# donk CS2 facial-action observations

[半秒回放验证与转播时间对照](experiments/camera_timing_2026-12-14/README.md)按完整 Demo、可用画面和两者交集分别计数，另列 4 项赛事的 4,478 个纯回放回合。

[十人小窗跨赛事测试与消融实验](experiments/camera_transfer_2026-12-14/README.md)新增 Fragadelphia 19 的 137 个有效回合，列出 EWC 训练的 HOG、ResNet-18、ViT-B/16 在不同转播上的逐回合结果。

[EWC 以外的转播筛查和单选手对照](experiments/camera_visibility_2026-12-13/README.md)收录 58 个视频的筛查记录、78 个历史回合的单人小窗测量和 62 项赛事的 Demo 人数汇总。

[EWC 2025 十人同屏相机与逐帧数据](experiments/camera_edition_2026-12-13/README.md)收录 126 个候选回合、103 个通过回合及 10,300 条连续小窗测量。

[补充时间点与 14 项赛事的布局筛查](experiments/camera_index_2026-12-13/README.md)包括额外小窗测量和 375 张抽样画面的定位与布局记录。

[新增两场同屏相机索引和历史回合更正](experiments/camera_index_2026-12-13/README.md)收录 92 个回合的边界筛查结果、通过回合的小窗数值和七条 Demo 差量更正。

[独立转播复查与 G2 新配对](experiments/tog_cross_event_alt_2026-12-12/README.md)收录三个备用转播的同源核验、G2 Mirage 双存活输赢配对及新加坡 Major 的延后计分边界。

[跨赛事真人小窗与独立评阅](experiments/tog_cross_event_2026-12-12/README.md)收录 23 个回合、14 名选手、10 项赛事的近端帧及等时长对照。含 3 个新发现的 donk 存活输分回合，独立双人评阅待回收。

[十选手动作与延迟实验](experiments/tog_multi_player_2026-12-11/README.md)收录 277 个不同转播回合、506 条逐帧目视序列、45 组预定存活输赢配对及严格头口子集、等时长参照、跨人和跨系列赛折外验证。

**[打开在线数据集浏览页](https://coralr-1.github.io/donk-cs2-facial-actions/)** · **[下载完整公开数据包](https://github.com/coralr-1/donk-cs2-facial-actions/releases/tag/data-2026-12-09g)**

[分类进度与原转播](examples/targeted_emotion/README.md)每类 3,405 张的累计与缺口已列出。定向补采累计 470 张，覆盖 40 个地图回合。强烈挫败累计 48 张，来自 G2 和 1win 两场的 2 个独立片段。70 个候选回合均已核对结算和附近画面。

[香港站决赛遮脸动作案例](examples/targeted_emotion/SEVERE_REVIEW.md#香港站决赛的遮脸动作补查)记录 3 个地图回合的 19 张动作证据，含官方转播时标、击杀与比分。

公开数据包含 **10,258 条逐图标注**、297 条分回合序列、100 场系列赛和 5,399 个 Demo 回合。全部截图都有具体情绪标签和支持度。可按结算阶段、输赢、落后、口部动作、地图、情绪和标注依据筛选，并导出 CSV。下载包含 JSONL、Parquet、字典和校验清单。

[稀缺赛况补采与等时长非结算对照](experiments/tog_rare_strata_2026-12-10/README.md)收录 22 场的新队列、两段合格序列、固定延迟窗口、非结算参照和冻结模型复算。

[阵亡赢分边界复查与存活输赢补采](experiments/tog_rare_recheck_2026-12-10/README.md)收录 26 个边界复查、12 场冻结候选、89 张截图的动作标注索引与独立复算结果。

[独立观战源复查与存活输赢配对](experiments/tog_survivor_alt_2026-12-10/README.md)收录 17 个备用转播复查、12 场冻结队列、新增两组配对和 146 张逐帧动作标注。

[存活输赢配对及头口可读性复验](experiments/tog_survivor_readable_2026-12-10/README.md)收录 Eternal Fire 两个赢分候选复查、3 组新的同半场配对和 214 张遮挡图的逐帧动作标注。

[唇线完整的存活输赢配对](experiments/tog_survivor_lip_2026-12-10/README.md)收录 1 组头部与口部均可判读的严格配对和 120 张逐帧动作标注。

[新赛事采集和延迟窗口复验](experiments/tog_external_capture_2026-12-10/README.md)收录 6 场新比赛的候选审核、7 个回合的逐帧标注、冻结模型预测和两个延迟动作案例。

[采集条件控制复验](experiments/tog_capture_control_2026-12-09/README.md)收录光照与平移检查、按系列赛和赛事分组重跑、半秒窗口分析及输赢差值的敏感性结果。

[IEEE TOG 实验基准](experiments/tog_round_end_benchmark_2026-12-09/README.md)收录严格配对、取样偏差审计、赛况因素对照、六种预测基线、折外验证和投稿用图表。

[最新跨系列赛同半场对照](experiments/blind_round_end_multiseries_2026-12-09/README.md)收录 Vitality 与 FURIA 的 2 组新增配对、2 个待配对回合和 93 回合复算。

[独立转播核验与最新同半场对照](experiments/blind_round_end_independent_controls_2026-12-09/README.md)包括 Complexity R3、R7 及另外四个候选的复查、ShindeN 新增 20 张逐帧动作标注和 89 回合复算。

[跨场同半场存活对照补采](experiments/blind_round_end_survivor_batch_2026-12-09/README.md)收录 30 张新增的逐帧动作标注、三场待配对回合、候选转播筛查和 Demo 复算。

[G2 Mirage 复核与同半场存活对照](experiments/blind_round_end_same_half_2026-12-09/README.md)收录新增的 20 张逐帧动作标注、同半场赢输配对、G2 原转播复核和 87 回合比例与置信区间。

[跨比赛追加连续帧与 89 回合敏感性分析](experiments/blind_round_end_extension_2026-12-09/README.md)收录 3 场比赛的 50 张连续帧、逐帧动作和两组跨半场对照。

[连续帧补采与 85 回合复算](experiments/blind_round_end_sequences_2026-12-09/README.md)记录 5 场的存活输赢对照、100 张逐帧动作标注，以及两组变化比例和置信区间。

[82 回合动作盲标实验](experiments/blind_round_end_2026-12-09/README.md)发布逐回合动作标注、Demo 胜负连接、95% 置信区间和追加输赢对照。

[逐图情境情绪推断](CONTEXT_EMOTIONS.md)结合[面部可见线索](AFFECT_LABELS.md)、截图前后击杀和回合局势，含疑似强烈挫败反应筛查和原转播案例。

A single-player observational research dataset covering 100 HLTV series, 246 maps and 5,399 Team Spirit rounds played by donk from 2024 to 2026. The release includes derived match and round metrics, public broadcast references and manual annotations of visible head and mouth actions.

The original collection contains 346 frame observations, 203 frames with visible-action labels and 51 event comparisons. A second batch reviewed 75 mid-to-late-round, trailing, round-loss and engagement windows, including 34 matched event controls and 7 quiet-time controls. Seven windows were eligible for comparing visible actions. One case and its matched control were both eligible. The second batch supports a coverage analysis and a descriptive comparison of that pair.

The round-end follow-up records 28 newly reviewed windows and 12 eligible pre/post observations. Three additional loss–win sets have eligible observations in both windows, including one set with a previously labeled case and a new control. Read the protocol, observed coverage and links in the [follow-up report](experiments/matched_followup_2026-12-08/README.md).

The [same-half survivor cohort](experiments/same_half_survivor_2026-12-08/README.md) adds 29 newly reviewed windows. Its fixed queue yielded two complete loss–win sets matched by map, half, side and trailing status; donk survives both events. Six windows have eligible action labels. The analysis reports coverage and descriptive results.

[实战标注案例 · In-play facecam examples](examples/annotation_cases.md) documents 29 reviewed engagement pairs. The [per-frame index](examples/in_play_facecam.jsonl) contains 153 entries, with 152 strict in-play records from 97 series.

[回合前后标注 · Round-end facecam examples](examples/round_end_facecam.md) records 10,106 annotated frames, with 8,042 shown before the round ended and 2,064 after. The set includes 70 frames from the same round in a research clip that reorders the broadcast. The [frame index](examples/round_end_facecam.jsonl) records the source timeline, camera type, round outcome and visible actions. The [sequence index](examples/round_end_sequences.jsonl) groups individually reviewed frames by round, broadcast time and camera segment.

## Data

| File | Unit and use |
|---|---|
| [data/series.parquet](data/series.parquet) | One row per series, keyed by HLTV `match_id` |
| [data/maps.parquet](data/maps.parquet) | One row per map, keyed by `map_uid` |
| [data/rounds_analysis.parquet](data/rounds_analysis.parquet) | One row per donk round, keyed by `map_uid, real_round` |
| [data/vod_maps.parquet](data/vod_maps.parquet) | Map-level broadcast links and navigation anchors |
| [data/face_observations.jsonl](data/face_observations.jsonl) | Original frame observations with player-camera identity, quality and visible-action text |
| [data/face_frame_samples.parquet](data/face_frame_samples.parquet) | Original sampled frames as timestamps, notes and links |
| [data/face_round_labels.jsonl](data/face_round_labels.jsonl) | Original manually recorded event comparisons |
| [data/face_event_pairs.parquet](data/face_event_pairs.parquet) | Event comparisons with Demo ticks and links to the sampled moments |
| [data/face_series_progress.parquet](data/face_series_progress.parquet) | Coverage and timeline provenance by series |
| [experiments/matched_2026-12-08](experiments/matched_2026-12-08) | Frozen sampling list, timed annotation records, analysis table and results |
| [experiments/pilot_2026-12-08/results.json](experiments/pilot_2026-12-08/results.json) | Earlier exploratory analysis summary |
| [DATA_DICTIONARY.md](DATA_DICTIONARY.md) | Keys, endpoints, screening rules and missingness |

The event rows in the matched batch use `window_id`. Join batches only after checking the round key, event tick and broadcast times for overlaps. Tables without eligible footage retain missing values for action change. Action codes describe visible features at the sampled times. Neither participant self-report nor a reference assessment was collected.

## Reproduce the matched analysis

Run from the root with Python 3.12. The script checks the frozen schedule hash and rebuilds the results from the reviewed timestamps and annotations.

```bash
python -m pip install -r requirements.txt
python scripts/analyze_matched_review.py --directory experiments/matched_2026-12-08
```

[中文实验记录](experiments/matched_2026-12-08/README.md)

## Sources and use

For research use, cite the upstream CS2 S-Tier Demos collections by zhangx1ang, the HLTV match pages, and the original organizer broadcasts. The upstream data terms specify noncommercial research and teaching. This archive contains derived tables, annotation text, broadcast time links and three separately licensed still-image examples. The [example page](examples/still_annotation_examples.md) documents image-specific credits and licenses. Source recordings and broadcast media are available through their respective rights holders and referenced sources. [Upstream mirror and citation](https://github.com/weyoung-open-lab/cs2-s-tier-demos) · [Upstream terms](https://github.com/weyoung-open-lab/cs2-s-tier-demos/blob/main/TERMS.md) · [ESL broadcast licensing](https://eslfaceitgroup.com/mediarights/)

File hashes and row counts for the distributed data are in [manifest.json](manifest.json).
