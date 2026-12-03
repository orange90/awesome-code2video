# Awesome Code2Video

收录 **程序化视频、视频即代码、代码驱动的视频生成和 Agent 视频制作** 的框架、论文、模型、评测与费用资料。

[English](README.md) · [知乎长文](docs/article.zh-CN.md) · [时间线](docs/timeline.md) · [token 与费用](docs/costs-and-tokens.md) · [结构化目录](data/resources.json)

**资料核对日期：2026-12-03。首版共 27 项。** 条目按用途分类，并附原始链接。开放权重、可见源码、论文研究和闭源视频模型分别标注；各项目的使用权限以原项目许可为准。

## 从哪里开始

- **网页动效、产品界面、品牌模板：** 阅读 Remotion、HyperFrames 及其官方 Agent 指南。
- **数学、算法与知识解释：** 从 Manim 入手，再看 TheoremExplainAgent、Code2Video。
- **想理解 AI 引入后的变化：** 按 LogoMotion → TheoremExplainAgent → Code2Video 的顺序阅读。
- **想判断视频做得怎样：** 分开检查运行成功、画面设计、时序、知识正确性和修改保留情况。
- **想和 Seedance 比较：** 阅读费用说明与长文。两种路线可以在同一个工程中配合使用。

## 名称与范围

Programmatic Video 通常指程序控制的编排、编辑与渲染。Video as Code 强调工程可编辑、可复用和可版本管理。Code-to-Video、Code-based Video Generation 强调代码作为中间表示。Agentic Video Creation 强调 AI 操作制作流程，也可能调用生图、生视频和编辑工具。

这些名称有交集，目前没有一个统一覆盖所有工作的命名标准。本仓库使用 awesome-code2video 作为目录名。

Show Lab 的 Code2Video、HeyGen Code2Video Benchmark、Code2Video-AA、Code2Video-Compass 是不同项目。Lottie 生成属于相邻的结构化动画方向。Seedance 作为闭源视频模型对照收录。

典型流程是：需求 → 分镜 → 代码 → 渲染 → 查看画面 → 修改 → 交付。本地渲染不需要每一帧都调用一次大模型。

## 媒体与动画基础

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **FFmpeg** | — | 媒体处理、编码和合成基础设施。 | [project](https://ffmpeg.org/) · [docs](https://ffmpeg.org/documentation.html) |
| **MoviePy** | — | 使用 Python 自动剪辑、处理和合成视频。 | [code](https://github.com/Zulko/moviepy) · [docs](https://zulko.github.io/moviepy/) |
| **Blender** | — | 可通过脚本控制的三维场景、动画、渲染和模拟。 | [project](https://www.blender.org/) · [docs](https://docs.blender.org/api/current/) |
| **Manim Community** | 2020 | 数学动画引擎；社区分支形成于 2020 年。 | [code](https://github.com/ManimCommunity/manim) · [docs](https://docs.manim.community/en/stable/) · [history](https://docs.manim.community/en/stable/faq/installation.html) |

## 视频框架与 Agent 工具

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **Remotion** | 2021 | 基于 React 的视频工程、预览、渲染和应用工具。 | [code](https://github.com/remotion-dev/remotion) · [project](https://www.remotion.dev/) · [release](https://www.remotion.dev/blog/introducing-remotion) |
| **Motion Canvas** | — | 使用 TypeScript 编排矢量动画，并与配音同步。 | [code](https://github.com/motion-canvas/motion-canvas) · [docs](https://motioncanvas.io/docs/) |
| **HyperFrames** | 2026 | 使用 HTML、CSS、媒体及可定位时间的动画生成视频，支持 Agent 与 Studio 工作流。 | [code](https://github.com/heygen-com/hyperframes) · [project](https://hyperframes.studio/) · [rules](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-core/references/determinism-rules.md) |
| **Remotion Agent Skills** | 2026 | 指导编程 Agent 制作 Remotion 视频的官方技能。 | [code](https://github.com/remotion-dev/skills) · [docs](https://www.remotion.dev/docs/agents/skills) |

## 生成与制作 Agent

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **LogoMotion** | 2024 | 根据设计内容生成 Logo 动画代码，并通过视觉反馈修复。 | [paper](https://arxiv.org/abs/2405.07065) |
| **TheoremExplainAgent** | 2025 | 通过规划与 Manim 代码生成长篇定理讲解视频，并提出 TheoremExplainBench。 | [paper](https://arxiv.org/abs/2502.19400) · [proceedings](https://aclanthology.org/2025.acl-long.332/) · [code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [project](https://tiger-ai-lab.github.io/TheoremExplainAgent/) |
| **Code2Video — Show Lab** | 2025 | 使用 Planner、Coder、Critic 组织教育动画，并修复代码和视觉布局。 | [paper](https://arxiv.org/abs/2510.01174) · [proceedings](https://proceedings.mlr.press/v306/chen26bx.html) · [code](https://github.com/showlab/Code2Video) · [project](https://showlab.github.io/Code2Video/) |
| **EcoVid** | 2026 | 使用语音时间锚点、几何反馈与缓存感知上下文管理改善跨框架制作流程。 | [paper](https://arxiv.org/abs/2611.40472) |

## 训练与结构化动画模型

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **ManimTrainer / ManimAgent** | 2026 | 研究监督微调、强化学习与渲染反馈如何协同改善 Manim 动画生成。 | [paper](https://arxiv.org/abs/2604.18364) |
| **OmniLottie** | 2026 | 将 Lottie 转为结构化序列，学习多模态矢量动画生成；提供 MMLottie-2M。 | [paper](https://arxiv.org/abs/2603.02138) · [project](https://openvglab.github.io/OmniLottie/) |
| **LottieGPT** | 2026 | 通过 Lottie tokenizer 自回归生成可编辑的矢量动画。 | [paper](https://arxiv.org/abs/2604.11792) · [project](https://lottiegpt.github.io/) |
| **SenseNova 6.8 Code2Video** | 2026 | 面向代码短视频制作的开放权重模型及工作流；发布以定性展示为主。 | [code](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) · [weights](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video) |
| **ManimCode** | 2026 | 从包含渲染、反馈与修订的数据中学习生成、检查和修改 Manim 程序。 | [paper](https://arxiv.org/abs/2611.08294) |

## 物理模拟与代码和像素混合路线

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **GPT4Motion** | 2023 | GPT-4 编写 Blender 物理脚本，模拟结果再引导扩散模型生成视频。 | [paper](https://arxiv.org/abs/2311.12631) · [proceedings](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf) |
| **MoReGen** | 2025 | Agent、物理模拟器和渲染器生成运动视频，以 MoReSet 研究轨迹与物理有效性。 | [paper](https://arxiv.org/abs/2512.04221) · [code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| **Coda-DaVinci** | 2026 | 按任务选择三维代理、模拟和提示方式，引导视频生成模型。 | [paper](https://arxiv.org/abs/2611.26595) |

## 基准与评测

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **MMMC / TeachQuiz** | 2025 | Code2Video 提出的教育视频评测及知识传递代理指标。 | [paper](https://arxiv.org/abs/2510.01174) · [code](https://github.com/showlab/Code2Video) |
| **Code2Video-Compass** | 2026 | 覆盖文字、图片和视频参考输入的通用代码视频生成评测。 | [paper](https://arxiv.org/abs/2610.28416) · [project](https://code2video-compass.github.io/) |
| **HeyGen Code2Video Benchmark** | 2026 | 在 HyperFrames 上执行创意 brief，使用五个维度评价动效设计。 | [article](https://www.heygen.com/research/introducing-code2video-benchmark) · [arena](https://www.kaggle.com/benchmarks/heygen/code2video-arena) |
| **Code2Video-AA** | 2026 | Artificial Analysis 对创意 brief 评测的独立实施，报告 token 和调用成本。 | [article](https://artificialanalysis.ai/articles/code2video-aa) |
| **AVCodeEdit** | 2026 | 检查音视频编辑正确性，以及未要求修改内容的保留情况。 | [paper](https://arxiv.org/abs/2611.41298) · [project](https://avcodeedit.github.io/) |

## 视频生成模型对照

| 工作 | 时间 | 内容 | 原始链接 |
|---|---|---|---|
| **Seedance 2.0** | 2026 | 作为对照及潜在素材来源收录的多模态视频生成模型。 | [article](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0/) |
| **Seedance 2.5** | 2026 | 支持参考素材与编辑的音视频联合生成模型，可参与混合制作。 | [project](https://seed.bytedance.com/en/seedance2_5) · [article](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) · [pricing](https://www.volcengine.com/docs/82379/1544106) |

## 时间线与配图

[时间线说明](docs/timeline.md) · [能力演进图](assets/01-capability-timeline.png) · [两种路线图](assets/02-two-routes.png) · [配图来源与提示词](docs/illustrations.md)

能力曲线表示可自动完成任务范围的定性变化。AI 编程与渲染反馈逐步进入制作流程；曲线没有使用实测画质或性能指数。

## 快速开始

可以直接在 GitHub 阅读，也可以下载仓库后检查目录：

```bash
git clone https://github.com/orange90/awesome-code2video.git
cd awesome-code2video
python3 scripts/validate_catalog.py
```

校验脚本需要 Python 3.10 或更新版本，不需要安装依赖或提供密钥。成功输出包含 **Validated 27 resources** 和本地 Markdown 链接检查结果。更新本地仓库可运行 **git pull --ff-only**；删除前先保留自己的修改，再移除克隆目录。没有 Python 时，仍可直接在 GitHub 阅读文件。

## 使用与维护

可直接阅读目录，或使用 [JSON 数据](data/resources.json)。记录包含分类、原始链接、中英文简介，以及适用的日期和开放状态说明。

本地检查命令为 **python3 scripts/validate_catalog.py**，从仓库根目录运行。只使用 Python 标准库，不需要密钥，不安装或运行收录的软件。检查通过后会输出条目数量和本地链接状态。外部网站可用性单独核对。

论文时间优先采用首次公开日期，会议年份与预印本年份分别处理。近期预印本与作者报告结果不写成独立复现结论。价格附核对日期和计费条件；文本、视觉与视频 token 按各自计费口径解释。

新增或纠错请参考 [贡献指南](CONTRIBUTING.md)，或提交 [Issue](https://github.com/orange90/awesome-code2video/issues)。变更记录见 [CHANGELOG.md](CHANGELOG.md)。

## 许可

本仓库原创目录、文章、插图和脚本采用 [MIT License](LICENSE)。链接指向的论文、软件、模型与数据遵循各自许可；本仓库不分发第三方代码或权重副本。
