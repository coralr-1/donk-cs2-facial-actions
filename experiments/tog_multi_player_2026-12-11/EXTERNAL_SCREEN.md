# 独立赛事来源的边界复核

在第一批模型冻结后，抽查了独立年份和赛制的源。EWC 2025 的 Spirit–HEROIC 和 PGL Masters Bucharest 2026 的 Spirit–BetBoom 有 Demo。先为 donk 冻结三张地图的 11 个存活候选，再沿转播实际比分核对。十个回合完成相邻边界核对，一个回合在比分更新附近切回放。结果如下。

| 审核状态 | 回合数 | 说明 |
|---|---:|---|
| 定位到 donk 的连续小窗 | 2 | HEROIC Mirage R10 和 BetBoom Anubis R14，均为存活赢分 |
| 定位到 sh1ro 的存活输赢配对 | 2 | BetBoom Ancient R4 输与 R7 赢，同半场同侧。原 donk 候选中这两个回合的画面显示 sh1ro |
| 其他选手小窗 | 4 | 该组对照保持相同选手，不能替代 donk |
| 无选手小窗 | 2 | HEROIC Mirage R8 与 BetBoom Anubis R16 |
| 比分边界被切镜掩盖 | 1 | HEROIC Mirage R1 |

sh1ro 的 R4 和 R7 在 Demo 均无阵亡，且 HUD 显示仍存活。两边最近头动均未见明显变化，近端约 0.067 秒。0.9 秒时，R7 抬头，R4 无明显头部变化。因耳麦位置和分辨率，唇线不计入严格组。四个片段共 40 张近端逐帧目视标签，均另审了 0.4、0.9、1.5、2、3 秒端点。共七档参照，缺参照的保留空值。只有 sh1ro 的 R4 有 0.9 秒可用参照。选手更替是参照不足的主要原因。

- [PGL Ancient R4 输](https://www.youtube.com/watch?v=JK1UTBRWDEw&t=4639s) · [PGL Ancient R7 赢](https://www.youtube.com/watch?v=JK1UTBRWDEw&t=4931s)
- [EWC 2025 Mirage R10 赢](https://www.youtube.com/watch?v=ByfuhHXhjVU&t=5352s) · [PGL Anubis R14 赢](https://www.youtube.com/watch?v=JK1UTBRWDEw&t=1892s)
- [候选](external_probe_frozen.jsonl) · [镜头审核](external_capture_audit.jsonl) · [逐帧索引、字段与端点](external_sequences.jsonl) · [探索性模型预测](external_predictions.jsonl)

衍生的 sh1ro 配对源于原片机位识别，事前冻结对象为 donk。上述镜头各只显示被导演选中的一人，与 EWC 2026 十人布局不同。主实验的计数和估计保持不变。四条外部序列仅支持可行性核查，只有一个 0.9 秒正例。模型使用 EWC 2026 训练，对每条额外排除测试选手，外部数据未参加拟合。未用四条数据报告可推广的排序指标。

当前合并模型在唯一阳性 sh1ro R7 上给出的概率约为 0.0000%，这个案例显示了转播版式变化下的漏检。四条的量级不足以区分游戏反应、灯光及取景对特征分布的作用。
