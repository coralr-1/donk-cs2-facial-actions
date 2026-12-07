# 同半场存活结算的输赢对照

2026-12-08 · 公开转播、单选手、单评阅者

本轮新增核看 **29 个不同的回合结算窗口**。其中 28 个来自提前锁定的 14 组同地图、同半场、同攻守且 donk 存活至结算的输赢对照。另有 1 个用于给此前可判读的输回合补同层对照，单独记录。

## 覆盖与配对结果

| 主队列 | 核看 | 前后可判读 | 镜头缺失 |
|---|---:|---:|---:|
| 失分病例 | 14 | 3 | 11 |
| 赢分对照 | 14 | 3 | 11 |
| 合计 | 28 | 6 | 22 |

主队列有 19 个第 16 回合及以后窗口、10 个回合前落后窗口、14 个最终失分窗口，对应可判读数分别为 4、2、3。条件可以重叠。两侧都能判读的匹配组有 **2 组**，占 14 组的 14.3%。

| 比较 | 失分病例 | 赢分对照 | 结果 |
|---|---|---|---|
| G2 · Mirage · 下半场 | R21，Spirit 12:8 → 12:9，炸弹爆炸 | R20，Spirit 11:8 → 12:8，最后一杀 | 失分窗口可见头部从侧向转回，赢分窗口未见明显动作变化 |
| MOUZ · Ancient · 上半场 | R7，Spirit 1:5 → 1:6，计时耗尽 | R12，Spirit 3:8 → 4:8，队友最后一杀 | 两窗口均未见明显动作变化 |

补充对照来自 FaZe Mirage。此前 R18 的存活失分画面已可判读，新增复核同半场 R13 赢分，结算前后均为 sh1ro 小窗，未形成完整配对。该批次引用旧病例，因此累计只增加 1 个独立窗口。

## 可解释范围

G2 的失分窗口中，donk 在爆包前数秒连杀，头部转向从比分改变前已开始。两帧记录的是观察到的头部姿态差异。结算、先前交火、回合阶段和比分在这些样本中可能同窗或相关。MOUZ 两个窗口的回合前均落后，G2 两个窗口均领先。当前只有两组完整对照、一组不一致配对，且两组的输赢结算原因不同。按方案保留描述结果，未运行显著性检验。当前资料无法给胜负、回合阶段、落后或连败指标排序。

[标注案例与示意图](../../examples/annotation_cases.md)列出对应的前后时间、标注值与录像链接。动作编码只对应采样帧，可见动作与选手的自评状态需独立测量。

## 数据与复算

- [主队列协议](protocol.md) · [冻结队列](review_schedule.parquet) · [人工标注](reviews.jsonl) · [合并分析表](reviewed_windows.parquet) · [统计结果](results.json)
- [补充对照协议](control_extension/protocol.md) · [冻结队列](control_extension/review_schedule.parquet) · [人工标注](control_extension/reviews.jsonl) · [合并分析表](control_extension/reviewed_windows.parquet) · [统计结果](control_extension/results.json)

在项目根目录运行以下命令。

```bash
python scripts/analyze_matched_review.py --directory experiments/same_half_survivor_2026-12-08
python scripts/analyze_matched_review.py --directory experiments/same_half_survivor_2026-12-08/control_extension
```
