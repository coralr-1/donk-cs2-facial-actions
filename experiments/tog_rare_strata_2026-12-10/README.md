# 稀缺赛况补采与等时长的非结算对照

2026 年 12 月 10 日。本批冻结 **22 场未进入既有结算动作实验的系列赛、59 个不同候选回合**。共取得 65 个导航窗口。新增 **2 个不同系列赛的合格回合**，共 20 张结算前后逐帧图像。另完成 8 个延迟或非结算比较，合计 **30 张唯一真人小窗图像**。逐帧和比较标签来自一位评阅者。原始转播用于定位与身份核对，因此评阅者可能接触过赛况。

## 稀缺赛况和同半场对照

| 冻结用途 | 候选回合 | 有完整近端画面 | 核验情况 |
|---|---:|---:|---|
| donk 存活输分 | 7 | 0 | 小窗撤除、切场馆，或镜头给其他选手 |
| donk 阵亡但队伍赢分 | 38 | 0 | 12 个有明确画面不合格原因，26 个已解码但未确认有效结算边界 |
| 存活赢分候选 | 14 | 2 | 通过的两个回合均缺同地图同半场的合格存活输分回合 |

同半场新配对为 **0 组**。MOUZ Dust2 R21 是接近纳入的存活输分候选。4589.39 秒开始短暂显示具名 donk 小窗，约 4590.3 秒画面淡出到场馆，数值比分还未更新。作为潜在配对的同半场 R18 结算由 torzsi 小窗跨过首次比分更新，donk 此后才出现。BETBOOM Anubis R16 为另一存活输分候选，比分转到 8:8 时没有 donk 小窗。 [MOUZ Dust2 R21](https://www.youtube.com/watch?v=urtM5q6WVYo&t=4588s) · [MOUZ Dust2 R18](https://www.youtube.com/watch?v=urtM5q6WVYo&t=4166s) · [BETBOOM Anubis R16](https://www.youtube.com/watch?v=rIG_-eyz6cw&t=2179s)

阵亡赢分窗口中，PGL Astana 对 FURIA 的 Nuke R3 在 3183.9 秒附近切入新比分，实时小窗是 molodoy。对 Astralis 的 Mirage R3 在 6054.2 秒附近更新比分，画面显示 chopper。未解出的窗口保留时间范围和独立状态。 [FURIA Nuke R3](https://www.youtube.com/watch?v=zVJErtv8QuI&t=3182s) · [Astralis Mirage R3](https://www.youtube.com/watch?v=Px3E0ffCtjg&t=6052s) · [完整审核表](capture_audit.jsonl)

## 近端、延迟和非结算比较

两个入选回合使用具名真人小窗。近端分别为 1795.963–1796.029 秒和 1922.037–1922.104 秒，间隔均约 0.067 秒。每回合结算前后各 5 张原图，固定裁脸去除比分和击杀栏，再逐图标注。两回合最近端点均为头部与口部无明显变化。

两个目标间距实际为约 **0.400 秒**与 **0.868 秒**。每种跨结算间距都用同一回合、同一机位、比分和击杀栏在区间内无事件更新的等长非结算区间作为参照。MOUZ 采用结束于参考帧约前 3.5 秒的区间，较近的两个备选存在切镜或击杀栏更新。BETBOOM 采用约前 1.5 秒的区间。两个窗口均用 A/B 随机顺序判读。

| 新比赛与回合 | 0.40 秒跨结算 | 0.40 秒非结算参照 | 0.90 秒跨结算 | 0.90 秒非结算参照 |
|---|---|---|---|---|
| PGL Masters Bucharest 2026 vs MOUZ，Nuke R15 | 无明显变化 | 头部无明显变化，口部过曝 | 头抬高 | 头部无明显变化，口部过曝 |
| PGL Masters Bucharest 2026 vs BETBOOM，Anubis R14 | 嘴唇由窄变为小幅圆形张口 | 两部位无明显变化 | 可见小幅圆形张口 | 两部位无明显变化 |

MOUZ 的头部变化在 1796.830 秒的截图可见。BETBOOM 的小幅张口在 1922.437 与 1922.904 秒可见。四组跨结算和等时长非结算比较来自两个回合，只能作为配对方法和动作时序的实例。 [MOUZ Nuke R15](https://www.youtube.com/watch?v=urtM5q6WVYo&t=1795s) · [BETBOOM Anubis R14](https://www.youtube.com/watch?v=rIG_-eyz6cw&t=1921s) · [逐帧标注](frame_reviews.jsonl) · [窗口标签](window_reviews.jsonl)

## 独立验证状态

用上一批冻结的半秒模型对这两个新系列赛的最近端点生成预测。2 个综合可判读回合均为阴性，独立样本尚无用于估计排序的两个类别，因此未报告 AP、AUC 或输赢效应。结算延迟标签保存在单独的窗口表中。 [冻结模型](../tog_external_capture_2026-12-10/frozen_models.json) · [预测](predictions.jsonl)

## 数据与复算

[历史来源冻结队列](frozen_queue.jsonl) · [近期来源冻结队列](contemporary_frozen_queue.jsonl) · [主序列时标](sequence_key.jsonl) · [逐图来源与哈希](frame_key.jsonl) · [延迟和非结算窗口](window_key.jsonl) · [结果](results.json) · [协议](PROTOCOL.md)

在公开仓库根目录从数值特征复算预测、采集覆盖和配对窗口计数：

```sh
exp=experiments/tog_rare_strata_2026-12-10
frozen=experiments/tog_external_capture_2026-12-10/frozen_models.json
OPENBLAS_NUM_THREADS=1 uv run --python 3.12.15 --with-requirements "$exp/requirements.txt" \
  python scripts/analyze_tog_rare_strata.py "$exp" "$frozen"
```

本地有原图和遮挡图时可加 --with-frames 复算数值特征。等时长真人示例和独立复标包保存在本地。公开版提供转播时标、逐图标签、数值特征与校验清单。
