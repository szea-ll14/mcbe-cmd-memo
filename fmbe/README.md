# FMBEの定式化

キツネ（fox）にくわえさせたブロックをplayanimationで動かすFMBEについて、「アニメーションに代入した値 → ブロックの位置」を行列で表したもの。

| ファイル | 内容 | 出典 |
|---|---|---|
| [formula.md](formula.md) | 一般式：各ボーンのpos/rot/scaleからアイテムの位置を出す。どのFMBEでも使える | — |
| [original.md](original.md) | 元祖Original（8コマンド） | [コマンダーの集い ライブラリフォーラム](https://discord.com/channels/941651004884152380/1279614772685570181/1333346999352688640) |
| [extend.md](extend.md) | Extend FMBE（5コマンド・剪断付） | [mcbe-cmd-memo/Discussion#5](https://github.com/szea-ll14/mcbe-cmd-memo/discussions/5) |
| [extend_3cmd.md](extend_3cmd.md) | Extend 3cmd | [bilibili（摸鱼玖霖）](https://www.bilibili.com/video/BV1d6RiBAErv) |
| [xyzscale.md](xyzscale.md) | xyzscale（7コマンド・3軸独立の拡大） | [コマンダーの集い マイクラフォーラム](https://discord.com/channels/941651004884152380/1578777051672875029/1578778022763434036) |
| [xyzscale_6cmd.md](xyzscale_6cmd.md) | xyzscale 6cmd（xyzscaleと同じ変換） | [同じスレッド（Depelo）](https://discord.com/channels/941651004884152380/1578777051672875029/1579488781415874640) |
| [xyzscale_extend.md](xyzscale_extend.md) | xyzscale Extend（6コマンド・剪断付） | [同じスレッド（Depelo）](https://discord.com/channels/941651004884152380/1578777051672875029/1579488781415874640) |
| [affine.md](affine.md) | Affine（11コマンド・JEのディスプレイと同じ入力で任意のアフィン変換）。ゲーム内では未確認 | このフォルダで作成 |
| [affine.mcfunction](affine.mcfunction) | Affineのコマンドを1行ずつにしたもの | 同上 |
| [plane.md](plane.md) | Plane（4コマンド・2つのベクトルで張る平行四辺形の面）。ゲーム内では未確認 | このフォルダで作成 |
| [plane.mcfunction](plane.mcfunction) | Planeのコマンドを1行ずつにしたもの | 同上 |
| [tools/](tools/) | シミュレータと検証スクリプト | — |

# FMBEのしくみ

- キツネは口（headボーン）にアイテムを持たせられ、キツネ自身を透明にしても持たせたアイテムは表示される。FMBEはこれをブロック表示に使う
- `/playanimation` で、ほかのモブ用のvanillaアニメーション（`creeper.swelling`、`ender_dragon.neck_head_movement`、`warden.move` など）をキツネに再生させる。アニメーションはボーンを名前で動かすので、キツネにも同じ名前のボーン（root・body・head）があれば効く
- 各アニメーションは、Molangの変数（`v.swelling_scale1` など）でボーンの回転・位置・拡大を決める。FMBEは、どの変数がどのボーンのどのチャンネルに効くかを組み合わせて、headを好きな位置・向き・大きさにする（一覧は [formula.md](formula.md) の5）
- 変数を書き込む場所は `/playanimation` の終了式（stop expression）。終了式はMolangとして評価され、その中の代入（`v.x = …;`）はエンティティの変数として残る
- コマンドの書式：`/playanimation <対象> <アニメーション> <次の状態> <ブレンド時間> "<終了式>" <コントローラー名>`
  - コントローラー名が同じものは上書きされる。`controller.animation.fox.move` はキツネ本来の歩行アニメーションの枠を上書きして止めるために使う。それ以外の名前（c1・c2…）は任意
- 利用者は `v.xpos`・`v.yrot`・`v.scale` などの**入力変数**を与える。各版のコマンドの頭にある `v.xpos = v.xpos ?? 0;` は、未定義のときの既定値

## 新しいFMBEを解析する手順

1. コマンドを、コマンドの順にアニメーションと終了式の組として読む
2. 終了式から、各アニメーションが使う変数（`v.head_position_x` など）を入力変数の式で表す
3. [formula.md](formula.md) の5の表で、その変数がどのボーンのどのチャンネルに入るかを調べ、formula.mdの1の規則（足し算・掛け算・`this`・override）で各ボーンの $` 𝜟_b,\ 𝜽_b,\ 𝝈_b `$ を出す
   - 表にないアニメーションは、vanillaのanimation.jsonで、そのアニメーションが書くボーン・チャンネル・式を調べて足す（`tools/fmbe_sim.py` の `ANIM` にも足す）
4. formula.mdの3の式 $` 𝒙 = ⋯ 𝑩_{\text{root}}𝑩_{\text{body}}𝑩_{\text{head}}𝑯𝒙_0 `$ に入れて、行列を整理する
5. `tools/` で、ランダムな入力に対してシミュレータと整理した式が一致するか確かめる

## tools

Python 3とnumpyが必要。

| ファイル | 内容 |
|---|---|
| [tools/fmbe_sim.py](tools/fmbe_sim.py) | シミュレータ。コマンド列をMolangとして評価し、formula.mdの規則でボーンを合成して、$` 𝒙_0 `$ → ワールドの4×4行列を出す |
| [tools/verify.py](tools/verify.py) | 各版のmdに書いた変換行列が、シミュレータと一致するかを確かめる |

```sh
cd tools
python verify.py                                 # 全版の式を検証（旧H・新Hの両方）
python fmbe_sim.py ../extend.md xpos=1 yrot=30   # 入力を与えて行列を表示
python fmbe_sim.py ../original.md --new ypos=16  # Preview 26.10.24以降のHで計算
```

- コマンドは各版のmdの最初の ```` ```mcfunction ```` ブロックから読む。mdのコマンドを直せば、検証もそれに従う
- 各ファイルの「誤差」は、シミュレータとmdの式との差。式の整理が正しいことを示すだけで、ゲームとの一致を示すものではない
- シミュレータの規則と定数（$` 1 / 128 `$、$` 𝑯 `$）はゲーム内で全部は確かめていない。定数は実測を簡単な分数に丸めたもの。詳しくは [formula.md](formula.md) の6

# 各版の比較

| | Original | Extend | Extend 3cmd | xyzscale | xyzscale 6cmd | xyzscale Extend |
|---|---|---|---|---|---|---|
| コマンド数 | 8 | 5 | 3 | 7 | 6 | 6 |
| pos単位 | 1/16 block | block | block（$` x,\ z `$ 反転） | block | block | block |
| 変形中心 | 足元 +0.5 | 足元 | 足元（近似） | 足元 | 足元 | 足元 |
| 回転順 $` 𝑸 `$ | $` 𝑹_y 𝑹_z 𝑹_x `$ | $` 𝑹_y 𝑹_x 𝑹_z `$ | $` 𝑹_y 𝑹_x 𝑹_z `$ | $` 𝑹_y 𝑹_x 𝑹_z `$ | $` 𝑹_y 𝑹_x 𝑹_z `$ | $` 𝑹_y 𝑹_x 𝑹_z `$ |
| 拡大 | $` s ⋅ \mathop{\mathrm{diag}}(a,\ c,\ a) `$ | $` s 𝜮_𝒏 𝜮_y `$ | $` s 𝜮_𝒏 𝜮_y `$ | $` s ⋅ \mathop{\mathrm{diag}}(x,\ y,\ z) `$ | $` s ⋅ \mathop{\mathrm{diag}}(x,\ y,\ z) `$ | $` s𝜮_𝒏 ⋅ (a,\ c,\ a) `$ |
| 剪断 | なし | あり | あり | なし | なし | あり |

## 版ごとのズレ（同じ位置を指定したとき）
各版で「指定した位置」が何を指しているかを比べる。

- **回転中心**：回転・拡大しても動かない点
- **ブロック原点**：アイテム空間の $` 𝒙_0=𝟎 `$

全変数0（ただしscale = $` s `$）のときの値。「ブロック原点 − 回転中心」はブロックのローカル座標で、$` s `$ 倍され、回転に追従する。理想は $` 𝟎 `$（原点と中心が一致）。

| 版 | 回転中心（ワールド） | 原点 − 中心（Preview 26.10.24より前） | 原点 − 中心（Preview 26.10.24以降） | 新バージョンへの調整 |
|---|---|---|---|---|
| Original | $` (0,\ 0.5,\ 0) `$ + pos/16 | $` (0,\ -\frac{3}{35},\ 0) `$ | $` ≈ 𝟎 `$ | **済** |
| Extend | $` (0,\ 0,\ 0) `$ + pos | $` 𝟎 `$ | $` (0,\ +0.0857,\ 0) `$ | なし |
| xyzscale・xyzscale 6cmd・xyzscale Extend | $` (0,\ 0,\ 0) `$ + pos | $` (0,\ -\frac{3}{35},\ 0) `$ | $` 𝟎 `$ | **済**（4.7） |
| Extend 3cmd | $` (0,\ -0.027,\ 0) `$ + pos（$` s `$ で動く） | $` (0,\ +0.041,\ +0.014) `$ | $` (0,\ +0.127,\ +0.014) `$ | なし |

- 新バージョンで調整されているかは、headの $` y `$ 基準値が5（旧）か4.7（新）かで判別できる
- **ExtendとExtend 3cmdは未調整**。新バージョンでは、ブロックがローカル $` y `$ に $` \frac{3}{35}s≈0.086s `$ block（約 $` 1.4s `$ px）高く表示される。直し方は [extend.md](extend.md) の4.
