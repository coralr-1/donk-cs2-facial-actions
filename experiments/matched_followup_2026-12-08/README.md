# donk 中后段回合结算补采

2026-12-08 · 公开转播、单选手、单评阅者

本轮新增核看 **28 个不同的回合结算窗口**。12 个能判读 donk 的前后动作，均未见明显变化。通过本轮新录像，新增 **3 组完整病例—赢分对照**。主队列贡献 2 组，补齐已可见病例的队列贡献 1 组。

## 固定结算队列

冻结后逐一核看了 12 场系列赛的 26 个窗口。病例、对照同地图、同 Demo 分段、同为落后或同为非落后。半场、比分差、攻守和结算方式在分析表中逐行记录。12 个地图中有一张贡献给两种结算类型。

| 类型 | 失分病例可判读 / 核看 | 赢分对照可判读 / 核看 | 两侧均可判读的组 |
|---|---:|---:|---:|
| donk 被最后一杀带走或完成最后一杀 | 5 / 7 | 4 / 7 | 2 |
| donk 存活至计时结束、爆炸或拆包 | 1 / 6 | 1 / 6 | 0 |
| 合计 | 6 / 13 | 5 / 13 | 2 |

26 个窗口中，10 个发生在第 16 回合及以后，14 个在回合前落后，13 个最终失分。11 个可判读，14 个缺少合格 donk 镜头，1 个远景的面部细节不足。两个预先选定的完整组分别来自 Aurora Anubis 和 FaZe Mirage。Aurora 为同半场对照，FaZe 为跨半场对照，两组都匹配回合前落后。

## 补齐已有病例的对照

为两个原已可判读的失分窗口各加一个同半场、同地图、同为落后的赢分窗口。The Huns Dust2 第 9 回合找到了 donk 完成最后一杀前后的连续小窗，和第 8 回合失分组成完整比较。MOUZ Dust2 第 18 回合结算前仍是 PR 小窗，donk 镜头在结算后才切入。两条原病例都记录了来源窗口编号，独立样本数中只计一次。这批按已有病例的可见性补采，覆盖率与固定队列分别报告。

## 三组完整对照

| 对手与地图 | 失分病例 | 赢分对照 | 判读 |
|---|---|---|---|
| Aurora · Anubis | R18，6:11 → 6:12 | R14，4:9 → 5:9 | 两窗口均未见明显动作变化 |
| FaZe · Mirage | R8，3:4 → 3:5 | R14，5:8 → 6:8 | 两窗口均未见明显动作变化 |
| The Huns · Dust2 | R8，3:4 → 3:5 | R9，3:5 → 4:5 | 两窗口均未见明显动作变化 |

本轮新增数据合计有 11 个第 16 回合及以后窗口、16 个落后窗口和 13 个输回合窗口。条件可重叠。12 个可判读窗口的标签只描述采样画面。和前一批固定方案核对后，本轮 28 个新窗口的 `map_uid + real_round + anchor_tick` 均为新增。补采对照使用的两条病例通过 `reused_window_id` 回连。

当前完整对照均为最后一杀结算，病例与对照同时区别于 donk 的阵亡或击杀。存活结算仍没有完整病例—对照组，且本轮没有不一致匹配组。公开转播的切镜选择、少量样本和单评阅者限制了结果。比分、回合阶段、回合胜负的关联强弱仍无法排序。本轮未做显著性检验。

## 数据与复算

- [主队列协议](protocol.md) · [冻结队列](review_schedule.parquet) · [人工标注](reviews.jsonl) · [合并分析表](reviewed_windows.parquet) · [统计结果](results.json)
- [补齐对照协议](control_extension/protocol.md) · [冻结队列](control_extension/review_schedule.parquet) · [人工标注](control_extension/reviews.jsonl) · [合并分析表](control_extension/reviewed_windows.parquet) · [统计结果](control_extension/results.json)

在项目根目录执行以下命令。

```bash
python scripts/analyze_matched_review.py --directory experiments/matched_followup_2026-12-08
python scripts/analyze_matched_review.py --directory experiments/matched_followup_2026-12-08/control_extension
```
