# Affine

JEのディスプレイエンティティの `transformation` と同じ入力で、任意のアフィン変換をかけるFMBE（11コマンド）。

出典：このフォルダで新しく作ったもの。**シミュレータで確かめただけで、ゲーム内では未確認**（「6. ゲーム内で確かめること」）

1行ずつ貼れる形は [affine.mcfunction](affine.mcfunction)。記号・一般式は [formula.md](formula.md) を参照。

## コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.llama.baby_transform _ 0 "
  v.n = 1;
" c2

/playanimation @e[tag=fmbe] animation.llama.baby_transform _ 0 "
  v.n = 2;
" c3

/playanimation @e[tag=fmbe] animation.llama.baby_transform _ 0 "
  v.n = 3;
" c4

/playanimation @e[tag=fmbe] animation.llama.baby_transform _ 0 "
  v.n = 4;
" c5

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.tx = v.tx ?? 0;
  v.ty = v.ty ?? 0;
  v.tz = v.tz ?? 0;
  v.lx = v.lx ?? 0;
  v.ly = v.ly ?? 0;
  v.lz = v.lz ?? 0;
  v.lw = v.lw ?? 1;
  v.sx = v.sx ?? 1;
  v.sy = v.sy ?? 1;
  v.sz = v.sz ?? 1;
  v.rx = v.rx ?? 0;
  v.ry = v.ry ?? 0;
  v.rz = v.rz ?? 0;
  v.rw = v.rw ?? 1;
  v.ox = v.ox ?? 0.5;
  v.oy = v.oy ?? 0.5;
  v.oz = v.oz ?? 0.5;
  t.n = 2 / (v.lx * v.lx + v.ly * v.ly + v.lz * v.lz + v.lw * v.lw);
  t.a00 = 1 - t.n * (v.ly * v.ly + v.lz * v.lz);
  t.a01 = t.n * (v.lx * v.ly - v.lz * v.lw);
  t.a02 = t.n * (v.lx * v.lz + v.ly * v.lw);
  t.a10 = t.n * (v.lx * v.ly + v.lz * v.lw);
  t.a11 = 1 - t.n * (v.lx * v.lx + v.lz * v.lz);
  t.a12 = t.n * (v.ly * v.lz - v.lx * v.lw);
  t.a20 = t.n * (v.lx * v.lz - v.ly * v.lw);
  t.a21 = t.n * (v.ly * v.lz + v.lx * v.lw);
  t.a22 = 1 - t.n * (v.lx * v.lx + v.ly * v.ly);
  t.n = 2 / (v.rx * v.rx + v.ry * v.ry + v.rz * v.rz + v.rw * v.rw);
  t.b00 = 1 - t.n * (v.ry * v.ry + v.rz * v.rz);
  t.b01 = t.n * (v.rx * v.ry - v.rz * v.rw);
  t.b02 = t.n * (v.rx * v.rz + v.ry * v.rw);
  t.b10 = t.n * (v.rx * v.ry + v.rz * v.rw);
  t.b11 = 1 - t.n * (v.rx * v.rx + v.rz * v.rz);
  t.b12 = t.n * (v.ry * v.rz - v.rx * v.rw);
  t.b20 = t.n * (v.rx * v.rz - v.ry * v.rw);
  t.b21 = t.n * (v.ry * v.rz + v.rx * v.rw);
  t.b22 = 1 - t.n * (v.rx * v.rx + v.ry * v.ry);
  t.sx = math.abs(v.sx) < 0.001 ? 0.001 : v.sx;
  t.sy = math.abs(v.sy) < 0.001 ? 0.001 : v.sy;
  t.sz = math.abs(v.sz) < 0.001 ? 0.001 : v.sz;
  t.hx = math.abs(t.sx);
  t.hy = math.abs(t.sy);
  t.hz = math.abs(t.sz);
  t.mx = math.max(t.hx, math.max(t.hy, t.hz));
  t.mn = math.min(t.hx, math.min(t.hy, t.hz));
  t.md = math.max(math.min(t.hx, t.hy), math.min(math.max(t.hx, t.hy), t.hz));
  t.e = t.mx * t.mn <= t.md * t.md;
  t.d0 = t.e ? t.sx / t.mx : t.mn / t.sx;
  t.d1 = t.e ? t.sy / t.mx : t.mn / t.sy;
  t.d2 = t.e ? t.sz / t.mx : t.mn / t.sz;
  t.n00 = -(t.a20 * t.d0 * t.b00 + t.a21 * t.d1 * t.b10 + t.a22 * t.d2 * t.b20);
  t.n01 = -(t.a20 * t.d0 * t.b01 + t.a21 * t.d1 * t.b11 + t.a22 * t.d2 * t.b21);
  t.n02 = (t.a20 * t.d0 * t.b02 + t.a21 * t.d1 * t.b12 + t.a22 * t.d2 * t.b22);
  t.n10 = -(t.a00 * t.d0 * t.b00 + t.a01 * t.d1 * t.b10 + t.a02 * t.d2 * t.b20);
  t.n11 = -(t.a00 * t.d0 * t.b01 + t.a01 * t.d1 * t.b11 + t.a02 * t.d2 * t.b21);
  t.n12 = (t.a00 * t.d0 * t.b02 + t.a01 * t.d1 * t.b12 + t.a02 * t.d2 * t.b22);
  t.n20 = -(t.a10 * t.d0 * t.b00 + t.a11 * t.d1 * t.b10 + t.a12 * t.d2 * t.b20);
  t.n21 = -(t.a10 * t.d0 * t.b01 + t.a11 * t.d1 * t.b11 + t.a12 * t.d2 * t.b21);
  t.n22 = (t.a10 * t.d0 * t.b02 + t.a11 * t.d1 * t.b12 + t.a12 * t.d2 * t.b22);
  t.c00 = t.n00 * t.n00 + t.n10 * t.n10 + t.n20 * t.n20;
  t.c11 = t.n01 * t.n01 + t.n11 * t.n11 + t.n21 * t.n21;
  t.c22 = t.n02 * t.n02 + t.n12 * t.n12 + t.n22 * t.n22;
  t.c01 = t.n00 * t.n01 + t.n10 * t.n11 + t.n20 * t.n21;
  t.c02 = t.n00 * t.n02 + t.n10 * t.n12 + t.n20 * t.n22;
  t.c12 = t.n01 * t.n02 + t.n11 * t.n12 + t.n21 * t.n22;
  t.p = math.pow(1.2, v.n);
  t.k = t.p * t.p;
  t.i1 = t.c00 + t.c22;
  t.i2 = t.c00 * t.c22 - t.c02 * t.c02;
  t.i3 = t.c00 * t.c11 - t.c01 * t.c01 + t.c11 * t.c22 - t.c12 * t.c12;
  t.i4 = t.d0 * t.d0 * t.d1 * t.d1 * t.d2 * t.d2;
  t.lo = 1;
  t.hi = math.max(1, t.k * t.i1 / t.c11);
  loop(20, {
    t.g = math.sqrt(t.lo * t.hi);
    t.j1 = t.i1 + t.g * t.c11;
    t.j2 = t.i2 + t.g * t.i3;
    t.q = t.j1 / 3;
    t.w = math.sqrt(math.max(t.q * t.q - t.j2 / 3, 0.000000000001));
    t.f = math.acos(math.clamp((2 * t.q * t.q * t.q - t.q * t.j2 + t.g * t.i4) / (2 * t.w * t.w * t.w), -1, 1)) / 3;
    t.l1 = t.q + 2 * t.w * math.cos(t.f);
    t.l2 = t.q + 2 * t.w * math.cos(t.f - 120);
    t.o = t.l1 < t.k * t.l2;
    t.lo = t.o ? t.g : t.lo;
    t.hi = t.o ? t.hi : t.g;
  });
  t.m = math.sqrt(t.g);
  t.n01 = t.n01 * t.m;
  t.n11 = t.n11 * t.m;
  t.n21 = t.n21 * t.m;
  t.x0 = t.c00 - t.l1;
  t.x1 = t.c11 * t.g - t.l1;
  t.x2 = t.c22 - t.l1;
  t.y0 = t.c01 * t.m;
  t.y2 = t.c12 * t.m;
  t.z00 = t.x1 * t.x2 - t.y2 * t.y2;
  t.z11 = t.x0 * t.x2 - t.c02 * t.c02;
  t.z22 = t.x0 * t.x1 - t.y0 * t.y0;
  t.z01 = t.c02 * t.y2 - t.y0 * t.x2;
  t.z02 = t.y0 * t.y2 - t.c02 * t.x1;
  t.z12 = t.y0 * t.c02 - t.x0 * t.y2;
  t.r = t.z00 >= t.z11 && t.z00 >= t.z22 ? 0 : (t.z11 >= t.z22 ? 1 : 2);
  t.w0 = t.r == 0 ? t.z00 : (t.r == 1 ? t.z01 : t.z02);
  t.w1 = t.r == 0 ? t.z01 : (t.r == 1 ? t.z11 : t.z12);
  t.w2 = t.r == 0 ? t.z02 : (t.r == 1 ? t.z12 : t.z22);
  t.f = math.sqrt(t.w0 * t.w0 + t.w1 * t.w1 + t.w2 * t.w2);
  t.w0 = t.w0 / t.f;
  t.w1 = t.w1 / t.f;
  t.w2 = t.w2 / t.f;
  t.f = math.atan2(t.w1, t.w0);
  t.e0 = -math.sin(t.f);
  t.e1 = math.cos(t.f);
  t.f0 = -t.w2 * t.e1;
  t.f1 = t.w2 * t.e0;
  t.f2 = t.w0 * t.e1 - t.w1 * t.e0;
  t.g0 = t.n00 * t.e0 + t.n01 * t.e1;
  t.g1 = t.n10 * t.e0 + t.n11 * t.e1;
  t.g2 = t.n20 * t.e0 + t.n21 * t.e1;
  t.h0 = t.n00 * t.f0 + t.n01 * t.f1 + t.n02 * t.f2;
  t.h1 = t.n10 * t.f0 + t.n11 * t.f1 + t.n12 * t.f2;
  t.h2 = t.n20 * t.f0 + t.n21 * t.f1 + t.n22 * t.f2;
  t.f = math.atan2(2 * (t.g0 * t.h0 + t.g1 * t.h1 + t.g2 * t.h2), t.g0 * t.g0 + t.g1 * t.g1 + t.g2 * t.g2 - (t.h0 * t.h0 + t.h1 * t.h1 + t.h2 * t.h2)) / 2;
  t.cs = math.cos(t.f);
  t.sn = math.sin(t.f);
  t.v0 = t.cs * t.e0 + t.sn * t.f0;
  t.v1 = t.cs * t.e1 + t.sn * t.f1;
  t.v2 = t.sn * t.f2;
  t.q0 = t.w1 * t.v2 - t.w2 * t.v1;
  t.q1 = t.w2 * t.v0 - t.w0 * t.v2;
  t.q2 = t.w0 * t.v1 - t.w1 * t.v0;
  t.u0 = t.n00 * t.w0 + t.n01 * t.w1 + t.n02 * t.w2;
  t.u1 = t.n10 * t.w0 + t.n11 * t.w1 + t.n12 * t.w2;
  t.u2 = t.n20 * t.w0 + t.n21 * t.w1 + t.n22 * t.w2;
  t.o0 = t.cs * t.g0 + t.sn * t.h0;
  t.o1 = t.cs * t.g1 + t.sn * t.h1;
  t.o2 = t.cs * t.g2 + t.sn * t.h2;
  t.s1 = math.sqrt(t.u0 * t.u0 + t.u1 * t.u1 + t.u2 * t.u2);
  t.u0 = t.u0 / t.s1;
  t.u1 = t.u1 / t.s1;
  t.u2 = t.u2 / t.s1;
  t.f = t.o0 * t.u0 + t.o1 * t.u1 + t.o2 * t.u2;
  t.o0 = t.o0 - t.f * t.u0;
  t.o1 = t.o1 - t.f * t.u1;
  t.o2 = t.o2 - t.f * t.u2;
  t.f = math.sqrt(t.o0 * t.o0 + t.o1 * t.o1 + t.o2 * t.o2);
  t.o0 = t.o0 / t.f;
  t.o1 = t.o1 / t.f;
  t.o2 = t.o2 / t.f;
  t.y0 = t.u1 * t.o2 - t.u2 * t.o1;
  t.y1 = t.u2 * t.o0 - t.u0 * t.o2;
  t.y2 = t.u0 * t.o1 - t.u1 * t.o0;
  t.s3 = t.y0 * (t.n00 * t.q0 + t.n01 * t.q1 + t.n02 * t.q2) + t.y1 * (t.n10 * t.q0 + t.n11 * t.q1 + t.n12 * t.q2) + t.y2 * (t.n20 * t.q0 + t.n21 * t.q1 + t.n22 * t.q2);
  t.x0 = t.e ? t.u0 : t.o0;
  t.z0 = t.e ? -t.o0 : t.u0;
  t.x1 = t.e ? t.u1 : t.o1;
  t.z1 = t.e ? -t.o1 : t.u1;
  t.x2 = t.e ? t.u2 : t.o2;
  t.z2 = t.e ? -t.o2 : t.u2;
  t.i0 = t.e ? t.w0 : t.v0;
  t.k0 = t.e ? -t.v0 : t.w0;
  t.i1 = t.e ? t.w1 : t.v1;
  t.k1 = t.e ? -t.v1 : t.w1;
  t.i2 = t.e ? t.w2 : t.v2;
  t.k2 = t.e ? -t.v2 : t.w2;
  t.da = t.e ? 32 / 7 * t.mx * t.s1 / t.p : 32 / 7 * t.mn / t.s1;
  t.db = t.e ? 32 / 7 * t.mx * t.s3 : 32 / 7 * t.mn / t.s3;
  t.dt = t.e ? 1 / t.m : t.m;
  t.f = math.atan2(t.x1, t.x0);
  v.body_z_rot = -t.f;
  v.attack_body_rot_y = math.atan2(-t.x2, math.sqrt(t.x0 * t.x0 + t.x1 * t.x1));
  t.e0 = -math.sin(t.f);
  t.e1 = math.cos(t.f);
  v.body_x_rot = math.atan2(t.z0 * t.e0 + t.z1 * t.e1, t.y0 * t.e0 + t.y1 * t.e1);
  t.f = math.atan2(t.q0, t.i0);
  v.head_rotation_z = -t.f;
  v.head_rotation_y = math.atan2(-t.k0, math.sqrt(t.i0 * t.i0 + t.q0 * t.q0));
  t.e0 = -math.sin(t.f);
  t.e1 = math.cos(t.f);
  v.head_rotation_x = math.atan2(t.i2 * t.e0 + t.q2 * t.e1, t.i1 * t.e0 + t.q1 * t.e1);
  t.hx = t.sx * (t.b00 * v.ox + t.b01 * v.oy + t.b02 * v.oz);
  t.hy = t.sy * (t.b10 * v.ox + t.b11 * v.oy + t.b12 * v.oz);
  t.hz = t.sz * (t.b20 * v.ox + t.b21 * v.oy + t.b22 * v.oz);
  t.gx = 16 * (v.tx + t.a00 * t.hx + t.a01 * t.hy + t.a02 * t.hz);
  t.gy = 16 * (v.ty + t.a10 * t.hx + t.a11 * t.hy + t.a12 * t.hz);
  t.gz = 16 * (v.tz + t.a20 * t.hx + t.a21 * t.hy + t.a22 * t.hz);
  t.g0 = -t.gz;
  t.g1 = 24 - t.gx - 8 + 5.5 * v.n;
  t.g2 = 0.125 - t.gy + 5 * v.n;
  v.head_position_x = (t.x0 * t.g0 + t.x1 * t.g1 + t.x2 * t.g2) / (t.p * t.da) + 4.7 * t.dt * t.i1 + 8 * t.i2;
  v.head_position_y = (t.y0 * t.g0 + t.y1 * t.g1 + t.y2 * t.g2) / (t.db) + 4.7 * t.dt * t.q1 + 8 * t.q2;
  v.head_position_z = (t.z0 * t.g0 + t.z1 * t.g1 + t.z2 * t.g2) / (t.da) + 4.7 * t.dt * t.k1 + 8 * t.k2;
  v.af = t.dt;
  v.swelling_scale1 = t.da;
  v.swelling_scale2 = t.db / t.dt;
" c6

/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" c7

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale1 = 1;
  v.swelling_scale2 = v.af ?? 1;
" c8

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.head_x_rot = 0;
  v.head_z_rot = 0;
" c9

/playanimation @e[tag=fmbe] animation.player.attack.rotations _ 0 "
" c10

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
" c11
```

## 1. 入力変数
| JEの `transformation` | 変数 | 既定 |
|---|---|---|
| `translation` | `v.tx` `v.ty` `v.tz` [block] | 0, 0, 0 |
| `left_rotation`（四元数） | `v.lx` `v.ly` `v.lz` `v.lw` | 0, 0, 0, 1 |
| `scale` | `v.sx` `v.sy` `v.sz`（負も可） | 1, 1, 1 |
| `right_rotation`（四元数） | `v.rx` `v.ry` `v.rz` `v.rw` | 0, 0, 0, 1 |
| （なし） | `v.ox` `v.oy` `v.oz`：ブロックの中心の座標 | 0.5, 0.5, 0.5 |

- 既定の `v.ox`〜`v.oz` は `block_display` と同じで、ブロックの角が原点。0にすると `item_display` のようにブロックの中心が原点になる
- 四元数は内部で長さ1に直す。全部0にしてはいけない
- 軸 $` (x,\ y,\ z) `$（長さ1）のまわりに $` θ `$ 回すときは $` (x \sin \frac{θ}{2},\ y \sin \frac{θ}{2},\ z \sin \frac{θ}{2},\ \cos \frac{θ}{2}) `$
- scaleの絶対値が0.001未満のときは0.001として扱う

例：
```mcfunction
/playanimation @e[tag=fmbe] animation.player.attack.positions _ 0 "v.ty = 1; v.lz = math.sin(15); v.lw = math.cos(15); v.sx = 2;" input
```

## 2. 変換行列
```math
𝒙 = 𝑻(𝒕) 𝑹(𝒒_l) 𝑺(s_x,\ s_y,\ s_z) 𝑹(𝒒_r) 𝑻(𝒐) 𝒙_0
```

- $` 𝑹(𝒒) `$：四元数の回転。JEと同じく、右回転 → スケール → 左回転 → 並進の順にかかる。座標の原点はキツネの足元
- この式はPreview 26.10.24以降のもの。それより前では、ブロックがローカル $` y `$ に $` -\frac{3}{35} `$ ずれる（最後が $` 𝑻(0,\ -\frac{3}{35},\ 0) 𝑻(𝒐) `$ になる）。直すには、c6の `4.7` を3か所とも `5` にする
- キツネの向き $` ψ `$ によらない

## 3. 使える範囲
scaleの絶対値を大きい順に $` s_1 ≥ s_2 ≥ s_3 `$ とする。`llama.baby_transform` を $` n `$ 回重ねるとき、次の条件を満たせば正確に作れる。回転と並進には制限がない。

```math
\min \left(\frac{s_1}{s_2},\ \frac{s_2}{s_3}\right) ≤ 1.2^n
```

| $` n `$ | $` 1.2^n `$ | 必ず作れる $` s_1/s_3 `$ | コマンド数 |
|---|---|---|---|
| 2 | 1.44 | 2.07 | 9 |
| 4（既定） | 2.07 | 4.29 | 11 |
| 6 | 2.98 | 8.91 | 13 |
| 9 | 5.15 | 26.6 | 16 |

- 2軸の倍率が近ければ、残りの1軸はいくらでも極端にできる。薄い板 $` (1,\ 1,\ 0.01) `$ も細い棒 $` (5,\ 0.1,\ 0.1) `$ も $` n = 1 `$ で足りる
- 届かないのは、$` (9,\ 3,\ 1) `$ のように3軸とも大きく違うとき（$` n=4 `$ の場合）。この場合は形がゆがむ
- 増やすには、llamaの行を同じ場所に足して、`v.n = 5;`、`v.n = 6;` … と番号を続け、コントローラー名を重ならないようにする。$` n `$ の値は、最後の行の `v.n` が使われる

任意のアフィン変換は特異値分解で $` 𝑻𝑹𝑺𝑹 `$ の形に書けるので、$` n `$ を十分大きくすれば、可逆なアフィン変換はすべて作れる。

## 4. しくみ
### なぜ今までの方法では作れないか
線形部分は $` 𝑹_1𝑫_1𝑹_2𝑫_2 `$（bodyの回転・拡大、headの回転・拡大）。`creeper.swelling` の拡大は $` \mathop{\mathrm{diag}} (p,\ q,\ p) `$ の形なので、自由度は

```math
(3+2)+(3+2)-1-1=8
```

- $` -1 `$：全体の倍率は、$` 𝑫_1 `$ と $` 𝑫_2 `$ のどちらに入れても同じ
- $` -1 `$：bodyの $` y `$ 軸まわりの回転は $` 𝑫_1 `$ を素通りするので、$` 𝑹_1 `$ と $` 𝑹_2 `$ のどちらに入れても同じ

一般の3×3行列は自由度9なので、1つ足りない。[xyzscale](xyzscale.md) は $` 𝑹_2 `$ を90°に固定して3軸の拡大を作っているので、右回転を入れる場所がない。

vanillaで、変数を使ってキツネのroot・body・headを拡大できるのは `creeper.swelling` と `happy_ghast.scale`（3軸同じ倍率）だけ。防具立ての腕の先にも、変数で3軸を別々に拡大できるボーンはない。

### 足りない1つを足す
`llama.baby_transform` はbodyの $` x `$ だけを1.2倍にする。$` n `$ 回重ねて $` ρ = 1.2^n `$ とすると、$` 𝑫_1 = \mathop{\mathrm{diag}} (ρ a,\ b,\ a) `$ になる。$` y `$ 軸まわりの回転が素通りしなくなるので、自由度が9になる。llamaがheadに書く分は、あとの `sleeping`（c7）で消える。bodyの位置のずれ $` (0,\ -5.5n,\ -5n) `$ pxは、headのpositionで打ち消す。

### 解き方（c6）
$` 𝑾 = 𝑹_1 \mathop{\mathrm{diag}} (ρ a,\ b,\ a) 𝑹_2 \mathop{\mathrm{diag}} (1,\ t,\ 1) `$ となる $` t `$ を探す。$` 𝑾 \mathop{\mathrm{diag}} (1,\ 1/t,\ 1) `$ の特異値のうち2つの比がちょうど $` ρ `$ になればよい。

1. $` g=1 / t^2 `$ とする。$` g = 1 `$ のとき、特異値は入力のscaleそのもの。$` g `$ を大きくすると $` σ_1 / σ_2 `$ は限りなく大きくなるので、$` g = 1 `$ で $` σ_1 / σ_2 ≤ ρ `$ なら、途中に必ず $` σ_1 / σ_2 = ρ `$ の点がある
2. $` σ_2 / σ_3 `$ のほうが小さいときは、$` 𝑾 `$ の代わりに $` 𝑾^{-𝖳} = 𝑳 𝑺^{-1} 𝑹 `$ で同じことをする（`t.e` が0のとき）。特異値が逆数になり、順番が入れ替わる
3. 3次方程式の解の公式で特異値を出しながら、`loop` の二分法20回で $` g `$ を求める
4. 特異ベクトルから $` 𝑹_1,\ 𝑹_2 `$ を作り、Euler角に分解する。`atan2` だけを使うので、特異点でも場合分けがいらない

## 5. 検証（シミュレータ）
| 条件 | JEの式との差（最大） |
|---|---|
| 倍精度、ランダムな入力 | $` 2 × 10^{-6} `$ block（二分法の打ち切り） |
| 単精度（Molangと同じfloat32を想定）、3軸がほぼ同じ倍率 | $` 6 × 10^{-4} `$ block |
| 単精度、それ以外 | $` 3 × 10^{-5} `$ block |

負のscale、90°・180°の回転の組み合わせ、キツネの向きを変えた場合も含む。

## 6. ゲーム内で確かめること
シミュレータの規則にしたがって作ったので、次の3つが違っていると動かない。

1. **入力なしの表示**：キツネの足元から $` +x,\ +y,\ +z `$ に1 blockの、ふつうの大きさのブロックが出るか
   - 平行にずれる → `llama.baby_transform` のbodyのpositionの符号か大きさが想定と違う。$` n `$ を変えるとずれも変わるはず
   - ゆがむ → llamaの拡大が掛かっていないか、重ねがけになっていない
   - ブロックが出ない → `loop` か `t.` が使えていない可能性。コンテンツログを見る
2. **右回転**：`v.sx = 2` と `v.rz = math.sin(22.5); v.rw = math.cos(22.5)` で、$` x `$ 方向に伸びたひし形の柱になるか（xyzscaleでは作れない形）
3. **重さ**：c6は毎フレーム、1体ごとに計算する。数を増やしたときに重くならないか
