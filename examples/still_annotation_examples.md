# donk 补充单帧标注示例

![donk 实拍面部动作手工标注，三幅照片标出嘴部开合及下颌遮挡](images/donk-real-still-annotations.png)

## 实拍图片标注

青色 A 框标出嘴部。黄色 B 框标出手遮住下颌边缘的区域。三张图分别记录采样当下可见的动作和遮挡。单帧无法判读前后变化，`action_change` 留空，三张图均列在教学示例中。

| 图 | 场景 | 手工标注 | 原图 |
|---|---|---|---|
| 01 | BetBoom Dacha Dubai 2023 领奖 | 双唇分开，可见牙齿 | [原始图文件](images/donk-mvp-source.png) |
| 02 | 同赛事现场视频 | 双唇闭合，未见牙齿 | [原始图文件](images/donk-dacha-source.png) |
| 03 | 2025 年 1 月 19 日 Team Spirit 媒体日 | 双唇闭合，嘴部可判读，下颌边缘部分遮挡 | [原始图文件](images/donk-media-day-source.jpg) |

[标注 JSON](real_still_annotations.json)记录原图像素坐标、区域标签、来源和许可。图 01、02 来源于 Aunkere 的赛事现场视频，原图以 CC BY 3.0 授权。 [图 01 来源](https://commons.wikimedia.org/wiki/File:Donk_MVP_BetBoom_Dacha_Dubai_2023_(cropped).png) · [图 02 来源](https://commons.wikimedia.org/wiki/File:Donkdacha.png) · [原视频](https://www.youtube.com/watch?v=vLqzWyTVC9s) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

图 03 由 TS.BigFARGO 拍摄，原图以 CC BY-SA 4.0 授权。合图使用显示裁切与缩放，并添加标注框和文字，以 CC BY-SA 4.0 发布。 [图 03 来源](https://commons.wikimedia.org/wiki/File:Team_spirit_19.01.202531303_%D0%BA%D0%BE%D0%BF%D0%B8%D1%8F_(cropped).jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
