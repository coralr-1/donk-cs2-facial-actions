# 逐图情境情绪推断

10,258 张赛事转播截图各有具体情绪或表现状态标签。逐图保留可见面部线索、推断依据、支持度、同回合前后击杀和赛况。当前数据暂无选手情绪自评。

[在线筛选](https://coralr-1.github.io/donk-cs2-facial-actions/) · [逐图推断 JSONL](examples/contextual_emotions.jsonl) · [5,043 张逐图目视复核](examples/context_visual_reviews.jsonl) · [分类统计和输入校验](examples/contextual_emotion_coverage.json) · [独立面部线索](AFFECT_LABELS.md)

| 情绪分类 | 复核批次 · 原数量 | 复核批次 · 新数量 | 全库 · 新数量 |
|---|---:|---:|---:|
| 专注 | 2,170 | 3,405 | 7,864 |
| 平静 | 18 | 1,168 | 1,798 |
| 紧张 | 1,478 | 233 | 295 |
| 愉快 | 907 | 135 | 138 |
| 受挫 | 377 | 82 | 82 |
| 激动 | 0 | 0 | 46 |
| 松了一口气 | 93 | 20 | 29 |
| 强烈挫败（疑似心态崩溃） | 0 | 0 | 6 |
| 合计 | 5,043 | 5,043 | 10,258 |

## 5,043 张逐图目视复核

上一版 5,043 张仅用赛况推测。这次由 Codex 在 43 组按转播、地图回合、镜头和时间排好的真人裁脸图上逐张查看，复查了部分细微笑容与抬手片段的较大裁脸图和邻帧，再按观察和赛况重算情绪标签。4,926 张有同镜头 1.2 秒内的前帧或后帧，其中 4,509 张两侧都有。117 张缺可用同镜头近邻。每张保留回合前比分、人数劣势、结算前后、击杀记录、原标签、观察代码、相邻截图编号和裁脸哈希。

目视记录分为未见明显变化 3,403 张、张口或口型变化 662 张、头部或视线转向 142 张、抿嘴或唇部收紧 91 张、手或手臂动作 48 张、可见笑容 8 张、画面受限 689 张。每张记录最明确的一项观察。张口或头部转向的情绪方向可不明确。面部或动作线索可判读的 4,354 张按线索重新推断，689 张因遮挡、裁切或画质问题沿用低把握赛况标签。总体有 2,389 张改类，2,654 张保留原类别。

稳态小窗结合对战阶段可推断专注。已结算而无清楚情绪方向时推断平静。结算前面对明确赛况压力且可见抿嘴或口型变化时推断紧张。阵亡后见到手部动作，或阵亡及输分后可见唇部收紧时推断受挫。笑容可支持愉快，曾有人数劣势后赢分且同帧可见笑容时可推断松了一口气。6 张强烈挫败筛查仍来自同一片段，满足持续遮额、个人阵亡、回合告负和连败或对手图点等条件，供复核可见反应。选手的主观情绪和支持需求未经评估。

## 时间对齐

用同源转播的人工事件锚点或结算 HUD 区间和 Demo 的 64 Hz tick 估算击杀相对截图的时间。先后关系仅在整个误差区间位于截图之前或之后时给定。展示与截图前后各 5 秒相交的同回合击杀。只有全部位于 5 秒窗内且先后关系明确的事件参与规则。截图后的事件仅用于识别临近交火，后来回合输赢不会用于结算前标签。已有 8,356 张与至少一条附近击杀对齐。赛前比分、存活人数差和此前连败独立保留。214 张无可用逐杀时轴，事件字段留空。 [校准和覆盖](examples/contextual_emotion_coverage.json)

## 实战原转播复核

- **对 Falcons · Anubis 第 3 回合**。Spirit 2:0 领先，画面显示 donk 的对战小窗。逐帧复核未见明显表情变化，结合对战阶段仍标为专注。 [逐图标注](https://coralr-1.github.io/donk-cs2-facial-actions/?image=2369506-anubis-r03-348)
- **对 FaZe · Nuke 第 4 回合**。donk 击杀 broky 和 ropz 后赢分。真人小窗可见口型变化，笑容证据不足，从愉快改标为平静。 [复核标注](https://coralr-1.github.io/donk-cs2-facial-actions/?image=2369507_de_nuke_r4_bsnsszAV0p4_pts_369p444) · [原转播](https://www.youtube.com/watch?v=bsnsszAV0p4&t=369s)
- **对 Astralis · Dust2 第 1 回合**。donk 被 stavn 击杀后失分，随后具名小窗可见他抬手触额。保留受挫标签并增加动作证据。 [复核标注](https://coralr-1.github.io/donk-cs2-facial-actions/?image=2382233_de_dust2_r1_FXfmhitoqMI_pts_100p584) · [原转播](https://www.youtube.com/watch?v=FXfmhitoqMI&t=100s)
- **对 G2 · Anubis 第 28 回合**。Spirit 加时从 13:14 变为 13:15，连续第三回合失分。donk 被 malbsMd 击杀后，具名小窗连续可见手遮额或遮眼。6 张截图对应同一片段，属于待复核的强烈挫败反应。 [筛查标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=severe_frustration_candidate) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
- **对 FURIA · Mirage 第 9 回合**。Spirit 在 2:6 落后时，donk 击杀 molodoy 并赢分，随后张口和抬手，HUD 显示 11 HP，标为激动。 [逐图标注](https://coralr-1.github.io/donk-cs2-facial-actions/?emotion=excited&image=2389663_de_mirage_r9_JUQ92xiQsC4_temporal_midpoints_pts_1173p456) · [原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1173s)

## 研究使用

标签以 `image_id` 与下载包中完整的 `frame_annotations.jsonl` 关联。它们由既有逐图观察和可复算规则生成。连帧应按片段或回合处理依赖性。要检验击杀、比分、回合结果与表情变化的关系，使用盲于赛况的面部标签或独立自评作结局，避免把参与标签推断的变量再次作为解释变量。 [Barrett 等，2019](https://pubmed.ncbi.nlm.nih.gov/31313636/) · [Aviezer 等，2012](https://pubmed.ncbi.nlm.nih.gov/23197536/)
