# donk 情绪分类补采

[打开补采浏览页](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html) · [逐图 JSONL](frames.jsonl) · [分类统计](coverage.json) · [窗口审计](window_audit.jsonl)

## 每类 3,405 张的采集进度

本批新增 107 张，涉及 12 场系列赛的 12 个地图回合。按地图、回合和标签分组，新增 8 组。定向补采累计 232 张，与底库合计 10,490 张。其余类别合计还差 21,209 张。

| 分类 | 当前截图 | 本批新增 | 距目标 | 含此类的地图回合 |
|---|---:|---:|---:|---:|
| 专注 | 7,864 | 0 | 0 | 248 |
| 平静 | 1,813 | 15 | 1,592 | 143 |
| 紧张 | 352 | 35 | 3,053 | 39 |
| 愉快 | 174 | 16 | 3,231 | 31 |
| 受挫 | 115 | 8 | 3,290 | 19 |
| 激动 | 80 | 6 | 3,325 | 14 |
| 松了一口气 | 77 | 27 | 3,328 | 5 |
| 强烈挫败（疑似心态崩溃） | 15 | 0 | 3,390 | 1 |

合计包含底库各证据等级。逐帧依据和支持度独立存储，可按标签核对回合结算、击杀及比分。Dendele 的 27 张「松了一口气」沿用同一手枪局翻盘片段。强烈挫败保留 15 张、1 个独立片段。此次额外核看的 Vitality Mirage 第 5 回合在 1:4 时切向对手席和场馆远景，排除于入库。 [Vitality 原转播](https://www.youtube.com/watch?v=mNj0w7l64Aw&t=3232s)

### 本批实拍标注案例

- **NAVI · Nuke 第 8 回合 · 紧张**。赛况为 3:4，Spirit 处于 2v5。具名小窗连续可见鼓腮、抿嘴和抬下巴。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2372336_de_nuke_r8_tense)
- **Dendele · Cache 第 1 回合 · 松了一口气**。一度少两人，donk 五杀后的同一近景中，嘴角由收紧转为上扬。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2396924_de_cache_r1_relieved)

## 既往补采

[2026 年 12 月 9 日强烈挫败筛查与实拍案例](SEVERE_REVIEW.md)新增 5 张合格截图，均来自 G2 的既有片段。定向补采累计 125 张，原库与补采合计 10,383 张。

2026 年 12 月 8 日的均衡补采新增 51 张，均发生在结算后，涉及 13 个地图回合。两轮定向补采累计 120 张，结算前 24 张，结算后 96 张，涉及 23 个地图回合。与 10,258 张底库合计 10,378 张。

[补采浏览页](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html) · [逐图 JSONL](frames.jsonl) · [片段索引](episodes.jsonl) · [筛查窗口](window_audit.jsonl) · [分类计数](coverage.json)

## 2026 年 12 月 8 日的分类统计

| 分类 | 前次补采 | 当日新增 | 补采累计 | 补采覆盖回合 | 加上底库 |
|---|---:|---:|---:|---:|---:|
| 紧张 | 22 | 0 | 22 | 4 | 317 |
| 愉快 | 6 | 14 | 20 | 7 | 158 |
| 受挫 | 21 | 4 | 25 | 5 | 107 |
| 激动 | 8 | 20 | 28 | 9 | 74 |
| 松了一口气 | 8 | 13 | 21 | 3 | 50 |
| 强烈挫败（疑似心态崩溃） | 4 | 0 | 4 | 1 | 10 |

## 取样与核验

沿用主办方连续转播中的具名选手小窗和紧接结算的真人特写。核对身份、比分和原视频帧时间后，结合前后画面的笑容、嘴形、头部与手臂动作逐帧写观察，再用 Demo 的击杀、比分和存活人数差提供情境。同源同回合帧距原有样本至少 31 毫秒，同时校验文件哈希。此次重点找愉快、激动和松了一口气，也复核了连败、图点失分和个人阵亡的窗口。

2026 年 12 月 8 日筛查 49 个标注窗口，48 个成功解码，13 个有入库帧。其中 Nuke 对 Astralis 第 23 回合，以比分从 12:10 到 13:10 对齐官方完整版，并逐帧避开底库研究剪辑里已经收录的早段庆祝。新增的「松了一口气」帧来自 3 个回合，其中两个回合首次进入定向补采；标签保留为待复核推断。

「强烈挫败（疑似心态崩溃）」要求结算后多帧持续遮额或遮眼，叠加本人阵亡、连败或图点失分。截至 2026 年 12 月 8 日，共 1 个反应片段、10 帧。布达佩斯 Major 对 Vitality 的 Dust2 第 21 回合，虽可见低头和手扶额侧，但队伍镜头在结算超过 8 秒后才出现，按受挫收录 4 张。筛查标签记录镜头中可见的高强度反应及情境，未采集选手自评。

一次反应的多张图按同一地图回合分组。一次回合若出现不同标签，会在不同类别各计一次。数据按目标类别定向取样，保留批次以便区分自然频率和补采构成。

## 实拍标注案例

- **对 FURIA · Mirage 第 12 回合 · 激动**。比分 5:6，donk 三杀赢分。连续具名小窗可见张口、握拳及结算后的变化。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2389663_de_mirage_r12_excited) · [原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1519s)
- **对 Liquid · Dust2 第 21 回合 · 愉快**。donk 四杀结束地图。紧邻结算的队伍镜头可看到转头时的笑容与面颊抬起。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2378908_de_dust2_r21_pleased) · [原转播](https://www.youtube.com/watch?v=GZtuwxjTYPU&t=6193s)
- **对 Dendele · Cache 第 1 回合 · 松了一口气**。一度少两人，donk 五杀赢下手枪局。具名小窗之后的特写里，嘴角由收紧转为上扬。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2396924_de_cache_r1_relieved) · [原转播](https://www.youtube.com/watch?v=PtYHZZKLY80&t=3052s)
- **对 Astralis · Nuke 第 23 回合 · 松了一口气**。原转播连续记录 1v4 后比分跳到 13:10、张口庆祝和稍后出现的浅笑。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2382251_de_nuke_r23_relieved) · [原转播](https://www.youtube.com/watch?v=Px3E0ffCtjg&t=5666s)
- **对 Vitality · Dust2 第 21 回合 · 受挫**。面对赛点且已经连失六分。结果落实后，队伍镜头捕捉到低头与手遮额侧。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2388128_de_dust2_r21_frustrated) · [原转播](https://www.youtube.com/watch?v=4dIfPa0NrjY&t=8303s)
- **对 G2 · Anubis 第 28 回合 · 强烈挫败筛查**。第三次连续失分后，同一个具名镜头连续拍到抬手遮额或遮眼。 [逐帧标注](https://coralr-1.github.io/donk-cs2-facial-actions/targeted-emotion.html#2376879_de_anubis_r28_GuhAzualkcg_37756.890) · [原转播](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s)
