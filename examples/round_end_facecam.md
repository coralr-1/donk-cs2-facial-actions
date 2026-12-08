# 真人小窗与回合结算标注 · Round-end facecam annotations

本批新增 112 张 donk 转播真人截图的逐图标注，含 57 张结算前与 55 张结算后。21 个回合两侧均有截图。公开数据含赛事录像链接、播放器时间、回合编号、脸框坐标、回合结果及可见动作。

[逐帧索引 · JSONL](round_end_facecam.jsonl) · [覆盖统计](round_end_facecam_coverage.json)

| 比赛与回合 | 结算前 | 结算后 |
|---|---|---|
| IEM Katowice 2025，Spirit–NAVI，Mirage R11 | 1361.122 秒，Spirit 4:6，具名小窗，未见明显张口。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1361s) | 1367.203 秒，Spirit 5:6，真人特写，张口、露齿、嘴角上扬。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1367s) |
| BLAST Fall Groups 2024，Spirit–HEROIC，Vertigo R20 | 6037.031 秒，具名小窗，未见明显张口。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6037s) | 6039.241 秒，同小窗，下巴抬高，口部无法判读。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6039s) |
| PGL Astana 2026，Spirit–The Huns，Dust2 R9 | 972.327 秒，正在交火，头朝画面右侧，口部无法判读。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=972s) | 975.313 秒，Spirit 回合胜利提示，小窗里可见抬手，口部无法判读。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=975s) |

`before_round_end` and `after_round_end` refer to the end of the indexed round. `camera_context` distinguishes the gameplay playercam from a close-up shown immediately after the round. `mouth_signal` may be `open`, `no_obvious_opening`, or `unclear`. Where both sides establish a time bracket, the index includes the last reviewed time before and the first reviewed time after the round end. `seconds_from_end` is relative to an estimate within that bracket. A null value indicates insufficient timing evidence. The dataset records visible actions and retains uncertain observations.

The collection target is 10,000 images. This release adds 112 unique frames to 152 previously verified in-play images. Images remain in the local research archive.
