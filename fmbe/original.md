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
" f2

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.head_rotation_x = 0;
  v.head_rotation_y = 0;
  v.head_rotation_z = 0;
  v.head_position_x = (v.xbasepos * 3741 / 8000) * math.sqrt(v.xzscale) * math.sqrt(v.scale);
  v.head_position_y = (10.0509 + v.ybasepos * 3741 / 8000) * math.sqrt(v.yscale) * math.sqrt(v.scale);
  v.head_position_z = (17.108 - v.zbasepos * 3741 / 8000) * math.sqrt(v.xzscale) * math.sqrt(v.scale);
" f3

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.body_x_rot = 90 + v.xrot;
  v.body_z_rot = 90 + v.yrot;
" f4

/playanimation @e[tag=fmbe] animation.player.attack.rotations _ 0 "
  v.attack_body_rot_y = -v.zrot;
" f5

/playanimation @e[tag=fmbe] animation.parrot.moving _ 0 "
  v.wing_flap = (16 - v.xpos) / 0.3;
" f6

/playanimation @e[tag=fmbe] animation.minecart.move.v1.0 _ 0 "
  v.rail_offset.x = 0;
  v.rail_offset.y = 1.6485 + v.ypos / 16;
  v.rail_offset.z = 0;
" f7

/playanimation @e[tag=fmbe] animation.parrot.dance _ 0 "
  v.dance.x = -v.zpos;
  v.dance.y = 0;
" f8
```

## 1. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $p$ [px] |
| `v.xrot` `v.yrot` `v.zrot` | $r_x,r_y,r_z$ |
| `v.scale` `v.xzscale` `v.yscale` | $s,\ a,\ c$ |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $b$ [px] |

$\sigma_1=2.1385\sqrt{as}$、$\sigma_2=2.1385\sqrt{cs}$（`swelling_scale1`, `swelling_scale2`）

## 2. 一般式に入る値
| ボーン | $\Delta_b$ | $\theta_b$ | $\sigma_b$ |
|---|---|---|---|
| root | $(24\cos\psi,\ 16\cdot1.6485+p_y-18.5,\ 24\sin\psi)$ | $(-90,\ 270-\psi,\ 0)$ | $(1,1,1)$ |
| body | $(-p_z,\ 16-p_x,\ 0)$ | $(90+r_x,\ -r_z,\ 90+r_y)$ | $(\sigma_1,\sigma_2,\sigma_1)$ |
| head | $\left(\tfrac{3741}{8000}b_x\sqrt{as},\ (h+\tfrac{3741}{8000}b_y)\sqrt{cs},\ (17.108-\tfrac{3741}{8000}b_z)\sqrt{as}\right)$ | $(0,0,0)$ | $(\sigma_1,\sigma_2,\sigma_1)$ |

- $h=10.0509$（`head_position_y` の定数。4. を参照）
- 各値の出どころ：
  - root：`sleeping` と `minecart`（f7）の和
  - body pos：$y$ は `parrot.moving`（f6）、$x$ は `parrot.dance`（f8）
  - body rot：`warden.move`（f4）と `attack.rotations`（f5）
  - head rot：`ender_dragon`（f3、`- this`）で0、さらに `parrot.dance` の `-this` でも0
  - head pos：`ender_dragon`（f3）

## 3. 変換行列
$$\begin{array}{l}
T\!\left(\tfrac{p_x}{16},\ \tfrac{p_y}{16}+\tfrac12,\ \tfrac{p_z}{16}\right)\\
R_y(-r_y)\,R_z(-r_z)\,R_x(r_x)\\
S(\lambda sa,\ \lambda sc,\ \lambda sa)\\
T\!\left(\mu\tfrac{b_x}{16},\ \mu\tfrac{b_y}{16}+\delta,\ \mu\tfrac{b_z}{16}\right)
\end{array}$$

| 定数 | 式 | 値 | 理想値 |
|---|---|---|---|
| $\lambda$ | $2.1385^2\cdot\frac7{32}$ | $1.000384$ | 1 |
| $\mu$ | $\frac{3741/8000}{2.1385\cdot 7/32}$ | $0.999633$ | 1 |
| $\delta$（旧 $H$） | $\left(\frac{h}{2.1385}-5\right)\frac27$ | $-0.085721$ | — |
| $\delta$（新 $H$） | 上 $+\frac3{35}$ | $-0.0000067$ | 0 |
| $\tfrac12$ | $\frac{16\cdot1.6485-18.5}{16}+\frac1{128}$ | $0.5000625$ | $\frac12$ |

- シミュレータと誤差 $10^{-14}$ で一致（新旧どちらの $H$ でも、$\psi$ も任意）
- **変形の中心**（回転・拡大の不動点）は、どの $s$ でも $\left(\tfrac{p_x}{16},\ \tfrac12+\tfrac{p_y}{16},\ \tfrac{p_z}{16}\right)$ で固定
- 新バージョンでは $\delta\approx0$ なので、**ブロック原点 = 変形の中心**
- 回転順は X→Z→Y（外因的、$Q=R_yR_zR_x$）。他の版は Z→X→Y（$R_yR_xR_z$）で、ここだけ違う
- pos・basepos は 1=1/16 block
- 理想形（新バージョン）：$T(\tfrac{p}{16}+\tfrac12e_y)\,Q\,S(sa,sc,sa)\,T(\tfrac{b}{16})$

## 4. Preview 26.10.24 への対応
**Preview 26.10.24** で、くわえたアイテムが約 1.37 px 上にずれた。これは [formula.md](formula.md) 4.1 の $H_{\text{新}}$（アイテム空間で $+\tfrac3{35}$ block $=1.371$ px）とちょうど一致する。

これに合わせて `head_position_y` の定数を $h=10.0509=4.7\times2.1385$ にしてある（対応前は $5\times2.1385=10.6925$）。head を $0.3$ px 下げることにあたり、ちょうど $0.3\cdot\sigma^2/16=\tfrac3{35}$ block を打ち消す。そのため新バージョンでは $\delta\approx0$ になる。

## 5. 定数から読み取れること
Originalの定数（2.1385、1.6485）は、ほかの版と違い、簡単な分数から作られていない。ゲーム内で合わせ込んだ値なら、実測行列や $H$ の丸めた分数（[formula.md](formula.md) の6.2）を確かめる手がかりになる（合わせ込んだものかどうかは未確認）。

| | Originalの定数から逆算した値 | 丸めた分数 | 差 |
|---|---|---|---|
| アイテムの縮尺 $k$（$H$ の $\tfrac7{32}$） | $1/2.1385^2=0.218666$ | $7/32=0.21875$ | 0.04% |
| $y$ のオフセット | $0.5-\frac{16\cdot1.6485-18.5}{16}=0.00775$ | $1/128=0.0078125$ | 0.00006 block |

- 2.1385は $\sqrt{32/7}=2.13809$ を丸めた値ではない（丸めるなら2.1381）
- $3741/8000$ は $1/2.1385=0.467617$ とほぼ同じで、2.1385から作った値と思われる（独立した手がかりではない）
- $y$ のオフセットは、1.6485の桁（4桁）の範囲で $1/128$ と区別がつかない
- 3.の表の「理想値」は、$k=7/32$ が正しいとしたときのもの。$k=0.218666$ が正しければ $\lambda=\mu=1$ がOriginalのほうで、ほかの版が0.04%小さく表示されていることになる

**確かめ方**：ずれはscaleに比例するので、大きくすると見える。理想値に直した版（xyzscaleなど）で `v.scale` を2000にすると、0.04%の差は0.8 blockになる。本物のブロックの縁とそろうかを見れば、$k$ がどちらかわかる。
