# xyzscale Extend

出典：コマンダーの集い マイクラフォーラム[「FMBE xyzscale version」](https://discord.com/channels/941651004884152380/1578777051672875029/1579488781415874640)（Depelo作）

記号・一般式は [formula.md](formula.md) を参照。

## コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.xpos = v.xpos ?? 0;
  v.ypos = v.ypos ?? 0;
  v.zpos = v.zpos ?? 0;
  v.xrot = v.xrot ?? 0;
  v.yrot = v.yrot ?? 0;
  v.zrot = v.zrot ?? 0;
  v.scale = v.scale ?? 1;
  v.xzscale = v.xzscale ?? 1;
  v.yscale = v.yscale ?? 1;
  v.extend_scale = v.extend_scale ?? 1;
  v.extend_xrot = v.extend_xrot ?? -90;
  v.extend_yrot = v.extend_yrot ?? 0;
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.ga = math.cos(v.xrot);
  v.gb = math.sin(v.xrot);
  v.gc = math.cos(v.yrot);
  v.gd = math.sin(v.yrot);
  v.ge = math.cos(v.zrot);
  v.gf = math.sin(v.zrot);
  v.r0 = v.gc * v.ge + v.gd * v.gb * v.gf;
  v.r1 = v.gc * v.gf - v.gd * v.gb * v.ge;
  v.r2 = -v.gd * v.ga;
  v.r3 = -v.ga * v.gf;
  v.r4 = v.ga * v.ge;
  v.r5 = -v.gb;
  v.r6 = v.gd * v.ge - v.gc * v.gb * v.gf;
  v.r7 = v.gd * v.gf + v.gc * v.gb * v.ge;
  v.r8 = v.gc * v.ga;
  v.n0 = -math.sin(v.extend_yrot) * math.cos(v.extend_xrot);
  v.n1 = -math.sin(v.extend_xrot);
  v.n2 = math.cos(v.extend_yrot) * math.cos(v.extend_xrot);
  v.cc = math.sqrt(v.n1 * v.n1 + v.n2 * v.n2);
  v.ok = v.cc > 0.000001;
  v.u0 = v.cc;
  v.u1 = v.ok ? -v.n0 * v.n1 / v.cc : -v.n0;
  v.u2 = v.ok ? -v.n0 * v.n2 / v.cc : 0;
  v.m1 = v.ok ? v.n2 / v.cc : 0;
  v.m2 = v.ok ? -v.n1 / v.cc : -1;
  v.k0 = v.r0 * v.u0 + v.r1 * v.u1 + v.r2 * v.u2;
  v.k3 = v.r3 * v.u0 + v.r4 * v.u1 + v.r5 * v.u2;
  v.k6 = v.r6 * v.u0 + v.r7 * v.u1 + v.r8 * v.u2;
  v.k1 = v.r0 * v.n0 + v.r1 * v.n1 + v.r2 * v.n2;
  v.k4 = v.r3 * v.n0 + v.r4 * v.n1 + v.r5 * v.n2;
  v.k7 = v.r6 * v.n0 + v.r7 * v.n1 + v.r8 * v.n2;
  v.k2 = v.r1 * v.m1 + v.r2 * v.m2;
  v.k5 = v.r4 * v.m1 + v.r5 * v.m2;
  v.k8 = v.r7 * v.m1 + v.r8 * v.m2;
  v.px = v.xpos - 1;
  v.py = v.ypos - 1 / 128;
  v.pz = v.zpos;
  v.swelling_scale1 = 32 / 7 * v.scale * v.xzscale;
  v.swelling_scale2 = 32 / 7 * v.scale * v.xzscale * v.extend_scale * v.xzscale / v.yscale;
" c2

/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" c3

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale1 = 1;
  v.swelling_scale2 = (v.yscale ?? 1) / (v.xzscale ?? 1);
" c4

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.px = v.px ?? -1;
  v.py = v.py ?? -1 / 128;
  v.pz = v.pz ?? 0;
  v.k4 = v.k4 ?? 1;
  v.hb = (v.yscale ?? 1) / (v.xzscale ?? 1) * (3.5 * (v.ybasepos ?? 0) + 4.7);
  v.qx = 3.5 * ((v.k0 ?? 1) * v.px + (v.k3 ?? 0) * v.py + (v.k6 ?? 0) * v.pz) / ((v.scale ?? 1) * (v.xzscale ?? 1)) + (v.u0 ?? 1) * 3.5 * (v.xbasepos ?? 0) + (v.u1 ?? 0) * v.hb + (v.u2 ?? 0) * 3.5 * (v.zbasepos ?? 0) - 8 * (v.u2 ?? 0);
  v.head_position_y = 8 + 3.5 * ((v.k1 ?? 0) * v.px + v.k4 * v.py + (v.k7 ?? 0) * v.pz) / ((v.scale ?? 1) * (v.xzscale ?? 1) * (v.extend_scale ?? 1)) + (v.n0 ?? 0) * 3.5 * (v.xbasepos ?? 0) + (v.n1 ?? 1) * v.hb + (v.n2 ?? 0) * 3.5 * (v.zbasepos ?? 0) - 8 * ((v.n2 ?? 0) + 1);
  v.qz = 3.5 * ((v.k2 ?? 0) * v.px + (v.k5 ?? 0) * v.py + (v.k8 ?? -1) * v.pz) / ((v.scale ?? 1) * (v.xzscale ?? 1)) + (v.m1 ?? 0) * v.hb + (v.m2 ?? -1) * 3.5 * (v.zbasepos ?? 0) - 8 * (v.m2 ?? -1);
  v.bg = math.abs(v.k4) < 0.999999;
  v.body_x_rot = math.asin(math.clamp(v.k4, -1, 1));
  v.th = v.bg ? math.atan2((v.k3 ?? 0), -(v.k5 ?? 0)) : 0;
  v.body_z_rot = v.bg ? -math.atan2((v.k7 ?? 0), -(v.k1 ?? 0)) : -math.atan2(-(v.k0 ?? 1), -(v.k6 ?? 0));
  v.tc = math.cos(v.th);
  v.ts = math.sin(v.th);
" c5

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.tc = v.tc ?? 1;
  v.ts = v.ts ?? 0;
  v.qx = v.qx ?? -448 / 128;
  v.h0 = v.tc * (v.u0 ?? 1);
  v.h1 = v.tc * (v.u1 ?? 0) + v.ts * (v.m1 ?? 0);
  v.h6 = -v.ts * (v.u0 ?? 1);
  v.h7 = -v.ts * (v.u1 ?? 0) + v.tc * (v.m1 ?? 0);
  v.h8 = v.ts * (v.u2 ?? 0) - v.tc * (v.m2 ?? -1);
  v.hg = math.abs(v.h6) < 0.999999;
  v.head_rotation_x = v.hg ? -math.atan2(v.h7, v.h8) : 0;
  v.head_rotation_y = math.asin(math.clamp(-v.h6, -1, 1));
  v.head_rotation_z = v.hg ? -math.atan2((v.n0 ?? 0), v.h0) : -math.atan2(-v.h1, (v.n1 ?? 1));
  v.head_position_x = v.tc * v.qx + v.ts * (v.qz ?? 8);
  v.head_position_z = -v.ts * v.qx + v.tc * (v.qz ?? 8);
" c6
```

## 1. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $` 𝒑 `$ [block] |
| `v.xrot` `v.yrot` `v.zrot` | $` r_x,\ r_y,\ r_z `$ |
| `v.scale` | $` s `$ |
| `v.xzscale` `v.yscale` | $` a,\ c `$ |
| `v.extend_scale` | $` e_s `$ |
| `v.extend_xrot` `v.extend_yrot` | $` e_x,\ e_y `$（既定 $` -90,\ 0 `$） |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $` 𝒃 `$ [block] |

`v.xscale`・`v.zscale` はない（$` x `$ と $` z `$ は `v.xzscale` で共通）。

## 2. 構成とトリック
6コマンド。[xyzscale](xyzscale.md) と同じく、`player.sleeping` を2回使ってbodyとheadのscaleを別々にする。

1. `sleeping` を通常どおり適用
2. `creeper`（c2）でbody・headの両方に $` \frac{32}{7}sa(1,\ e_s\frac{a}{c},\ 1) `$ をかける
3. `sleeping`（c3）がoverrideで**headだけ**を既定に戻す
4. `creeper`（c4）が $` (1,\ \frac{c}{a},\ 1) `$ を掛ける

その結果：

- bodyのscale $` =\frac{32}{7}sa(1,\ e_s,\ 1) `$
- headのscale $` =(1,\ \frac{c}{a},\ 1) `$
- bodyのローカル $` y `$ を方向 $` 𝒏 `$ に向けるので、bodyのscaleは「$` 𝒏 `$ 方向に $` e_s `$ 倍」になる。headはその傾きを戻してアイテムの向きをそろえるので、headのscaleは「アイテムの $` y `$ 方向に $` c/a `$ 倍」になる

変数の意味：

| 変数 | 内容 |
|---|---|
| `v.r0`〜`v.r8` | 回転行列 $` 𝑸 `$ の成分（行の順） |
| `v.n0`〜`v.n2` | 伸ばす方向 $` 𝒏 `$ |
| `v.u0`〜`v.u2`、`v.m1` `v.m2` | $` 𝒏 `$ に直交する2方向（`v.m0` は常に0なので省略） |
| `v.k0`〜`v.k8` | $` 𝑸[𝒖,\ 𝒏,\ 𝒎] `$。bodyの回転のもと |

## 3. 変換行列
```math
𝒙 = 𝑻(𝒑) 𝑸 𝑺(s) 𝜮_𝒏(e_s) \mathop{\mathrm{diag}}(a,\ c,\ a) 𝑻\left(b_x,\ b_y-\frac{3}{35},\ b_z\right) 𝒙_0
```

```math
𝑸 = 𝑹_y(-r_y)𝑹_x(r_x)𝑹_z(-r_z),\qquad
𝒏 = \begin{bmatrix} -\sin e_y\cos e_x \\ -\sin e_x \\ \cos e_y\cos e_x \end{bmatrix}
```

$` 𝜮_𝒏(e_s) `$ は方向 $` 𝒏 `$ に $` e_s `$ 倍する行列。

- 誤差 $` 10^{-14} `$ で一致（$` ψ `$ も任意）
- 変形の中心は足元。回転順と $` 𝒏 `$ の定義は [Extend](extend.md) と同じ
- **剪断**：$` 𝒏 `$ がアイテムの $` y `$ 軸と平行でも垂直でもなく、$` c≠ a `$ のとき、$` 𝜮_𝒏\mathop{\mathrm{diag}}(a,\ c,\ a) `$ が対称行列にならず、剪断を含む
- 既定の $` 𝒏=𝒆_y `$ では、$` y `$ 方向に $` e_s c `$ 倍、$` x,\ z `$ 方向に $` a `$ 倍

**Extendとの関係**：Extendは $` 𝜮_𝒏(e_s)\mathop{\mathrm{diag}}(1,\ e_s,\ 1) `$ で、$` y `$ 方向の倍率が $` e_s `$ に固定されている。こちらは $` y `$ の倍率を `v.yscale` で自由に決められる。$` a=1,\ c=e_s `$ とするとExtendと同じ変換になる（Extendを旧 $` 𝑯 `$、こちらを新 $` 𝑯 `$ で計算したとき）。

**数値の注意**：回転をEuler角に分解するとき、特異点の近くを `math.abs(...) < 0.999999` で判定している（bodyは `v.k4`、headは `v.h6`）。特異点から約0.08°以内だと（ちょうど特異点のときは除く）、角度が丸められて、シミュレータで0.005 blockほどずれる。倍率や位置が大きいほど増える。既定の $` 𝒏=𝒆_y `$ では、`v.xrot` と `v.zrot` がどちらも0に近いとき（body）や、`v.zrot` が0でなく `v.xrot` が0に近いとき（head）に起こる。

## 4. Preview 26.10.24への対応（済）
- headの $` y `$ 基準値が `3.5 * (v.ybasepos ?? 0) + 4.7` で、新バージョン向け
- 上の式の $` -\frac{3}{35} `$ は旧 $` 𝑯 `$ で計算したときの値。新バージョンでは $` +\frac{3}{35} `$ で打ち消され、$` 𝑻(𝒃) `$ になる（[formula.md](formula.md) 4.1）
