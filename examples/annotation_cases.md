# donk 录像标注案例

每例都列出比赛情境、动作证据和数据行位置。录像链接跳到整秒，小数秒用于在播放器中逐帧复核。病例与对照的比较先检查两个窗口是否各自满足身份、机位和时间范围。动作标签描述采样画面中的头部或嘴部变化。

| 标注值 | 记录条件 |
|---|---|
| `true` | 前后可判读，出现明显张口状态、嘴角或头部姿态变化 |
| `false` | 前后可判读，两帧未见明显变化 |
| `null` | 身份、机位、脸部细节或事件时间不满足本批口径。保留复核状态及原因 |

## 1. 同地图、同半场的完整对照

2026 ESL Pro League Season 24，Spirit 对 Aurora，Anubis。两个回合开始时 Spirit 都落后。在第 18 回合，HUD 从 donk 尚存活的 73 HP 变为 0 HP，击杀栏显示 woxic 击杀 donk，比分从 6:11 变为 6:12。第 14 回合为赢分对照，donk 最后一杀后比分从 4:9 变为 5:9。

| 数据行 | 事件前 / 后，秒 | 前后动作 | 标注 |
|---|---|---|---|
| `deciding_elimination_01_case` | 5469.057 / 5471.093 | 两帧均头朝屏幕，无明显张口 | `valid` · `false` |
| `deciding_elimination_01_matched_control` | 4956.021 / 4958.093 | 两帧均头朝屏幕，无明显张口 | `valid` · `false` |

[失分前帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=5469s) · [失分后帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=5471s) · [赢分前帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4956s) · [赢分后帧](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4958s) · [数据行](../experiments/matched_followup_2026-12-08/reviews.jsonl)

## 2. 逐帧定位，阵亡后小窗很快切走

2024 Copenhagen Major，Spirit 对 FaZe，Mirage 第 8 回合。1148.140 秒仍存活，1148.540 秒已显示 broky 击杀 donk，Spirit 从 3:4 到 3:5。最终取 1148.020 秒与 1149.007 秒。两帧均可读到同一 donk 小窗，之后才淡出。因此 `deciding_elimination_06_case` 标为 `valid`、`action_change = false`。 [从事件前回看](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1148s) · [数据行](../experiments/matched_followup_2026-12-08/reviews.jsonl)

## 3. 可见动作变化，回合前落后

2024 BLAST Premier Fall Groups，Spirit 对 HEROIC，Vertigo 第 20 回合。Spirit 8:11 落后，donk 击杀 sjuush 并赢分。同一具名小窗的 6037 秒和 6039 秒显示结算后下巴较前帧抬高。先导标注字段 `face_action_change_label` 的原始值为 `chin_raises_between_samples`。该先导样本使用秒级界点，判读口径见先导记录。按 `map_uid = 2373779_de_vertigo` 和 `real_round = 20` 查找。 [前帧](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6037s) · [后帧](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6039s) · [先导标注行](../data/face_round_labels.jsonl)

## 4. 结算可确认，选手机位缺失

Spirit 对 MOUZ，Dust2 第 18 回合。Spirit 7:10 落后，donk 击杀 PR，比分变为 8:10。6146.239 秒及 6147.246 秒拍到的是 PR。6147.446 秒才切到 donk。因缺 donk 的结算前帧，对照行 `recovered_control_02_matched_control` 的状态为 `camera_missing`，动作值留为 `null`。 [从事件前回看](https://www.youtube.com/watch?v=5XRoifLuVvQ&t=6146s) · [补采数据行](../experiments/matched_followup_2026-12-08/control_extension/reviews.jsonl)

## 5. 已有失分病例与新增赢分对照

2026 PGL Astana，Spirit 对 The Huns，Dust2。复用第 8 回合 869.051 / 870.115 秒的病例，Spirit 从 3:4 变为 3:5。补采第 9 回合的 972.050 / 973.049 秒，donk 完成最后一杀，Spirit 从 3:5 变为 4:5。两窗口的前后均使用当回合内同一具名小窗，动作值均为 `false`。`recovered_control_01_case` 用 `reused_window_id` 回连 `round_loss_12_case`，因此复用病例只计作一个独立窗口。 [病例](https://www.youtube.com/watch?v=BndocpduWU0&t=869s) · [新增对照](https://www.youtube.com/watch?v=BndocpduWU0&t=972s) · [补采数据行](../experiments/matched_followup_2026-12-08/control_extension/reviews.jsonl)
