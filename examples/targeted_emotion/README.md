# donk 六类情绪定向补采

已入库 69 张新的赛事转播真人截图，结算前 24 张、结算后 45 张，涉及 12 个地图回合，其中 3 个是首次收录。15 条片段记录按地图回合与标签计，若同一回合出现两种标签会生成两条记录。新增帧与原库 10,258 张可合并为 10,327 张。

[在线补采浏览页](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html) · [逐图 JSONL](frames.jsonl) · [片段索引](episodes.jsonl) · [筛查窗口](window_audit.jsonl) · [分类计数](coverage.json)

| 分类 | 新增截图 | 含该类别的回合 | 其中首次入库回合 | 两批合计截图 |
|---|---:|---:|---:|---:|
| 紧张 | 22 | 4 | 2 | 317 |
| 愉快 | 6 | 3 | 1 | 144 |
| 受挫 | 21 | 4 | 1 | 103 |
| 激动 | 8 | 2 | 0 | 54 |
| 松了一口气 | 8 | 1 | 0 | 37 |
| 强烈挫败（疑似心态崩溃） | 4 | 1 | 0 | 10 |

## 取样与核验

优先查找赛点、连败、阵亡、个人最后一杀以及人数劣势后赢分的窗口。查找清单共 95 个窗口，93 个成功解码，包含同回合的不同观察区间。15 个窗口有纳入帧，3 个窗口在逐图去重后没有剩余帧，其余解码窗口未获得可入库的目标标签。导播切人、手机剪辑或截取片段身份无法确认时不入库。确认为 donk 后，按头部、口型、抿嘴、笑容、手部动作和相邻帧变化记录表情证据，并对照 Demo 击杀、比分、连败与人数劣势。带时标的导播比分边界用于判定结算前后。击杀时间保留估计区间，时间不确定时保留先后待定。候选帧距原库同回合、同源截图不足 31 毫秒的 48 张已剔除。

「疑似心态崩溃」本批补入 4 张，均属于原先 BLAST World Final 对 G2 的 Anubis 第 28 回合。两批共 10 帧，独立片段仍为 1。该标签用于复核可见的遮额或遮眼动作与回合情境，选手主观感受未经评估。

此批按目标类别定向抽取。分析分布或比较指标时保留批次来源，连帧按同一地图回合或反应片段分组。

## 实拍标注案例

- **对 G2 · Ancient 第 21 回合 · 紧张**。Spirit 8:12 面对图点。具名小窗能看到 donk 在对枪、掉血到阵亡前后嘴形变化。 [在线逐帧](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2372739_de_ancient_r21_tense) · [原转播](https://www.youtube.com/watch?v=x4UNf8k__kk&t=36742s)
- **对 G2 · Ancient 第 21 回合 · 受挫**。同一回合失分后保留了低把握的受挫推断，头部动作与摘耳机相近，供复核。 [在线逐帧](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2372739_de_ancient_r21_frustrated) · [原转播](https://www.youtube.com/watch?v=x4UNf8k__kk&t=36764s)
- **对 Eternal Fire · Nuke 第 2 回合 · 松了一口气**。Spirit 曾少两名存活队员，donk 四杀后赢分。连续小窗里可见结算后嘴角由收紧转为上扬。 [在线逐帧](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2380072_de_nuke_r2_relieved) · [原转播](https://www.youtube.com/watch?v=Dc98p_8-rso&t=230s)
- **对 G2 · Anubis 第 28 回合 · 强烈挫败筛查**。第三次连续失分后，donk 在具名小窗内连续抬手遮额或遮眼。此次新增属于同一既有片段。 [在线逐帧](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2376879_de_anubis_r28_GuhAzualkcg_37756.890) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
