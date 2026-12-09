# 强烈挫败逐帧筛查

## 1win 图点失分后的实时近景

从原 100 场之外的 Demo 中筛出 110 个候选回合。为 40 个候选寻找转播时段，核看 11 场系列赛的 33 个真实结算及相邻画面。按原标准新增 **33 张、1 个独立片段**。全库强烈挫败累计 **48 张、2 个独立片段**。

ESL Pro League Season 24 对 1win 的 Anubis 第 22 回合。Spirit 已两连败并以 9:12 落后，donk 是本方最后存活者，剩余 3 名对手。Ax1Le 击杀 donk，比分从 9:12 到 9:13。Demo 中击杀与 `round_end` 同为 tick 211316。 [官方连续转播](https://www.youtube.com/watch?v=WgFF3k5YwQ8&t=5740s) · [Demo 清洗库](https://github.com/weyoung-open-lab/cs2-s-tier-demos/releases/tag/clean-v1)

5740.531 秒仍是 6 HP，击杀和新比分均在 5740.632 秒可见。原直播先切 1win，5744.446 秒切到 donk，拍到手掌盖住额头与眼部。抽取这一连续近景的 33 帧，时段为 5744.446–5745.517 秒，跨度 1.071 秒。按死亡下界计算，最后一张仍距死亡不到 5 秒。之后的遮挡画面作为近邻对照。 [逐图浏览](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2398742_de_anubis_r22_severe_frustration_candidate) · [击杀、结算与相邻帧时标](live_death_review.jsonl)

另外核对里约对 Vitality 的 Nuke 第 18 回合及阿斯塔纳对 FURIA 的 Overpass 加时第 27 回合。前者在实时结算镜头中抬手触碰口鼻，额眼可见。后者接近额部的画面在比分更新约 10 秒后。 [里约](https://www.youtube.com/watch?v=2U0OOT0ZddM&t=22533s) · [阿斯塔纳](https://www.youtube.com/watch?v=RV9oJnqqiPg&t=6674s) · [完整筛查结果](live_death_review.jsonl)

还核看了成都站对 Heroic 的 6 个回合。Overpass 第 20 回合的后续近景中，手在口部附近，前额与眼部保持可见。 [该回合结算](https://www.youtube.com/watch?v=jwR9ossMLlA&t=2565s) · [逐窗索引](live_death_review.jsonl)

2026 年 12 月 9 日，核看 31 场系列赛的 50 个地图回合窗口，其中 49 个回合是本次首次进入定向筛查。本轮新增 5 张强烈挫败标签截图，均来自已收录的 G2 Anubis 第 28 回合。新增独立片段 0 个。该轮结束时累计 15 张、1 个独立片段。

## 筛查条件

逐张核对同一场的真人小窗或结算特写、前后相邻帧、实际比分变动和 Demo 死亡、连败及图点。沿用原规则，结算后不超过 8 秒，同一连续镜头至少 3 张显示遮额或遮眼，持续至少 0.55 秒。本人阵亡须落在截图前可确认的 5 秒内，且进入本回合时已有两连败或面对对方图点。存在时序重放或遮挡时，记录筛查用图及原因。所有入库帧与同源同回合的旧帧相隔至少 31 毫秒，并校验图片哈希。该标签记录可观察动作与局势，暂无选手自评。

## 实拍案例

本轮保留 18 张额外核验截图，来自 4 个不同比赛回合。下方三类额外证据分别显示摘耳机、短暂遮额和官方回放。它们保存在筛查证据索引，排除于强烈挫败样本数。另保留一组 Astralis 赛后近景作为无持续遮挡的对照。

- **G2 · Anubis 第 28 回合**。加时 13:14 至 13:15，donk 阵亡并连输第三回合。右下具名小窗连续出现遮额动作，补帧归入原片段。 [浏览逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2376879_de_anubis_r28_GuhAzualkcg_37756.890) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
- **RED Canids · Mirage 第 21 回合**。从 8:12 到 8:13。chay 击杀 donk 后，donk 闭眼并双手拿住耳罩。手部动作止于耳罩。 [原转播](https://www.youtube.com/watch?v=8UuPdGKJACk&t=3214s)
- **NAVI · 卡托维兹 Nuke 第 14 回合**。比分从 7:6 到 7:7。donk 抬手掠过一只眼，随后摸耳机。动作未持续到 0.55 秒，且出现时距本人阵亡已超过 5 秒。 [原转播](https://www.youtube.com/watch?v=_qDmzafiNDM&t=8671s)
- **NAVI · 达拉斯 Nuke 第 19 回合**。比分从 11:7 到 11:8。jL 击杀 donk。能看到持续遮脸的特写位于 Intel 回放段，真实结算与回放分别留档。Demo 显示回合开始前为一连败，且对方未到图点。 [真实结算画面](https://www.youtube.com/watch?v=d3hius5abN8&t=4776s) · [原转播](https://www.youtube.com/watch?v=d3hius5abN8&t=4804s)
- **Astralis · 克拉科夫 Dust2 第 3 回合**。比分从 0:2 到 0:3。ryu 击杀 donk。结算后的真人特写眼神向下，额头和眼部一直可见。 [原转播](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=322s)

[逐帧筛查证据](severe_screening_evidence.jsonl) · [完整窗口筛查](window_audit.jsonl) · [计数](coverage.json)

## 香港站决赛的遮脸动作补查

追加筛查 4 场系列赛，逐段核对 27 个转播窗口。筛出 **19 张可见遮脸动作截图，分属 3 个地图回合**，另附 19 张判读对照帧。3 个回合均来自香港站同一场决赛。香港站这轮的严格标签新增 0 张。

| 地图回合 | Spirit 比分 | 击杀 donk | 遮脸动作截图 | 直播结算和动作 |
|---|---|---|---:|---|
| Ancient R16 | 7:8 → 7:9 | FalleN | 5 | [结算](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2231s) · [遮脸画面](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2261s) |
| Dust2 R18 | 5:12 → 5:13 | KSCERATO | 5 | [结算](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=5696s) · [遮脸画面](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=5708s) |
| Mirage R14 | 6:7 → 6:8 | yuurih | 9 | [结算](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=7570s) · [遮脸画面](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=7598s) |

- **Ancient R16**。结算后直播近景仅核实手贴口鼻附近；长时间遮额出现在带 REPLAY 的回放。Spirit 刚赢第 15 回合，未处于两连败或对方图点。 [击杀证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2230s) · [动作证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=2261s)

- **Dust2 R18**。FURIA 图点，Spirit 连输下半场的最后六回合。转播先切胜方和全景，首次看到 donk 捂脸约在结算 12 秒、本人阵亡 28 秒后。后侧视角可见手的位置，眉眼细节受遮挡。 [击杀证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=5681s) · [动作证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=5709s)

- **Mirage R14**。直播结算切到 FURIA。donk 的遮额出现在带 REPLAY 的片段；转播实时时间里，donk 已在结算约 10 秒前阵亡。 [击杀证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=7561s) · [动作证据](https://www.youtube.com/watch?v=FGK9LuXKm8g&t=7599s)

ESL 对 Aurora 的 Anubis 第 18 回合可作为对照，同回合确认 donk 在结算前阵亡，结算后约 8 到 9 秒才切到近景，可见低头但未看到持续遮脸。科隆半决赛地图结束后出现按头动作，镜头属于获胜的 Falcons。 [Aurora](https://www.youtube.com/watch?v=82y98I__G4o&t=10136s) · [Falcons](https://www.youtube.com/watch?v=XLlmc1hmklc&t=30989s) · [香港站对 G2](https://www.youtube.com/watch?v=OO6vlPylfxs&t=2885s)

按 `review_batch=hong_kong_cover_review_2026-12-09` 筛选逐图索引，可查看帧时间、真实比分翻转区间、击杀区间和画面来源。 [逐图动作核验](cover_action_review.jsonl) · [转播窗口](new_broadcast_screening.jsonl)
