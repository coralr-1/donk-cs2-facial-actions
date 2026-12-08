# 逐图情境情绪推断

10,258 张赛事转播截图各有具体情绪或表现状态标签。逐图保留可见面部线索、推断依据、支持度、同回合前后击杀和赛况。当前数据暂无选手情绪自评。

[在线筛选](https://coralr-1.github.io/donk-cs2-facial-actions/) · [逐图推断 JSONL](examples/contextual_emotions.jsonl) · [覆盖和输入校验](examples/contextual_emotion_coverage.json) · [独立面部线索](AFFECT_LABELS.md)

| 推断 | 张数 | 判定依据 |
|---|---:|---|
| 激动 | 46 | 张口、笑容或抬手与个人击杀或赢分相符，含近邻辅助 |
| 愉快 | 910 | 可见笑容，或仅按已赢分作很低把握推测 |
| 松了一口气 | 102 | 曾有人数劣势且最终赢分，有无笑容影响支持度 |
| 紧张 | 1,540 | 比分或人数压力，结合可见反应、近邻帧或单独赛况推测 |
| 专注 | 6,629 | 存活小窗且无明显反应，或根据对战阶段推测 |
| 平静 | 648 | 结算后无明显反应，或在个人已阵亡而回合持续时作很低把握推测 |
| 受挫 | 377 | 截图前已阵亡或失分。缺直接面部支持时仅为赛况推测 |
| 强烈挫败（疑似心态崩溃） | 6 | 连续出现遮额或遮眼，同时有个人阵亡、失分，以及此前连败或面对对方图点 |

53 张的面部和情境线索一致，4,949 张为低把握推断，213 张由近邻帧辅助推测，5,043 张仅用赛况作很低把握估计。近邻推测使用同一镜头、同一结算阶段的相邻原始帧，各自相距不超过 0.6 秒，两侧已有标签相同且中间无跳过的候选帧。两侧截图编号可按 `image_id` 查阅。 [筛选仅赛况推测的记录](https://coralr-1.github.io/donk-cs2-facial-actions/?support=context_only)

“疑似心态崩溃”是待复核的强烈反应筛查，要求同一连续镜头至少三张目视确认的遮额或遮眼，相邻观察不超过 0.45 秒，首末帧至少相差 0.55 秒。6 张来自同一片段。录像可用于复核动作和赛况，主观感受与心理支持需求仍未经评估。

## 时间对齐

用同源转播的人工事件锚点或结算 HUD 区间和 Demo 的 64 Hz tick 估算击杀相对截图的时间。先后关系仅在整个误差区间位于截图之前或之后时给定。展示与截图前后各 5 秒相交的同回合击杀。只有全部位于 5 秒窗内且先后关系明确的事件参与规则。截图后的事件仅用于识别临近交火，后来回合输赢不会用于结算前标签。已有 8,356 张与至少一条附近击杀对齐。赛前比分、存活人数差和此前连败独立保留。214 张无可用逐杀时轴，事件字段留空。 [校准和覆盖](examples/contextual_emotion_coverage.json)

## 实战原转播复核

- **对 Falcons · Anubis 第 3 回合**。Spirit 2:0 领先，画面显示 donk 的对战小窗。面部细节不足，以对战阶段作“专注”的很低把握推测。 [逐图标注](https://coralr-1.github.io/donk-cs2-facial-actions/?image=2369506-anubis-r03-348)
- **对 G2 · Anubis 第 28 回合**。Spirit 加时从 13:14 变为 13:15，连续第三回合失分。donk 被 malbsMd 击杀后，具名小窗连续可见手遮额或遮眼。6 张截图对应同一片段，属于待复核的强烈挫败反应。 [筛查标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=severe_frustration_candidate) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
- **对 FURIA · Mirage 第 9 回合**。Spirit 在 2:6 落后时，donk 击杀 molodoy 并赢分，随后张口和抬手，HUD 显示 11 HP，标为激动。 [逐图标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=excited&image=2389663_de_mirage_r9_JUQ92xiQsC4_temporal_midpoints_pts_1173p456) · [原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1173s)

## 研究使用

标签以 `image_id` 与下载包中完整的 `frame_annotations.jsonl` 关联。它们由既有逐图观察和可复算规则生成。连帧应按片段或回合处理依赖性。要检验击杀、比分、回合结果与表情变化的关系，使用盲于赛况的面部标签或独立自评作结局，避免把参与标签推断的变量再次作为解释变量。 [Barrett 等，2019](https://pubmed.ncbi.nlm.nih.gov/31313636/) · [Aviezer 等，2012](https://pubmed.ncbi.nlm.nih.gov/23197536/)
