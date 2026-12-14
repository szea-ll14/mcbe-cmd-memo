# Extend

出典：[mcbe-cmd-memo/Discussion#5](https://github.com/szea-ll14/mcbe-cmd-memo/discussions/5)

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
  v.extend_scale = v.extend_scale ?? 1;
  v.extend_xrot = v.extend_xrot ?? -90;
  v.extend_yrot = v.extend_yrot ?? 0;
  v.xbasepos = v.xbasepos ?? 0;
  v.ybasepos = v.ybasepos ?? 0;
  v.zbasepos = v.zbasepos ?? 0;
  v.F.r5 = -math.sin(v.xrot);
  v.F.r2 = -math.sin(v.yrot);
  v.F.r3 = -math.sin(v.zrot);
  v.F.r4 = math.cos(v.zrot);
  v.F.r8 = math.cos(v.yrot);
  v.F.r0 = -v.F.r5 * v.F.r2 * v.F.r3 + v.F.r8 * v.F.r4;
  v.F.r1 = -v.F.r5 * v.F.r2 * v.F.r4 - v.F.r8 * v.F.r3;
  v.F.r6 = -v.F.r5 * v.F.r8 * v.F.r3 - v.F.r2 * v.F.r4;
  v.F.r7 = -v.F.r5 * v.F.r8 * v.F.r4 + v.F.r2 * v.F.r3;
  v.F.r2 = v.F.r2 * math.cos(v.xrot);
  v.F.r3 = v.F.r3 * math.cos(v.xrot);
  v.F.r4 = v.F.r4 * math.cos(v.xrot);
  v.F.r8 = v.F.r8 * math.cos(v.xrot);
  v.F.e0 = math.cos(v.extend_yrot);
  v.F.e4 = math.cos(v.extend_xrot);
  v.F.e5 = -math.sin(v.extend_xrot);
  v.F.e6 = math.sin(v.extend_yrot);
  v.F.e1 = v.F.e5 * v.F.e6;
  v.F.e2 = -v.F.e4 * v.F.e6;
  v.F.e7 = -v.F.e5 * v.F.e0;
  v.F.e8 = v.F.e4 * v.F.e0;
  v.F.p0 = v.F.r0 * v.F.e0 + v.F.r2 * v.F.e6;
  v.F.p1 = v.F.r0 * v.F.e1 + v.F.r1 * v.F.e4 + v.F.r2 * v.F.e7;
  v.F.p2 = v.F.r0 * v.F.e2 + v.F.r1 * v.F.e5 + v.F.r2 * v.F.e8;
  v.F.p3 = v.F.r3 * v.F.e0 + v.F.r5 * v.F.e6;
  v.F.p4 = v.F.r3 * v.F.e1 + v.F.r4 * v.F.e4 + v.F.r5 * v.F.e7;
  v.F.p5 = v.F.r3 * v.F.e2 + v.F.r4 * v.F.e5 + v.F.r5 * v.F.e8;
  v.F.p6 = v.F.r6 * v.F.e0 + v.F.r8 * v.F.e6;
  v.F.p7 = v.F.r6 * v.F.e1 + v.F.r7 * v.F.e4 + v.F.r8 * v.F.e7;
  v.F.p8 = v.F.r6 * v.F.e2 + v.F.r7 * v.F.e5 + v.F.r8 * v.F.e8;
" controller.animation.fox.move

/playanimation @e[tag=fmbe] animation.creeper.swelling _ 0 "
  v.swelling_scale2 = v.extend_scale * (v.swelling_scale1 = (v.F.s = math.sqrt(32 / 7 * v.scale)));
" f2

/playanimation @e[tag=fmbe] animation.ender_dragon.neck_head_movement _ 0 "
  v.head_position_x = -16 / v.F.s * ((v.xpos - 1) * v.F.p1 + (v.ypos - 1 / 128) * v.F.p4 + v.zpos * v.F.p7 + (v.xbasepos * v.F.e1 + (v.ybasepos + 10 / 7) * v.extend_scale * v.F.e4 + (v.zbasepos - 16 / 7) * v.F.e7) * v.scale);
  v.head_position_y = 16 / v.F.s * (((v.xpos - 1) * v.F.p2 + (v.ypos - 1 / 128) * v.F.p5 + v.zpos * v.F.p8) / v.extend_scale + (v.xbasepos * v.F.e2 + (v.ybasepos + 10 / 7) * v.extend_scale * v.F.e5 + (v.zbasepos - 16 / 7) * v.F.e8) * v.scale);
  v.head_position_z = 16 / v.F.s * ((v.xpos - 1) * v.F.p0 + (v.ypos - 1 / 128) * v.F.p3 + v.zpos * v.F.p6 + (v.xbasepos * v.F.e0 + (v.zbasepos - 16 / 7) * v.F.e6) * v.scale);
  v.head_rotation_x = v.F.e6 ? math.atan2(0, -v.F.e6) : math.atan2(-v.F.e8, v.F.e5);
  v.head_rotation_y = math.asin(-v.F.e0);
  v.head_rotation_z = v.F.e6 ? math.atan2(-v.F.e2, -v.F.e1) : 0;
" f3

/playanimation @e[tag=fmbe] animation.warden.move _ 0 "
  v.body_x_rot = v.F.p5 || v.F.p3 ? math.atan2(v.F.p5, -v.F.p3) : math.atan2(-v.F.p0, -v.F.p2);
  v.body_z_rot = v.F.p5 || v.F.p3 ? math.atan2(-v.F.p1, v.F.p7) : 0;
" f4

/playanimation @e[tag=fmbe] animation.player.attack.rotations _ 0 "
  v.attack_body_rot_y = math.asin(-v.F.p4);
" f5
```

## 1. 入力変数
| 変数 | 記号 |
|---|---|
| `v.xpos` `v.ypos` `v.zpos` | $p$ [block] |
| `v.xrot` `v.yrot` `v.zrot` | $r_x,r_y,r_z$ |
| `v.scale` | $s$ |
| `v.extend_scale` | $e_s$ |
| `v.extend_xrot` `v.extend_yrot` | $e_x,e_y$（既定 $-90, 0$） |
| `v.xbasepos` `v.ybasepos` `v.zbasepos` | $b$ [block] |

## 2. 一般式に入る値
| ボーン | 入る値 |
|---|---|
| root | `player.sleeping` のみ |
| body | rot = (`body_x_rot`, `attack_body_rot_y`, `body_z_rot`)、scale = $(\sigma, e_s\sigma, \sigma)$、$\sigma=\sqrt{32s/7}$ |
| head | rot・pos = `ender_dragon` の値（絶対値）、scale = $(\sigma, e_s\sigma, \sigma)$ |

bodyの回転には、行列 $P = (\text{回転})\cdot(\text{extend 回転})$ をEuler角に分解した値が入る。headの回転には、extend方向のEuler角が入る。

## 3. 変換行列
$$
\boxed{x = T(p)\; Q\; S(s)\; \Sigma_n(e_s)\; \Sigma_{e_y}(e_s)\; T(b)\; x_0}
$$

$$
Q = R_y(-r_y)\,R_x(r_x)\,R_z(-r_z),\qquad
n = \begin{bmatrix}-\sin e_y\cos e_x\\ -\sin e_x\\ \cos e_y\cos e_x\end{bmatrix}
= R_y(-e_y)R_x(e_x)\,e_z
$$

- 作るときに目標にした変換（**設計式**）

  $$T(p)\,Q\,S(s)\,E\,\mathrm{diag}(1,1,e_s)\,E^{\mathsf T}\,\mathrm{diag}(1,e_s,1)\,T(b),\qquad E=R_y(-e_y)R_x(e_x)$$

  と、誤差 $10^{-14}$ で一致した（$\psi$ も任意）。$E\,\mathrm{diag}(1,1,e_s)\,E^{\mathsf T}=\Sigma_n(e_s)$ なので、上の式と同じもの
- 変形の中心はキツネの足元 $x_0=-b$
- **「剪断」の正体**：伸縮が2段かかる
  1. アイテムのローカル $y$ 方向に $e_s$ 倍（bodyのscaleから）
  2. 方向 $n$ に $e_s$ 倍（headを $n$ に向けてからのscale）

  $n$ と $y$ が一致しないとき、$\Sigma_n\Sigma_y$ は対称行列にならないので剪断を含む（立方体が平行六面体になる）。既定の $n=e_y$ では単に $y$ 方向に $e_s^2$ 倍。

## 4. Preview 26.10.24への対応（未調整）
- headの $y$ 基準値が `v.ybasepos + 10 / 7`（$\tfrac{10}7\cdot\tfrac{16}{32/7}=5$）で、旧バージョンのまま
- 新バージョンでは、ブロックがローカル $y$ に $\tfrac3{35}s\approx0.086\,s$ block（約 $1.4\,s$ px）高く表示される（[formula.md](formula.md) 4.1）
- 直し方：
  - `10/7` を `47/35`（$=4.7\cdot\tfrac27$）にする
  - または `v.ybasepos` に $-3/35$ を足す
  - どちらもextendの有無によらず、設計式と誤差 $10^{-14}$ で一致することを確認した（シミュレータ上。ゲーム内は未確認）
