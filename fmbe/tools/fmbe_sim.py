"""FMBE シミュレータ

playanimation コマンド列（アニメーション名 + Molang 式）を受け取り、
キツネの root/body/head ボーンを formula.md の規則で合成して、
アイテム空間 x0 → ワールド（キツネの足元が原点、block 単位）の 4×4 行列を返す。

使い方（コマンドライン）:
    python fmbe_sim.py ../extend.md xpos=1 yrot=30 scale=2
    python fmbe_sim.py ../original.md --new ypos=16      # Preview 26.10.24 以降の H を使う

規則（formula.md 1〜4 と同じ）:
- コマンドの順に、まず Molang 式を評価して変数を更新し、次にそのアニメーションをボーンに足す
- position・rotation は足し算、scale は掛け算。`this` はその時点までの値
- override のアニメーション（player.sleeping）は、自分が触るボーンだけを既定値に戻す
- 最初に animation.fox.setup が body の既定回転 90° を打ち消す
- head の pivot は実質値 (0,8,0) を使う（formula.md 4 の※）
- 変数が前のコマンドを参照し合う版があるので、frames 回くり返して定常にする

前提・仮定:
- q.model_scale = 1/16（minecart.move の rail_offset を ×16 で効かせる解釈。formula.md 5 の※）
- H は 3D ブロック用。旧バージョンの実測値から逆算したもの
"""
import re, math, sys
import numpy as np

# ---------------------------------------------------------------- Molang
TOK = re.compile(r"\s*(\d+\.\d*|\.\d+|\d+|[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*)*"
                 r"|\?\?|==|!=|<=|>=|&&|\|\||[-+*/()?:,=<>!;{}])")


def tokenize(s):
    s = s.strip(); out = []; i = 0
    while i < len(s):
        m = TOK.match(s, i)
        if not m:
            if s[i:].strip() == '': break
            raise SyntaxError(s[i:i + 30])
        out.append(m.group(1)); i = m.end()
    return out


def norm(name):
    n = name.lower()
    for a, b in (('variable.', 'v.'), ('query.', 'q.')):
        if n.startswith(a): n = b + n[len(a):]
    return n


D = math.radians
FUN = {
    'math.sin': lambda a: math.sin(D(a)), 'math.cos': lambda a: math.cos(D(a)),
    'math.asin': lambda a: math.degrees(math.asin(max(-1, min(1, a)))),
    'math.acos': lambda a: math.degrees(math.acos(max(-1, min(1, a)))),
    'math.atan2': lambda y, x: math.degrees(math.atan2(y, x)),
    'math.sqrt': lambda a: math.sqrt(a) if a >= 0 else 0.0,
    'math.abs': abs, 'math.pow': lambda a, b: a ** b,
    'math.min': min, 'math.max': max,
    'math.clamp': lambda a, lo, hi: max(lo, min(hi, a)),
}


class _Parser:
    """Molang のサブセット（代入・三項・??・論理・比較・四則・単項・math.*・loop）"""

    def __init__(s, toks, env): s.t = toks; s.i = 0; s.env = env
    def peek(s): return s.t[s.i] if s.i < len(s.t) else None

    def eat(s, x=None):
        tok = s.peek()
        if x is not None and tok != x: raise SyntaxError(f"expected {x} got {tok}")
        s.i += 1; return tok

    def program(s):
        val = 0.0
        while s.peek() is not None:
            if s.peek() == ';': s.eat(); continue
            val = s.loop() if s.peek() == 'loop' else s.assign()
        return val

    def loop(s):
        """loop(回数, { 文; … })"""
        s.eat('loop'); s.eat('('); n = int(s.assign()); s.eat(','); s.eat('{')
        start = s.i
        for _ in range(n):
            s.i = start
            while s.peek() != '}':
                if s.peek() == ';': s.eat(); continue
                s.assign()
        s.eat('}'); s.eat(')'); return 0.0

    def _is_name(s, tok): return tok is not None and re.match(r"[A-Za-z_]", tok)

    def assign(s):
        tok = s.peek()
        if s._is_name(tok) and s.i + 1 < len(s.t) and s.t[s.i + 1] == '=':
            s.eat(); s.eat('=')
            v = s.assign(); s.env[norm(tok)] = v; return v
        return s.ternary()

    def ternary(s):
        c = s.coalesce()
        if s.peek() == '?':
            s.eat(); a = s.assign(); s.eat(':'); b = s.assign()
            return a if c != 0 else b
        return c

    def coalesce(s):
        tok = s.peek()
        if s._is_name(tok) and s.i + 1 < len(s.t) and s.t[s.i + 1] == '??':
            s.eat(); s.eat('??'); b = s.coalesce()
            n = norm(tok)
            return s.env[n] if n in s.env else b
        return s.orr()

    def orr(s):
        a = s.andd()
        while s.peek() == '||': s.eat(); b = s.andd(); a = 1.0 if (a or b) else 0.0
        return a

    def andd(s):
        a = s.eq()
        while s.peek() == '&&': s.eat(); b = s.eq(); a = 1.0 if (a and b) else 0.0
        return a

    def eq(s):
        a = s.rel()
        while s.peek() in ('==', '!='):
            op = s.eat(); b = s.rel(); a = float((a == b) if op == '==' else (a != b))
        return a

    def rel(s):
        a = s.add()
        while s.peek() in ('<', '>', '<=', '>='):
            op = s.eat(); b = s.add()
            a = float({'<': a < b, '>': a > b, '<=': a <= b, '>=': a >= b}[op])
        return a

    def add(s):
        a = s.mul()
        while s.peek() in ('+', '-'):
            op = s.eat(); b = s.mul(); a = a + b if op == '+' else a - b
        return a

    def mul(s):
        a = s.unary()
        while s.peek() in ('*', '/'):
            op = s.eat(); b = s.unary(); a = a * b if op == '*' else (a / b if b != 0 else 0.0)
        return a

    def unary(s):
        if s.peek() == '-': s.eat(); return -s.unary()
        if s.peek() == '+': s.eat(); return s.unary()
        if s.peek() == '!': s.eat(); return float(not s.unary())
        return s.primary()

    def primary(s):
        tok = s.eat()
        if tok == '(':
            v = s.assign(); s.eat(')'); return v
        if re.match(r"[\d.]", tok): return float(tok)
        n = norm(tok)
        if s.peek() == '(' and n.startswith('math.'):
            s.eat('('); args = []
            if s.peek() != ')':
                args.append(s.assign())
                while s.peek() == ',': s.eat(); args.append(s.assign())
            s.eat(')'); return float(FUN[n](*args))
        if n == 'math.pi': return math.pi
        return float(s.env.get(n, 0.0))


def run(expr, env):
    """Molang 式を評価する。代入は env（変数名 → 値）に書き込まれる"""
    return _Parser(tokenize(str(expr)), env).program()


# ---------------------------------------------------------------- アニメーション
# vanilla の animation.json から、FMBE で使うボーン・チャンネルだけを写したもの
ANIM = {
    'animation.creeper.swelling': dict(bones={
        'body': {'scale': ['v.swelling_scale1', 'v.swelling_scale2', 'v.swelling_scale1']},
        'head': {'scale': ['v.swelling_scale1', 'v.swelling_scale2', 'v.swelling_scale1']}}),
    'animation.ender_dragon.neck_head_movement': dict(bones={
        'head': {'rotation': ['v.head_rotation_x - this', 'v.head_rotation_y - this', 'v.head_rotation_z - this'],
                 'position': ['v.head_position_x - this', 'v.head_position_y - this', 'v.head_position_z - this']}}),
    'animation.warden.move': dict(bones={
        'head': {'rotation': ['v.head_x_rot', 0, 'v.head_z_rot']},
        'body': {'rotation': ['v.body_x_rot', 0, 'v.body_z_rot']}}),
    'animation.player.attack.rotations': dict(bones={
        'body': {'rotation': [0, 'v.attack_body_rot_y', 0]}}),
    'animation.player.sleeping': dict(override=True, bones={
        'head': {'rotation': ['30.0 - this', '-this', '-this']},
        'root': {'position': ['24.0 * math.cos(query.body_y_rotation) * math.cos(query.sleep_rotation) - 24.0 * math.sin(query.body_y_rotation) * math.sin(query.sleep_rotation)', 0,
                              '24.0 * math.cos(query.body_y_rotation) * math.sin(query.sleep_rotation) + 24.0 * math.sin(query.body_y_rotation) * math.cos(query.sleep_rotation)'],
                 'rotation': [-90, '270.0 - query.sleep_rotation - query.body_y_rotation', 0]}}),
    'animation.parrot.moving': dict(bones={'body': {'position': [0, 'v.wing_flap * 0.3', 0]}}),
    'animation.parrot.dance': dict(bones={
        'body': {'position': ['v.dance.x - this', 'v.dance.y', 0]},
        'head': {'rotation': ['-this', '-this', 'v.dance.y * 23.0 - this']}}),
    'animation.minecart.move.v1.0': dict(bones={
        'root': {'position': ['v.rail_offset.x / q.model_scale', 'v.rail_offset.y / q.model_scale - 18.5', 'v.rail_offset.z / q.model_scale'],
                 'rotation': [0, 0, '-v.rail_rotation.z']}}),
    'animation.llama.baby_transform': dict(bones={
        'body': {'position': [0, -5.5, -5.0], 'scale': [1.2, 1.0, 1.0]},
        'head': {'position': [0, 2.0, 0], 'scale': [1.3, 1.2, 1.2]}}),
    'animation.fox.setup': dict(bones={'body': {'rotation': ['-this', 0, 0]}}),
}

# キツネのボーン。head の pivot は実質値（formula.md 4 の※）
GEO = {'root': dict(parent=None, pivot=[0, 0, 0], rot=[0, 0, 0]),
       'body': dict(parent='root', pivot=[0, 8, 0], rot=[90, 0, 0]),
       'head': dict(parent='body', pivot=[0, 8, 0], rot=[0, 0, 0])}


# ---------------------------------------------------------------- 行列
def Rx(a): a = D(a); c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1.]])
def Ry(a): a = D(a); c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1.]])
def Rz(a): a = D(a); c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
def T(v): M = np.eye(4); M[:3, 3] = v; return M
def S(v): return np.diag([*v, 1.])
def R(r): return Rz(-r[2]) @ Ry(r[1]) @ Rx(-r[0])   # ボーン回転の規約（formula.md 2）
def Sigma(u, k):
    """方向 u に k 倍伸ばす 4×4 行列"""
    u = np.asarray(u, float); M = np.eye(4); M[:3, :3] += (k - 1) * np.outer(u, u); return M


F = np.diag([1 / 16, 1 / 16, -1 / 16, 1.])
Y0 = T([0, 1 / 128, 0])
H_OLD = np.array([[3.5, 0, 0, 0], [0, 3.5, 0, 3], [0, 0, -3.5, -8], [0, 0, 0, 1.]])   # Preview 26.10.24 より前
H_NEW = T([0, 0.3, 0]) @ H_OLD                                                       # Preview 26.10.24 以降


# ---------------------------------------------------------------- 合成
def _default_pose():
    return {b: dict(position=np.zeros(3), rotation=np.array(g['rot'], float), scale=np.ones(3)) for b, g in GEO.items()}


def _apply_anim(pose, name, env):
    a = ANIM[name]
    if a.get('override'):
        for bone in a['bones']:
            g = GEO[bone]; pose[bone] = dict(position=np.zeros(3), rotation=np.array(g['rot'], float), scale=np.ones(3))
    for bone, chans in a['bones'].items():
        for ch, vals in chans.items():
            cur = pose[bone][ch]; new = cur.copy()
            for k in range(3):
                e = dict(env); e['this'] = cur[k]
                v = float(vals[k]) if isinstance(vals[k], (int, float)) else run(vals[k], e)
                new[k] = cur[k] * v if ch == 'scale' else cur[k] + v
            pose[bone][ch] = new


def simulate(cmds, inputs, yaw=0.0, frames=6, H=H_OLD, model_scale=1 / 16):
    """cmds: [(アニメーション名, Molang 式), ...]（コマンドの順）
    inputs: {'xpos': 1, ...}（v. は省略可）
    yaw: q.body_y_rotation
    戻り値: (4×4 行列, 変数, ボーンの姿勢)。行列は x0 → ワールド（キツネの足元が原点）"""
    env = {'q.body_y_rotation': yaw, 'q.sleep_rotation': 0.0, 'q.model_scale': model_scale}
    env.update({(k if k.startswith('v.') else 'v.' + k): float(v) for k, v in inputs.items()})
    for _ in range(frames):
        pose = _default_pose()
        _apply_anim(pose, 'animation.fox.setup', env)
        for name, expr in cmds:
            run(expr, env)
            _apply_anim(pose, name, env)
    M = np.eye(4)
    for b in ('root', 'body', 'head'):
        g = GEO[b]; p = pose[b]; c = np.array(g['pivot'], float)
        M = M @ T(c + p['position']) @ R(p['rotation']) @ S(p['scale']) @ T(-c)
    return Ry(-yaw) @ Y0 @ F @ M @ H, env, pose


CMD = re.compile(r'playanimation\s+@e\[[^\]]*\]\s+(\S+)\s+\S+\s+\S+\s+"(.*?)"\s+(\S+)', re.S)


def parse_cmds(text):
    """playanimation コマンド列 → [(アニメーション名, Molang 式), ...]"""
    return [(m.group(1), m.group(2)) for m in CMD.finditer(text)]


def load_md(path):
    """各版の md の最初の ```mcfunction ブロックからコマンドを読む"""
    text = open(path, encoding='utf8').read()
    m = re.search(r'```mcfunction\n(.*?)```', text, re.S)
    return parse_cmds(m.group(1))


if __name__ == '__main__':
    np.set_printoptions(suppress=True, precision=6)
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit()
    H = H_NEW if '--new' in args else H_OLD
    inputs = dict(a.split('=') for a in args[1:] if '=' in a)
    M = simulate(load_md(args[0]), inputs, H=H)[0]
    print(M)
