# Plane

ブロックを平らにつぶし、点 $` 𝒕 `$ から $` 𝒖 `$ と $` 𝒗 `$ の方向に張る平行四辺形にするFMBE（4コマンド）。

出典：このフォルダで新しく作ったもの。**シミュレータで確かめただけで、ゲーム内では未確認**（「5. ゲーム内で確かめること」）

1行ずつ貼れる形は [plane.mcfunction](plane.mcfunction)。記号・一般式は [formula.md](formula.md) を参照。

## コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.ux = v.ux ?? 1;
  v.uy = v.uy ?? 0;
  v.uz = v.uz ?? 0;
  v.vx = v.vx ?? 0;
  v.vy = v.vy ?? 0;
  v.vz = v.vz ?? 1;
  v.tx = v.tx ?? 0;
  v.ty = v.ty ?? 0;
  v.tz = v.tz ?? 0;
  v.e = v.e ?? 0.001;
  t.a0 = -v.uz;
  t.a1 = -v.ux;
  t.a2 = -v.uy;
  t.c0 = v.vz;
  t.c1 = v.vx;
  t.c2 = v.vy;
  t.uu = t.a0 * t.a0 + t.a1 * t.a1 + t.a2 * t.a2;
  t.vv = t.c0 * t.c0 + t.c1 * t.c1 + t.c2 * t.c2;
  t.uv = t.a0 * t.c0 + t.a1 * t.c1 + t.a2 * t.c2;
  t.d = t.vv - t.uu;
  t.w = (math.abs(t.d) + math.sqrt(t.d * t.d + 4 * t.uv * t.uv)) / 2;
  t.l = t.w > 0 ? t.uv * t.uv / t.w : 0;
  t.m = math.sqrt(math.max(t.uu, t.vv) + t.l);
  t.f = math.sqrt(1 - v.e * v.e);
  t.g = math.sqrt(t.d > 0 ? t.w : t.l) / t.f;
  t.h = math.sqrt(t.d > 0 ? t.l : t.w) / t.f * (t.uv > 0 ? -1 : 1);
  t.n0 = t.a1 * t.c2 - t.a2 * t.c1;
  t.n1 = t.a2 * t.c0 - t.a0 * t.c2;
  t.n2 = t.a0 * t.c1 - t.a1 * t.c0;
  t.q = math.max(t.n0 * t.n0 + t.n1 * t.n1 + t.n2 * t.n2, 0.000000000001);
  t.i0 = v.e * (t.g * (t.c1 * t.n2 - t.c2 * t.n1) + t.h * (t.n1 * t.a2 - t.n2 * t.a1)) / t.q;
  t.i1 = v.e * (t.g * (t.c2 * t.n0 - t.c0 * t.n2) + t.h * (t.n2 * t.a0 - t.n0 * t.a2)) / t.q;
  t.i2 = v.e * (t.g * (t.c0 * t.n1 - t.c1 * t.n0) + t.h * (t.n0 * t.a1 - t.n1 * t.a0)) / t.q;
  t.r = math.sqrt(math.max(1 - (t.i0 * t.i0 + t.i1 * t.i1 + t.i2 * t.i2), 0) / t.q);
  t.b0 = t.i0 + t.r * t.n0;
  t.b1 = t.i1 + t.r * t.n1;
  t.b2 = t.i2 + t.r * t.n2;
  t.k = math.sqrt(t.b0 * t.b0 + t.b1 * t.b1);
  t.z = math.atan2(-t.b0, t.b1);
  t.x = math.atan2(t.b2, t.k);
  v.body_x_rot = -t.x;
  v.body_z_rot = -t.z;
  t.x0 = math.cos(t.z);
  t.x1 = math.sin(t.z);
  t.z2 = math.cos(t.x);
  t.z0 = t.x1 * math.sin(t.x);
  t.z1 = -t.x0 * math.sin(t.x);
  t.o0 = (t.x0 * t.a0 + t.x1 * t.a1) / t.m;
  t.o1 = t.g / t.m;
  t.o2 = (t.z0 * t.a0 + t.z1 * t.a1 + t.z2 * t.a2) / t.m;
  t.s0 = (t.x0 * t.c0 + t.x1 * t.c1) / t.m;
  t.s1 = t.h / t.m;
  t.s2 = (t.z0 * t.c0 + t.z1 * t.c1 + t.z2 * t.c2) / t.m;
  t.p0 = t.s1 * t.o2 - t.s2 * t.o1;
  t.p1 = t.s2 * t.o0 - t.s0 * t.o2;
  t.p2 = t.s0 * t.o1 - t.s1 * t.o0;
  t.y = math.atan2(t.o1, t.o0);
  v.head_rotation_z = -t.y;
  v.head_rotation_y = math.atan2(-t.o2, math.sqrt(t.o0 * t.o0 + t.o1 * t.o1));
  t.k0 = -math.sin(t.y);
  t.k1 = math.cos(t.y);
  v.head_rotation_x = math.atan2(t.s0 * t.k0 + t.s1 * t.k1, t.p0 * t.k0 + t.p1 * t.k1);
  v.swelling_scale1 = math.sqrt(32 / 7 * t.m);
  v.swelling_scale2 = v.swelling_scale1 * v.e;
  t.j0 = -16 * v.tz;
  t.j1 = 16 - 16 * v.tx;
  t.j2 = 0.125 - 16 * v.ty;
  v.head_position_x = (t.x0 * t.j0 + t.x1 * t.j1) / v.swelling_scale1 + v.swelling_scale1 * (1.75 * t.o0 + (4.7 - 1.75) * v.e * t.p0 + 6.25 * t.s0);
  v.head_position_y = (t.b0 * t.j0 + t.b1 * t.j1 + t.b2 * t.j2) / v.swelling_scale2 + v.swelling_scale1 * (1.75 * t.o1 + (4.7 - 1.75) * v.e * t.p1 + 6.25 * t.s1);
  v.head_position_z = (t.z0 * t.j0 + t.z1 * t.j1 + t.z2 * t.j2) / v.swelling_scale1 + v.swelling_scale1 * (1.75 * t.o2 + (4.7 - 1.75) * v.e * t.p2 + 6.25 * t.s2);
" c2

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.head_x_rot = 0;
  v.head_z_rot = 0;
" c3

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
" c4
```

## 1. 入力変数
| 変数 | 記号 | 既定 |
|---|---|---|
| `v.ux` `v.uy` `v.uz` | $` 𝒖 `$ [block] | 1, 0, 0 |
| `v.vx` `v.vy` `v.vz` | $` 𝒗 `$ [block] | 0, 0, 1 |
| `v.tx` `v.ty` `v.tz` | $` 𝒕 `$ [block]（キツネの足元が原点） | 0, 0, 0 |
| `v.e` | $` ε `$：つぶし具合 | 0.001 |

頂点は $` 𝒕,\ 𝒕+𝒖,\ 𝒕+𝒗,\ 𝒕+𝒖+𝒗 `$。既定では、足元から $` +x,\ +z `$ に1 block広がる水平な正方形。

**どの面が見えるか**：
- $` 𝒗×𝒖 `$ の側からは、ブロックの**上面**が見える。$` 𝒖 `$ がブロックの東（$` +x `$）、$` 𝒗 `$ が南（$` +z `$）にあたる。見ている人から見て $` 𝒖 `$ を右向きにすると、$` 𝒗 `$ は下向き
- 反対側からは下面が見える
- 裏表を逆にするには、$` 𝒖 `$ と $` 𝒗 `$ を入れ替える

例（キツネの足元から立つ、幅2・高さ1の斜めの壁）：
```mcfunction
/playanimation @e[tag=fmbe] animation.player.attack.positions _ 0 "v.ux = 2; v.uy = 0.5; v.uz = 0; v.vx = 0; v.vy = -1; v.vz = 0; v.ty = 1;" input
```

## 2. 変換
ブロックの上面の点 $` 𝒙_0=(a-\frac{1}{2},\ \frac{1}{2},\ b-\frac{1}{2}) `$ が

```math
𝒙 = 𝒕 + a𝒖 + b𝒗 \qquad (0≤ a≤1,\ 0≤ b≤1)
```

に移る。上面はぴったり平行四辺形になる。

- 下面は、上面から大きさの $` ε `$ 倍（既定で0.1%）ほど面に沿ってずれる。面に垂直な厚みは、大きさのおよそ $` ε^2 `$〜$` ε `$ 倍
- キツネの向き $` ψ `$ によらない
- Preview 26.10.24以降向け。それより前で使うには、c2の `4.7` を3か所とも `5` にする

## 3. 使える範囲
$` 𝒖,\ 𝒗 `$ を並べた3×2行列の特異値を $` s_1≥ s_2 `$ とすると、$` s_2/s_1≥ ε `$ なら正確。

- 正方形に近い形なら何でもよい。細長い形も、幅が長さの1000分の1くらいまで（既定のとき）
- $` 𝒖 `$ と $` 𝒗 `$ が平行か、どちらかが0のときは、面にならない。エラーにはならず、細い線になる

## 4. しくみ
[Extend](extend.md) と同じく、1回の `creeper.swelling` をbodyとheadの両方にかける。線形部分は

```math
𝑾 = 𝑹_1𝑫𝑹_2𝑫,\qquad 𝑫=p\mathop{\mathrm{diag}}(1,\ ε,\ 1)
```

- headの $` 𝑫 `$ が、ブロックを $` y `$ 方向につぶして板にする
- $` 𝑹_2 `$ が板を傾ける
- bodyの $` 𝑫 `$ が、傾いた板をもう一度つぶす。これは「傾けた正方形の影」を作るのと同じで、傾ける角度と向きで、どんな平行四辺形の形にもなる
- $` 𝑹_1 `$ が、その影を目的の面の向きに置く

`extend_scale` を0に近づけたExtendにあたる。$` ε=0 `$ にすると、bodyの $` y `$ 方向にはheadのpositionが効かなくなり、その方向に動かせない。そこで小さい値を残し、headのpositionを $` 1/ε `$ 倍して打ち消している。

### 解き方
$` 𝒂,\ 𝒄 `$ を、$` 𝒖,\ 𝒗 `$ をモデル空間の向きに直したものとする。bodyの $` y `$ 軸の行き先を $` 𝒃 `$、$` P=s_1^2 `$ とすると、$` 𝑹_2 `$ の列が長さ1で直交する条件から

```math
𝒃⋅𝒂 = \frac{ε}{\sqrt{1-ε^2}}\sqrt{P-|𝒂|^2},\qquad
𝒃⋅𝒄 = ∓\frac{ε}{\sqrt{1-ε^2}}\sqrt{P-|𝒄|^2}
```

（符号は $` 𝒂⋅𝒄 `$ が正なら $` - `$）。$` 𝒃 `$ は長さ1なので、残りは面の法線方向の成分として決まる。$` P `$ は2次方程式の解なので、繰り返し計算はいらない。

**コマンドを減らせる理由**：bodyの $` y `$ 軸まわりの回転は $` 𝑫 `$ を素通りするので、$` 𝑹_2 `$ に含められる。$` 𝑹_1 `$ は $` 𝒃 `$ の向きだけ決めればよく、`warden.move` の2つの角度で足りる。`player.attack.rotations` はいらない。

## 5. ゲーム内で確かめること
1. **入力なしの表示**：足元から $` +x,\ +z `$ に1 blockの、水平な面が出るか
2. **ちらつき**：上面と下面がほとんど同じ位置にあるので、重なってちらつく可能性がある。そのときは `v.e` を0.03くらいに上げる（下面のずれは3%になるが、上面は正確なまま）
3. **明るさ**：極端につぶすので、陰影が不自然になる可能性がある
4. **表示が消えないか**：headのpositionが大きな値（約8000 × 距離[block]）になる

## 6. 検証（シミュレータ）
ランダムな $` 𝒖,\ 𝒗 `$（長さの比は約50倍まで）、$` 𝒕 `$ は±20 block。

| 条件 | 頂点のずれ（最大） |
|---|---|
| 倍精度 | $` 2×10^{-14} `$ block |
| 単精度（Molangと同じfloat32を想定） | $` 1.4×10^{-5} `$ block |

軸に平行な向き、100 block離れた位置、50 blockの大きさでも、単精度で $` 2×10^{-5} `$ block以下。
