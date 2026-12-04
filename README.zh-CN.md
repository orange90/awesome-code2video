# Awesome Code2Video

用代码做可编辑的视频。你可以从一条产品宣发片、一段数学动画或一套 Agent 成片评测出发，先看效果，再打开源码，判断这条路线适不适合自己的项目。

[English](README.md) · [作品画廊](docs/gallery.md) · [发展时间线](docs/timeline.md) · [与 Seedance 的成本对照](docs/costs-and-tokens.md) · [知乎长文](docs/article.zh-CN.md)

## 按任务选路线

| 想做什么 | 先看效果 | 打开源码或实验方法 | 采用前先弄清什么 |
|---|---|---|---|
| 产品宣发、界面更新 | [Shotcraft 成片画廊](https://vincentwei1021.github.io/video-shotcraft/) | [可编辑镜头模板](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) | 准备自己的截图和品牌素材，按页面重调镜头位置。团队使用前看 [Remotion 许可](https://www.remotion.dev/pricing)。 |
| 数学、算法科普 | [Manim 动画与对应代码](https://docs.manim.community/en/stable/examples.html) | [Manim](https://github.com/ManimCommunity/manim) · [Show Lab 教学 Agent](https://github.com/showlab/Code2Video) | 精确表达公式可从 Manim 起步，交给 Agent 写代码后仍要复核推导、标签和时序。 |
| 让 Agent 独立交成片 | [九套系统的成片质量与费用](docs/benchmarks.zh-CN.md#vibevideobench) | [VibeVideoBench 原始实验](https://arxiv.org/html/2610.35864v3) | 对齐任务、时间预算和工具环境，再比较可播放率、质量与 API 费用。 |

## 一个需求，两版成片

**Folio** 是本仓库制作的 10 秒虚构产品更新片。第一版介绍任务看板，第二版换成周日历。片头和片尾沿用，可以并排看改稿效果，也可以改成自己的界面重渲染。

![同一时间点的两版画面。左侧是薄荷绿看板，右侧是杏色周日历。](examples/folio/comparison.png)

[播放双版对照动图](examples/folio/comparison.webp) · [下载成片、查看改稿耗时与复现步骤](examples/folio/README.md) · [可编辑渲染源码](examples/folio/render.py)

## 分类目录

[动画基础](#媒体与动画基础) · [视频框架](#视频框架与-agent-工具) · [模板](#模板与镜头配方) · [制作 Agent](#生成与制作-agent) · [动画模型](#训练与结构化动画模型) · [混合制作](#物理模拟与代码和像素混合路线) · [评测](#基准与评测) · [视频模型对照](#视频生成模型对照) · [相关资料库](#相关资料库)

[六套评测的排名、token 与费用](docs/benchmarks.zh-CN.md) · [九个项目详解](docs/project-guide.zh-CN.md) · [结构化目录](data/resources.json) · [推荐项目](https://github.com/orange90/awesome-code2video/issues/new?template=resource.md) · [纠正排名或价格](https://github.com/orange90/awesome-code2video/issues/new?template=correction.md)

**资料核对日期：2026-12-03。共 41 项，其中 4 项为相关资料库。** 条目按用途分类，并附原始链接。开放权重、可见源码、论文研究和闭源视频模型分别标注；各项目的使用权限以原项目许可为准。 目录条目与[评测快照](docs/benchmarks.zh-CN.md)分别记录核对日期。

## 名称与范围

Programmatic Video 通常指程序控制的编排、编辑与渲染。Video as Code 强调工程可编辑、可复用和可版本管理。Code-to-Video、Code-based Video Generation 强调代码作为中间表示。Agentic Video Creation 强调 AI 操作制作流程，也可能调用生图、生视频和编辑工具。

这些名称有交集，目前没有一个统一覆盖所有工作的命名标准。本仓库使用 awesome-code2video 作为目录名。

Show Lab 的 Code2Video、HeyGen Code2Video Benchmark、Code2Video-AA、Code2Video-Compass 是不同项目。Lottie 生成属于相邻的结构化动画方向。Seedance 作为闭源视频模型对照收录。

典型流程是：需求 → 分镜 → 代码 → 渲染 → 查看画面 → 修改 → 交付。本地渲染不需要每一帧都调用一次大模型。

<!-- CATALOG:START -->

## 媒体与动画基础

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **FFmpeg** | — | 媒体处理、编码和合成基础设施。 | [project](https://ffmpeg.org/) · [docs](https://ffmpeg.org/documentation.html) |
| **MoviePy** | — | 使用 Python 自动剪辑、处理和合成视频。 | [code](https://github.com/Zulko/moviepy) · [docs](https://zulko.github.io/moviepy/) |
| **Blender** | — | 可通过脚本控制的三维场景、动画、渲染和模拟。 | [project](https://www.blender.org/) · [docs](https://docs.blender.org/api/current/) |
| **Manim Community** | 2020 | 数学动画引擎；社区分支形成于 2020 年。<br>用 Python 控制公式和几何关系，需要自己调布局、渲染。 〔社区文档与动画示例〕 | [code](https://github.com/ManimCommunity/manim) · [docs](https://docs.manim.community/en/stable/) · [history](https://docs.manim.community/en/stable/faq/installation.html) · [examples](https://docs.manim.community/en/stable/examples.html) |

## 视频框架与 Agent 工具

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **Remotion** | 2021 | 基于 React 的视频工程、预览、渲染和应用工具。<br>用 React 批量出不同版本，团队使用前核对公司许可。 〔官方文档与许可〕 | [code](https://github.com/remotion-dev/remotion) · [project](https://www.remotion.dev/) · [release](https://www.remotion.dev/blog/introducing-remotion) · [license](https://www.remotion.dev/pricing) |
| **Motion Canvas** | — | 使用 TypeScript 编排矢量动画，并与配音同步。 | [code](https://github.com/motion-canvas/motion-canvas) · [docs](https://motioncanvas.io/docs/) |
| **HyperFrames** | 2026 | 使用 HTML、CSS、媒体及可定位时间的动画生成视频，支持 Agent 与 Studio 工作流。 | [code](https://github.com/heygen-com/hyperframes) · [project](https://hyperframes.studio/) · [rules](https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx) |
| **Remotion Agent Skills** | 2026 | 指导编程 Agent 制作 Remotion 视频的官方技能。 | [code](https://github.com/remotion-dev/skills) · [docs](https://www.remotion.dev/docs/agents/skills) |
| **Revideo** | — | 使用 TypeScript 编写场景，提供无界面渲染 API 和 React 预览播放器；仓库已迁移至 midrender。 | [code](https://github.com/midrender/revideo) · [docs](https://docs.re.video/) · [详解](docs/project-guide.zh-CN.md#revideo) |
| **Editly** | — | 使用 Node.js 与 FFmpeg 按声明式配置剪辑素材，提供 JSON5、命令行和 JavaScript API。 | [code](https://github.com/mifi/editly) · [examples](https://github.com/mifi/editly/tree/master/examples) · [详解](docs/project-guide.zh-CN.md#editly) |
| **Diffusion Studio Core** | — | 基于 TypeScript、Canvas 与 WebCodecs 的浏览器视频合成引擎，适合时间轴媒体应用。 | [code](https://github.com/diffusionstudio/core) · [docs](https://docs.diffusion.studio/docs) · [详解](docs/project-guide.zh-CN.md#diffusion-studio-core) |

## 模板与镜头配方

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **Video Shotcraft** | — | 面向产品宣传片的 Remotion 镜头配方、预览与制作工作流，支持可继续编辑的交付。<br>需要自己的产品截图，还要按界面位置调整镜头。 〔作者成片与模板〕 | [code](https://github.com/Vincentwei1021/video-shotcraft) · [gallery](https://vincentwei1021.github.io/video-shotcraft/) · [template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) · [详解](docs/project-guide.zh-CN.md#video-shotcraft) |
| **varg code2video templates** | — | Agent 可读的 HTML、Canvas、WebGL 和 Python 模板，区分本地渲染与需付费服务的生成素材路线。 | [code](https://github.com/vargHQ/code2video-templates) · [index](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md) · [详解](docs/project-guide.zh-CN.md#varg-code2video-templates) |

## 生成与制作 Agent

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **LogoMotion** | 2024 | 根据设计内容生成 Logo 动画代码，并通过视觉反馈修复。 | [paper](https://arxiv.org/abs/2405.07065) |
| **TheoremExplainAgent** | 2025 | 通过规划与 Manim 代码生成长篇定理讲解视频，并提出 TheoremExplainBench。 | [paper](https://arxiv.org/abs/2502.19400) · [proceedings](https://aclanthology.org/2025.acl-long.332/) · [code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [project](https://tiger-ai-lab.github.io/TheoremExplainAgent/) |
| **Code2Video — Show Lab** | 2025 | 使用 Planner、Coder、Critic 组织教育动画，并修复代码和视觉布局。<br>适合研究教学 Agent，成片中的推导仍需校验。 〔论文与作者样片〕 | [paper](https://arxiv.org/abs/2510.01174) · [proceedings](https://proceedings.mlr.press/v306/chen26bx.html) · [code](https://github.com/showlab/Code2Video) · [project](https://showlab.github.io/Code2Video/) · [详解](docs/project-guide.zh-CN.md#show-lab-code2video) |
| **EcoVid** | 2026 | 使用语音时间锚点、几何反馈与缓存感知上下文管理改善跨框架制作流程。 | [paper](https://arxiv.org/abs/2611.40472) |
| **Manim Video Agent** | — | 从 Markdown brief 出发，规划、检查、渲染并配音 Manim 场景，支持按场景重试。 | [code](https://github.com/aviasthana1/manim-video-agent) · [详解](docs/project-guide.zh-CN.md#manim-video-agent) |
| **Paper2Video / PaperTalker** | 2025 | 论文演讲视频工作流与评测，组织幻灯片、字幕、指针、语音及可选人物讲解。<br>按管线要求准备论文源文件，核对讲解、图表与页序。 〔论文与作者样片〕 | [paper](https://arxiv.org/abs/2510.05096) · [code](https://github.com/showlab/Paper2Video) · [project](https://showlab.github.io/Paper2Video/) · [详解](docs/project-guide.zh-CN.md#paper2video-papertalker) |

## 训练与结构化动画模型

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **ManimTrainer / ManimAgent** | 2026 | 研究监督微调、强化学习与渲染反馈如何协同改善 Manim 动画生成。 | [paper](https://arxiv.org/abs/2604.18364) |
| **OmniLottie** | 2026 | 将 Lottie 转为结构化序列，学习多模态矢量动画生成；提供 MMLottie-2M。 | [paper](https://arxiv.org/abs/2603.02138) · [project](https://openvglab.github.io/OmniLottie/) |
| **LottieGPT** | 2026 | 通过 Lottie tokenizer 自回归生成可编辑的矢量动画。 | [paper](https://arxiv.org/abs/2604.11792) · [project](https://lottiegpt.github.io/) |
| **SenseNova 6.8 Code2Video** | 2026 | 面向代码短视频制作的开放权重模型及工作流；发布以定性展示为主。 | [code](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) · [weights](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video) |
| **ManimCode** | 2026 | 从包含渲染、反馈与修订的数据中学习生成、检查和修改 Manim 程序。 | [paper](https://arxiv.org/abs/2611.08294) |

## 物理模拟与代码和像素混合路线

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **GPT4Motion** | 2023 | GPT-4 编写 Blender 物理脚本，模拟结果再引导扩散模型生成视频。 | [paper](https://arxiv.org/abs/2311.12631) · [proceedings](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf) |
| **MoReGen** | 2025 | Agent、物理模拟器和渲染器生成运动视频，以 MoReSet 研究轨迹与物理有效性。 | [paper](https://arxiv.org/abs/2512.04221) · [code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| **Coda-DaVinci** | 2026 | 按任务选择三维代理、模拟和提示方式，引导视频生成模型。 | [paper](https://arxiv.org/abs/2611.26595) |

## 基准与评测

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **MMMC / TeachQuiz** | 2025 | Code2Video 提出的教育视频评测及知识传递代理指标。 | [paper](https://arxiv.org/abs/2510.01174) · [code](https://github.com/showlab/Code2Video) |
| **Code2Video-Compass** | 2026 | 覆盖文字、图片和视频参考输入的通用代码视频生成评测。 | [paper](https://arxiv.org/abs/2610.28416) · [project](https://code2video-compass.github.io/) |
| **HeyGen Code2Video Benchmark** | 2026 | 在 HyperFrames 上执行创意 brief，使用五个维度评价动效设计。 | [article](https://www.heygen.com/research/introducing-code2video-benchmark) |
| **Code2Video-AA** | 2026 | Artificial Analysis 对创意 brief 评测的独立实施，报告 token 和调用成本。<br>适合看品牌短片，引用时保留推理设置和价格快照日期。 〔官方榜单与评测方法〕 | [article](https://artificialanalysis.ai/articles/code2video-aa) · [leaderboard](https://artificialanalysis.ai/evaluations/code2video-aa) |
| **AVCodeEdit** | 2026 | 检查音视频编辑正确性，以及未要求修改内容的保留情况。 | [paper](https://arxiv.org/abs/2611.41298) · [project](https://avcodeedit.github.io/) |
| **DATAREEL** | 2026 | 由数据表、表达意图、时长与风格参考生成可执行数据动画及同步字幕的评测。<br>适合评估动态图表叙事，留意数值与字幕同步。 〔论文与公开评测〕 | [paper](https://arxiv.org/abs/2604.25220) · [code](https://github.com/vis-nlp/DataReel) · [project](https://data-reel.github.io/) · [详解](docs/project-guide.zh-CN.md#datareel) |
| **Animation2Code** | 2026 | 从参考视频重建可执行网页动画，分开评估外观与时间动态是否一致。<br>适合看参考动画还原，比较模型时对齐输入帧率。 〔论文与作者案例〕 | [paper](https://arxiv.org/abs/2606.28593) · [code](https://github.com/anya-ji/animation2code) · [project](https://anya-ji.github.io/animation2code-website/) |
| **VibeVideoBench** | 2026 | 在不提供生图、生视频模型的环境中，评估 Agent 按要求交付完整音视频的能力。<br>比较对象含模型与 Agent 工具环境，API 费用不含渲染和人工审片。 〔论文与费用表〕 | [paper](https://arxiv.org/abs/2610.35864) |

## 视频生成模型对照

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **Seedance 2.0** | 2026 | 作为对照及潜在素材来源收录的多模态视频生成模型。 | [article](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0/) |
| **Seedance 2.5** | 2026 | 支持参考素材与编辑的音视频联合生成模型，可参与混合制作。 | [project](https://seed.bytedance.com/en/seedance2_5) · [article](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) · [pricing](https://www.volcengine.com/docs/82379/1544106) |

## 相关资料库

| 工作 | 时间 | 内容 | 原始链接与详解 |
|---|---|---|---|
| **zsyverse/awesome-code2video** | — | 偏研究的论文与评测目录，覆盖训练、模拟和制作 Agent。 | [code](https://github.com/zsyverse/awesome-code2video) |
| **imjszhang/awesome-code-video** | — | 偏创作的作品预览、可编辑案例、镜头配方、风格与复用说明。 | [code](https://github.com/imjszhang/awesome-code-video) |
| **ZanePoe/awesome_ai_video_creation** | — | 覆盖编辑器、Agent、代码视频和相邻媒体工作流的创作者工具目录。 | [code](https://github.com/ZanePoe/awesome_ai_video_creation) |
| **wjlgatech/animate-anything** | — | 按动画技术栈分层，并提供结构化和 Agent 可读索引的目录。 | [code](https://github.com/wjlgatech/animate-anything) |

<!-- CATALOG:END -->

## 时间线与配图

[时间线说明](docs/timeline.md) · [能力演进图](assets/01-capability-timeline.png) · [两种路线图](assets/02-two-routes.png) · [配图来源与提示词](docs/illustrations.md)

能力曲线表示可自动完成任务范围的定性变化。AI 编程与渲染反馈逐步进入制作流程；曲线没有使用实测画质或性能指数。

## 贡献与维护

[贡献指南](CONTRIBUTING.md) · [变更记录](CHANGELOG.md) · [原始来源与收录方式](docs/related-lists.md)

## 许可

本仓库原创目录、文章、插图和脚本采用 [MIT License](LICENSE)。链接指向的论文、软件、模型与数据遵循各自许可；本仓库不分发第三方代码或权重副本。新增的原项目预览图保留原始许可，详见 [第三方图片署名](THIRD_PARTY_NOTICES.md)。
