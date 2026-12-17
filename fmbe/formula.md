# FMBEの一般式

各ボーンのpos/rot/scaleからアイテムの位置を出す式。どのFMBEでも使える。
各版の値を代入した結果は [README.md](README.md) の一覧から。

# 0. 記号・座標

| 空間 | 単位 | 軸 |
|---|---|---|
| モデル空間（geo.jsonに書いてある座標） | px (=1/16 block) | モデル正面が $` -z `$ |
| ワールド（エンティティの足元が原点） | block | $` x `$=東, $` y `$=上, $` z `$=南 |
| アイテム空間 $` 𝒙_0 `$ | block | ブロック自身の座標。全入力0のときワールドと同じ向き。原点は、全入力0のExtend FMBE（新バージョン向けに直したもの）でキツネの足元に来る点 |

標準の右手系回転行列を使う（角度は度）。

```math
𝑹_x(θ)=\begin{bmatrix}1&0&0\\0&\cosθ&-\sinθ\\0&\sinθ&\cosθ\end{bmatrix},\quad
𝑹_y(θ)=\begin{bmatrix}\cosθ&0&\sinθ\\0&1&0\\-\sinθ&0&\cosθ\end{bmatrix},\quad
𝑹_z(θ)=\begin{bmatrix}\cosθ&-\sinθ&0\\\sinθ&\cosθ&0\\0&0&1\end{bmatrix}
```

その他の記号：

- 行列・ベクトルは太字斜体（$` 𝑹,\ 𝒙_0,\ 𝜮 `$）、数は細字。同じ文字でも区別する：$` e_y `$ はextendの角度、$` 𝒆_y `$ は単位ベクトル
- $` 𝑻(𝒗) `$：平行移動の4×4行列
- $` 𝑺(𝒗)=\mathop{\mathrm{diag}}(𝒗) `$：拡大の4×4行列
- 方向 $` 𝒖 `$（単位ベクトル）に $` k `$ 倍伸ばす行列：$` 𝜮_𝒖(k) = 𝑰 + (k-1) 𝒖 𝒖^𝖳 `$
- $` 𝒆_x,\ 𝒆_y,\ 𝒆_z `$：各軸の単位ベクトル

# 1. 入力
各ボーン $` b∈\lbrace\text{root},\ \text{body},\ \text{head}\rbrace `$ に対し、アニメーションの合計値を与える。

| 記号 | 意味 |
|---|---|
| $` 𝜟_b `$ | position（px） |
| $` 𝜽_b `$ | rotation（度） |
| $` 𝝈_b `$ | scale |

合計の規則：

- コマンドの順に処理し、positionとrotationは**足し算**、scaleは**掛け算**
- `a - this` のチャンネルは、合計値が $` a `$ になる（`this` = その時点までの値）
- `override_previous_animation: true` のアニメーション（`player.sleeping` など）は、**自分が触るボーンだけ**を既定値に戻してから適用する
- 何も書き込まれないチャンネルは、position・rotationが0、scaleが1
- 最初に `animation.fox.setup` がbodyのrotationを `-this` にする（geoの90°を打ち消す）

# 2. ボーン1本の行列
```math
𝑩_b = 𝑻(𝒄_b+𝜟_b) 𝑹(𝝆_b+𝜽_b) 𝑺(𝝈_b) 𝑻(-𝒄_b),
\qquad
𝑹(r_x,\ r_y,\ r_z) = 𝑹_z(-r_z)𝑹_y(r_y)𝑹_x(-r_x)
```

- $` 𝒄_b `$：pivot
- $` 𝝆_b `$：既定回転
- 回転は $` x→ y→ z `$ の順に適用される（外因的）。$` x `$ と $` z `$ は符号が反転する

# 3. アイテム位置
```math
𝒙 = 𝑻(\text{entity pos})𝑹_y(-ψ)𝑻\left(0,\ \frac{1}{128},\ 0\right)𝑭
𝑩_{\text{root}}𝑩_{\text{body}}𝑩_{\text{head}}𝑯𝒙_0
```

- $` ψ `$ = `q.body_y_rotation`
- $` 𝑭=\mathop{\mathrm{diag}}\left(\frac{1}{16},\ \frac{1}{16},\ -\frac{1}{16},\ 1\right) `$：px→blockの変換と、$` z `$ の反転
- $` 𝑻(0,\ \frac{1}{128},\ 0) `$：実測で入っていた定数（下の「実測行列」）。規約からは出てこない。実測を簡単な分数に丸めた値で、精度は未確認

# 4. キツネの定数
| ボーン | 親 | pivot $` 𝒄_b `$ | 既定回転 $` 𝝆_b `$ |
|---|---|---|---|
| root | — | $` (0,\ 0,\ 0) `$ | $` (0,\ 0,\ 0) `$ |
| body | root | $` (0,\ 8,\ 0) `$ | $` (90,\ 0,\ 0) `$ → `setup` で0 |
| head | body | $` (0,\ 8,\ 0) `$ ※ | $` (0,\ 0,\ 0) `$ |

※ geo上のhead pivotは $` (0,\ 8,\ -3) `$。しかし `ender_dragon.neck_head_movement` がheadのpositionを `… - this` で書くと、親pivotからのずれ $` (0,\ 0,\ -3) `$ も打ち消される。この場合、実質的なpivotは $` (0,\ 8,\ 0) `$ と同じになる（$` 𝑯 `$ をそのぶん置き直したものと数学的に等価）。

- ゲーム内で `player.sleeping` のもとbody・headの回転・位置・拡大を1つずつ動かして測った変換行列（以下「**実測行列**」）は、この扱いと一致する
- [Extend FMBE](extend.md) が設計式どおりになるのも、この扱いのときだけ。geo上の値 $` (0,\ 8,\ -3) `$ との違いはpx単位のずれになるので、定数の丸めとは関係なく区別できる
- このフォルダで扱った4版はすべてhead positionを `ender_dragon` で書くので、この扱いになる

アイテム → headボーン空間の変換 $` 𝑯 `$（3Dブロック、旧バージョンでの実測値から逆算）。もとの実測値は $` \frac{7}{32} `$・$` \frac{21}{16} `$・$` \frac{65}{128} `$ など簡単な分数に丸めたもので、精度は未確認（6を参照）：

```math
𝑯=\begin{bmatrix}
 \frac{7}{2} & 0 & 0 & 0 \\
 0 & \frac{7}{2} & 0 & 3 \\
 0 & 0 & -\frac{7}{2} & -8 \\
 0 & 0 & 0 & 1
\end{bmatrix}
```

2Dブロック（板状に表示されるブロック）とブロックではないアイテムは、同じ実測から次のようになる（$` α=25° `$）。

```math
𝑯_{\text{2D}} = 𝑻\left(\frac{11}{8},\ \frac{137}{32},\ -\frac{443}{64}\right) 𝑨,\qquad
𝑯_{\text{item}} = 𝑻\left(\frac{5}{64},\ \frac{255}{64},\ -\frac{443}{64}\right) 𝑨,\qquad
𝑨=\frac{128}{17}\begin{bmatrix} \cos α & -\sin α & 0 \\ 0 & 0 & 1 \\ \sin α & \cos α & 0 \end{bmatrix}
```

- キツネ以外のエンティティを使う場合は、この表と $` 𝑯 `$ を作り直す（1〜3はそのまま使える）

## 4.1 ゲームのバージョンによる違い
上の $` 𝑯 `$ はPreview 26.10.24より前に測った値。**Preview 26.10.24**で、くわえたアイテムがheadローカルの $` y `$ に $` +0.3 `$ pxずれた（[original.md](original.md) の「4. Preview 26.10.24への対応」）。

```math
𝑯_{\text{新}} = 𝑻(0,\ 0.3,\ 0)𝑯 \qquad\left(\text{アイテム空間では } \frac{0.3}{3.5}=\frac{3}{35}\text{ block} = 1.371\text{ px}\right)
```

$` 𝑯 `$ はheadローカルにかかるので、どの版でもズレは「ブロックのローカル $` y `$ に $` +\frac{3}{35}s `$」として現れる（回転に追従し、scale倍になる）。

各版のファイルの式は、旧 $` 𝑯 `$ で計算したもの。新バージョンでは、各式の最後の $` 𝑻(⋯) `$ の $` y `$ に $` +\frac{3}{35} `$ を足す。

# 5. よく使うアニメーションが書く値
| アニメーション | ボーン・チャンネル | 値 |
|---|---|---|
| `player.sleeping`（override） | root pos | $` (24\cos ψ,\ 0,\ 24\sin ψ) `$ ※`q.sleep_rotation`=0 |
|  | root rot | $` (-90,\ 270-ψ,\ 0) `$ |
|  | head rot | $` (30,\ 0,\ 0) `$（絶対値） |
| `creeper.swelling` | body・head scale | ×(`swelling_scale1`, `swelling_scale2`, `swelling_scale1`) |
| `ender_dragon.neck_head_movement` | head rot | (`head_rotation_x`, `_y`, `_z`)（絶対値） |
|  | head pos | (`head_position_x`, `_y`, `_z`)（絶対値、4の※） |
| `warden.move` | body rot | 加算 (`body_x_rot`, 0, `body_z_rot`) |
|  | head rot | 加算 (`head_x_rot`, 0, `head_z_rot`) |
| `player.attack.rotations` | body rot | 加算 (0, `attack_body_rot_y`, 0) |
| `parrot.moving` | body pos | 加算 (0, `wing_flap*0.3`, 0) |
| `parrot.dance` | body pos | $` x `$ は絶対値 `dance.x`、$` y `$ は加算 `dance.y` |
|  | head rot | 絶対値 $` (0,\ 0,\ 23⋅ `$ `dance.y` $` ) `$ |
| `llama.baby_transform` | body pos・scale | 加算 $` (0,\ -5.5,\ -5) `$・×$` (1.2,\ 1,\ 1) `$ |
|  | head pos・scale | 加算 $` (0,\ 2,\ 0) `$・×$` (1.3,\ 1.2,\ 1.2) `$ |
| `minecart.move.v1.0` | root pos | 加算 $` (16 `$ `rail_offset.x` $` ,\ 16 `$ `rail_offset.y` $` -18.5,\ 16 `$ `rail_offset.z` $` ) `$ ※ |

※ 元の式は `rail_offset / q.model_scale`。Originalの `ypos` が1=1/16 blockで効くという既知の挙動に合うのは ×16（`q.model_scale` の実際の値は未確認）。

`player.sleeping` のrootは $` ψ `$ を打ち消すので、これを使うFMBEでは結果が $` ψ `$ によらない。

# 6. 検証と未確認の点
- 各版の式は、Molangを評価してここの規則でボーンを合成するシミュレータ（[tools/fmbe_sim.py](tools/fmbe_sim.py)）で、コマンド文字列をそのまま通して導いた。各版の式との一致は [tools/verify.py](tools/verify.py) で確かめられる
- **各ファイルの「誤差」は、シミュレータとmdの式との差**。式の整理が正しいことを示すだけで、ゲームとの一致を示すものではない

## 6.1 ゲームとの対応
- 実測で確かめたもの（実測行列との一致）：
  - 回転の規約・$` 𝑭 `$・bodyの回転と拡大・headのposition
- 構造の規則。間違っていれば式の形が崩れる（ずれが定数の丸めより桁違いに大きい）ので、各版がゲーム内で見た目どおり動いていることが一応の裏付けになる：
  - `this` の意味
  - overrideの範囲
  - scaleは掛け算
  - head pivotの実質値

## 6.2 定数の精度（未確認）
- 実測行列と $` 𝑯 `$ の定数（$` \frac{1}{128} `$、$` \frac{7}{32} `$、$` \frac{21}{16} `$、$` \frac{65}{128} `$ など）は、実測を簡単な分数に丸めた値。どこまで正しいかは確かめていない
- Extend・Extend 3cmd・xyzscaleのコマンドの定数（`1/128`、`32/7`、`16/7`、`10/7`、`3.5` など）も、同じ実測から作られている。そのためシミュレータとこれらの版が一致するのは当然で、**定数の正しさの裏付けにはならない**
- 別系統の手がかりとして、Originalの定数（2.1385、1.6485）から逆算した値がある（[original.md](original.md) の5）。縮尺は $` 7/32 `$ と0.04%違う
- 定数 $` 1/128 `$ は、`sleeping` を使わない [Extend 3cmd](extend_3cmd.md) でも同じ値かは未確認
