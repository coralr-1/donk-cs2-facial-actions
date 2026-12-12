# 独立转播与新赛事补采 · 2026 年 12 月 12 日

本批在 ESL Pro League S22 的 Spirit–G2 Mirage 找到一组新的 donk 双存活输赢配对，下半场 R21 输配相邻的 R20 赢。R14 也有合格赢分镜头，保留作同一输分回合的备用对照。本批另收录 Wildcard Nuke R21 的 donk 存活输分，以及 sh1ro、stanislaw、FalleN 的三个存活输分镜头。新加坡 Major 的两条画面对齐到延后数字更新，单列为辅助样本。

## 三个优先案例

| 既有输分回合 | 同图同半场存活赢分候选 | 备用回放对照结果 |
|---|---|---|
| Austin Major · 对 MOUZ · Mirage R15 | R19、R21、R23 | Maincast 与 BLAST 共享观战信号。R19、R21 是自由机位，R23 结算小窗是 sh1ro。[Maincast](https://www.youtube.com/watch?v=RItRx49rH_U&t=8051s) |
| EPL S21 · 对 TYLOO · Nuke R3 | R1、R2、R9 | Maincast 与 ESL 共享观战信号。三条赢分视角依次是 chopper、magixx、Moseyuh。[Maincast](https://www.youtube.com/watch?v=k_ziNABt_N8&t=387s) |
| PGL Astana 2025 · 对 Astralis · Dust2 R15 | R16 | Maincast 与 PGL 共享观战信号。R16 镜头在 magixx、Staehr 及现场画面之间切换。[Maincast](https://www.youtube.com/watch?v=Diy0Q6qHgrQ&t=19250s) |

三个 Maincast 回放实际解码覆盖全部 10 个目标回合。将中心灰度画面按时间差对齐，并核看原画面的选手镜头和剪辑。十个窗口各自的最高中心灰度相关系数为 0.9845–1.0000。该数值用于辅助核对，来源归类以观战视角和切换一致为依据。Bilibili 两个入口返回 HTTP 412。三份剪辑回放仅保留链接元数据。[查证索引](priority_feed_comparison.jsonl) · [可访问性记录](source_availability.jsonl)

## 新画面与配对

| 录像 | 选手和回合 | 最近旧比分帧 | 本批处置 |
|---|---|---:|---|
| EPL S22 · G2 · Mirage | donk，R21 输 | 6189.413 s | 主配对。唇线和头部送评。[原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6188s) |
| EPL S22 · G2 · Mirage | donk，R20 赢 | 6044.917 s | 按冻结顺序配 R21，端点间距约 0.067 秒。[原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6044s) |
| EPL S22 · G2 · Mirage | donk，R14 赢 | 5219.554 s | 同图同半场备用对照，仍归同一 R21。[原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5218s) |
| EPL S20 · Wildcard · Nuke | donk，R21 输 | 6834.379 s | 唯一可配赢分 R23 的镜头是 stanislaw。[原转播](https://www.youtube.com/watch?v=jMztxDDUOcg&t=6833s) |
| Singapore Major · FURIA · Mirage | donk，R12 输 | 9097.956 s | 数字更新晚于首个可读胜方动画 4.605 秒。[原转播](https://www.youtube.com/watch?v=7RFpnuMPdGc&t=9092s) |
| Singapore Major · FURIA · Mirage | FalleN，R19 输 | 10023.430 s | 数字更新晚于首个可读胜方动画 4.671 秒。两个时点拍到的选手不同。[原转播](https://www.youtube.com/watch?v=7RFpnuMPdGc&t=10018s) |

本轮实际收录 8 个独立地图回合、4 名选手、3 项赛事、2 类制作信号。其中 6 个是常规数字更新端点，2 个是数字延后显示。按实际取样每回合前后各 5 张，共 80 张主帧，端点跨度 0.067–0.267 秒。连同延迟窗及对照的不同裁剪帧 317 张。sh1ro 的 G2 Mirage R17、stanislaw 的 Wildcard Nuke R23 也已收入。其同半场赢分候选的可读镜头不满足连续性。本批其他选手新增完整配对为 0 组。

## 延迟与等时长非结算参照

| 延迟档 | 全部已保留结算窗 | 常规计分端点结算窗 | 等时长非结算参照 |
|---:|---:|---:|---:|
| 0.4 秒 | 8 | 6 | 4 |
| 0.9 秒 | 8 | 6 | 3 |
| 1.5 秒 | 5 | 4 | 1 |
| 2.0 秒 | 4 | 4 | 1 |
| 3.0 秒 | 2 | 2 | 0 |

数字延后显示的两段在序列索引里保留了首个胜方动画证据和时差，排除在以录像结算为零点的主延迟汇总之外。配对 R21 的 0.4 和 0.9 秒都有等时长对照。R20 在结算前才切到 donk，未取到等时长对照。G2 R14 的 0.4 秒有参照，3 秒仍有同一小窗。

## 冻结和独立评阅

- 首轮队列冻结了 3 个优先输分、7 个同半场赢分，以及 8 项赛事 214 个常规回合的 114 条选手配对候选。新加坡演示回放的冻结表增收 60 个可读 Demo 回合与 19 条选手配对候选。两批冻结提交分别为 `c23713db38067811c43652ca79b6ace8e9905d01` 和 `0762705c9ac6236366c71eb048ce0337ba015b18`。[方法](PROTOCOL.md) · [新加坡 Demo 索引](singapore_source_index.jsonl)
- `capture_audit.jsonl` 区分导航、备用源同源核查和有效采集。`sequences.jsonl` 含 Demo 结束 tick、裁切边界、每帧原始 PTS、源图和裁剪图 SHA-256。`observed_pairs.jsonl` 列实际配对。`pair_alternates.jsonl` 记复用同一输分回合的备用对照。
- 本地 A、B 各 44 项独立评阅任务。主帧逐张记录头部姿态和唇部可见状态，其余为匿名打乱的延迟及等时长窗口。评阅图板屏蔽比分、击杀栏、转播时间和名牌。看清头部及唇线的严格配对数等待两份独立答案确认。
- 独立评阅实收 **0/2**。本批新增独立系列只有一组存活输赢镜头对，正式跨赛事验证仍待新增配对和标签。没有发布头口动作比例、模型效果或置信区间。
- GitHub 公开转播索引、冻结候选、版本与时标、哈希和覆盖结果。原图、匿名包和解码键保存在本地 `private`。

在项目根目录执行以下命令合并两份独立标签。`Pillow` 及统计依赖与前一批相同。

```bash
D=experiments/tog_cross_event_alt_2026-12-12
python scripts/review_tog_cross_event.py score "$D" A-responses.json B-responses.json --out "$D/review_results.json"
```
