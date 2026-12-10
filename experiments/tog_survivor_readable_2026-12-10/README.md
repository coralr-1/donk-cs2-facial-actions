# 存活输赢配对及头口可读性复验

## Eternal Fire · Nuke R4

Demo 筛出同半场、同攻守方、donk 存活到结算的赢分回合 R2 和 R3。R2 的原转播在炸弹自由视角后切到现场，未保留跨结算的 donk 小窗。R3 的比分从 0:2 跳到 0:3 时，小窗是 XANTARES，随后切到其他机位。两个公开剪辑复查后也没有捕获合格小窗，另一个备用链接为私有。R4 留在遗留待配对表。各来源、时间和原图哈希见 [Eternal Fire 审计](eternal_fire_source_audit.jsonl)。[R2 原转播](https://www.youtube.com/watch?v=dOaZ4mjJmG4&t=2664s) · [R3 原转播](https://www.youtube.com/watch?v=dOaZ4mjJmG4&t=2792s)

## 新比赛和逐帧标注

17 场此前未进入结算动作实验的比赛，共冻结 108 个候选，其中 34 个存活输分、74 个预排赢分对照。三个输分回合有合格的连续 donk 画面，五个赢分回合同样通过采集门槛。未定位到准确直播结算、未提取的赢分对照及有明确画面排除理由的候选均留在 [采集审计](new_capture_audit.jsonl)。冻结发生在候选对应的目标镜头审查前。

| 比赛与地图 | 半场 | 存活输分 | 配对的存活赢分 | 口部可读性 |
| --- | --- | ---: | ---: | --- |
| FUT · Anubis | 下半场 | R23 | R20 | 两回合的耳麦遮挡唇线 |
| FUT · Anubis | 上半场 | R1 | R8 | 两回合的耳麦遮挡唇线 |
| 3DMAX · Overpass | 上半场 | R11 | R10 | 输分可读，赢分的画面下边缘与模糊遮挡唇线 |

FUT R10 和 3DMAX R9 也有连续画面，作为额外候选保留。3DMAX 官方归档使用同样的选手小窗和裁切。该半场其余五个存活赢分也完成时点审核，结算中出现其他选手机位或无选手小窗。两场比赛的来源可直接跳转至结算附近。 [FUT Anubis 转播](https://www.youtube.com/watch?v=pmyN2w-XNTQ&t=6328s) · [3DMAX 官方归档](https://www.youtube.com/watch?v=05xIaz_90i4&t=5276s)

8 个回合，每回合结算前后各 5 张，共 80 张主帧。最近端点间隔约 0.067–0.084 秒。加入延迟窗口、同回合等长参照和其中的中间帧后，共 214 张唯一源帧。遮住比分、击杀栏、选手文字和弹药信息后，逐张判读头部朝向、口部开合与能见度。协议和逐帧记录分别见 [处理协议](PROTOCOL.md) 与 [标签](frame_reviews.jsonl)。评阅者有一人，参与过原转播的时点和身份核对。

## 复算结果

三个配对来自两场独立系列赛。最近端点头部变化为输分 0/3、赢分 0/3。按独立系列计，输分和赢分各 0/2 场出现变化，精确 95% 区间均为 0%–84.2%。严格要求双方全部主帧都可读头部和口部时，本批符合条件的输赢配对为 0。该口径下无法估计口部输赢差异，也没有达到冻结模型独立验证的样本条件。

0.4 秒和 0.9 秒各有 8 个跨结算窗口、6 个合格的等时长非结算参照。每档有 1 个结算窗口看到抬头、6 个参照均未看到明确头部变化。两档变化来自同一个回合 FUT Anubis R23。3DMAX 的两个可采集赢分回合中，依次核对的非结算参照含换镜，保留缺失记录。口部可判读的 3DMAX R11 在两档的结算和参照均没有可见开合变化。

[可复算数据与结果](results.json)包含窗口、配对、序列和标签。原始转播截图、裁脸图和源画面证据保存在本地实验目录。公开特征可重跑如下。

```bash
uv run --with-requirements experiments/tog_survivor_readable_2026-12-10/requirements.txt \
  python scripts/analyze_tog_survivor_readable.py \
  experiments/tog_survivor_readable_2026-12-10 \
  experiments/tog_external_capture_2026-12-10/frozen_models.json
```
