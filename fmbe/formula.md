# FMBEの一般式

各ボーンのpos/rot/scaleからアイテムの位置を出す式。どのFMBEでも使える。
各版の値を代入した結果は [README.md](README.md) の一覧から。

# 0. 記号・座標

| 空間 | 単位 | 軸 |
|---|---|---|
| モデル空間（geo.jsonに書いてある座標） | px (=1/16 block) | モデル正面が $-z$ |
| ワールド（エンティティの足元が原点） | block | $x$=東, $y$=上, $z$=南 |
| アイテム空間 $x_0$ | block | ブロック自身の座標。全入力0のときワールドと同じ向き。原点は、全入力0のExtend FMBE（新バージョン向けに直したもの）でキツネの足元に来る点 |

標準の右手系回転行列を使う（角度は度）。

$$
R_x(\theta)=\begin{bmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{bmatrix},\quad
R_y(\theta)=\begin{bmatrix}\cos\theta&0&\sin\theta\\0&1&0\\-\sin\theta&0&\cos\theta\end{bmatrix},\quad
R_z(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}
$$

その他の記号：

- $T(v)$：平行移動の4×4行列
- $S(v)=\mathrm{diag}(v)$：拡大の4×4行列
- 方向 $u$（単位ベクトル）に $k$ 倍伸ばす行列：$\Sigma_u(k) = I + (k-1)\,u u^{\mathsf T}$
- $e_x, e_y, e_z$：各軸の単位ベクトル

# 1. 入力
各ボーン $b\in\{\text{root},\text{body},\text{head}\}$ に対し、アニメーションの合計値を与える。

| 記号 | 意味 |
|---|---|
| $\Delta_b$ | position（px） |
| $\theta_b$ | rotation（度） |
| $\sigma_b$ | scale |

合計の規則：

- コマンドの順に処理し、positionとrotationは**足し算**、scaleは**掛け算**
- `a - this` のチャンネルは、合計値が $a$ になる（`this` = その時点までの値）
- `override_previous_animation: true` のアニメーション（`player.sleeping` など）は、**自分が触るボーンだけ**を既定値に戻してから適用する
- 何も書き込まれないチャンネルは、position・rotationが0、scaleが1
- 最初に `animation.fox.setup` がbodyのrotationを `-this` にする（geoの90°を打ち消す）

# 2. ボーン1本の行列
$$
B_b = T(c_b+\Delta_b)\; R(\rho_b+\theta_b)\; S(\sigma_b)\; T(-c_b),
\qquad
R(r_x,r_y,r_z) = R_z(-r_z)\,R_y(r_y)\,R_x(-r_x)
$$

- $c_b$：pivot
- $\rho_b$：既定回転
- 回転は $x\to y\to z$ の順に適用される（外因的）。$x$ と $z$ は符号が反転する

# 3. アイテム位置
$$
\boxed{
x = T(\text{entity pos})\;R_y(-\psi)\;T\!\left(0,\tfrac1{128},0\right)\;F\;
B_{\text{root}}\,B_{\text{body}}\,B_{\text{head}}\;H\;x_0
}
$$

- $\psi$ = `q.body_y_rotation`
- $F=\mathrm{diag}\!\left(\tfrac1{16},\tfrac1{16},-\tfrac1{16},1\right)$：px→blockの変換と、$z$ の反転
- $T(0,\tfrac1{128},0)$：実測で入っていた定数（下の「実測行列」）。規約からは出てこない。実測を簡単な分数に丸めた値で、精度は未確認

# 4. キツネの定数
| ボーン | 親 | pivot $c_b$ | 既定回転 $\rho_b$ |
|---|---|---|---|
| root | — | $(0,0,0)$ | $(0,0,0)$ |
| body | root | $(0,8,0)$ | $(90,0,0)$ → `setup` で0 |
| head | body | $(0,8,0)$ ※ | $(0,0,0)$ |

※ geo上のhead pivotは $(0,8,-3)$。しかし `ender_dragon.neck_head_movement` がheadのpositionを `… - this` で書くと、親pivotからのずれ $(0,0,-3)$ も打ち消される。この場合、実質的なpivotは $(0,8,0)$ と同じになる（$H$ をそのぶん置き直したものと数学的に等価）。

- ゲーム内で `player.sleeping` のもとbody・headの回転・位置・拡大を1つずつ動かして測った変換行列（以下「**実測行列**」）は、この扱いと一致する
- [Extend FMBE](extend.md) が設計式どおりになるのも、この扱いのときだけ。geo上の値 $(0,8,-3)$ との違いはpx単位のずれになるので、定数の丸めとは関係なく区別できる
- このフォルダで扱った4版はすべてhead positionを `ender_dragon` で書くので、この扱いになる

アイテム → headボーン空間の変換 $H$（3Dブロック、旧バージョンでの実測値から逆算）。もとの実測値は $\tfrac7{32}$・$\tfrac{21}{16}$・$\tfrac{65}{128}$ など簡単な分数に丸めたもので、精度は未確認（6を参照）：

$$
H=\begin{bmatrix}
 \tfrac72&0&0&0\\
 0&\tfrac72&0&3\\
 0&0&-\tfrac72&-8\\
 0&0&0&1
\end{bmatrix}
$$

2Dブロック（板状に表示されるブロック）と普通のアイテムは、同じ実測から次のようになる（$\alpha=25°$）。

$$
H_{\text{2D}} = T\!\left(\tfrac{11}8,\ \tfrac{137}{32},\ -\tfrac{443}{64}\right) A,\qquad
H_{\text{item}} = T\!\left(\tfrac{5}{64},\ \tfrac{255}{64},\ -\tfrac{443}{64}\right) A,\qquad
A=\tfrac{128}{17}\begin{bmatrix}\cos\alpha&-\sin\alpha&0\\0&0&1\\\sin\alpha&\cos\alpha&0\end{bmatrix}
$$

- キツネ以外のエンティティを使う場合は、この表と $H$ を作り直す（1〜3はそのまま使える）

## 4.1 ゲームのバージョンによる違い
上の $H$ はPreview 26.10.24より前に測った値。**Preview 26.10.24**で、くわえたアイテムがheadローカルの $y$ に $+0.3$ pxずれた（[original.md](original.md) の「4. Preview 26.10.24への対応」）。

$$
H_{\text{新}} = T(0,\ 0.3,\ 0)\,H \qquad\left(\text{アイテム空間では } +\tfrac{0.3}{3.5}=+\tfrac3{35}\text{ block} = 1.371\text{ px}\right)
$$

$H$ はheadローカルにかかるので、どの版でもズレは「ブロックのローカル $y$ に $+\tfrac3{35}s$」として現れる（回転に追従し、scale倍になる）。

各版のファイルの式は、旧 $H$ で計算したもの。新バージョンでは、各式の最後の $T(\cdots)$ の $y$ に $+\tfrac3{35}$ を足す。

# 5. よく使うアニメーションが書く値
| アニメーション | ボーン・チャンネル | 値 |
|---|---|---|
| `player.sleeping`（override） | root pos | $(24\cos\psi,\ 0,\ 24\sin\psi)$ ※`q.sleep_rotation`=0 |
|  | root rot | $(-90,\ 270-\psi,\ 0)$ |
|  | head rot | $(30,0,0)$（絶対値） |
| `creeper.swelling` | body・head scale | ×(`swelling_scale1`, `swelling_scale2`, `swelling_scale1`) |
| `ender_dragon.neck_head_movement` | head rot | (`head_rotation_x`, `_y`, `_z`)（絶対値） |
|  | head pos | (`head_position_x`, `_y`, `_z`)（絶対値、4の※） |
| `warden.move` | body rot | 加算 (`body_x_rot`, 0, `body_z_rot`) |
|  | head rot | 加算 (`head_x_rot`, 0, `head_z_rot`) |
| `player.attack.rotations` | body rot | 加算 (0, `attack_body_rot_y`, 0) |
| `parrot.moving` | body pos | 加算 (0, `wing_flap*0.3`, 0) |
| `parrot.dance` | body pos | $x$ は絶対値 `dance.x`、$y$ は加算 `dance.y` |
|  | head rot | 絶対値 $(0,0,23\cdot$`dance.y`$)$ |
| `llama.baby_transform` | body pos・scale | 加算 $(0,-5.5,-5)$・×$(1.2,1,1)$ |
|  | head pos・scale | 加算 $(0,2,0)$・×$(1.3,1.2,1.2)$ |
| `minecart.move.v1.0` | root pos | 加算 $(16\,$`rail_offset.x`$,\ 16\,$`rail_offset.y`$-18.5,\ 16\,$`rail_offset.z`$)$ ※ |

※ 元の式は `rail_offset / q.model_scale`。Originalの `ypos` が1=1/16 blockで効くという既知の挙動に合うのは ×16（`q.model_scale` の実際の値は未確認）。

`player.sleeping` のrootは $\psi$ を打ち消すので、これを使うFMBEでは結果が $\psi$ によらない。

# 6. 検証と未確認の点
- 各版の式は、Molangを評価してここの規則でボーンを合成するシミュレータ（[tools/fmbe_sim.py](tools/fmbe_sim.py)）で、コマンド文字列をそのまま通して導いた。各版の式との一致は [tools/verify.py](tools/verify.py) で確かめられる
- **各ファイルの「誤差」は、シミュレータとmdの式との差**。式の整理が正しいことを示すだけで、ゲームとの一致を示すものではない

## 6.1 ゲームとの対応
- 実測で確かめたもの（実測行列との一致）：
  - 回転の規約・$F$・bodyの回転と拡大・headのposition
- 構造の規則。間違っていれば式の形が崩れる（ずれが定数の丸めより桁違いに大きい）ので、各版がゲーム内で見た目どおり動いていることが一応の裏付けになる：
  - `this` の意味
  - overrideの範囲
  - scaleは掛け算
  - head pivotの実質値

## 6.2 定数の精度（未確認）
- 実測行列と $H$ の定数（$\tfrac1{128}$、$\tfrac7{32}$、$\tfrac{21}{16}$、$\tfrac{65}{128}$ など）は、実測を簡単な分数に丸めた値。どこまで正しいかは確かめていない
- Extend・Extend 3cmd・xyzscaleのコマンドの定数（`1/128`、`32/7`、`16/7`、`10/7`、`3.5` など）も、同じ実測から作られている。そのためシミュレータとこれらの版が一致するのは当然で、**定数の正しさの裏付けにはならない**
- 別系統の手がかりとして、Originalの定数（2.1385、1.6485）から逆算した値がある（[original.md](original.md) の5）。縮尺は $7/32$ と0.04%違う
- 定数 $1/128$ は、`sleeping` を使わない [Extend 3cmd](extend_3cmd.md) でも同じ値かは未確認
