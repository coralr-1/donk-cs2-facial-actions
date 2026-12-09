# 独立转播核验与同半场对照补采

2026 年 12 月 9 日，新增对 ShindeN 的一组同半场存活输赢对照。原来三个待配对回合的六个相反结果候选均在其他发布渠道重新核对，取得的版本沿用原导播，所以三个待配对回合仍在候选库。

## Complexity、Virtus.pro 和 Falcons 的待配对核验

| 待配对回合 | 相反结果候选 | 核验结果 |
| --- | --- | --- |
| Complexity Nuke R8 输分 | R3、R7 | BLAST 站内重播在同一比分更新处仍分别显示 floppy、magixx。时间为 10464.033–10464.267 秒及 10926.633–10926.867 秒。 |
| Virtus.pro Ancient R8 赢分 | R2、R3、R10 | 俄语伴看沿用原导播。R2 从 1:0 到 1:1 时仍为 sh1ro，比分更新后才切到 donk。R3 和 R10 在比分更新处无可用小窗。 |
| Falcons Nuke R16 输分 | R20 | Maincast 乌语版本在 11:8 到 12:8 的结算附近沿用原切镜。旧比分时为 sh1ro，新比分时没有可用 donk 小窗。 |

逐候选的来源、比分、取样时间和审计图哈希载于 [来源核验索引](priority_source_review.jsonl)。未解码的合集和俄语归档线索单列。此前三个待配对回合的真人截图索引保留在[上一轮](../blind_round_end_survivor_batch_2026-12-09/README.md)。

[BLAST 站内重播](https://blast.tv/cs/tournaments/blast-premier-fall-groups-2024/match/ee14888b/spirit-complexity) · [Virtus.pro 俄语伴看](https://rutube.ru/video/54be5a38e0632e79e715a387e34234c9/) · [Falcons 乌语转播](https://www.youtube.com/watch?v=mah8oJsKAwM&t=2718s)

## 新增同半场配对

在九场系列赛的 39 个候选地图回合取得 41 个导航或复核窗口，逐窗口进度载于 [筛查索引](screening.jsonl)。ShindeN Nuke R2 和 R4 通过纳入标准，均为上半场 CT 方，donk 均存活到结算。

| 回合 | Demo 结果 | 从 Spirit 视角的比分 | 结算夹定时间 | 头部和口部端点 |
| --- | --- | --- | --- | --- |
| R2 | 赢，2 杀 0 死 | 1:0 → 2:0 | 3678.941–3679.025 秒 | 两部位均无明显变化 |
| R4 | 输，1 杀 0 死 | 3:0 → 3:1 | 3930.284–3930.368 秒 | 两部位均无明显变化 |

每回合结算前后各 5 张连续采样帧，约每 0.084 秒一张。共 20 张原截图、20 张遮挡图，以及四个比分边界的核对图。裁脸图遮住比分、击杀栏和选手名，按随机 A/B 顺序逐张记录头部朝向与口部状态。单一评阅者先定位原转播，因此接触过部分赛况。

[R2 官方转播](https://www.youtube.com/watch?v=fNmUYlD8L9E&t=3678s) · [R4 官方转播](https://www.youtube.com/watch?v=fNmUYlD8L9E&t=3929s)

## Demo 复算

完整同半场存活对照现有 5 组 10 个回合。综合变化为赢分 1/5（20.0%，95% CI 0.0%–60.0%），输分 0/5（0.0%，Bootstrap 区间退化为 0.0%–0.0%）。两组均未观察到明显头部变化，赢分的一个变化来自口部。零事件样本的 Bootstrap 区间只显示重抽样的结果，实际发生率仍有不确定性。

与原盲标结果去重合并后，扩展分析共有 43 场系列赛、89 个地图回合。比例的分母为各结果下能评估对应部位的回合数。区间按系列赛进行 20,000 次百分位 Bootstrap。

| 89 回合扩展 | 赢分变化率（95% CI） | 输分变化率（95% CI） |
| --- | --- | --- |
| 综合 | 4/47，8.5%（1.9%–17.4%） | 3/30，10.0%（0.0%–22.2%） |
| 头部 | 0/52，0.0%（0.0%–0.0%） | 3/37，8.1%（0.0%–18.2%） |
| 口部 | 4/47，8.5%（1.9%–17.4%） | 2/30，6.7%（0.0%–16.7%） |

综合变化的输分减赢分为 +1.5 个百分点（95% CI −12.4 至 +16.8）。加入两组跨半场备选的 93 回合分析中，赢分 4/48（8.3%，1.9%–17.0%），输分 4/32（12.5%，2.8%–25.8%），差值 +4.2 个百分点（−10.2 至 +20.0）。两个扩展区间均跨过 0。

## 数据与复算入口

- [逐帧头部和口部标注](frame_reviews.jsonl)、[回合端点标注](endpoint_reviews.jsonl)与[版本哈希](review_freeze.json)
- [原始时间、阶段和截图哈希](sequence_key.jsonl)及[采集规则](protocol.md)
- [新增地图的 Demo 衍生行](demo_supplement.jsonl)、[Demo 来源](demo_provenance.json)及[合并表](joined_rounds.jsonl)
- [完整结果 JSON](results.json)与[复算脚本](../../scripts/analyze_survivor_batch.py)

原始截图、遮挡图和来源核验图分别保存在本地项目的 `stills/`、`masked_frames/`、`masked_sheets/`、`settlement_evidence/`、`source_review_stills/`。公开版提供逐帧标签和可供回看核验的索引。

```bash
uv run --with pyarrow --with numpy python scripts/analyze_survivor_batch.py \
  experiments/blind_round_end_independent_controls_2026-12-09 \
  experiments/blind_round_end_2026-12-09 \
  experiments/blind_round_end_sequences_2026-12-09 \
  experiments/blind_round_end_extension_2026-12-09 \
  experiments/blind_round_end_same_half_2026-12-09 data/rounds_analysis.parquet
```
