# 同屏相机索引与历史回合更正

新增同一赛事 G2 对 FURIA、Legacy 对 Falcons 两场系列赛。按地图顺序，P、Q、R 分别为 Ancient、Anubis、Dust2，S、T 分别为 Mirage、Dust2。逐个检查全部 92 个常规回合，65 个回合在数字比分切换前后各 5 个采样时点都包含两队小窗。20 个回合切换时缺少完整小窗，7 个在截取窗口中无法复核数字更新。未验证的时点不能作为结算时点。记录描述转播信号，不作为选手情绪标签。

- transfer_frozen.csv 为冻结的回合清单。key 对应地图代码和两位回合编号。end_s 是 Demo 时钟。参考队为 team1_slug，按地图确定。
- transfer.csv 为逐回合筛查结果。status 为 continuous 才通过。pre_time_s、post_time_s 为原播秒数。own、opp 为结算存活数。won 表示参考队赢分。team1_left 表示在画面左侧。format_id 指向原视频编码。
- validation_frames.csv 为本地解码帧号、展示秒数、相对位置与 SHA-256。916 条记录含 650 个合格采样时点和 266 个筛查时点。哈希是本地 JPEG 文件哈希。未确认边界的筛查记录不提供相对位置。
- transfer_tiles.csv 记录每个通过回合在旧比分末帧的 10 个相机小窗的数值摘要。每张 1920 × 1080 原帧取左右两栏 64 × 48 的矩形，起点横坐标分别为 41、1812，纵坐标为 636 + 92 × slot。spread 是逐像素最大通道减最小通道的均值。core 取中央 32 × 24，ring 排除中央 48 × 36。luma、contrast 是灰度均值与标准差，dy、dx 是相邻像素的平均绝对差。own_bank 为 1 表示参考队。
- corrections.csv 为早期十选手候选的差量更正，按 map_uid、real_round 和 player 连接。仅计开局冻结结束起至结算 tick 的事件，个人击杀不含自杀。Ancient 第 12 回合重置的十个事件不计入比赛。共更正七行，其中四行存活状态改变。原候选表保留以复核历史结果。重新配对后原 45 组不变。

原始影像由 [EWC Extra 的 G2 对 FURIA](https://www.youtube.com/watch?v=NI2bp53rMn8) 和 [Legacy 对 Falcons](https://www.youtube.com/watch?v=BT_vcsOQnAQ) 提供。比赛记录基于 [zhangx1ang 的 CS2 S-Tier Demos](https://www.kaggle.com/zhangx1ang)。仅用于非商业研究和教学。本站不提供选手照片或原始转播视频的再分发。
