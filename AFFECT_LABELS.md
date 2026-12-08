# donk 逐图情绪表现标注

版本 `observable_expression_v1` 覆盖全部 10,258 张入库截图。按 `image_id` 连接原逐图索引和分回合序列。 [逐图情绪表现 JSONL](examples/frame_affect_annotations.jsonl) · [覆盖统计](examples/affect_coverage.json) · [在线筛选](https://coralr-1.github.io/donk-cs2-facial-actions/)

| 标签代码 | 画面含义 | 截图数 |
|---|---|---:|
| `positive_smile` | 目视确认微笑或笑容 | 41 |
| `negative_frown` | 目视确认有眉间收拢与眉头下压的皱眉样线索 | 0 |
| `reaction_direction_unclear` | 可见张口、抬手等明显动作，情绪方向不明 | 758 |
| `no_clear_emotional_cue` | 当前画面未见明显情绪线索 | 5,070 |
| `unclear_cue` | 留有部分细节，判定线索不足 | 3,961 |
| `image_unassessable` | 模糊、角度、遮挡或检测缺失限制判读 | 428 |

`affect_evidence` 保存判定依据。`affect_method=visual_review` 有 **543 张**，涵盖候选及抽查帧。`affect_method=landmarks_and_existing_action_labels` 有 **9,715 张**，逐图重新测量脸部点位后结合既有动作记录分类。比分、输赢和是否落后不参与评定。正向或负向线索需目视确认。`self_reported_mood` 全部为空。

41 张笑容帧来自 9 个地图回合，包含结算后的特写、团队镜头和具名对战小窗。连续帧来自同一回合和镜头，分析时按回合组织。画面线索与选手的主观体验需分别测量。 [面部运动与情绪推断综述](https://doi.org/10.1177/1529100619832930)

- NAVI Mirage 第 11 回合结算后，1367.203 秒可见嘴角上扬和露齿笑容。 [看原转播](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1367s)
- FURIA Mirage 第 9 回合结算后，1173.456 秒可见张口、抬手，情绪方向不明。 [看原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1173s)
