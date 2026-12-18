# xyzscale

出典：コマンダーの集い マイクラフォーラム[「FMBE xyzscale version」](https://discord.com/channels/941651004884152380/1578777051672875029/1578778022763434036)（sol&neon作）

記号・一般式は [formula.md](formula.md) を参照。

## 1. コマンド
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
  v.xscale = v.xscale ?? 1;
  v.yscale = v.yscale ?? 1;
  v.zscale = v.zscale ?? 1;
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.fsx = v.scale * v.xscale;
  v.fsy = v.scale * v.yscale;
  v.fsz = v.scale * v.zscale;
  v.fr5 = -math.sin(v.xrot);
  v.fr2 = -math.sin(v.yrot);
  v.fr3 = -math.sin(v.zrot);
  v.fr4 = math.cos(v.zrot);
  v.fr8 = math.cos(v.yrot);
  v.fr0 = -v.fr5 * v.fr2 * v.fr3 + v.fr8 * v.fr4;
  v.fr1 = -v.fr5 * v.fr2 * v.fr4 - v.fr8 * v.fr3;
  v.fr6 = -v.fr5 * v.fr8 * v.fr3 - v.fr2 * v.fr4;
  v.fr7 = -v.fr5 * v.fr8 * v.fr4 + v.fr2 * v.fr3;
  v.fr2 = v.fr2 * math.cos(v.xrot);
  v.fr3 = v.fr3 * math.cos(v.xrot);
  v.fr4 = v.fr4 * math.cos(v.xrot);
  v.fr8 = v.fr8 * math.cos(v.xrot);
  v.swelling_scale1 = 32 / 7 * v.fsx;
  v.swelling_scale2 = 32 / 7 * v.fsz * v.fsx / v.fsy;
  return 0;
" c2

/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
  return 0;
" c3

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale1 = 1;
  v.swelling_scale2 = (v.fsy ?? 1) / (v.fsx ?? 1);
  return 0;
" c4

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.head_position_x = 3.5 * ((((v.xpos ?? 0) - 1) * (v.fr0 ?? 1) + ((v.ypos ?? 0) - 1 / 128) * (v.fr3 ?? 0) + (v.zpos ?? 0) * (v.fr6 ?? 0)) / (v.fsx ?? 1) + (v.xbasepos ?? 0));
  v.head_position_y = 8 - 3.5 * ((((v.xpos ?? 0) - 1) * (v.fr2 ?? 0) + ((v.ypos ?? 0) - 1 / 128) * (v.fr5 ?? 0) + (v.zpos ?? 0) * (v.fr8 ?? 1)) / (v.fsz ?? 1) + (v.zbasepos ?? 0));
  v.head_position_z = -3.5 * (((v.xpos ?? 0) - 1) * (v.fr1 ?? 0) + ((v.ypos ?? 0) - 1 / 128) * (v.fr4 ?? 1) + (v.zpos ?? 0) * (v.fr7 ?? 0)) / (v.fsx ?? 1) - (3.5 * (v.ybasepos ?? 0) + 4.7) * (v.fsy ?? 1) / (v.fsx ?? 1);
  v.head_rotation_x = 90;
  v.head_rotation_y = 0;
  v.head_rotation_z = 0;
  return 0;
" c5

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.body_x_rot = (v.fr5 ?? 0) || (v.fr4 ?? 1) ? math.atan2(-(v.fr5 ?? 0), v.fr4 ?? 1) : math.atan2(-(v.fr1 ?? 0), -(v.fr2 ?? 0));
  v.body_z_rot = (v.fr5 ?? 0) || (v.fr4 ?? 1) ? math.atan2(v.fr0 ?? 1, -(v.fr6 ?? 0)) : 0;
  v.head_x_rot = 0;
  v.head_z_rot = 0;
  return 0;
" c6

/playanimation @e[tag=fmbe] animation.player.attack.rotations _ 0 "
  v.attack_body_rot_y = math.asin(v.fr3 ?? 0);
  return 0;
" c7
```

## 2. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $` 𝒑 `$ [block] |
| `v.xrot` `v.yrot` `v.zrot` | $` r_x,\ r_y,\ r_z `$ |
| `v.scale` | $` s `$ |
| `v.xscale` `v.yscale` `v.zscale` | $` f_x/s,\ f_y/s,\ f_z/s `$ |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $` 𝒃 `$ [block] |

## 3. 変換行列
```math
𝒙 = 𝑻(𝒑) 𝑹_y(-r_y)𝑹_x(r_x)𝑹_z(-r_z) 𝑺(f_x,\ f_y,\ f_z) 𝑻(𝒃) 𝒙_0
```

- 誤差 $` 10^{-15} `$ で一致（$` ψ `$ も任意）
- pos・baseposは1 block単位
- `v.fr0`〜`v.fr8` は回転行列 $` 𝑹_y(-r_y)𝑹_x(r_x)𝑹_z(-r_z) `$ の成分（行の順）。bodyの回転には、これをEuler角に分解した値が入る
- 変形の中心は足元。回転順はExtendと同じ
- この結果がきれいに出ることは、一般式の規則のうち次の2つの裏付けにもなっている：
  - 「scaleは掛け算」
  - 「overrideは触るボーンだけ戻す」

## 4. 構成とトリック
7コマンド。`player.sleeping` を2回使うのがポイント。

1. `sleeping` を通常どおり適用
2. `creeper`（c2）でbody・headの両方に $` (\frac{32}{7} f_x,\ \frac{32}{7} \frac{f_zf_x}{f_y},\ \frac{32}{7} f_x) `$ をかける
3. `sleeping`（c3）がoverrideで**headだけ**を既定に戻す（bodyは触らないのでc2の分が残る）
4. `creeper`（c4）が $` (1,\ f_y / f_x,\ 1) `$ を掛ける

ここで $` f_x = s ⋅ `$ `xscale`、$` f_y = s ⋅ `$ `yscale`、$` f_z = s ⋅ `$ `zscale`。

その結果：

- bodyのscale $` = \frac{32}{7} (f_x,\ f_z,\ f_x) `$
- headのscale $` = (1,\ f_y / f_x,\ 1) `$
- headはrot $` (90,\ 0,\ 0) `$ で90°倒れているので、bodyのローカル $` y `$（$` f_z `$）とheadのローカル $` y `$ が別のワールド軸に乗る

こうして3軸独立の拡大を実現している。回転はすべてbodyが受け持つ（`warden.move` と `player.attack.rotations`）。
