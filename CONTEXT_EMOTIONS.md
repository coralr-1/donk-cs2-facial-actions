# 逐图情境情绪推断

10,258 张赛事转播截图各有一个情境推断标签。逐图保留既有可见面部线索、推断依据、支持度、同回合前后击杀和赛况。支持度表示可见线索与赛况的一致程度。当前数据暂无选手情绪自评。

[在线筛选](https://coralr-1.github.io/donk-cs2-facial-actions/) · [逐图推断 JSONL](examples/contextual_emotions.jsonl) · [覆盖和输入校验](examples/contextual_emotion_coverage.json) · [独立面部线索](AFFECT_LABELS.md)

| 推断 | 张数 | 判定依据 |
|---|---:|---|
| 激动 | 44 | 笑容伴张口和露齿或抬手，或张口伴抬手，且与此前个人击杀或已知赢分相符 |
| 愉快 | 3 | 有可见笑容 |
| 松了一口气 | 9 | 赢分后可见笑容，回合内曾落后至少两名存活队员，低把握 |
| 紧张 | 62 | 存活时面临人数或比分压力，且有可见口部动作，低把握 |
| 专注 | 4,268 | 存活且在具名对战小窗内，无明显表情变化线索，低把握 |
| 平静 | 610 | 结算后无明显表情变化线索，低把握 |
| 受挫 | 0 | 阵亡或输分后可见明确皱眉或遮额 |
| 强烈挫败（疑似心态崩溃） | 6 | 连续出现遮额或遮眼，同时有个人阵亡、失分，以及此前连败或面对对方图点 |
| 证据不足 | 5,256 | 线索有限或存在多种解释 |

“疑似心态崩溃”是待复核的强烈反应筛查。要求同一连续镜头至少三张目视确认的遮额或遮眼，相邻观察不超过 0.45 秒，首末帧至少相差 0.55 秒。6 张来自同一片段。录像可用于复核动作和赛况，主观感受与心理支持需求仍未经评估。

## 时间对齐

用同源转播的人工事件锚点或结算 HUD 区间和 Demo 的 64 Hz tick 估算击杀相对截图的时间。先后关系仅在整个误差区间位于截图之前或之后时给定。展示与截图前后各 5 秒相交的同回合击杀。只有全部位于 5 秒窗内且先后关系明确的事件参与规则。截图后的事件仅用于识别临近交火，后来回合输赢不会用于结算前标签。已有 8,356 张与至少一条附近击杀对齐。赛前比分、存活人数差和此前连败独立保留。214 张无可用逐杀时轴，事件字段留空。 [校准和覆盖](examples/contextual_emotion_coverage.json)

## 实战原转播复核

- **对 G2 · Anubis 第 28 回合**。Spirit 加时从 13:14 变为 13:15，连续第三回合失分。donk 被 malbsMd 击杀后，具名小窗连续可见手遮额或遮眼。6 张截图对应同一片段，属于待复核的强烈挫败反应。 [筛查标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=severe_frustration_candidate) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
- **对 FURIA · Mirage 第 9 回合**。Spirit 在 2:6 落后时，donk 击杀 molodoy 并赢分，随后张口和抬手，HUD 显示 11 HP，标为激动。 [逐图标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=excited&image=2389663_de_mirage_r9_JUQ92xiQsC4_temporal_midpoints_pts_1173p456) · [原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1173s)

## 研究使用

标签以 `image_id` 与下载包中完整的 `frame_annotations.jsonl` 关联。它们由既有逐图观察和可复算规则生成。连帧应按片段或回合处理依赖性。要检验击杀、比分、回合结果与表情变化的关系，使用盲于赛况的面部标签或独立自评作结局，避免把参与标签推断的变量再次作为解释变量。 [Barrett 等，2019](https://pubmed.ncbi.nlm.nih.gov/31313636/) · [Aviezer 等，2012](https://pubmed.ncbi.nlm.nih.gov/23197536/)
