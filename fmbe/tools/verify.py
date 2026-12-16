"""各版の md に書いた変換行列が、シミュレータの結果と一致するかを確かめる

    python verify.py

コマンドは各版の md から直接読む。ランダムな入力（キツネの向き ψ も含む）で
シミュレータの行列と md の式を比べ、最大誤差を出す。
旧 H（Preview 26.10.24 より前）と新 H（以降）の両方で確かめる。
新 H では、各式の右端に T(0, 3/35, 0) が掛かる（formula.md 4.1）。
"""
import os
import numpy as np
from fmbe_sim import simulate, load_md, H_OLD, H_NEW, T, S, Rx, Ry, Rz, Sigma, D

HERE = os.path.dirname(os.path.abspath(__file__))
md = lambda name: load_md(os.path.join(HERE, '..', name))
rng = np.random.default_rng(0)
NEW_SHIFT = T([0, 3 / 35, 0])


def rand(keys, pos=2.0):
    out = {}
    for k in keys:
        if 'rot' in k: out[k] = rng.uniform(-170, 170)
        elif 'scale' in k: out[k] = rng.uniform(0.4, 2.5)
        else: out[k] = rng.uniform(-pos, pos)
    return out


def check(name, cmds, keys, formula, pos=2.0, n=40):
    for era, H, shift in (('旧H', H_OLD, np.eye(4)), ('新H', H_NEW, NEW_SHIFT)):
        err = 0
        for _ in range(n):
            kw = rand(keys, pos)
            M = simulate(cmds, kw, yaw=rng.uniform(-180, 180), H=H)[0]
            err = max(err, np.abs(M - formula(**kw) @ shift).max())
        print(f'{name:15s} {era}  最大誤差 {err:.1e}')


# ---------------------------------------------------------------- Original（original.md 3）
LAM = 2.1385 ** 2 * 7 / 32
MU = (3741 / 8000) / (2.1385 * 7 / 32)
DELTA_OLD = (10.0509 / 2.1385 - 5) * 2 / 7
HALF = (16 * 1.6485 - 18.5) / 16 + 1 / 128


def original(xpos, ypos, zpos, xrot, yrot, zrot, scale, xzscale, yscale, xbasepos, ybasepos, zbasepos):
    s, a, c = scale, xzscale, yscale
    return (T([xpos / 16, ypos / 16 + HALF, zpos / 16]) @ Ry(-yrot) @ Rz(-zrot) @ Rx(xrot)
            @ S([LAM * s * a, LAM * s * c, LAM * s * a])
            @ T([MU * xbasepos / 16, MU * ybasepos / 16 + DELTA_OLD, MU * zbasepos / 16]))


# ---------------------------------------------------------------- Extend（extend.md 3）
def extend(xpos, ypos, zpos, xrot, yrot, zrot, scale, extend_scale, extend_xrot, extend_yrot, xbasepos, ybasepos, zbasepos):
    ex, ey, es = extend_xrot, extend_yrot, extend_scale
    n = (Ry(-ey) @ Rx(ex))[:3, 2]
    return (T([xpos, ypos, zpos]) @ Ry(-yrot) @ Rx(xrot) @ Rz(-zrot) @ S([scale] * 3)
            @ Sigma(n, es) @ Sigma([0, 1, 0], es) @ T([xbasepos, ybasepos, zbasepos]))


# ---------------------------------------------------------------- xyzscale・xyzscale 6cmd（各 md の 2）
def xyzscale(xpos, ypos, zpos, xrot, yrot, zrot, scale, xscale, yscale, zscale, xbasepos, ybasepos, zbasepos):
    return (T([xpos, ypos, zpos]) @ Ry(-yrot) @ Rx(xrot) @ Rz(-zrot)
            @ S([scale * xscale, scale * yscale, scale * zscale]) @ T([xbasepos, ybasepos - 3 / 35, zbasepos]))


# ---------------------------------------------------------------- xyzscale Extend（xyzscale_extend.md 3）
def xyzscale_extend(xpos, ypos, zpos, xrot, yrot, zrot, scale, xzscale, yscale, extend_scale, extend_xrot, extend_yrot, xbasepos, ybasepos, zbasepos):
    n = (Ry(-extend_yrot) @ Rx(extend_xrot))[:3, 2]
    return (T([xpos, ypos, zpos]) @ Ry(-yrot) @ Rx(xrot) @ Rz(-zrot) @ S([scale] * 3)
            @ Sigma(n, extend_scale) @ S([xzscale, yscale, xzscale]) @ T([xbasepos, ybasepos - 3 / 35, zbasepos]))


# ---------------------------------------------------------------- Extend 3cmd（extend_3cmd.md 2、近似式）
def check_extend_3cmd(cmds, n=20):
    """線形部分 Q s Σ_n Σ_y と、pos の項 κ s Σ_{Qn} diag(-1,1,-1) p だけを確かめる"""
    kappa = 7.5 / (16 / np.sqrt(32 / 7))
    el = ep = 0
    for _ in range(n):
        kw = rand(['xrot', 'yrot', 'zrot', 'scale', 'extend_scale', 'extend_xrot', 'extend_yrot'])
        ex, ey, es, s = kw['extend_xrot'], kw['extend_yrot'], kw['extend_scale'], kw['scale']
        nv = np.array([np.sin(D(ey)) * np.cos(D(ex)), np.sin(D(ex)), np.cos(D(ey)) * np.cos(D(ex))])
        Q = Ry(-kw['yrot']) @ Rx(kw['xrot']) @ Rz(-kw['zrot'])
        M = simulate(cmds, kw)[0]
        el = max(el, np.abs(M[:3, :3] - (Q @ S([s] * 3) @ Sigma(nv, es) @ Sigma([0, 1, 0], es))[:3, :3]).max())
        p = rng.uniform(-2, 2, 3)
        dt = simulate(cmds, dict(kw, xpos=p[0], ypos=p[1], zpos=p[2]))[0][:3, 3] - M[:3, 3]
        ep = max(ep, np.abs(dt - kappa * s * Sigma(Q[:3, :3] @ nv, es)[:3, :3] @ (np.array([-1, 1, -1]) * p)).max())
    print(f'{"Extend 3cmd":15s} 線形部分  最大誤差 {el:.1e}')
    print(f'{"Extend 3cmd":15s} posの項   最大誤差 {ep:.1e}')


# ---------------------------------------------------------------- Affine（affine.md 2）
def check_affine(cmds, n=60, n_llama=4):
    """JE の transformation（並進・左回転・スケール・右回転）と比べる。新 H"""
    def quat(q):
        x, y, z, w = q / np.linalg.norm(q); M = np.eye(4)
        M[:3, :3] = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
        return M
    err = cnt = 0
    while cnt < n:
        t, l, r = rng.uniform(-3, 3, 3), rng.normal(size=4), rng.normal(size=4)
        s = np.exp(rng.uniform(-1.5, 1.5, 3)) * rng.choice([-1, 1], 3)
        a = np.sort(abs(s))[::-1]
        if min(a[0] / a[1], a[1] / a[2]) > 1.2 ** n_llama: continue   # 届かない範囲（affine.md 3）
        cnt += 1
        kw = dict(zip('tx ty tz lx ly lz lw sx sy sz rx ry rz rw'.split(), [*t, *l, *s, *r]))
        M = simulate(cmds, kw, yaw=rng.uniform(-180, 180), frames=2, H=H_NEW)[0]
        err = max(err, np.abs(M - T(t) @ quat(l) @ S(s) @ quat(r) @ T([.5, .5, .5])).max())
    print(f'{"Affine":15s} 新H  最大誤差 {err:.1e}')


# ---------------------------------------------------------------- Plane（plane.md 2）
def check_plane(cmds, n=100):
    """ブロックの上面の 4 頂点が t, t+u, t+v, t+u+v に来るか。新 H"""
    err = 0
    for _ in range(n):
        u, v, t = rng.normal(size=3) * 2, rng.normal(size=3), rng.uniform(-5, 5, 3)
        kw = dict(zip('ux uy uz vx vy vz tx ty tz'.split(), [*u, *v, *t]))
        M = simulate(cmds, kw, yaw=rng.uniform(-180, 180), frames=2, H=H_NEW)[0]
        for a in (0, 1):
            for b in (0, 1):
                err = max(err, np.abs((M @ [a - .5, .5, b - .5, 1])[:3] - (t + a * u + b * v)).max())
    print(f'{"Plane":15s} 新H  最大誤差 {err:.1e}')


if __name__ == '__main__':
    check('Original', md('original.md'),
          ['xpos', 'ypos', 'zpos', 'xrot', 'yrot', 'zrot', 'scale', 'xzscale', 'yscale', 'xbasepos', 'ybasepos', 'zbasepos'],
          original, pos=30)
    check('Extend', md('extend.md'),
          ['xpos', 'ypos', 'zpos', 'xrot', 'yrot', 'zrot', 'scale', 'extend_scale', 'extend_xrot', 'extend_yrot', 'xbasepos', 'ybasepos', 'zbasepos'],
          extend)
    for name, file in (('xyzscale', 'xyzscale.md'), ('xyzscale 6cmd', 'xyzscale_6cmd.md')):
        check(name, md(file),
              ['xpos', 'ypos', 'zpos', 'xrot', 'yrot', 'zrot', 'scale', 'xscale', 'yscale', 'zscale', 'xbasepos', 'ybasepos', 'zbasepos'],
              xyzscale)
    check('xyzscale Extend', md('xyzscale_extend.md'),
          ['xpos', 'ypos', 'zpos', 'xrot', 'yrot', 'zrot', 'scale', 'xzscale', 'yscale', 'extend_scale', 'extend_xrot', 'extend_yrot', 'xbasepos', 'ybasepos', 'zbasepos'],
          xyzscale_extend)
    check_extend_3cmd(md('extend_3cmd.md'))
    check_affine(md('affine.md'))
    check_plane(md('plane.md'))
