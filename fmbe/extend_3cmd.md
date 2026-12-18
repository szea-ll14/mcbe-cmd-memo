# Extend 3cmd

出典：bilibili [『FMBE』极限压缩！FMBE只需三cb？？？](https://www.bilibili.com/video/BV1d6RiBAErv)（摸鱼玖霖作、コマンドは固定コメントにある）

記号・一般式は [formula.md](formula.md) を参照。

## 1. コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.xrot = v.xrot ?? 0;
  v.yrot = v.yrot ?? 0;
  v.zrot = v.zrot ?? 0;
  v.xpos = v.xpos ?? 0;
  v.ypos = v.ypos ?? 0;
  v.zpos = v.zpos ?? 0;
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.scale = v.scale ?? 1;
  v.extend_scale = v.extend_scale ?? 1;
  v.extend_xrot = v.extend_xrot ?? 90;
  v.extend_yrot = v.extend_yrot ?? 0;
  v.rex = v.extend_xrot - 90;
  v.rx.co = math.cos(v.xrot);
  v.rx.si = math.sin(v.xrot);
  v.ry.co = math.cos(v.yrot - q.body_y_rotation);
  v.ry.si = math.sin(v.yrot - q.body_y_rotation);
  v.rz.co = math.cos(v.zrot);
  v.rz.si = math.sin(v.zrot);
  v.v1.x = v.exy.co;
  v.v1.z = v.exy.si;
  v.v2.x = v.exx.si * v.exy.si;
  v.v2.y = v.exx.co;
  v.v2.z = -v.exx.si * v.exy.co;
  v.v3.x = -v.exx.co * v.exy.si;
  v.v3.y = v.exx.si;
  v.v3.z = v.exy.co * v.exx.co;
  v.t1.x = v.ry.co * v.rz.co + v.ry.si * v.rx.si * v.rz.si;
  v.t1.y = v.ry.si * v.rx.si * v.rz.co - v.ry.co * v.rz.si;
  v.t1.z = v.ry.si * v.rx.co;
  v.t2.x = v.rx.co * v.rz.si;
  v.t2.y = v.rx.co * v.rz.co;
  v.t2.z = -v.rx.si;
  v.t3.x = -v.ry.si * v.rz.co + v.ry.co * v.rx.si * v.rz.si;
  v.t3.y = v.ry.co * v.rx.si * v.rz.co + v.ry.si * v.rz.si;
  v.t3.z = v.ry.co * v.rx.co;
  v.ar11 = v.v1.x * v.t1.x + v.v1.z * v.t1.z;
  v.ar13 = v.v1.x * v.t3.x + v.v1.z * v.t3.z;
  v.ar21 = v.v2.x * v.t1.x + v.v2.y * v.t1.y + v.v2.z * v.t1.z;
  v.ar22 = v.v2.x * v.t2.x + v.v2.y * v.t2.y + v.v2.z * v.t2.z;
  v.ar23 = v.v2.x * v.t3.x + v.v2.y * v.t3.y + v.v2.z * v.t3.z;
  v.ar31 = v.v3.x * v.t1.x + v.v3.y * v.t1.y + v.v3.z * v.t1.z;
  v.ar33 = v.v3.x * v.t3.x + v.v3.y * v.t3.y + v.v3.z * v.t3.z;
  v.body_x_rot = math.asin(v.ar23);
  v.r_lock = 90 == math.abs(v.body_x_rot) ? 1 : 0;
  v.body_z_rot = v.r_lock ? 0 : -math.atan2(v.ar21, v.ar22);
  v.temp_y = v.r_lock ? -math.atan2(v.ar31, v.ar11) : -math.atan2(v.ar13, v.ar33);
" c1

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.exx.co = math.cos(v.rex);
  v.exx.si = math.sin(v.rex);
  v.exy.co = math.cos(v.extend_yrot);
  v.exy.si = math.sin(v.extend_yrot);
  v.ty.co = math.cos(v.temp_y);
  v.ty.si = math.sin(v.temp_y);
  v.r11 = v.exy.co * v.ty.co - v.exy.si * v.exx.co * v.ty.si;
  v.r12 = v.exy.si * v.exx.si;
  v.r13 = v.exy.si * v.exx.co * v.ty.co + v.exy.co * v.ty.si;
  v.r21 = v.exx.si * v.ty.si;
  v.r22 = v.exx.co;
  v.r23 = -v.exx.si * v.ty.co;
  v.r33 = v.exy.co * v.exx.co * v.ty.co - v.exy.si * v.ty.si;
  v.head_rotation_y = math.asin(v.r13);
  v.ex_lock = 90 == math.abs(v.head_rotation_y) ? 1 : 0;
  v.head_rotation_z = v.ex_lock ? 0 : math.atan2(v.r12, v.r11);
  v.test = v.body_z_rot == 90 ? 1 : 0;
  v.head_rotation_x = v.ex_lock ? (v.test ? -1 : 1) * math.atan2(v.r21, v.r22) : math.atan2(-v.r23, v.r33);
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale2 = v.extend_scale * (v.swelling_scale1 = (math.sqrt(32 / 7 * v.scale)));
  v.xr = v.body_x_rot;
  v.yr = q.body_y_rotation;
  v.zr = -v.body_z_rot;
  v.p1.x = -math.cos(v.zr) * math.cos(v.yr);
  v.p1.y = math.sin(v.zr);
  v.p1.z = -math.cos(v.zr) * math.sin(v.yr);
  v.p2.x = math.cos(v.xr) * math.sin(v.zr) * math.cos(v.yr) + math.sin(v.xr) * math.sin(v.yr);
  v.p2.y = math.cos(v.xr) * math.cos(v.zr);
  v.p2.z = -math.sin(v.xr) * math.cos(v.yr) + math.cos(v.xr) * math.sin(v.zr) * math.sin(v.yr);
  v.p3.x = math.sin(v.xr) * math.sin(v.zr) * math.cos(v.yr) - math.cos(v.xr) * math.sin(v.yr);
  v.p3.y = math.sin(v.xr) * math.cos(v.zr);
  v.p3.z = math.cos(v.xr) * math.cos(v.yr) + math.sin(v.xr) * math.sin(v.zr) * math.sin(v.yr);
  v.align_x.x = v.rz.si * v.rx.si * math.sin(v.yrot) - v.rz.co * math.cos(v.yrot);
  v.align_y.x = -v.rz.si * v.rx.co;
  v.align_z.x = v.rz.si * v.rx.si * math.cos(v.yrot) + v.rz.co * math.sin(v.yrot);
  v.align_x.y = -v.rz.si * math.cos(v.yrot) + v.rz.co * v.rx.si * math.sin(v.yrot);
  v.align_y.y = v.rz.co * v.rx.co;
  v.align_z.y = -v.rz.co * v.rx.si * math.cos(v.yrot) - v.rz.si * math.sin(v.yrot);
  v.align_x.z = v.rx.co * math.sin(v.yrot);
  v.align_y.z = -v.rx.si;
  v.align_z.z = -v.rx.co * math.cos(v.yrot);
  v.qr = math.sqrt(v.scale);
  v.xp = v.qr * (7.5 * v.xpos + v.align_x.y * (11 + 7.5 * (v.ybasepos + (v.extend_scale - 1) * 1.4125)) + v.align_x.z * (-17 + 7.5 * v.zbasepos) + 7.5 * v.xbasepos * v.align_x.x);
  v.yp = v.qr * ((v.scale / 2 - 0.5) / v.scale * 7.5 + 7.5 * v.ypos + v.align_y.y * (11 + 7.5 * (v.ybasepos + (v.extend_scale - 1) * 1.4125)) + v.align_y.z * (-17 + 7.5 * v.zbasepos) + 7.5 * (v.xbasepos * v.align_y.x) - 4);
  v.zp = v.qr * (7.5 * v.zpos + v.align_z.y * (11 + 7.5 * (v.ybasepos + (v.extend_scale - 1) * 1.4125)) + v.align_z.z * (-17 + 7.5 * v.zbasepos) + 7.5 * v.xbasepos * v.align_z.x);
  v.head_position_x = v.xp * v.p1.x + v.yp * v.p1.y + v.zp * v.p1.z;
  v.head_position_y = v.xp * v.p2.x + v.yp * v.p2.y + v.zp * v.p2.z;
  v.head_position_z = v.xp * v.p3.x + v.yp * v.p3.y + v.zp * v.p3.z;
" c3
```

## 2. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $` 𝒑 `$ [block]（$` x,\ z `$ は反転。3. を参照） |
| `v.xrot` `v.yrot` `v.zrot` | $` r_x,\ r_y,\ r_z `$ |
| `v.scale` | $` s `$ |
| `v.extend_scale` | $` e_s `$ |
| `v.extend_xrot` `v.extend_yrot` | $` e_x,\ e_y `$（既定 $` 90,\ 0 `$） |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $` 𝒃 `$ [block] |

## 3. 変換行列（近似、$` κ = 7.5/7.483 = 1.0022 `$）
```math
𝒙 ≈ κ s𝜮_{𝑸𝒏}(e_s)\mathop{\mathrm{diag}}(-1,\ 1,\ -1)𝒑 + 𝑸 s𝜮_𝒏(e_s)𝜮_{𝒆_y}(e_s)(𝒙_0 + κ𝒃' ) + 𝜺
```

```math
𝑸 = 𝑹_y(-r_y)𝑹_x(r_x)𝑹_z(-r_z),\qquad
𝒏=\begin{bmatrix} \sin e_y\cos e_x \\ \sin e_x \\ \cos e_y\cos e_x \end{bmatrix}(\text{既定 } e_x=90 ⇒ 𝒏=𝒆_y)
```

- この式は26.10より前のもの（5. を参照）
- **線形部分**（向き・伸縮・剪断）は [Extend](extend.md) と同じ構造。ただしextendの角度の符号が逆（$` 𝒏 `$ の $` x `$・$` y `$ 成分の符号）
- **pos**：
  - 単位はblock。ワールド軸方向に動くが、**$` x `$ と $` z `$ が反転**している
  - さらに $` s `$ と $` 𝜮_{𝑸𝒏}(e_s) `$ がかかる。$` 𝑸𝒏 `$ は回転後のブロックのextend方向で、posもその方向に $` e_s `$ 倍に伸びる。scaleやextendをかけた状態でposを動かすと、移動量が変わる
- **basepos**：$` 𝒃'=(b_x',\ b_y/e_s,\ b_z) `$
  - $` b_z `$ はアイテムのローカル軸どおり
  - $` b_y `$ は $` 1/e_s `$ がかかる（$` y `$ 方向の伸縮を受けない）
  - $` b_x `$ は `v.align_x.*` が `math.sin(v.yrot)` を使っているためか、$` r_y≠0 `$ のとき余計に回る（$` r_y=50 `$ では約 $` 2r_y `$ 回転した方向へ）。符号ミスの可能性が高い
- $` 𝜺 `$：近似定数による小さなずれ。全変数0で $` (0,\ 0.015,\ 0.014) `$ block

※ ここは数値実験からの当てはめ。線形部分（誤差 $` 10^{-14} `$）とposの項（$` κ=7.5/(16/\sqrt{32/7}) `$ を丸めずに使えば誤差 $` 10^{-14} `$）は、ランダム入力で一致を確認した（[tools/verify.py](tools/verify.py)）。$` b_x `$ と $` 𝜺 `$ は数値で観察しただけ。

## 4. 構成
- `player.sleeping` を使わない。rootは動かさず、$` ψ `$ は各式の `q.body_y_rotation` で打ち消している（$` ψ `$ によらないことは確認済み）
- `fox.move` の枠を `ender_dragon` で上書きしている
- 3コマンドの間で変数を前のコマンドから参照し合っている（例：`v.exx.co` は2番目で作って1番目で使う）。数フレーム後に定常になる
- 定数が近似値（$` 7.5 ≈ 16/\sqrt{32/7}=7.483 `$ など）なので、結果は約0.2%と0.01〜0.08 blockずれる

## 5. ズレ
- 26.10に**未対応**（headの $` y `$ 基準値が5のまま）。26.10以降では、ブロックがローカル $` y `$ に $` \frac{3}{35}s `$ block高く表示される（[formula.md](formula.md) 4.1）
- これとは別に、定数の近似によるズレもある
  - 原点の $` +0.041,\ +0.014 `$
  - 回転中心が足元より約 $` 0.027s `$ 下にある
  - 原因は `11`、`-17`、`- 4`、`(v.scale / 2 - 0.5) / v.scale * 7.5` など

## 6. 未確認の点
ゲーム内で確かめたい：

- posの $` x,\ z `$ 反転
- $` r_y≠0 `$ のときの $` b_x `$ の回り込み
- 確認例：`v.yrot=90; v.xbasepos=1`
- `sleeping` を使わないので、一般式の定数 $` 1/128 `$ が同じ値かどうか
