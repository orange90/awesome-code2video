# Folio · 一个需求，两版成片

[返回中文首页](../../README.zh-CN.md) · [English index](../../README.md) · [Render source](render.py)

Folio 是一个虚构的任务管理工具。第一条发布片介绍看板，改稿要求把功能换成周日历，强调色由薄荷绿改为杏色。下面两版的片长、剪辑点和六项任务都相同。画面、界面和时间轴为本仓库原创，使用仓库的 [MIT 许可](../../LICENSE)。

![左为看板，右为周日历，两版同步播放。Before and after play in sync.](comparison.webp)

**下载原始 MP4** · [第一版，Board view](https://raw.githubusercontent.com/orange90/awesome-code2video/main/examples/folio/before.mp4) · [改稿版，Week view](https://raw.githubusercontent.com/orange90/awesome-code2video/main/examples/folio/after.mp4) · [静态对照图](comparison.png)

## 改了什么

| 改动项 | 第一版 | 改稿版 |
|---|---|---|
| 功能文案 | Board view | Week view |
| 强调色 | `#95EAC3` | `#FFBC85` |
| 产品截图 | [三列看板](screens/board.png) | [五天日历](screens/week.png) |

对照 [before.json](before.json) 和 [after.json](after.json) 即可看到三项输入。两张示意截图来自同一份 [界面绘制代码](screens.py)，其中记录了演示指针要强调的位置。替换成自己的 PNG 也可以渲染，普通 PNG 会跳过指针效果。功能名使用两个简短英文单词，排版为这条样片设计。

| 时间 | 镜头 | 实测结果 |
|---|---|---|
| 0–2 秒 | 品牌片头 | 两版解码后 48 帧逐帧相同 |
| 2–8 秒 | 功能介绍与界面演示 | 两版 144 帧均有变化 |
| 8–10 秒 | 品牌片尾 | 两版解码后 48 帧逐帧相同 |

## 渲染耗时与费用

两条样片都在 Apple M3 Pro 上完整重渲染，使用 Pillow 12.2.0、FFmpeg 8.1.1 和 libx264。第一版 **1.53 秒**，改稿版 **1.69 秒**。每个数字是单次运行，从启动编码器到成片写完的经过时间，不含准备截图、编辑或审片。输出均为 **1280 × 720，24 fps，10 秒，无音轨**。本例没有实现镜头缓存。

渲染脚本在本地运行，**渲染步骤的模型 API 调用、计费 token 和模型 API 费用均为 0**。制作项目时使用了编程助手，创作阶段的 token 与服务费用没有单独计量。硬件、电力和人工也没有计价。这组数字仅适用于本例，不能作为其他框架或 Seedance 的费用对比。

## Reproduce locally

Use Python 3.10+, Pillow and an FFmpeg installation with the libx264 encoder. The commands run from this directory. The two input PNGs are included. In a virtual environment:

```bash
python3 -m pip install Pillow==12.2.0
python3 render.py before.json before.mp4
python3 render.py after.json after.mp4
python3 verify.py
```

The last command uses FFprobe and FFmpeg to compare decoded frames. For the published cuts the three runs are 48 identical, 144 changed, 48 identical. Both files are rendered in full. No model or cloud service is called by these scripts. To rebuild the fictional screenshots, run `python3 screens.py` first. To regenerate the cover and animated comparison, run `python3 preview.py` after rendering.

The timing above is a single local measurement per cut. The original brief, template authoring and review time are outside that measurement.
