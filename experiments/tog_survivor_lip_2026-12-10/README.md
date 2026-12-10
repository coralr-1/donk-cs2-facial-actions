# 唇线完整的存活输赢配对

## 新增严格配对

**BLAST Premier World Final 2024 对 G2，Dust2 上半场，R6 输分配 R11 赢分。** Demo 确认 donk 在两回合都存活到结算，半场与攻守方一致。屏幕比分分别从 G2 5–Spirit 0 到 6–0，以及 G2 7–Spirit 3 到 7–4。两回合各有十张头部与唇线均可判读的主分析图，耳麦未挡住唇线。最近端点均相隔约 0.067 秒。赛况裁除后，两回合的最近端点均未见明显头部或口部变化。 [R6 转播](https://www.youtube.com/watch?v=MF77dlpvLRk&t=6004s) · [R11 转播](https://www.youtube.com/watch?v=MF77dlpvLRk&t=6743s)

R6 小窗的背景灯光在结算后短暂变化，记录为转播条件。R11 距事件 1.5、2.5、3.5 秒的参照候选显示另一位选手，两个时长都采用补录列表里距结算 7.5 秒的首个可用等时长参照。两回合的 0.4、0.9 秒跨结算和非结算参照均未见明确头口变化。

## 补采覆盖

从 19 场此前未进入结算动作实验的系列赛冻结 114 个候选，31 个存活输分和 83 个预排的同半场存活赢分。4 个回合获得连续真人小窗。本批保留结算主帧 40 张，含两个延迟窗口、等时长参照及中间帧共 120 张唯一源帧。0.4、0.9 秒各有 4 个结算窗口及 4 个时长匹配的非结算窗口。

| 回合 | 采集与可读性 |
| --- | --- |
| G2 Dust2 R6 | 存活输分，头部和口部均可判读，纳入严格配对 |
| G2 Dust2 R11 | 存活赢分，头部和口部均可判读，纳入严格配对 |
| MOUZ Nuke R2 | 存活输分，头部和口部均可判读。同半场唯一 Demo 合格赢分 R8 在结算前切到其他选手 |
| Falcons Nuke R6 | 存活输分，头部可判读，麦克风遮住唇线。同半场赢分候选缺连续合格小窗 |

比分和击杀栏已裁除。逐帧标注为本次 AI 的单次遮挡判读，判读前看过原转播以核对身份和时点。MOUZ Nuke R2 与 Falcons Nuke R6 的原转播可跳至边界核查。 [MOUZ R2](https://www.youtube.com/watch?v=iMGzvyOIPFQ&t=6448s) · [Falcons R6](https://www.youtube.com/watch?v=7OOAtWvwtt8&t=5008s)

Eternal Fire Nuke R4 本轮未检索到新的独立观战源，沿用上一批的待配对状态。 [上一批审计](../tog_survivor_readable_2026-12-10/eternal_fire_source_audit.jsonl)

## 复算

严格配对只有一场。头部和口部在输赢组均为 0/1，精确 95% 区间均为 0%–97.5%。冻结模型对该配对的两回合生成了预测。两回合均为未见变化，缺少阳性，AUC/AP 仍不可估，也无法估计稳定的输赢差异。

[逐帧动作标签](frame_reviews.jsonl) · [源帧时间与哈希](frame_key.jsonl) · [冻结候选采集审计](new_capture_audit.jsonl) · [严格配对](strict_survivor_pairs.jsonl) · [复算结果](results.json)

原始截图、遮挡图和边界证据保存在本地实验目录。公开特征可复算如下。

```bash
uv run --with-requirements experiments/tog_survivor_lip_2026-12-10/requirements.txt \
  python scripts/analyze_tog_survivor_lip.py \
  experiments/tog_survivor_lip_2026-12-10 \
  experiments/tog_external_capture_2026-12-10/frozen_models.json
```
