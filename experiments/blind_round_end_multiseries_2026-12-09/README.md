# 不同系列赛的同半场存活对照补采

2026 年 12 月 9 日，新增 **2 场、2 组、4 个配对回合、40 张逐帧标注截图**。另采到 **2 场、2 个待配对回合、20 张截图**。每回合结算前后各 5 张，间隔约 0.083 秒。正式配对累计 **7 场 7 组 14 回合**。

## 新增配对

| 系列赛与配对条件 | 回合与比分（Spirit 视角） | 结算界限 | 端点判定 |
| --- | --- | --- | --- |
| BLAST Rivals 香港 2025，Vitality Nuke 下半场 T 方 | R16 输，8:7 → 8:8 | 5803.173–5803.257 秒 | 头部和口部均无明显变化 |
| 同一系列赛、地图与半场 | R22 赢，9:12 → 10:12 | 6696.075–6696.159 秒 | 头部和口部均无明显变化 |
| BLAST Rivals 香港 2026，FURIA Ancient 下半场 CT 方 | R14 输，6:7 → 6:8 | 2002.572–2002.655 秒 | 头部无明显变化，麦克风遮住唇部 |
| 同一系列赛、地图与半场 | R19 赢，9:9 → 10:9 | 2522.019–2522.103 秒 | 头部无明显变化，麦克风遮住唇部 |

四个回合均有实时具名 donk 小窗，Demo 核实均存活至结算。Vitality R22 用交火双方的侧边 donk 真人小窗。该帧的主视角 HUD 同时有静态选手头像，裁脸只取侧窗。FURIA 两回合的口部标为不可判读，头部进入该指标统计。

[Vitality R16](https://www.youtube.com/watch?v=ShaapH9gQZY&t=5802s) · [Vitality R22](https://www.youtube.com/watch?v=ShaapH9gQZY&t=6695s) · [FURIA R14](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2001s) · [FURIA R19](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2521s)

## 候选筛查和待配对

本轮取得 20 场系列赛、53 个候选地图回合的 62 个解码窗口。表中仅记录已看画面的判定。未取得画面或仅取得导航画面的条目也保留在[筛查索引](screening.jsonl)。

| 新增待配对 | 时间与结果 | 同半场赢分候选 |
| --- | --- | --- |
| IEM Cologne 2024 对 G2，Nuke 上半场 T 方 R10 | 1196.535–1196.619 秒，2:7 → 2:8，头部与口部均无明显变化 | R4、R9 结算时切给其他选手或场馆 |
| PGL Singapore Major 2026 对 FUT，Dust2 下半场 CT 方 R14 | 1925.540–1925.624 秒，5:8 后出现 FUT 胜方图形，数字比分稍后显示 5:9，头部和口部均无明显变化 | R16 结算时为 SunPayus，R17 新结果出现前已切至场馆 |

Complexity、Virtus.pro、Falcons 三场在本轮没有新的独立导播链接，沿用[前轮来源核验](../blind_round_end_independent_controls_2026-12-09/priority_source_review.jsonl)。新加坡 Major 的筛选读取了 5 场、12 张地图的公开 Demo 解析。FUT 回合的胜方图形仅用于待配对窗口。

[G2 R10 官方 VOD](https://www.youtube.com/watch?v=fPLZL_aLH4U&t=1195s) · [FUT R14 官方 VOD](https://www.youtube.com/watch?v=6EviZkVqT4Y&t=1924s) · [新加坡 Major Demo 解析目录](https://subtick.gg/pro/events/pgl-major-singapore-2026)

## Demo 复算

完整对照的综合变化为赢分 **1/6（16.7%，95% CI 0.0%–50.0%）**，输分 **0/6（0.0%，Bootstrap 区间退化为 0.0%–0.0%）**。赢分和输分的头部变化均为 0/7。FURIA 两回合因口部遮挡且头部无明确变化，综合指标亦为缺失。零事件组的百分位区间仅反映当前样本的重抽样。

| 93 回合扩展，45 场系列赛 | 赢分变化率（95% CI） | 输分变化率（95% CI） |
| --- | --- | --- |
| 综合 | 4/48，8.3%（1.9%–17.0%） | 3/31，9.7%（0.0%–21.4%） |
| 头部 | 0/54，0.0%（0.0%–0.0%） | 3/39，7.7%（0.0%–17.1%） |
| 口部 | 4/48，8.3%（1.9%–17.0%） | 2/31，6.5%（0.0%–16.2%） |

扩展分析综合变化率的输分减赢分为 **+1.3 个百分点（95% CI −12.1 至 +16.0）**。纳入已核验的两组跨半场备选后为 97 回合、47 场，综合赢分 4/49（8.2%，1.9%–16.7%）、输分 4/33（12.1%，2.8%–25.0%），差值 +4.0 个百分点（−10.0 至 +19.2）。置信区间沿用以系列赛为单位的 20,000 次百分位 Bootstrap。

## 标注与复算

- [逐帧标注](frame_reviews.jsonl)、[回合端点](endpoint_reviews.jsonl)、[截图时标和哈希](sequence_key.jsonl)与[采集规则](protocol.md)
- [补充 Demo 行](demo_supplement.jsonl)、[Demo 来源](demo_provenance.json)、[合并表](joined_rounds.jsonl)与[完整结果](results.json)
- 原截图、裁脸图、标注拼图和记分核验图保存在本地。公开版发布标注、时间索引与可复算数据。

```bash
uv run --with pyarrow --with numpy python scripts/analyze_survivor_batch.py \
  experiments/blind_round_end_multiseries_2026-12-09 \
  experiments/blind_round_end_2026-12-09 \
  experiments/blind_round_end_sequences_2026-12-09 \
  experiments/blind_round_end_extension_2026-12-09 \
  experiments/blind_round_end_same_half_2026-12-09 data/rounds_analysis.parquet \
  --additional-prior experiments/blind_round_end_independent_controls_2026-12-09
```
