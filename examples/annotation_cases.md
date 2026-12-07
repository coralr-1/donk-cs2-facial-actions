# donk 面部动作标注案例

![donk 实拍面部动作手工标注，三幅照片标出嘴部开合及下颌遮挡](images/donk-real-still-annotations.png)

## 实拍图片标注

青色 A 框标出嘴部。黄色 B 框标出手遮住下颌边缘的区域。三张图分别记录采样当下可见的动作和遮挡。单帧无法判读前后变化，`action_change` 留空，三张图均列在教学示例中。

| 图 | 场景 | 手工标注 | 原图 |
|---|---|---|---|
| 01 | BetBoom Dacha Dubai 2023 领奖 | 双唇分开，可见牙齿 | [原始图文件](images/donk-mvp-source.png) |
| 02 | 同赛事现场视频 | 双唇闭合，未见牙齿 | [原始图文件](images/donk-dacha-source.png) |
| 03 | 2025 年 1 月 19 日 Team Spirit 媒体日 | 双唇闭合，嘴部可判读，下颌边缘部分遮挡 | [原始图文件](images/donk-media-day-source.jpg) |

[标注 JSON](real_still_annotations.json)记录原图像素坐标、区域标签、来源和许可。图 01、02 来源于 Aunkere 的赛事现场视频，原图以 CC BY 3.0 授权。 [图 01 来源](https://commons.wikimedia.org/wiki/File:Donk_MVP_BetBoom_Dacha_Dubai_2023_(cropped).png) · [图 02 来源](https://commons.wikimedia.org/wiki/File:Donkdacha.png) · [原视频](https://www.youtube.com/watch?v=vLqzWyTVC9s) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

图 03 由 TS.BigFARGO 拍摄，原图以 CC BY-SA 4.0 授权。合图使用显示裁切与缩放，并添加标注框和文字，以 CC BY-SA 4.0 发布。 [图 03 来源](https://commons.wikimedia.org/wiki/File:Team_spirit_19.01.202531303_%D0%BA%D0%BE%D0%BF%D0%B8%D1%8F_(cropped).jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

## 比赛回合前后标注

赛中用同一位选手在同一机位的前后画面判读变化。以 G2 Mirage 第 21 回合为例，donk 的头从侧向转回较正位置，记录为 `action_change = true`。赛事截图的公开再发布授权尚未核实，可在官方转播查看实际画面。 [结算前约 6188 秒](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6188s) · [结算后约 6190 秒](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6190s)

下方各例的顶部示意图根据标注表绘制，展示结算前后时间、比分、镜头或动作证据及记录值。录像链接跳到整秒，小数秒用于在播放器中逐帧复核。病例与对照的比较先检查两个窗口是否各自满足身份、机位和时间范围。动作标签描述采样画面中的头部或嘴部变化。

| 标注值 | 记录条件 |
|---|---|
| `true` | 前后可判读，出现明显张口状态、嘴角或头部姿态变化 |
| `false` | 前后可判读，两帧未见明显变化 |
| `null` | 身份、机位、脸部细节或事件时间不满足本批口径。保留复核状态及原因 |

## 1. 双侧存活，失分窗口观察到头部变化

![G2 Mirage 下半场存活输赢对照，R21 有头部变化，R20 未见明显变化](images/survivor-g2.png)

ESL Pro League Season 22，Spirit 对 G2，Mirage 第 21 回合。Spirit 从 12:8 到 12:9，donk 在爆包前后均为 100 HP。6188.135 秒的具名小窗显示头转向一侧，6190.429 秒头转回较正位置，标为 `action_change = true`。头部转向在结算前已开始，donk 在结算前数秒连杀。第 20 回合在同半场，他最后一杀赢分，两帧未见明显变化，标为 `false`。按 `same_half_survivor_06_case` 和 `same_half_survivor_06_matched_control` 查看。 [失分前帧](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6188s) · [失分后帧](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6190s) · [赢分前帧](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6044s) · [赢分后帧](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6046s) · [标注数据](../experiments/same_half_survivor_2026-12-08/reviews.jsonl)

## 2. 双侧存活，两个落后回合的对照

![MOUZ Ancient 上半场落后时的 R7 失分与 R12 赢分，两侧均未见明显变化](images/survivor-mouz.png)

ESL Pro League Season 21，Spirit 对 MOUZ，Ancient。第 7 回合倒计时耗尽，Spirit 从 1:5 到 1:6，donk 58 HP。回合结算后转播显示新的回合间倒计时，以比分跳变确认前后。第 12 回合 sh1ro 最后一杀赢分，Spirit 从 3:8 到 4:8，donk 53 HP。两个窗口各自前后都有连续具名小窗，动作值均为 `false`。按 `same_half_survivor_03_case` 和 `same_half_survivor_03_matched_control` 查看。 [失分前帧](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=8605s) · [失分后帧](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=8606s) · [赢分前帧](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=9194s) · [赢分后帧附近](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=9195s) · [标注数据](../experiments/same_half_survivor_2026-12-08/reviews.jsonl)

## 3. 同地图、同半场的完整对照

![Aurora Anubis 前后小窗与同半场匹配](images/aurora-matched.png)

2026 ESL Pro League Season 24，Spirit 对 Aurora，Anubis。两个回合开始时 Spirit 都落后。在第 18 回合，HUD 从 donk 尚存活的 73 HP 变为 0 HP，击杀栏显示 woxic 击杀 donk，比分从 6:11 变为 6:12。第 14 回合为赢分对照，donk 最后一杀后比分从 4:9 变为 5:9。

| 数据行 | 事件前 / 后，秒 | 前后动作 | 标注 |
|---|---|---|---|
| `deciding_elimination_01_case` | 5469.057 / 5471.093 | 两帧均头朝屏幕，无明显张口 | `valid` · `false` |
| `deciding_elimination_01_matched_control` | 4956.021 / 4958.093 | 两帧均头朝屏幕，无明显张口 | `valid` · `false` |

[失分前帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=5469s) · [失分后帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=5471s) · [赢分前帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4956s) · [赢分后帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4958s) · [数据行](../experiments/matched_followup_2026-12-08/reviews.jsonl)

## 4. 逐帧定位，阵亡后小窗很快切走

![FaZe Mirage 的逐帧对齐时间和切镜位置](images/faze-frame-step.png)

2024 Copenhagen Major，Spirit 对 FaZe，Mirage 第 8 回合。1148.140 秒仍存活，1148.540 秒已显示 broky 击杀 donk，Spirit 从 3:4 到 3:5。最终取 1148.020 秒与 1149.007 秒。两帧均可读到同一 donk 小窗，之后才淡出。因此 `deciding_elimination_06_case` 标为 `valid`、`action_change = false`。 [从事件前回看](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1148s) · [数据行](../experiments/matched_followup_2026-12-08/reviews.jsonl)

## 5. 可见动作变化，回合前落后

![HEROIC Vertigo 下巴抬高的先导标注](images/heroic-visible-change.png)

2024 BLAST Premier Fall Groups，Spirit 对 HEROIC，Vertigo 第 20 回合。Spirit 8:11 落后，donk 击杀 sjuush 并赢分。同一具名小窗的 6037 秒和 6039 秒显示结算后下巴较前帧抬高。先导标注字段 `face_action_change_label` 的原始值为 `chin_raises_between_samples`。该先导样本使用秒级界点，判读口径见先导记录。按 `map_uid = 2373779_de_vertigo` 和 `real_round = 20` 查找。 [前帧](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6037s) · [后帧](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6039s) · [先导标注行](../data/face_round_labels.jsonl)

## 6. 结算可确认，选手机位缺失

![MOUZ Dust2 结算前后因选手机位缺失而记为空](images/mouz-camera-missing.png)

Spirit 对 MOUZ，Dust2 第 18 回合。Spirit 7:10 落后，donk 击杀 PR，比分变为 8:10。6146.239 秒及 6147.246 秒拍到的是 PR。6147.446 秒才切到 donk。因缺 donk 的结算前帧，对照行 `recovered_control_02_matched_control` 的状态为 `camera_missing`，动作值留为 `null`。 [从事件前回看](https://www.youtube.com/watch?v=5XRoifLuVvQ&t=6146s) · [补采数据行](../experiments/matched_followup_2026-12-08/control_extension/reviews.jsonl)

## 7. 已有失分病例与新增赢分对照

![The Huns Dust2 旧失分病例与新增同半场赢分对照](images/huns-linked-control.png)

2026 PGL Astana，Spirit 对 The Huns，Dust2。复用第 8 回合 869.051 / 870.115 秒的病例，Spirit 从 3:4 变为 3:5。补采第 9 回合的 972.050 / 973.049 秒，donk 完成最后一杀，Spirit 从 3:5 变为 4:5。两窗口的前后均使用当回合内同一具名小窗，动作值均为 `false`。`recovered_control_01_case` 用 `reused_window_id` 回连 `round_loss_12_case`，因此复用病例只计作一个独立窗口。 [病例](https://www.youtube.com/watch?v=BndocpduWU0&t=869s) · [新增对照](https://www.youtube.com/watch?v=BndocpduWU0&t=972s) · [补采数据行](../experiments/matched_followup_2026-12-08/control_extension/reviews.jsonl)
