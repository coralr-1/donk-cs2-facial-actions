# 再补同地图同半场存活对照

## 本轮采集与 G2 重查条件

本轮取得 30 场比赛的 198 个可解码导航或核验窗口，关联 117 个候选地图回合。三场各有 1 个完整的实时真人小窗窗口，共 30 张唯一原图和 30 张遮挡比分、击杀栏及选手名的裁脸图。每回合结算前后各 5 张，间隔约 0.083 秒。三场目前均缺符合相同标准的反向结果回合，新增独立配对为 0。来源索引注明各窗口的判读状态。

| 系列赛与地图 | 已通过的回合 | 数字比分变动（录像秒） | 动作判定 | 同半场另侧 |
|---|---|---:|---|---|
| BLAST Open Spring 2025，Virtus.pro · Ancient | R8 赢分，CT，4:3 → 5:3 | 14028.233–14028.317 | 头朝画面右侧，口部两侧均有小开口。两项未见明确端点变化。 | 存活输分为 R2、R3、R10。R2 结算前为 sh1ro，R3 与 R10 结算处缺 donk 小窗。 |
| BLAST Fall Groups 2024，Complexity · Nuke | R8 输分，T，5:2 → 5:3 | 12908.333–12908.417 | 头朝画面左侧，头部未见明确变化。口部由窄唇缝变为小幅张口。 | 存活赢分为 R3 与 R7，实时结算的小窗分别是 floppy 和 magixx。 |
| BLAST Open Porto 2026，Falcons · Nuke | R16 输分，T，11:4 → 11:5 | 2139.049–2139.133 | 头朝画面左侧，口部保持窄唇缝。两项未见明确端点变化。 | 唯一存活赢分 R20 的实时结算画面为 sh1ro。回放重复该比分变化时出现 donk。 |

[里斯本 R8 原转播](https://www.youtube.com/watch?v=3OvE6t2UIQ0&t=14027s) · [Complexity R8 原转播](https://www.youtube.com/watch?v=gniZFHYROB0&t=12907s) · [波尔图 R16 原转播](https://www.youtube.com/watch?v=mzRUzg6iWQ0&t=2138s) · [波尔图 R20 实时结算](https://www.youtube.com/watch?v=mzRUzg6iWQ0&t=2708s) · [来源筛查](screening.jsonl)

G2 Mirage R24 沿用此前的未配对记录。本轮搜索的新索引仍链接到已看过的英文录像，另一联播线索暂无可核验的独立留档，因而本轮没有重新截取该回合。 [独立来源检索记录](g2_source_search.jsonl) · [R14、R16、R24 上轮核验](../blind_round_end_same_half_2026-12-09/g2_rewatch_audit.jsonl)

## Demo 复算

同半场存活完整对照仍为 4 场、4 组、8 个回合。综合变化为赢分 1/4（25.0%，95% CI 0.0%–75.0%）、输分 0/4（0.0%–0.0%）。样本中仅一次已观测变化，区间来自系列赛重抽样。

三个新窗口已接回 Demo 并核实存活和输赢，单列待配对。保留原 87 回合扩展队列及 91 回合跨半场敏感性队列。本轮重新计算，两份结果与上轮一致。下表区间为系列赛级 20,000 次百分位 Bootstrap，分母为各项可判读的回合。

| 指标 | 赢分（95% CI） | 输分（95% CI） |
|---|---:|---:|
| 87 回合扩展，头部或口部变化 | 4/46，8.7%（2.0%–17.6%） | 3/29，10.3%（0.0%–22.6%） |
| 87 回合扩展，头部变化 | 0/51，0.0%（0.0%–0.0%） | 3/36，8.3%（0.0%–18.4%） |
| 87 回合扩展，口部变化 | 4/46，8.7%（2.0%–17.6%） | 2/29，6.9%（0.0%–17.2%） |

87 回合的综合变化为输分高 1.6 个百分点（95% CI −12.5 至 +17.0 个百分点）。区间跨过零，差异方向仍有较大不确定性。零事件组的经验 Bootstrap 区间在零处退化。画面由一位评阅者核验并标注，核验原转播时接触过赛况。

[逐帧动作](frame_reviews.jsonl) · [端点判定](endpoint_reviews.jsonl) · [逐帧时标和哈希](sequence_key.jsonl) · [Demo 合并表](joined_rounds.jsonl) · [结果](results.json) · [实验方案](protocol.md)

原图、结算上下界截图和遮挡图保存在本地。公开版包含标注、时间、哈希、筛查和复算资料。在仓库根目录运行以下命令。

```bash
uv run --with pyarrow --with numpy python scripts/analyze_survivor_batch.py \
  experiments/blind_round_end_survivor_batch_2026-12-09 \
  experiments/blind_round_end_2026-12-09 \
  experiments/blind_round_end_sequences_2026-12-09 \
  experiments/blind_round_end_extension_2026-12-09 \
  experiments/blind_round_end_same_half_2026-12-09 data/rounds_analysis.parquet
```
