# xyzscale 6cmd

出典：コマンダーの集い マイクラフォーラム[「FMBE xyzscale version」](https://discord.com/channels/941651004884152380/1578777051672875029/1579488781415874640)（Depelo作）。[xyzscale](xyzscale.md) を7コマンドから6コマンドに減らしたもの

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
  v.xscale = v.xscale ?? 1;
  v.yscale = v.yscale ?? 1;
  v.zscale = v.zscale ?? 1;
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.fsx = v.scale * v.xscale;
  v.fsy = v.scale * v.yscale;
  v.fsz = v.scale * v.zscale;
  v.swelling_scale1 = 32 / 7 * v.fsx;
  v.swelling_scale2 = 32 / 7 * v.fsz * v.fsx / v.fsy;
" f2

/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
  v.fu = math.sin((v.yrot ?? 0)) * ((v.xpos ?? 0) - 1) - math.cos((v.yrot ?? 0)) * (v.zpos ?? 0);
  v.fw = -(3.5 * (v.ybasepos ?? 0) + 4.7) * (v.fsy ?? 1) / (v.fsx ?? 1);
  v.head_position_y = 8 + 3.5 * (math.cos((v.xrot ?? 0)) * v.fu + math.sin((v.xrot ?? 0)) * ((v.ypos ?? 0) - 1 / 128)) / (v.fsz ?? 1) - 3.5 * (v.zbasepos ?? 0);
  v.body_x_rot = (v.xrot ?? 0);
  v.body_z_rot = (v.yrot ?? 0) + 90;
  v.head_x_rot = 0;
  v.head_z_rot = 0;
" f3

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.head_position_x = 3.5 * (math.sin((v.yrot ?? 0)) * (v.zpos ?? 0) + math.cos((v.yrot ?? 0)) * ((v.xpos ?? 0) - 1)) / (v.fsx ?? 1) + 3.5 * math.cos((v.zrot ?? 0)) * (v.xbasepos ?? 0) - math.sin((v.zrot ?? 0)) * (v.fw ?? -4.7);
  v.swelling_scale1 = 1;
  v.swelling_scale2 = (v.fsy ?? 1) / (v.fsx ?? 1);
" f4

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.head_position_z = 3.5 * (math.sin((v.xrot ?? 0)) * (v.fu ?? 0) - math.cos((v.xrot ?? 0)) * ((v.ypos ?? 0) - 1 / 128)) / (v.fsx ?? 1) + 3.5 * math.sin((v.zrot ?? 0)) * (v.xbasepos ?? 0) + math.cos((v.zrot ?? 0)) * (v.fw ?? -4.7);
  v.head_rotation_x = 90;
  v.head_rotation_y = -(v.zrot ?? 0);
  v.head_rotation_z = 0;
" f5

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
" f6
```

## 1. 構成とトリック
6コマンド。`player.sleeping` を2回使うのがポイント。

1. `sleeping` を通常どおり適用
2. `creeper`（f2）でbody・headの両方に $(\tfrac{32}{7}f_x,\ \tfrac{32}{7}\tfrac{f_zf_x}{f_y},\ \tfrac{32}{7}f_x)$ をかける
3. `sleeping`（f3）がoverrideで**headだけ**を既定に戻す（bodyは触らないのでf2の分が残る）
4. `creeper`（f4）が $(1,\ f_y/f_x,\ 1)$ を掛ける

ここで $f_x=s\cdot$`xscale`、$f_y=s\cdot$`yscale`、$f_z=s\cdot$`zscale`。

その結果：

- bodyのscale $=\tfrac{32}{7}(f_x,\ f_z,\ f_x)$
- headのscale $=(1,\ f_y/f_x,\ 1)$
- headはrot $(90,\ -r_z,\ 0)$ で90°倒れているので、bodyのローカル $y$（$f_z$）とheadのローカル $y$ が別のワールド軸に乗る

こうして3軸独立の拡大を実現している。

headのposを求める式は、文字数を分けるためにf3・f4・f5の終了式に散らしてある。使うのは最後のf6（`ender_dragon`）で、それより前に代入されていればよい。

**7コマンド版から減らせる理由**：headは90°倒れているので、`head_rotation_y` に $-r_z$ を入れると、目標の回転のうち $R_z(-r_z)$ をheadが受け持てる。bodyに残るのは $R_y(-r_y)R_x(r_x)$ だけで、これは `warden.move` の `body_x_rot`・`body_z_rot` で直接作れる。そのため `player.attack.rotations`（bodyの $y$ 回転）も、Euler角への分解（`atan2`・`asin`）も要らない。

## 2. 変換行列
$$
\boxed{x = T(p)\; R_y(-r_y)\,R_x(r_x)\,R_z(-r_z)\; S(f_x, f_y, f_z)\; T\!\left(b_x,\ b_y-\tfrac3{35},\ b_z\right)\; x_0}
$$

- 誤差 $10^{-15}$ で一致（$\psi$ も任意）
- pos・baseposは1 block単位
- 変形の中心は足元。回転順はExtendと同じ
- [xyzscale](xyzscale.md) と同じ変換になる
- この結果がきれいに出ることは、一般式の規則のうち次の2つの裏付けにもなっている：
  - 「scaleは掛け算」
  - 「overrideは触るボーンだけ戻す」

## 3. Preview 26.10.24への対応（済）
- headの $y$ 基準値が `-(3.5 * (v.ybasepos ?? 0) + 4.7)` で、新バージョン向け
- 上の式の $-\tfrac3{35}$ は旧 $H$ で計算したときの値。新バージョンでは $+\tfrac3{35}$ で打ち消され、$T(b)$ になる（[formula.md](formula.md) 4.1）
