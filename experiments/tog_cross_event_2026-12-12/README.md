# 跨赛事真人小窗补采 · 2026 年 12 月 12 日

本批在 14 项赛事的 31 张地图上冻结了首轮候选，并在复查前补冻 StarLadder 的一张地图。共解码核查 41 个 donk 存活输分候选和 22 个预排赢分候选，另核查其他选手的对照。共收录 23 个不同地图回合的连续选手镜头，覆盖 14 名选手、13 场系列赛、10 项赛事及五类赛事制作信号。主端点保留前后各 5 张连续采样帧，共 230 张。含延迟和非结算区间的入库裁剪图共 1,179 张。最近端点间隔为 0.0667–0.0671 秒。

## donk 存活输赢

| 案例 | Demo 核对 | 原转播最近旧比分帧 | 本批处置 |
|---|---|---:|---|
| BLAST Austin Major · 对 MOUZ · Mirage R15 | 下半场存活输分 | 7561.154 s | 3 个同半场赢分候选均缺连续 donk 镜头。[原转播](https://www.youtube.com/watch?v=w6nw37lnFbQ&t=7560s) |
| ESL Pro League S21 · 对 TYLOO · Nuke R3 | 上半场存活输分 | 4183.483 s | 3 个同半场赢分候选的镜头分别是 chopper、magixx、Moseyuh。[原转播](https://www.youtube.com/watch?v=y1Le5Y_9IbI&t=4182s) |
| PGL Astana 2025 · 对 Astralis · Dust2 R15 | 下半场存活输分 | 2100.426 s | 同半场仅 R16 合格赢分，镜头在结算附近切给 magixx 和 Staehr。[原转播](https://www.youtube.com/watch?v=Px3E0ffCtjg&t=2099s) |
| PGL Astana 2026 · 对 The Huns · Dust2 R13 | 下半场存活赢分 | 1482.219 s | 同图下半场的存活输分候选 R18 显示 sh1ro。[原转播](https://www.youtube.com/watch?v=BndocpduWU0&t=1481s) |
| IEM Katowice 2025 · 对 NAVI · Mirage R15 和 R13 | 下半场均存活，R15 输、R13 赢 | 2052.560 s / 1772.016 s | 既有配对，重新取帧等待双人评阅。R13 在 0.9 秒时已切镜。[R15](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2051s) · [R13](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1771s) |

共 8 条 donk 镜头，含 5 条数字比分对齐的存活输分、2 条数字比分对齐的存活赢分和 1 条只能对齐胜方动画的存活输分。其中 4 条首次入库。其他选手收入 15 条序列，包括 sh1ro、Moseyuh 的存活输分和 mezii、Twistzz 等人的镜头。头部完整和唇线存在是送评优先条件，最终可读性由两位评阅者逐人逐帧确认。本批新增的完整同地图、同半场、两边存活的输赢配对为 0 组。各回合的排查原因和转播证据按 `window_id` 保留在审计索引。

## 延迟与非结算参照

| 延迟档 | 全部结算段 | 同回合等时长非结算段 | 仅数字比分结算段 | 对应数字比分非结算段 |
|---:|---:|---:|---:|---:|
| 0.4 秒 | 22 | 17 | 20 | 15 |
| 0.9 秒 | 18 | 14 | 16 | 12 |
| 1.5 秒 | 13 | 10 | 11 | 8 |
| 2.0 秒 | 12 | 8 | 10 | 7 |
| 3.0 秒 | 9 | 5 | 9 | 5 |

含两个按胜方动画对齐的次级回合。最终送评前排除了 6 个已切镜的延迟段，其中 1 个原本有非结算参照。其余缺失保留为空。窗口重复用到同一独立回合时，按回合和系列赛聚类。

## 独立双人标注状态

A、B 两份离线评阅包分别随机编号和排列。每份 151 项，包括 23 项结算前后十帧图板及 128 项延迟和等时长非结算图板。图板保留选手画面，比分、击杀栏、转播时间、姓名和候选类型未纳入评阅界面。换机位仍以原摄像位置和选手画面核查。评阅者各自逐帧记录头部姿态和嘴唇开闭，再单独判断两端点。分歧须保留。近端严格配对要求两位评阅者都能看清两回合全部入组帧的头部和唇线。

**已回收独立评阅 0/2。跨赛事正式验证尚未启动。** 本批已核查的镜头可用来核对覆盖、缺失和转播切镜。旧 Katowice 配对只用于复核。头部、口部一致率及结算与非结算的动作差异待独立标注返回后计算。正式模型验证使用冻结的 EWC 基准及新赛事数据，评估前核实外部样本的正负标签与各赛事覆盖。

## 文件和复算

- [`PROTOCOL.md`](PROTOCOL.md) 采集与标注冻结规则。第一批冻结提交 `fd84c7dd7f5dd6226cf48631e1e20b81cfec8681`。
- [`rounds_frozen.jsonl`](rounds_frozen.jsonl)、[`donk_pairs_frozen.jsonl`](donk_pairs_frozen.jsonl)、[`extension_frozen.jsonl`](extension_frozen.jsonl) 和 [`other_pairs_frozen.jsonl`](other_pairs_frozen.jsonl) 记录最初冻结和延伸候选及其 Demo 条件。
- [`capture_audit.jsonl`](capture_audit.jsonl) 记录 65 个地图回合的采集及 125 次解码证据。此处包括导航和未能复核精确数字结算边界的片段。[源补查](additional_sources.jsonl) 记录未能读取的备用回放。
- [`sequences.jsonl`](sequences.jsonl) 对齐 Demo 的镜头索引、前后帧来源、取样 PTS 和哈希，以及各窗的等时长参照。`anchor_kind` 区分数字比分 `score` 与胜方动画 `winner_banner`。
- [`observed_pairs.jsonl`](observed_pairs.jsonl) 完整的同图同半场双存活镜头及其历史状态。
- [`capture_results.json`](capture_results.json) 截图、独立回合、延迟窗、对照和评阅回收统计。
- 本地原图、裁剪图、证据图板、匿名评阅包和解码键保存在 `private`。公开版提供转播时标、裁剪边界、审计和 SHA-256。评阅者只接收自己的评阅包目录或压缩包。

在项目根目录执行以下命令。两份独立问卷导出后再合表。依赖 `Pillow` 及仓库现有统计依赖。

```bash
D=experiments/tog_cross_event_2026-12-12
python scripts/review_tog_cross_event.py build "$D"
python scripts/review_tog_cross_event.py score "$D" A-responses.json B-responses.json --out "$D/review_results.json"
```
