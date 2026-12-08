# 真人小窗与回合结算标注 · Round-end facecam annotations

回合结算采集共有 10,106 张 donk 转播真人截图的逐图标注，含 8,042 张结算前与 2,064 张结算后。112 个回合两侧均有截图，其中 111 个来自连续转播。公开数据含赛事录像链接、播放器时间、回合编号、脸框坐标、回合结果及可见动作。

[逐帧索引 · JSONL](round_end_facecam.jsonl) · [连续序列索引 · JSONL](round_end_sequences.jsonl) · [覆盖统计](round_end_facecam_coverage.json)

| 比赛与回合 | 结算前 | 结算后 |
|---|---|---|
| IEM Katowice 2025，Spirit–NAVI，Mirage R11 | 1361.122 秒，Spirit 4:6，具名小窗，未见明显张口。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1361s) | 1367.203 秒，Spirit 5:6，真人特写，张口、露齿、嘴角上扬。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1367s) |
| BLAST Fall Groups 2024，Spirit–HEROIC，Vertigo R20 | 6037.031 秒，具名小窗，未见明显张口。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6037s) | 6039.241 秒，同小窗，下巴抬高，口部无法判读。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6039s) |
| PGL Astana 2026，Spirit–The Huns，Dust2 R9 | 972.327 秒，正在交火，头朝画面右侧，口部无法判读。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=972s) | 975.313 秒，Spirit 回合胜利提示，小窗里可见抬手，口部无法判读。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=975s) |
| BLAST Spring Final 2024，Spirit–Virtus.pro，Ancient R3 | 32935.745 秒，Spirit 0:2，具名小窗，口部无法判读。[录像](https://www.youtube.com/watch?v=jCNmh8o1t70&t=32935s) | 32938.760 秒，Spirit 赢下该回合后的真人特写，张口、露齿、嘴角上扬。[录像](https://www.youtube.com/watch?v=jCNmh8o1t70&t=32938s) |
| PGL Major Copenhagen 2024，Spirit–FaZe，Mirage R17 | 2283.238 秒，Spirit 6:10，donk 21 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=2283s) | 2286.245 秒，Spirit 最后存活的 donk 阵亡，回合由 FaZe 拿下，小窗未切走。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=2286s) |
| PGL Major Copenhagen 2024，Spirit–FaZe，Mirage R18 | 约 2375.993 秒，Spirit 6:11，donk 具名小窗，交火时可见张口。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=2375s) | 约 2409.366 秒，Spirit 已追至 7:11，donk 存活，真人特写未见明显张口。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=2409s) |
| IEM Katowice 2025，Spirit–NAVI，Mirage R15 | 约 2052.013 秒，Spirit 7:7，具名小窗口部无法判读。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s) | 约 2052.747 秒，Spirit 以 7:8 落后，donk 存活，同一具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s) |
| BLAST Premier World Final 2024，Spirit–Vitality，Anubis R7 | 约 31514.170 秒，Spirit 4:2，具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=pgbESbkvZS4&t=31514s) | 约 31518.712 秒，Spirit 4:3，donk 存活，同一具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=pgbESbkvZS4&t=31518s) |
| BLAST Premier World Final 2024，Spirit–G2，Anubis R28 | 约 37755.436 秒，Spirit 13:14，donk 具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37755s) | 约 37756.218 秒，G2 以 15:13 赢下地图，同一具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37756s) |
| ESL Pro League S20，Spirit–MIBR，Anubis R23 | 约 7923.881 秒，Spirit 10:12，donk 具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=uCL9b3LVSpc&t=7923s) | 约 7924.564 秒，Spirit 追至 11:12，donk 100 HP，同一具名小窗未见明显张口。[录像](https://www.youtube.com/watch?v=uCL9b3LVSpc&t=7924s) |

## 回合前后连续序列

### 万张版本中的连续标注案例 · 2026-12-08

在 27 个已有回合的连续官方转播中补入 985 张实际解码帧。每帧保留原始时间戳、结算阶段和可见动作。FURIA Mirage 第 9 回合从 2:6 追到 3:6。1159.141 秒的具名小窗未见明显张口，1173.456 秒可见张口和抬手。该系列赛是 2026 年 IEM Kraków。 [结算前原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1159s) · [结算后原转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1173s)

MOUZ Ancient 第 4 回合由 0:3 到 0:4。4065.933 和 4066.483 秒均未见明显张口。两张截图中的小窗均显示 donk。 [回看比分结算](https://www.youtube.com/watch?v=sEtPS8BK33I&t=4065s)

当前 297 个序列引用 12,706 张，有 62 个序列达到同一小窗前后各至少 11 张。

### 新增交火回合中的张口标注 · 2026-12-08

本批补入 11 个此前无截图的回合、214 张结算前图。Virtus.pro Ancient 第 6 回合，33493.717、33493.900、33494.083 秒连续三帧可见 donk 张口和朝画面右侧转头。当时 Spirit 以 3:2 领先，回合结算后是 3:3。 [观看原转播](https://www.youtube.com/watch?v=jCNmh8o1t70&t=33493s)

当前 270 个序列引用 11,720 张，有 62 个序列达到同一小窗前后各至少 11 张。

### 同地图下半场的存活输赢对照 · 2026-12-08

以已核验的比分边界补足 23 个回合的具名小窗连续段，去重后增加 796 张。NAVI Mirage 下半场的第 13 回合与第 15 回合，Demo 均记录 donk 存活，分别赢分与失分。第 13 回合 1771.750 秒无明显张口，1772.090 秒嘴部无法判读。第 15 回合的 2052.627 秒与 2052.747 秒均无明显张口。两个回合的结算附近可见血量分别为 52 和 8。 [观看赢分回合](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1771s) · [观看失分回合](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s)

当前 259 个序列引用 11,506 张，有 62 个序列达到同一小窗前后各至少 11 张。

### Demo 交火定位后核对正式转播的新增回合 · 2026-12-08

本批补入 25 个先前没有截图的回合，新增 1,033 张逐图标注。MOUZ Ancient 第 4 回合，Spirit 从 0:3 到 0:4。4066.200 秒无明显张口，4066.383 秒已更新比分，4067.117 秒下巴比结算前高，嘴部判为无法判读。逐图索引的精确时间保留至毫秒。[观看 MOUZ 赛事转播](https://www.youtube.com/watch?v=sEtPS8BK33I&t=4066s)

FURIA Mirage 第 9 回合，Spirit 由 2:6 追到 3:6。1172.438 秒已显示新比分，1173.172 秒的具名小窗可见张口。此例来自 2026 年的转播。[观看 FURIA 赛事转播](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1172s)

当前 236 个序列引用 10,121 张，有 59 个序列达到同一小窗前后各至少 11 张。

10 个此前没有截图的回合增加 237 张具名实战小窗，其中结算前 218 张、结算后 19 张。用邻近已知回合和 Demo 时间寻找候选窗口，由直播 HUD 确认结算阶段。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| G2，Mirage R20 | 6044.867 秒，Spirit 11 比 8，donk 80 HP，脸朝画面右侧，未见明显张口。 [原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6044s) | 6045.051 秒，Spirit 12 比 8，donk 80 HP，脸朝画面右侧，未见明显张口。 [原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6045s) |

当前 211 个序列引用 9,088 张，有 59 个序列达到同一小窗前后各至少 11 张。

第二批从 20 个已有回合扩展正式转播画面，新增 549 张具名小窗，结算前 541 张，结算后 8 张。各图保留对应的结算阶段和录像时间点。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| Astralis，Dust2 R1 | 97.498 秒，0 比 0，未见明显张口，头朝画面左侧。 [原转播](https://www.youtube.com/watch?v=FXfmhitoqMI&t=97s) | 100.835 秒，Spirit 0 比 1，小窗里可见抬手，口部无法判读。 [原转播](https://www.youtube.com/watch?v=FXfmhitoqMI&t=100s) |
| MOUZ，Mirage R10 | 4033.104 秒，Spirit 6 比 3，头朝画面右侧，未见明显张口。 [原转播](https://www.youtube.com/watch?v=-yc_2pKk2M4&t=4033s) | 4052.358 秒，Spirit 7 比 3，小窗里可见张口。 [原转播](https://www.youtube.com/watch?v=-yc_2pKk2M4&t=4052s) |

当前 201 个序列引用 8,851 张，有 59 个序列达到同一小窗前后各至少 11 张。

本批从 23 个已有回合的官方转播继续截帧，新增 731 张具名对战小窗，其中 713 张在结算前，18 张在结算后。新图保留实际解码时间、可见动作及相邻画面的比分更新时间。7 个已有序列按加入的新帧刷新了最近帧引用。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| 哥本哈根 Major，FaZe，Mirage R14 | 1854.659 秒，Spirit 5 比 8，未见明显张口，头朝画面右侧。 [原转播](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1854s) | 1868.208 秒，Spirit 6 比 8，未见明显张口，头朝画面右侧。 [原转播](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1868s) |
| ESL Pro League S22，G2，Mirage R13 | 5126.784 秒，Spirit 8 比 4，头朝画面右侧，口部无法判读。 [原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5126s) | 5132.889 秒，Spirit 9 比 4，donk 抬手，口部无法判读。 [原转播](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5132s) |

当前 181 个序列引用 7,742 张，有 56 个序列达到同一小窗前后各至少 11 张。

利用已核实的赛中截图和回合读秒定位结算窗口，新增 236 张具名对战小窗。FaZe Nuke 第一回合结算前 59 张，目标小窗先于比分更新切走。Falcons Nuke 第一回合结算后 4 张，其中 119.159 秒可见张口、脸朝画面右侧及抬手。两例在本批均只取得一侧，逐帧索引保留实际的结算阶段。 [FaZe 时间点](https://www.youtube.com/watch?v=29fMfuSf6gA&t=125s) · [Falcons 时间点](https://www.youtube.com/watch?v=mzRUzg6iWQ0&t=119s)

当前 158 个序列引用 5,765 张，有 47 个序列达到同一小窗前后各至少 11 张。

残局补充新增 429 张，结算前 314 张、结算后 115 张。本批 4 个序列在同一具名小窗的结算两侧各达至少 11 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| Aurora Anubis R9 | 4099.035 秒，Spirit 3:5，口部被麦克风部分遮挡。共 55 张。 [录像](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4099s) | 4100.373 秒，Spirit 3:6，可见下巴抬高，口部无法判读。共 13 张。 [录像](https://www.youtube.com/watch?v=UTCvI0LwSbI&t=4100s) |
| HEROIC Ancient R10 | 1097.716 秒，Spirit 6:3，donk 张口。共 24 张。 [录像](https://www.youtube.com/watch?v=HT1fKMTRRck&t=1097s) | 1100.936 秒，Spirit 7:3，可见张口、嘴角上扬和下巴抬高。共 25 张。 [录像](https://www.youtube.com/watch?v=HT1fKMTRRck&t=1100s) |

当前 148 个序列引用 5,529 张，有 47 个序列达到同一小窗前后各至少 11 张。

中后段补充新增 207 张，其中 149 张对应 Spirit 结算前落后。以下两例均使用转播持续显示的具名对战小窗，由比分更新确定结算前后。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| NAVI Dust2 R17 | 2484.402 秒，Spirit 4:12，口部无法判读。结算前共 32 张。 [录像](https://www.youtube.com/watch?v=nrBsKtLoQko&t=2484s) | 2485.744 秒，Spirit 5:12，donk 存活，小窗可见下巴抬高。结算后共 19 张。 [录像](https://www.youtube.com/watch?v=nrBsKtLoQko&t=2485s) |
| Astralis Dust2 R27 | Spirit 14:12，结算前 38 张。 [录像](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=4044s) | Spirit 15:12，结算后 9 张。 [录像](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=4046s) |

当前 136 个序列引用 5,100 张，有 43 个序列达到同一小窗前后各至少 11 张。

本批新增 624 张具名对战小窗，结算前 409 张、结算后 215 张。7 个新序列达到同一小窗两侧各至少 11 张。逐图保留转播时间戳、比分更新区间和可见面部动作。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| NAVI Nuke R8 | 3115.556 秒，Spirit 3:4，未见明显张口。结算前共 56 张。 [录像](https://www.youtube.com/watch?v=d3hius5abN8&t=3115s) | 3117.836 秒，Spirit 3:5，同一小窗中下巴抬高，未见明显张口。结算后共 16 张。 [录像](https://www.youtube.com/watch?v=d3hius5abN8&t=3117s) |
| Astralis Overpass R5 | Spirit 1:3，结算前收录 60 张。 [录像](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=4904s) | Spirit 1:4，导播保留 donk 小窗，结算后收录 14 张。 [录像](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=4905s) |
| DENDELE Ancient R8 | Spirit 2:5，结算前收录 24 张。 [录像](https://www.youtube.com/watch?v=PtYHZZKLY80&t=1008s) | Spirit 3:5，结算后收录 14 张。 [录像](https://www.youtube.com/watch?v=PtYHZZKLY80&t=1010s) |

当前 130 个序列引用 4,893 张，有 42 个序列达到同一小窗前后各至少 11 张。

第八批复核 9 个回合的 953 张原始转播候选图，新增 366 张具名真人小窗，结算前 292 张、后 74 张。Astralis Dust2 R1 同一小窗有结算前 37 张、后 17 张。MOUZ Dust2 R2 跨过比分更新的同一小窗前 12 张、后 19 张。 Complexity Dust2 R2 使用炸弹引爆画面的比分，将结算限定在 2143.233 至 2143.867 秒。 [结算时的原转播](https://www.youtube.com/watch?v=gniZFHYROB0&t=2143s)

| 回合 | 结算前 | 结算后 |
|---|---|---|
| MOUZ Dust2 R2 | 197.781 秒，Spirit 1:0，donk 29 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=JqO4uSfsMxE&t=197s) | 199.516 秒，Spirit 2:0，donk 29 HP，可见张口及抬高下巴。[录像](https://www.youtube.com/watch?v=JqO4uSfsMxE&t=199s) |
| TYLOO Anubis R10 | 1621.363 秒，Spirit 7:2，donk 25 HP，可见张口。[录像](https://www.youtube.com/watch?v=y1Le5Y_9IbI&t=1621s) | 1621.497 秒，Spirit 7:3，donk 25 HP，同一小窗可见张口。[录像](https://www.youtube.com/watch?v=y1Le5Y_9IbI&t=1621s) |

当前 114 个序列引用 4,269 张，有 35 个序列达到同一小窗前后各至少 11 张。

第七批复核 9 个回合的 1,013 张原始转播帧，新增 225 张具名真人小窗，结算前 151 张、后 74 张。MOUZ Dust2 R5 的同一小窗序列结算前 40 张、后 42 张，Eternal Fire Nuke R2 为 51 / 12 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| MOUZ Dust2 R5 | 4157.017 秒，Spirit 0:4，donk 41 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=5XRoifLuVvQ&t=4157s) | 4161.550 秒，Spirit 1:4，donk 41 HP，可见张口、抬手。[录像](https://www.youtube.com/watch?v=5XRoifLuVvQ&t=4161s) |

原定 100 场中，目前有 97 场取得合格对战镜头。伦敦站小组赛的三场仍待找到真人对战镜头。对单场回放、替代语言录像和当天完整直播的正常对战画面进行抽查，选手区均显示静态人像条。 [FURIA 全天回放](https://www.youtube.com/watch?v=Bh1RT7eBVOM&t=35000s) · [Liquid 全天回放](https://www.youtube.com/watch?v=XWsV7ubbw_w&t=24100s) · [G2 全天回放](https://www.youtube.com/watch?v=Znm1s7ofvuQ&t=35900s)

补核 PARI Esports CS 的三场俄语完整转播。保留了七张比赛地图上的 97 个有图抽查点，其中 24 处是交火期间的具名 donk 静态人像，例如 FURIA Mirage 33103 秒、Liquid Dust2 8595 秒和 G2 Dust2 35208 秒。可见真人的切镜片段缺少可核验的同屏对战画面。本次新增合格小窗为 0。 [FURIA 俄语回放](https://live.vkvideo.ru/pari_esports_cs/record/57a83792-196f-455c-b2e8-ca9b46e8e5bc) · [Liquid 俄语回放](https://live.vkvideo.ru/pari_esports_cs/record/760d0075-86c6-4822-8dd2-5eeaf1810ade) · [G2 俄语回放](https://live.vkvideo.ru/pari_esports_cs/record/8829b25d-5e7b-420b-bb6b-1e0c62f3a672)

当前 105 个序列引用 3,903 张，有 33 个序列达到同一小窗前后各至少 11 张。

第六批复核 18 个回合的 2,024 张原始转播帧，新增 426 张具名真人小窗，结算前 265 张、后 161 张。18 条扩充序列引用 846 张，其中 420 张复用同一录像同一回合的已入库近邻图。G2 Mirage R14（46 / 24）与 R21（51 / 14）两组均处于同一张地图同半场，donk 存活至结算，分别为 Spirit 赢分与失分。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| G2 Anubis R28 | 37755.633 秒，Spirit 13:14，donk 46 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37755s) | 37757.367 秒，Spirit 13:15，donk 阵亡，同一具名小窗可见双臂抬起。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s) |
| NAVI Mirage R15 | 2052.627 秒，Spirit 7:7，donk 8 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s) | 2052.896 秒，Spirit 7:8，donk 8 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s) |

当前 96 个序列引用 3,473 张，有 31 个序列达到同一小窗前后各至少 11 张。

第五批复核 4 个回合的 390 张原始转播帧，新增 67 张具名真人小窗，结算前 62 张、后 5 张。RED Canids Ancient R4 的具名小窗跨过比分更新，前 14 张、后 5 张。 [原始转播](https://www.youtube.com/watch?v=8UuPdGKJACk&t=3680s)

当前 78 个序列引用 2,627 张，有 23 个序列达到同一小窗前后各至少 11 张。

第四批复核 10 个回合的 900 张原始转播帧，新增 363 张具名真人小窗，结算前 231 张、后 132 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| G2 Anubis R2 | 158.358 秒，Spirit 1:0，donk 24 HP，可见张口。[录像](https://www.youtube.com/watch?v=gjt8GM7yWyM&t=158s) | 158.492 秒，Spirit 2:0，donk 24 HP，口仍张开。[录像](https://www.youtube.com/watch?v=gjt8GM7yWyM&t=158s) |
| 9z Overpass R6 | 689.228 秒，Spirit 5:0，donk 77 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=1Wca4z5ELmk&t=688s) | 689.763 秒，Spirit 6:0，donk 77 HP，可见张口。[录像](https://www.youtube.com/watch?v=1Wca4z5ELmk&t=689s) |

当前 74 个序列引用 2,560 张，有 23 个序列达到同一小窗前后各至少 11 张。

第三批复核 12 个回合的 1,080 张官方转播候选图。新增 428 张具名真人小窗，结算前 342 张、结算后 86 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| Falcons Anubis R11 | 1460.615 秒，Spirit 5:5，未见明显张口。[录像](https://www.youtube.com/watch?v=fmHU01rVThM&t=1460s) | 1461.819 秒，Spirit 5:6，donk 阵亡，抬下巴并张口。[录像](https://www.youtube.com/watch?v=fmHU01rVThM&t=1461s) |
| FURIA Mirage R12 | 1518.901 秒，Spirit 5:6，donk 29 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1518s) | 1520.102 秒，Spirit 6:6，donk 29 HP，张口、露齿及抬手。[录像](https://www.youtube.com/watch?v=JUQ92xiQsC4&t=1520s) |

当前 64 个序列引用 2,197 张，有 19 个序列达到同一小窗前后各至少 11 张。

本批复核 12 个窗口的 1,080 张候选图，在 9 个回合新增 314 张具名真人小窗。结算前 233 张、后 81 张。累计 52 个序列引用 1,769 张，17 个序列在同一小窗的结算两侧各达至少 11 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| FaZe Mirage R7 | 1021.113 秒，Spirit 3:3，donk 100 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1021s) | 1021.247 秒，Spirit 3:4，donk 100 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1021s) |
| MIBR Anubis R22 | 7881.311 秒，Spirit 9:12，donk 59 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=uCL9b3LVSpc&t=7881s) | 7881.445 秒，Spirit 10:12，donk 59 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=uCL9b3LVSpc&t=7881s) |
| PARIVISION Anubis R12 | 32603.033 秒，Spirit 3:8，donk 31 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=YnPMPTu8Ypo&t=32603s) | 32603.167 秒，Spirit 3:9，donk 阵亡，同一小窗口部无法判读。[录像](https://www.youtube.com/watch?v=YnPMPTu8Ypo&t=32603s) |

第一批复核 16 个回合的 1,577 张原始转播帧，新增 592 张具名真人小窗。结算前 372 张、后 220 张。该批完成时有 43 个序列引用 1,455 张，其中 15 个序列在同一具名小窗中结算前后各有至少 11 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| MOUZ Ancient R7 | 8605.719 秒，Spirit 1:5，donk 58 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=8605s) | 8605.853 秒，Spirit 1:6，donk 58 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=Kga4y3VD6n0&t=8605s) |
| TYLOO Anubis R20 | 3213.851 秒，Spirit 10:9，donk 39 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=y1Le5Y_9IbI&t=3213s) | 3213.985 秒，比分变为 10:10，donk 0 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=y1Le5Y_9IbI&t=3213s) |
| Wildcard Nuke R21 | 6833.406 秒，Spirit 11:9，donk 100 HP，未见明显张口。[录像](https://www.youtube.com/watch?v=jMztxDDUOcg&t=6833s) | 6833.540 秒，转播显示炸弹引爆，随后 Wildcard 加一分，donk 小窗仍显示 100 HP。[录像](https://www.youtube.com/watch?v=jMztxDDUOcg&t=6833s) |

上一批复核 8 个回合的 575 张候选图，新增 152 张，结算前 38 张、后 114 张。新增 8 个序列引用 165 张，其中 13 张引用此前已入库的近邻图。该批完成时有 27 个序列引用 745 张，6 个回合在同一具名小窗中结算前后各有至少 11 张。

| 本批案例 | 结算前 | 结算后 |
|---|---|---|
| RED Canids Ancient R21，Spirit 赢分 | 5800.937 秒，Spirit 12:8，69 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=8UuPdGKJACk&t=5800s) | 5801.726 秒，Spirit 13:8，42 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=8UuPdGKJACk&t=5801s) |
| HEROIC Vertigo R20，Spirit 落后赢分 | 6037.920 秒，Spirit 8:11，58 HP，具名小窗口部无法判读。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6037s) | 6043.817 秒，Spirit 9:11，结算后约 5.82 秒的个人特写可见张口。[录像](https://www.youtube.com/watch?v=kMuQS-qjC3o&t=6043s) |
| G2 Anubis R28，Spirit 加时失分 | 37754.840 秒，Spirit 13:14，46 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37754s) | 37757.923 秒，Spirit 13:15，donk 阵亡，真人小窗在右下，可见抬手。[录像](https://www.youtube.com/watch?v=GuhAzualkcg&t=37757s) |

Astralis Dust2 R21 和 Falcons Anubis R28 这批只有结算后的可用镜头。两回合各有 20 张和 37 张。 [Astralis 转播](https://www.youtube.com/watch?v=0EQLBOYgNaY&t=3195s) · [Falcons 转播](https://www.youtube.com/watch?v=fmHU01rVThM&t=3910s)

此前复核 10 个回合的 416 张候选图，新增 259 张，结算前 111 张、结算后 148 张。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| The Huns Dust2 R13 | 24 张。1481.909 秒，Spirit 7:5，donk 12 HP，口部无法判读。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=1481s) | 32 张。1482.537 秒，Spirit 8:5，同一小窗显示 12 HP。[录像](https://www.youtube.com/watch?v=BndocpduWU0&t=1482s) |
| FaZe Mirage R14 | 13 张具名对战小窗，Spirit 5:8。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1866s) | 24 张同类小窗，Spirit 6:8，donk 63 HP。[录像](https://www.youtube.com/watch?v=sCdEw2uvXmU&t=1867s) |

在 BLAST Open London 2025 对 FURIA、Liquid 与 G2 的三场小组赛中，已抽查的对战画面使用静态人像，某些暂停显示真实选手镜头。这三场仍待找到对战期间的合格画面。 [BLAST 赛事总表](https://blast.tv/cs/tournaments/open-2025-season-2/match) · [Liquid Maincast 第二图](https://www.youtube.com/watch?v=YSvMjtwSswI&t=168s) · [G2 PARI 俄语转播](https://www.youtube.com/watch?v=KHX9SmxMjKY&t=67s)

上一批复核 9 个回合的 407 张候选截图，新增 232 张，序列引用 282 张。每个回合按 `vod_s` 升序保存，镜头片段、采样间隔和复用情况见 `segment`、`sampling_gap_s` 和 `reused`。逐帧动作通过 `image_id` 连接逐帧索引。同一回合中的帧在分析时应按回合分组。

| 对手与回合 | 赛果 | 同一具名小窗的结算前 / 后 |
|---|---|---|
| MOUZ Dust2 R5 | 赢分 | 22 / 22，局内 41 HP 至结算后。由 0:4 追至 1:4 后，仍可看到抬手动作。[录像](https://www.youtube.com/watch?v=5XRoifLuVvQ&t=4157s) |
| G2 Mirage R14 | 赢分 | 19 / 13，之后切到团队镜头。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5219s) |
| G2 Mirage R21 | 失分 | 20 / 11，结算两侧小窗均为 100 HP。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6189s) |
| Wildcard Nuke R25 | 赢分 | 20 / 11，之后另有 17 张个人特写，按镜头分段。[录像](https://www.youtube.com/watch?v=jMztxDDUOcg&t=7299s) |

另有 FaZe、MIBR、NAVI、Vitality 与 Aurora 五个序列保留了原有切镜、遮挡或帧数不足时的时间缺口。 [连续序列索引](round_end_sequences.jsonl)

## G2 Mirage 下半场存活输赢对照

新增 50 张，其中 12 张处于结算前，38 张处于结算后。G2 Mirage 的第 13、14 回合均为赢分，且与此前失分的第 21 回合在同一地图、半场和阵营。三个回合开局时 Spirit 都领先，donk 都活至结算。两次比较共用失分的第 21 回合。

| 回合 | 前次选用的结算前具名小窗 | 前次选用的结算后具名小窗 |
|---|---|---|
| R13 赢分 | 5127.382 秒，Spirit 8:4，口部无法判读。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5127s) | 5130.458 秒，Spirit 9:4，口部无法判读。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5130s) |
| R14 赢分 | 5219.390 秒，Spirit 9:4，约 −0.27 秒，未见明显张口。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5219s) | 5220.042 秒，Spirit 10:4，约 +0.38 秒，未见明显张口。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=5220s) |
| R21 失分 | 6188.208 秒，Spirit 12:8，口部无法判读。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6188s) | 6191.049 秒，Spirit 12:9，口部无法判读。[录像](https://www.youtube.com/watch?v=-emWI_4Sm1s&t=6191s) |

Vitality Anubis 第 8 回合失分后补到 12 张团队镜头。比分变成 4:4 后，约 +7.81 秒可见 donk 张口且手抬到耳机。 [Vitality R8 转播](https://www.youtube.com/watch?v=pgbESbkvZS4&t=31678s)

## 对战小窗与结算后案例

此前一批纳入 47 张。其中 16 张处于结算前，31 张处于结算后。两侧均有画面的新增回合包括 OG Dust2 R15、Wildcard Nuke R15 和 Liquid Dust2 R21。

| 回合 | 结算前 | 结算后 |
|---|---|---|
| OG，Dust2 R15 | 5184.457 秒，Spirit 11:3，donk 20 HP，具名小窗下口部无法判读。[录像](https://www.youtube.com/watch?v=0UGkrQ6scFc&t=5184s) | 5193.443 秒，Spirit 12:3。个人特写可见张口、牙齿及上扬的嘴角。[录像](https://www.youtube.com/watch?v=0UGkrQ6scFc&t=5193s) |
| Wildcard，Nuke R15 | 6030.127 秒，Spirit 10:4，donk 9 HP，小窗里口部无法判读。[录像](https://www.youtube.com/watch?v=jMztxDDUOcg&t=6030s) | 6038.528 秒，Spirit 10:5，结算后个人特写可见张口。[录像](https://www.youtube.com/watch?v=jMztxDDUOcg&t=6038s) |
| Liquid，Dust2 R21 | 6177.001 秒，Spirit 12:8，donk 3 HP，交火中口部无法判读。[录像](https://www.youtube.com/watch?v=GZtuwxjTYPU&t=6177s) | 6192.561 秒，约结算后 14.80 秒。地图 13:8 已结束，团队镜头可见张口、牙齿和嘴角上扬。[录像](https://www.youtube.com/watch?v=GZtuwxjTYPU&t=6192s) |

## 后段与加时赢分

新增 52 张赢分回合截图。MIBR Anubis R23、Wildcard Nuke R25 和 R26 都有结算前、后 1 秒内的同类小窗。Wildcard R29 的局内截图与结算后特写之间有时间间隔和导播切换。 [MIBR 结算前后](https://www.youtube.com/watch?v=uCL9b3LVSpc&t=7923s) · [Wildcard R25 结算前后](https://www.youtube.com/watch?v=jMztxDDUOcg&t=7299s) · [Wildcard R26 结算前后](https://www.youtube.com/watch?v=jMztxDDUOcg&t=7408s)

## 落后失分与地图赛点

本轮新增 60 张失分回合截图的逐图标注。新增前后图的有 G2 Anubis R28、Aurora Dust2 R20、FURIA Train R20、NAVI Mirage R21 与 MOUZ Dust2 R20。前三个回合都有距结算前、后 1 秒内的同类小窗。G2 地图结束约 4.30 秒后，个人特写另记录到张口。 [G2 结算后特写](https://www.youtube.com/watch?v=GuhAzualkcg&t=37760s) · [Aurora 结算前后](https://www.youtube.com/watch?v=bTAESxrgHOI&t=2835s) · [FURIA 结算前后](https://www.youtube.com/watch?v=zVJErtv8QuI&t=2814s)

## 同半场存活输赢对照

此前两批共新增 133 张。对 NAVI 的 Mirage R13 赢分与 R15 失分，两回合均从平分开始，donk 都活到结算，且每侧有距结算 10 秒以内的具名小窗。另有 G2（Mirage R19、R21）、The Huns（Dust2 R13、R18）和 Wildcard（Nuke R21、R23）的同半场存活输赢对照。三组新回合结算前的最近图分别距结算约 39、41 和 97 秒。Vitality 的 Anubis R2 赢分与 R7 失分也有结算前后 10 秒内的同类具名小窗，donk 均存活。 [NAVI 赢分回合](https://www.youtube.com/watch?v=_qDmzafiNDM&t=1767s) · [NAVI 失分回合](https://www.youtube.com/watch?v=_qDmzafiNDM&t=2052s)

## 学术研究剪辑中的回合前后

PGL Astana 2025 决赛，Spirit 对 Astralis，Nuke R23。结算前比分 12:10，donk 具名小窗的口部无法判读。结算后特写可见双臂抬起、张口、牙齿和上扬的嘴角。两批共 70 张图，均取自同一回合。第二批取样点错开 0.25 秒，保留每帧的剪辑时间。原赛事转播由 PGL 制作，研究剪辑来自 NJU-LINK 的 AVSCapBench，数据集发布许可为 CC BY-NC-SA 4.0。 [研究剪辑 175](https://huggingface.co/datasets/NJU-LINK/AVSCapBench/blob/07103541b01018d5f3a0a7b2d42faf9390ee2237/videos/175.mp4) · [AVSCapBench 论文](https://arxiv.org/abs/2607.12820) · [原转播结算前](https://www.youtube.com/watch?v=Px3E0ffCtjg&t=5643s) · [原转播结算后](https://www.youtube.com/watch?v=Px3E0ffCtjg&t=5655s)

For `edited_broadcast_clip` records, `source_clip_time_s` and `vod_s` refer to the clip timeline. The clip places a post-round shot before the gameplay. The round-end time bracket and time offset are null for these records. `source_verification_url` locates the corresponding round phase in the original broadcast.

`before_round_end` and `after_round_end` refer to the end of the indexed round. `camera_context` distinguishes an in-game playercam, a post-round individual close-up, and a post-round team shot with a trackable donk face. `mouth_signal` may be `open`, `no_obvious_opening`, or `unclear`. The round-end time bracket uses reviewed before and after frames or independently observed HUD evidence. `seconds_from_end` is relative to an estimate within that bracket. A null value indicates insufficient timing evidence. The dataset records visible actions and retains uncertain observations. For captured playback frames with `vod_capture_range_s`, the field brackets the screenshot between two player time readings. `vod_s` is the midpoint. Decoded source frames carry the original presentation timestamp as the numerator and denominator in `source_video_pts`, plus the broadcast format in `source_video_format`. The frame index and round-end bounds preserve gaps between the end of a round and the nearest usable player shot.

The collection target is 10,000 images. The round-end index contains 10,106 unique frames in addition to 152 previously verified in-play images, for 10,258 images in the local archive. Images remain in the local research archive.
