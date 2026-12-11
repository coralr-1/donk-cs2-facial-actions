# 文件与字段

| 文件 | 行数或内容 | 主键 |
|---|---|---|
| `candidates.jsonl` | 1,935 条 Demo 候选，含 `won`、`survived`、`death_tick`、`kills_by_end`、`spirit_score` | `id` |
| `capture_audit.jsonl` | 323 个逐回合的取帧与连续性审核，`old_donk` 为旧实验重叠 | `key` 对应 `round_id` |
| `source_frames.jsonl` | 5,057 张原始帧的 PTS、秒数与 SHA-256。PTS 等于 `pts_num / pts_den` | `key,n` |
| `sequences.jsonl` | 1,625 条逐人序列。裁剪框使用 1920 × 1080 原帧像素坐标，右下端点不含。 `main` 为顺序帧号列表，`windows` 为目标秒数到 `[尾帧,[参照首帧,参照尾帧]]` 的映射，缺参照时内列表为空 | `id` |
| `panel.jsonl` | 506 个被纳入目视样本的编号 | `code` ↔ `id` |
| `review_labels.jsonl` | 506 条序列，每条 10 条逐帧目视标注。0 为未见明显变化、1 为可见变化，`null` 为缺帧或不可判。头部逐帧值按首帧相对姿态编码。口部为 `closed_or_narrow`、`open` 或 `null` | `id` |
| `matched.jsonl` 与 `pair_results.jsonl` | 各 45 行，顺序 `[loss, win]`。 `strict` 为双方十帧头口均可判，`postdeath` 表示至少一侧存在赛后死亡 | `pair` |
| `motion_features.jsonl` | 12,993 条自动图像读数。 `type` 区分 `event` 和 `control`。背景是近似头部和嘴部矩形以外区域，可包含其他人体部位。光流单位为原始小窗像素。跟踪点不足时光流特征回退为 0，保留跟踪点数供分析 | `id,window,type` |
| `predictions.jsonl` | 840 条折外预测，`full` 460 与 `base_no_prior` 380 行。预测为 `head_0p9=1` 的概率 | `mode,id` |
| `results.json` | 比例、区间、延迟对照、折外验证、逐人覆盖及模型指标 | — |

每个公开时间戳可以用 `https://www.youtube.com/watch?v={video_id}&t={floor(time_s)}s` 定位附近的画面，用 PTS 做离线精确对齐。对照需看同人和同镜头。计时和身份的审核状态见 `capture_audit.jsonl`。阶段识别采用数字比分从旧分到新分，结合 Demo 结束时点和名单识别。

## 复现

在仓库根目录运行以下命令。统计环境记录于 `results.json`，本批运行使用 NumPy 2.5.5、SciPy 1.18.1、scikit-learn 1.10.0 和 OpenCV 5.1.0。公开版可直接用已经计算好的运动特征重算。原图留存版可另加 `--with-frames` 验证源图，或运行 `scripts/measure_tog_multi_player.py` 重测运动代理。

```sh
python3 scripts/verify_tog_multi_player.py experiments/tog_multi_player_2026-12-11
python3 scripts/analyze_tog_multi_player.py experiments/tog_multi_player_2026-12-11
```

`results.json` 的 `rd_ci` 是基于成对不一致计数的 Bonferroni 保守区间，假设不同选手回合独立。 `by_series` 先聚合回合再等权聚合系列，`bootstrap95` 条件于当前数据，`signflip_p` 基于观察到的系列差在对称假设下翻转。全为零的系列差不给出退化抽样区间。模型区间条件于现有折外预测，按系列整体重抽，未逐次重新训练模型。

## 补充验证文件

- `control_predictions.jsonl` 共 790 条，使用结算段拟合的模型同时预测 `event` 和等时长 `control`。以 `id,kind` 为键。 `control_transfer.json` 给出折内人数与各组结果。运行 `scripts/control_tog_multi_player.py` 复算。
- `external_probe_frozen.jsonl` 的 `center_s` 是初次推算的取帧时点。实际比对结果以 `external_capture_audit.jsonl` 的 `last_pre` 和 `first_post` 为准。`external_sequences.jsonl` 包含四条外部样本，`candidate_key` 连到实际转播。sh1ro 是在定位后增记，donk 的候选结果仍保留原行。外部控制中 `file_id` 区分同一播流的两次取帧批次。
- `external_predictions.jsonl` 为四条外部序列的逐条预测，运行 `scripts/external_tog_multi_player.py` 复算。完整样本偏差与结果见 [外部源复核](EXTERNAL_SCREEN.md)。
