# xyzscale

出典：手元のメモ（公開元なし）。コマンドは下に全文を載せる

記号・一般式は [formula.md](formula.md) を参照。

## コマンド
```mcfunction
/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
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
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale1 = 32 / 7 * v.fsx;
  v.swelling_scale2 = 32 / 7 * v.fsz * v.fsx / v.fsy;
" f2

/playanimation @e[tag=fmbe] animation.player.sleeping _ 0 "
" f3

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale1 = 1;
  v.swelling_scale2 = v.fsy / v.fsx;
" f4

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.fu = math.sin(v.yrot) * (v.xpos - 1) - math.cos(v.yrot) * v.zpos;
  v.fw = -(3.5 * v.ybasepos + 4.7) * v.fsy / v.fsx;
  v.head_position_y = 8 + 3.5 * (math.cos(v.xrot) * v.fu + math.sin(v.xrot) * (v.ypos - 1 / 128)) / v.fsz - 3.5 * v.zbasepos;
  v.body_x_rot = v.xrot;
  v.body_z_rot = v.yrot + 90;
  v.head_x_rot = 0;
  v.head_z_rot = 0;
" f5

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.head_position_x = 3.5 * (math.sin(v.yrot) * v.zpos + math.cos(v.yrot) * (v.xpos - 1)) / v.fsx + 3.5 * math.cos(v.zrot) * v.xbasepos - math.sin(v.zrot) * v.fw;
  v.head_position_z = 3.5 * (math.sin(v.xrot) * v.fu - math.cos(v.xrot) * (v.ypos - 1 / 128)) / v.fsx + 3.5 * math.sin(v.zrot) * v.xbasepos + math.cos(v.zrot) * v.fw;
  v.head_rotation_x = 90;
  v.head_rotation_y = -v.zrot;
  v.head_rotation_z = 0;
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

## 2. 変換行列
$$
\boxed{x = T(p)\; R_y(-r_y)\,R_x(r_x)\,R_z(-r_z)\; S(f_x, f_y, f_z)\; T\!\left(b_x,\ b_y-\tfrac3{35},\ b_z\right)\; x_0}
$$

- 誤差 $10^{-15}$ で一致（$\psi$ も任意）
- pos・baseposは1 block単位
- 変形の中心は足元。回転順はExtendと同じ
- この結果がきれいに出ることは、一般式の規則のうち次の2つの裏付けにもなっている：
  - 「scaleは掛け算」
  - 「overrideは触るボーンだけ戻す」

## 3. Preview 26.10.24への対応（済）
- headの $y$ 基準値が `-(3.5 * v.ybasepos + 4.7)` で、新バージョン向け
- 上の式の $-\tfrac3{35}$ は旧 $H$ で計算したときの値。新バージョンでは $+\tfrac3{35}$ で打ち消され、$T(b)$ になる（[formula.md](formula.md) 4.1）
