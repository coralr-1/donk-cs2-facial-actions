# EWC 2025 十人同屏相机记录

[半决赛 · The MongolZ 对 Vitality](https://www.youtube.com/watch?v=hQLYsPTPWJg) 和 [决赛 · The MongolZ 对 Aurora](https://www.youtube.com/watch?v=0KXWINERkwc) 各 3 张地图、63 个常规回合。该批属于其他选手的扩展数据，donk 的个人截图数不变。

| 来源 | 候选回合 | 通过回合 | 有效整帧 | 单时点小窗 | 10 个时点小窗合计 |
|---|---:|---:|---:|---:|---:|
| 半决赛 | 63 | 49 | 490 | 490 | 4,900 |
| 决赛 | 63 | 54 | 540 | 540 | 5,400 |
| 合计 | 126 | 103 | 1,030 | 1,030 | 10,300 |

一次画面含两队各五个小窗。每个有效回合在比分数字切换前后各保留五个采样帧，相邻约 0.067 秒。所有时点共享同一回合编号。单时点小窗已经包含在十个时点的总数内。重复帧不能增加独立回合数。这里没有人工情绪真值。

## 如何定位一个回合

用 key 连接各表。比如 U01 是半决赛第一张地图的第一回合。在 edition.csv 查看原转播的 video_id 和 pre_time_s，随后在 edition_frames.csv 找同一 key 下 n 为 4 和 5 的相邻采样。比较小窗时须再用 own_bank 和 slot 连接。slot 是画面的行位置，不保证跨回合对应同一个人。

| 文件 | 记录数 | 内容 |
|---|---:|---|
| [search_log.csv](search_log.csv) | 77 | 23 个候选视频的抽样日志。71 个位置解码成功，其中 3 处可见两队各五个小窗。包含未解码、非比赛及集锦画面。source 是搜索线索，channel 是实际读取的频道。|
| [edition_frozen.csv](edition_frozen.csv) | 126 | 回合清单、地图、队伍和先前比分。U 至 W 为半决赛，X 至 Z 为决赛。end_s 是 Demo 内时间，不等于视频时间。|
| [edition.csv](edition.csv) | 126 | 103 个 continuous，11 个 camera_banks_absent，12 个 unverified_transition。team1_left 表示该地图的第一支队伍在左侧。won 为它是否赢分。|
| [edition_frames.csv](edition_frames.csv) | 1,260 | 含排查未通过回合的取样时点及本地解码 JPEG 哈希。offset 从 −4 到 5，0 表示最后一个旧比分。未确认切换时留空。|
| [edition_ticks.csv](edition_ticks.csv) | 859 | 从回合结束倒数到淘汰时点的 tick 数，一秒 64 tick。bank 为 1 表示 team1。每行一次淘汰。|
| [edition_tiles.csv](edition_tiles.csv) | 1,030 | 每个通过回合在旧比分最后一帧的 10 个小窗测量值。|
| [edition_sequence.csv](edition_sequence.csv) | 10,300 | 所有通过回合的连续小窗。spread_sum 除以 3,072 得到通道差均值。abs_from_first 为灰度标准化后相对本窗口首帧的平均绝对差。|

## 测量口径

在 1920 × 1080 图像中取每个小窗中央 64 × 48 像素，区域左上角的横坐标为左侧 38、右侧 1818，纵坐标为 636 + 92 × slot，序号从 0 开始。own_bank 为 1 表示 team1。spread 是像素内最大和最小颜色通道差的均值，core 为中央 32 × 24，ring 排除中央 48 × 36。luma 和 contrast 为灰度均值与标准差，dx、dy 为沿两轴的相邻像素平均绝对差。用同一 slot 比较帧时，导播切换和画面处理也可能带来差异。

布局由 AI 单次检查，静态头像和单选手镜头均未计入。该抽样不能证明其他转播从未出现同类布局。两场来源属于同一赛事品牌。原视频与图像版权归各权利人。公开内容只含定位信息和数值摘要，按项目数据使用说明用于非商业研究或教学。相关的 [2026 场次索引](../camera_index_2026-12-13/README.md) 单独保存。
