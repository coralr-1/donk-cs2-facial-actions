# 十人小窗的跨赛事测试与图像消融

本批新增 Fragadelphia 19 的四个系列赛、11 张地图。已检验的十人同屏数据合计 582 个可用回合。EWC 的 445 回合来自此前的两届赛事，外部测试新增 137 回合。Fragadelphia 19 的比赛没有 donk，不能把这些回合算作他的个人照片。研究目标是判断转播小窗里保留了多少胜负信息。没有使用情绪标签。

## 直接查看

| 方法 | EWC 2026 两场四分之一决赛 · 65 | EWC 2025 · 103 | Fragadelphia 19 · 137 | 去掉发现来源决赛 · 79 |
|---|---:|---:|---:|---:|
| 彩色小窗计数 | 93.1% | 95.6% | 50.4% | 50.6% |
| HOG 加 RGB 直方图 | 92.3% | 76.7% | 54.0% | 55.7% |
| ResNet-18 | 90.8% | 95.1% | 48.2% | 50.6% |
| ViT-B/16 | 90.8% | 96.1% | 39.4% | 41.8% |

表中计分按每回合正确 1 分、平局半分、错误 0 分。最后一列是第三列的子集。查看 [EWC 汇总](vision_summary.csv)、[外部汇总](frag_summary.csv)、[EWC 每系列赛](vision_series.csv) 与 [缺失回合边界](transfer_bounds.csv)。分数描述这些录像上的表现。比赛、选手、布局和编码同时更换，无法单独归因给制作商。

## 来源与筛选

[筛查记录](search_frag.csv)含 54 条候选录像的 162 个位置，其中 138 个成功解码。另有同一条英国赛事录像的 36 个加密抽查位置。先在 [M80 对 KOLESIE 决赛](https://www.youtube.com/watch?v=2U95J9Sov7M) 发现该布局，随后固定这场及 [BlueJays 对 KOLESIE](https://www.youtube.com/watch?v=soPaYlVlFxU)、[M80 对 Fluxo](https://www.youtube.com/watch?v=aBmAhAvs-UY)、[Fluxo 对 Marsborne](https://www.youtube.com/watch?v=0fGJL2mH7G8)。[St. Clair College](https://stclairsaints.ca/news/fragadelphia19) 记录了当地转播与后台制作人员的参与。[EWC 制作报道](https://www.svgeurope.org/blog/headlines/esports-world-cup-2025-saudi-team-falcons-defend-title-as-broadcast-production-ramps-up-the-game/)介绍 EFG 的制作职责。未核实两项赛事的图形供应商是否完全独立。

1. [候选表](frag_candidates.csv)逐地图给出 HLTV 记录。series 11 至 14，12 为发现布局的决赛。won 指 team1 赢分，before_a 和 before_b 是结算前比分。用 key 连接 [筛选表](frag_eligible.csv)。228 个常规回合中 35 个未核实比分变化，56 个未通过两队小窗检查，137 个通过。见 [各地图分母](frag_coverage.csv)。未接入此次外部赛事的 Demo，无法验证 tick 延迟。
2. attempt_s 是粗略搜索时刻，pre_time_s 是转播最后一个旧比分采样时刻，单位秒。[十帧表](frag_sequence.csv)含 193 个对齐回合共 1,930 张截图的哈希、时间和席位相似度。[数字距离](frag_digits.csv)用于复核左右两侧的比分，L 和 R 各取距离最小的数字。offset 从 −4 到 0 是旧比分，1 到 5 是新比分，每隔 1/15 秒取样一次。以席位姓名条与该系列赛同位置中位模板的中心化相关性不低于 0.65 为条件，十个位置、十个时点都要通过。AI 查看保留布局，未做独立双人标注。
3. [主要小窗](frag_tiles.csv)在 offset 0 取 1,370 个中央 64 × 48 像素区域。bank 等于 1 表示 team1。每个像素的最大与最小通道差累加得到 spread_sum，除以 3,072 后严格大于 10 计一票。inner_sum 除以 1,728。[全时点测量](frag_repeated.csv)含 13,700 条重复记录，按 key、offset、bank、slot 唯一。[时间及阈值敏感性](frag_stability.csv)显示每个时点均有 136 次计数平局。

## 模型与消融

[原图哈希](vision_frames.csv)和[遮挡区域](vision_boxes.csv)来自 EWC。score 为 0 时采用中央备用框。输入为小窗中央区域，不含比分、击杀栏和姓名条。使用两队各五人特征均值之差。传统特征为 1,260 维 HOG 与 48 维通道直方图，冻结 ImageNet 权重的 ResNet-18 及 ViT-B/16 分别为 512 和 768 维。按开发集向量均方根长度缩放，训练无截距 L2 逻辑回归，C 取 1。只用 6 个 EWC 2026 系列赛的 277 回合拟合外测模型。dev_oof 为开发集留一系列赛预测。

- [EWC 逐回合](vision_predictions.csv)中的 RGB、gray、inside、outside、mask 分别为原色、灰度、仅留近似脸框、仅留框外、只留二值框，每项重新拟合分类器。test_gray 沿用原色分类器。count 的 p 为规则决定，Brier 留空。另见 [回合结束方式](vision_endings.csv)、[正则强度](vision_regularization.csv)。
- [空间打乱](vision_scrambled.csv)与[逐回合结果](vision_scrambled_predictions.csv)在每个小窗内独立重排 RGB 三元组，保留颜色分布。固定一次随机化，种子 20261214。refit 为重新拟合，RGB_only 仅在测试时打乱。为看到框外结果后追加的探索性检验。
- [Fragadelphia 逐回合](frag_predictions.csv)使用 EWC 已拟合的参数，未在新赛事上调参。[逐次删除系列赛](transfer_omissions.csv)和缺失边界属于事后敏感性检验。min_gap 将 EWC 缺失全判错，Fragadelphia 缺失全判对。max_gap 反向分配。该范围仅描述固定候选集合的缺失影响。
- [donk 单人投影](vision_focal_projections.csv)、[分赛事 AUC](vision_focal_events.csv)、[汇总](vision_focal_summary.csv)沿用 [原单人档案](../camera_visibility_2026-12-13/README.md)。63 回合里只有 11 项赛事的 40 回合兼有输赢，形成 36 个共享回合的比较。投影只用于同赛事内排序。

这里只公开派生数值、出处与定位记录。没有选手原图、逐人特征向量、心理状态或临床标签。使用原转播请遵守来源条件。
