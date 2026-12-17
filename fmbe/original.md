# Original

出典：コマンダーの集い ライブラリフォーラム[「playanimationの応用【FMBE】」](https://discord.com/channels/941651004884152380/1279614772685570181/1333346999352688640)（pipi_spamton作、Preview 26.10.24対応後）

記号・一般式は [formula.md](formula.md) を参照。

## コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.xpos = v.xpos ?? 0;
  v.ypos = v.ypos ?? 0;
  v.zpos = v.zpos ?? 0;
  v.xrot = v.xrot ?? 0;
  v.yrot = v.yrot ?? 0;
  v.zrot = v.zrot ?? 0;
  v.scale = v.scale ?? 1;
  v.xzscale = v.xzscale ?? 1;
  v.yscale = v.yscale ?? 1;
  v.swelling_scale1 = 2.1385 * math.sqrt(v.xzscale) * math.sqrt(v.scale);
  v.swelling_scale2 = 2.1385 * math.sqrt(v.yscale) * math.sqrt(v.scale);
" c2

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.head_rotation_x = 0;
  v.head_rotation_y = 0;
  v.head_rotation_z = 0;
  v.head_position_x = (v.xbasepos * 3741 / 8000) * math.sqrt(v.xzscale) * math.sqrt(v.scale);
  v.head_position_y = (10.0509 + v.ybasepos * 3741 / 8000) * math.sqrt(v.yscale) * math.sqrt(v.scale);
  v.head_position_z = (17.108 - v.zbasepos * 3741 / 8000) * math.sqrt(v.xzscale) * math.sqrt(v.scale);
" c3

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.body_x_rot = 90 + v.xrot;
  v.body_z_rot = 90 + v.yrot;
" c4

/playanimation @e[tag=fmbe] animation.player.attack.rotations _ 0 "
  v.attack_body_rot_y = -v.zrot;
" c5

/playanimation @e[tag=fmbe] animation.parrot.moving _ 0 "
  v.wing_flap = (16 - v.xpos) / 0.3;
" c6

/playanimation @e[tag=fmbe] animation.minecart.move.v1.0 _ 0 "
  v.rail_offset.x = 0;
  v.rail_offset.y = 1.6485 + v.ypos / 16;
  v.rail_offset.z = 0;
" c7

/playanimation @e[tag=fmbe] animation.parrot.dance _ 0 "
  v.dance.x = -v.zpos;
  v.dance.y = 0;
" c8
```

## 1. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $` 𝒑 `$ [px] |
| `v.xrot` `v.yrot` `v.zrot` | $` r_x,\ r_y,\ r_z `$ |
| `v.scale` `v.xzscale` `v.yscale` | $` s,\ a,\ c `$ |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $` 𝒃 `$ [px] |

$` σ_1=2.1385\sqrt{as} `$、$` σ_2=2.1385\sqrt{cs} `$（`swelling_scale1`, `swelling_scale2`）

## 2. 一般式に入る値
| ボーン | $` 𝜟_b `$ | $` 𝜽_b `$ | $` 𝝈_b `$ |
|---|---|---|---|
| root | $` (24\cos ψ,\ 16⋅1.6485+p_y-18.5,\ 24\sin ψ) `$ | $` (-90,\ 270-ψ,\ 0) `$ | $` (1,\ 1,\ 1) `$ |
| body | $` (-p_z,\ 16-p_x,\ 0) `$ | $` (90+r_x,\ -r_z,\ 90+r_y) `$ | $` (σ_1,\ σ_2,\ σ_1) `$ |
| head | $` \left(\frac{3741}{8000}b_x\sqrt{as},\ (h+\frac{3741}{8000}b_y)\sqrt{cs},\ (17.108-\frac{3741}{8000}b_z)\sqrt{as}\right) `$ | $` (0,\ 0,\ 0) `$ | $` (σ_1,\ σ_2,\ σ_1) `$ |

- $` h=10.0509 `$（`head_position_y` の定数。4. を参照）
- 各値の出どころ：
  - root：`sleeping` と `minecart`（c7）の和
  - body pos：$` y `$ は `parrot.moving`（c6）、$` x `$ は `parrot.dance`（c8）
  - body rot：`warden.move`（c4）と `attack.rotations`（c5）
  - head rot：`ender_dragon`（c3、`- this`）で0、さらに `parrot.dance` の `-this` でも0
  - head pos：`ender_dragon`（c3）

## 3. 変換行列
```math
\begin{array}{l}
𝑻\left(\frac{p_x}{16},\ \frac{p_y}{16}+\frac{1}{2},\ \frac{p_z}{16}\right)\\
𝑹_y(-r_y)𝑹_z(-r_z)𝑹_x(r_x)\\
𝑺(λ sa,\ λ sc,\ λ sa)\\
𝑻\left(μ\frac{b_x}{16},\ μ\frac{b_y}{16}+δ,\ μ\frac{b_z}{16}\right)
\end{array}
```

| 定数 | 式 | 値 | 理想値 |
|---|---|---|---|
| $` λ `$ | $` 2.1385^2⋅\frac{7}{32} `$ | $` 1.000384 `$ | 1 |
| $` μ `$ | $` \frac{3741/8000}{2.1385⋅ 7/32} `$ | $` 0.999633 `$ | 1 |
| $` δ `$（旧 $` 𝑯 `$） | $` \left(\frac{h}{2.1385}-5\right)\frac{2}{7} `$ | $` -0.085721 `$ | — |
| $` δ `$（新 $` 𝑯 `$） | 上 $` +\frac{3}{35} `$ | $` -0.0000067 `$ | 0 |
| $` \frac{1}{2} `$ | $` \frac{16⋅1.6485-18.5}{16}+\frac{1}{128} `$ | $` 0.5000625 `$ | $` \frac{1}{2} `$ |

- シミュレータと誤差 $` 10^{-14} `$ で一致（新旧どちらの $` 𝑯 `$ でも、$` ψ `$ も任意）
- **変形の中心**（回転・拡大の不動点）は、どの $` s `$ でも $` \left(\frac{p_x}{16},\ \frac{1}{2}+\frac{p_y}{16},\ \frac{p_z}{16}\right) `$ で固定
- 新バージョンでは $` δ≈0 `$ なので、**ブロック原点 = 変形の中心**
- 回転順は X→Z→Y（外因的、$` 𝑸=𝑹_y𝑹_z𝑹_x `$）。他の版は Z→X→Y（$` 𝑹_y𝑹_x𝑹_z `$）で、ここだけ違う
- pos・basepos は 1=1/16 block
- 理想形（新バージョン）：$` 𝑻(\frac{𝒑}{16}+\frac{1}{2}𝒆_y)𝑸𝑺(sa,\ sc,\ sa)𝑻(\frac{𝒃}{16}) `$

## 4. Preview 26.10.24 への対応
**Preview 26.10.24** で、くわえたアイテムが約 1.37 px 上にずれた。これは [formula.md](formula.md) 4.1 の $` 𝑯_{\text{新}} `$（アイテム空間で $` +\frac{3}{35} `$ block $` =1.371 `$ px）とちょうど一致する。

これに合わせて `head_position_y` の定数を $` h=10.0509=4.7×2.1385 `$ にしてある（対応前は $` 5×2.1385=10.6925 `$）。head を $` 0.3 `$ px 下げることにあたり、ちょうど $` 0.3⋅ σ^2/16=\frac{3}{35} `$ block を打ち消す。そのため新バージョンでは $` δ≈0 `$ になる。

## 5. 定数から読み取れること
Originalの定数（2.1385、1.6485）は、ほかの版と違い、簡単な分数から作られていない。ゲーム内で合わせ込んだ値なら、実測行列や $` 𝑯 `$ の丸めた分数（[formula.md](formula.md) の6.2）を確かめる手がかりになる（合わせ込んだものかどうかは未確認）。

| | Originalの定数から逆算した値 | 丸めた分数 | 差 |
|---|---|---|---|
| アイテムの縮尺 $` k `$（$` 𝑯 `$ の $` \frac{7}{32} `$） | $` 1/2.1385^2=0.218666 `$ | $` 7/32=0.21875 `$ | 0.04% |
| $` y `$ のオフセット | $` 0.5-\frac{16⋅1.6485-18.5}{16}=0.00775 `$ | $` 1/128=0.0078125 `$ | 0.00006 block |

- 2.1385は $` \sqrt{32/7}=2.13809 `$ を丸めた値ではない（丸めるなら2.1381）
- $` 3741/8000 `$ は $` 1/2.1385=0.467617 `$ とほぼ同じで、2.1385から作った値と思われる（独立した手がかりではない）
- $` y `$ のオフセットは、1.6485の桁（4桁）の範囲で $` 1/128 `$ と区別がつかない
- 3.の表の「理想値」は、$` k=7/32 `$ が正しいとしたときのもの。$` k=0.218666 `$ が正しければ $` λ=μ=1 `$ がOriginalのほうで、ほかの版が0.04%小さく表示されていることになる

**確かめ方**：ずれはscaleに比例するので、大きくすると見える。理想値に直した版（xyzscaleなど）で `v.scale` を2000にすると、0.04%の差は0.8 blockになる。本物のブロックの縁とそろうかを見れば、$` k `$ がどちらかわかる。
