# 新比赛采集与固定延迟窗口实验

2026 年 12 月 10 日。本轮覆盖此前未进入结算动作基准的 **6 场系列赛、76 个候选回合**。共解码 **90 个导航窗口**，重试按窗口计。最终新增 **7 个合格回合、70 张逐帧动作标注**。14 个固定延迟截图中有 1 张已在主序列内，两部分合计 **83 张唯一转播截图**。全部都是比赛进行中的 donk 真人小窗。原图、遮挡图、结算证据和复标材料保存于本地。

## 就近结算端点

两端点相隔 0.067–0.133 秒。每回合结算前后各 5 张，先固定时间与身份，再在裁脸后去掉比分和击杀栏的画面上逐张标注。单一评阅者先定位来源，接触过赛况。7 个回合均为 Team Spirit 赢分且 donk 存活至结算。头部均无明显变化。口部 3 个回合未见明显变化，另 4 个被麦克风或清晰度限制。综合结果为 **0 个阳性、3 个无明显变化、4 个不可判读**。

| 系列赛 | 地图与回合 | donk 击杀 | Spirit 比分更新 | 端点 VOD 秒数 | 综合判定 |
|---|---|---:|---|---|---|
| 新加坡 Major vs G2 | Nuke R17 | 2 | 6:10 → 7:10 | 2292.292–2292.426 | 口部不可判读 |
| 新加坡 Major vs MOUZ | Dust2 R16 | 5 | 8:7 → 9:7 | 6860.854–6860.921 | 无明显变化 |
| BLAST Open Porto 2026 vs MOUZ | Dust2 R9 | 3 | 4:4 → 5:4 | 1189.001–1189.068 | 无明显变化 |
| BLAST Rivals 香港 2026 vs MOUZ | Mirage R2 | 1 | 1:0 → 2:0 | 191.162–191.229 | 口部不可判读 |
| BLAST Rivals 香港 2026 vs FUT | Cache R22 | 3 | 12:9 → 13:9 | 3371.522–3371.589 | 口部不可判读 |
| BLAST Rivals 香港 2026 vs G2 | Mirage R2 | 3 | 1:0 → 2:0 | 164.058–164.125 | 口部不可判读 |
| BLAST Open Porto 2026 vs MOUZ | Nuke R6 | 2 | 4:1 → 5:1 | 9146.498–9146.565 | 无明显变化 |

PGL 用计时器变为结算标记的间隔定端，随后用胜方动画和比分复核。BLAST 使用首次比分更新。在时间索引可直接核对每个端点。 [PGL G2](https://www.youtube.com/watch?v=EOPK_JTDNPg&t=2291s) · [PGL MOUZ](https://www.youtube.com/watch?v=cCP74Fpo9Qg&t=6859s) · [Porto MOUZ](https://www.youtube.com/watch?v=XHCdQLS1Lo4&t=1188s) · [香港 MOUZ](https://www.youtube.com/watch?v=RFFJZ8RzYz4&t=190s) · [香港 FUT](https://www.youtube.com/watch?v=-J1UzMnFsqo&t=3370s) · [香港 G2](https://www.youtube.com/watch?v=OO6vlPylfxs&t=163s)

## 配对和独立验证

- 同半场复核未新增完整配对。Porto MOUZ Nuke R6 的同半场存活输分候选 R11，在 9820.568 秒仍有 donk 真人小窗，比分更新前小窗已撤。香港 MOUZ Ancient R14 也是爆弹结算前撤窗，R21 与 R22 的实时结算镜头分别是 zont1x 和 PR。7 个合格回合全部为赢分，当前没有新样本可重算配对效应。 [Porto Nuke R11](https://www.youtube.com/watch?v=XHCdQLS1Lo4&t=9819s) · [香港 Ancient R14](https://www.youtube.com/watch?v=RFFJZ8RzYz4&t=4598s)
- 看画面前冻结的 PGL 和 BLAST 队列合计 62 个候选，分别为赢且存活 35、赢且阵亡 12、输且存活 1、输且阵亡 14。冻结队列中的 5 个通过采集条件，2 个综合可判读且均无明显变化。12 个赢且阵亡中未核实到任何完整两侧窗口。筛查中明确排除 32 个不同回合，另有 37 个已解码但未确认可用边界。队列按赛况选取且存活输分覆盖偏少，接受比例用于描述本轮取样。
- 三个模型沿用上一轮半秒子集（64 个可判读回合、4 个阳性）拟合并冻结。同一系列赛从未跨入开发与新比赛两边。冻结模型对 7 个新回合生成了预测。独立队列只有 2 个可判读阴性，无法计算含正负对照的 AP/AUC 或验证半秒增益。其余 2 个定向补查回合随数据归档。 [上一轮采集条件控制](../tog_capture_control_2026-12-09/README.md) · [独立验证状态](validation.json) · [逐回合审核](capture_audit.jsonl)

## 补充实验 · 动作出现时间

从同一张最后明确尚未结算的图开始，抽固定目标间距约 0.40 秒和 0.90 秒两档的同机位画面。先看赛况去除后的双图，再连接时间和 Demo。延迟比较使用相同比赛素材和固定的取帧规则，结果只用于检验最近端点可能漏掉的后续动作。

| 口径 | 回合数 | 头部有变化 | 口部有变化 | 综合有变化 / 可判读 |
|---|---:|---:|---:|---:|
| 前六个合格回合，约 0.40 秒 | 6 | 0/6 | 0/2 | 0/2 |
| 同六回合，约 0.90 秒 | 6 | 1/6 | 0/2 | 1/2 |
| Porto Nuke R6 定向另外核对，约 0.40 秒 | 1 | 0/1 | 0/1 | 0/1 |
| Porto Nuke R6 定向另外核对，约 0.90 秒 | 1 | 0/1 | 1/1 | 1/1 |

两例均来自 Porto 对 MOUZ 的同一系列赛，分属两个地图回合。Dust2 R9 的参考端点为 1189.001 秒，1189.869 秒时头抬高。Nuke R6 的参考端点为 9146.498 秒，9147.366 秒时嘴部明显张开。两段均为赢分，两张端点实际间隔都约 0.868 秒，细节见延迟时标和标注。 [抬头原转播](https://www.youtube.com/watch?v=XHCdQLS1Lo4&t=1189s) · [张口原转播](https://www.youtube.com/watch?v=XHCdQLS1Lo4&t=9146s) · [延迟标注](latency_reviews.jsonl)

## 仍需补充的实验

1. **按赛况分层采样并记录拒收。** 下一批优先补存活输分和阵亡赢分，尽可能从同赛事多语种或不同制作方的实时机位核对。配对优先选同地图同半场；外部验证用看动作前确定的候选。动作强样本可用于错误分析。
2. **补独立第二评阅者。** 当前口部 4/7 不可判读，需以遮挡图独立记下可读性、头部与口部，再计算一致率和阳性一致率。复标包在本地 private_review/reviewer_material/。
3. **检验窗口长度带来的漏判。** 保留就近端点，同时在新比赛按固定规则并行标 0.40 秒与 0.90 秒，加入同回合等长度的非结算参考。当前延迟阳性来自同一系列赛，不能估计动作的一般反应时。

## 文件和复算

[逐帧标注](frame_reviews.jsonl) · [每回合端点](endpoint_reviews.jsonl) · [时标、裁脸范围和哈希](sequence_key.jsonl) · [Demo 纳入和候选](candidate_rounds.jsonl) · [数值特征](external_rounds.jsonl) · [预测](predictions.jsonl) · [结果](results.json) · [方案](PROTOCOL.md)

在公开仓库根目录从已发布的数值特征复算预测与结果：

```sh
exp=experiments/tog_external_capture_2026-12-10
OPENBLAS_NUM_THREADS=1 uv run --python 3.12.15 --with-requirements "$exp/requirements.txt" \
  python scripts/validate_tog_external.py "$exp"
```

持有本地像素原件时，可先运行 prepare_tog_external.py 重算图像特征并核验 SHA-256。GitHub 提供每帧的原转播时标、标注和可复算数据。
