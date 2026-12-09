# donk 赛事转播连续帧补采与 89 回合敏感性分析

本轮取得 24 场比赛、56 个不同地图回合的导航或核验画面，覆盖 70 个时段。保留 3 场、5 个回合的 50 张真人小窗截图，每回合结算前后各 5 张。全部 5 个回合中 donk 存活至结算。逐帧动作与端点标注均使用遮挡了比分、击杀栏和选手名的画面。候选窗口的状态与排除依据按原转播记录。 [转播筛查索引](screening.jsonl)

## 本轮对照

| 比赛 | 输分回合 | 赢分回合 | 配对状态 |
|---|---|---|---|
| StarLadder Budapest Major 2025，MOUZ · Overpass | R8，上半场 T 方，结算后短暂张口 | R13，下半场 CT 方，头部未见明确变化，麦克风遮住唇部 | 同地图，跨半场 |
| BLAST Bounty Fall 2025，The MongolZ · Mirage | R18，下半场 T 方，两部位均未见明显变化 | R29，加时 CT 方，两部位均未见明显变化 | 同地图，跨半场 |
| BLAST Fall Final 2024，G2 · Mirage | R24，下半场 T 方，两部位端点均未见明显变化 | 同半场存活赢分窗口仍缺可用连续小窗 | 待配对 |

三场均为原转播。MOUZ 两个窗口的比分栏被胜者动画覆盖，以旧比分和第一次清楚显示的回合胜者标志夹定时点。其余窗口使用原转播数字比分翻转。所有截图的原始 PTS、裁切坐标及哈希均保存在逐帧索引。 [MOUZ R8 原转播](https://www.youtube.com/watch?v=ypJVv5KmfdA&t=7142s) · [MOUZ R13 原转播](https://www.youtube.com/watch?v=ypJVv5KmfdA&t=7870s) · [The MongolZ R18 原转播](https://www.youtube.com/watch?v=Cj4PI_L0C7I&t=10655s) · [The MongolZ R29 原转播](https://www.youtube.com/watch?v=Cj4PI_L0C7I&t=12199s) · [G2 R24 原转播](https://www.youtube.com/watch?v=Y6ZW3jKAhko&t=12592s)

## Demo 复算

同半场口径仍为 85 个独立回合，本轮严格新增 0 组。加入 2 组跨半场对照，探索性样本为 43 场、89 个地图回合。待配对的 G2 R24 单独保留。区间按系列赛进行 20,000 次百分位 Bootstrap。合格分母按动作是否可判读计算。

| 指标 | 赢分（95% 置信区间） | 输分（95% 置信区间） |
|---|---:|---:|
| 85 回合原口径，头部或口部变化 | 4/45，8.9%（2.0%–18.2%） | 3/28，10.7%（0.0%–23.8%） |
| 89 回合敏感性分析，头部或口部变化 | 4/46，8.7%（2.0%–17.8%） | 4/30，13.3%（2.9%–27.3%） |
| 89 回合敏感性分析，头部变化 | 0/52，0.0%（0.0%–0.0%） | 3/37，8.1%（0.0%–17.9%） |
| 89 回合敏感性分析，口部变化 | 4/46，8.7%（2.0%–17.8%） | 3/30，10.0%（0.0%–22.2%） |

89 回合的综合变化为输分高 4.6 个百分点，差值的 95% 置信区间为 −10.4 至 +21.4 个百分点。组间差异方向仍有较大不确定性。扩展样本的攻守方会随半场切换，MOUZ 赢分 R13 的口部补记为无法判读。赢分组头部零事件使经验重抽样区间在零处退化。画面由一位评阅者核验和标注，核验时已接触部分赛况。

## 文件

[实验方案](protocol.md) · [50 张逐帧标注](frame_reviews.jsonl) · [端点动作判定](endpoint_reviews.jsonl) · [逐帧时标与哈希](sequence_key.jsonl) · [Demo 合并表](joined_rounds.jsonl) · [复算结果](results.json)

原始截图、遮挡图和结算上下界截图保存在本地。公开版提供完整的标注和时标。可从仓库根目录重算。

```bash
uv run --with pyarrow --with numpy python scripts/analyze_round_end_extension.py \
  experiments/blind_round_end_extension_2026-12-09 \
  experiments/blind_round_end_2026-12-09 \
  experiments/blind_round_end_sequences_2026-12-09 data/rounds_analysis.parquet
```
