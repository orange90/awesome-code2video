# 代码视频项目图文导览

核对日期：2026-12-03。[返回目录](../README.zh-CN.md) · [作品与流程图](gallery.md) · [费用说明](costs-and-tokens.md)

这份导览按实际任务解释工具和研究：输入什么、经过哪些步骤、能复用哪部分，以及制作时会出现哪些费用。下列介绍依据原项目文档；图片是作者发布的预览或方法图。本仓库没有安装并统一实测这些项目。

## 按任务找起点

| 想完成的任务 | 可以先看 | 需要准备或修改 |
|---|---|---|
| 产品功能、SaaS 宣传片 | Video Shotcraft | 真实截图、准确文案、品牌样式、镜头安排 |
| 对话故事、手机展示、短场景模板 | varg code2video templates | 对话 JSON、页面或素材，以及具体模板要求的输入 |
| 自己搭建视频生成服务 | Revideo、Remotion、HyperFrames | 场景代码、参数接口、渲染环境与任务队列 |
| Rust 动效及参数化渲染 | fframes | Rust 场景、参数及本地渲染器；按实际工程测试导出速度 |
| 用 HTML 做短片并检查字幕版式 | givemotion | 可编辑的 HTML 工程、字体与素材；先用作者演示了解效果 |
| 修改 Agent 生成的网页镜头并保留源镜头 | OpenFilm | 可编辑的 film.html 时间线、网页镜头和命令行缩略图总览 |
| 已有素材自动剪辑 | Editly | 视频、图片、音频与剪辑配置 |
| 已有素材的可追溯 Agent 剪辑 | cutscene | 原片、EDL、逐帧来源记录与成片检查 |
| 浏览器里的时间轴编辑器 | Diffusion Studio Core | 时间轴、交互界面、浏览器媒体能力与部署设置 |
| 用编程 Agent 剪辑已有录屏并添加字幕 | OrkasVideoStudio | 本地素材、剪辑说明、Node.js 与 FFmpeg |
| 带配音的数学或算法解释 | Manim Video Agent、Show Lab Code2Video | 内容、知识核验、布局检查、模型与声音服务配置 |
| 论文演讲视频 | Paper2Video / PaperTalker | 管线所需论文源文件、讲稿及可选参考媒体 |
| 数据驱动的图表叙事 | DATAREEL | 数据表、表达意图、时长与风格参考 |
| 用 Agent 编排结构化数据解释片 | OpenMontage | 保留场景参数、校验编辑产物及检查渲染图表 |

## Video Shotcraft

[原始仓库](https://github.com/Vincentwei1021/video-shotcraft) · [动态镜头画廊](https://vincentwei1021.github.io/video-shotcraft/) · [可编辑模板](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template)

![Video Shotcraft 作者发布的镜头预览拼图](../assets/upstream/shotcraft.webp)

*作者提供的预览，Apache-2.0；来源、固定版本与原始许可证见 [图片署名](../THIRD_PARTY_NOTICES.md)。点击原项目画廊可查看运动过程。*

这个项目补充了产品宣传片制作中的镜头设计知识。它围绕真实页面截图、分镜、Remotion 动画、节奏、声音和逐帧检查组织工作。镜头配方可以告诉 Agent 怎样处理标题、卡片、界面操作、数据和片尾。

例如，做一个研究工具的功能演示，可以先把真实页面和操作结果准备好，再选择标题揭示、界面聚焦、功能切换和片尾等镜头。每个镜头都要调整自己的页面坐标、字号、视觉重点和停留时间。镜头配方有实现参考，降低了完全从空白工程开始的工作量。

上游还提供模板和后续编辑工具，文档介绍了可编辑工程及剪映草稿等交付方式。具体兼容条件以对应导出指南为准。代码与文档采用 Apache-2.0，音频和第三方素材分别保留自己的许可；制作费用可能包括编程模型、Remotion 使用许可、声音素材和渲染。

## varg code2video templates

[原始仓库](https://github.com/vargHQ/code2video-templates) · [模板索引](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md)

这个仓库把不同类型的短视频做成 Agent 可读的文件夹，每种模板附输入要求、修改位置和渲染说明。当前文档列有聊天记录、手机折叠展示、笔记打字、卡片解释和字幕等类型。

选择模板时，先判断自己的内容能否适应该模板的结构。聊天模板可以接收对话数据；产品页面展示需要替换截图或页面；一个完整解释短片通常还要重新安排信息顺序。模板中已有的素材和时长也需要复核。

它明确区分了本地代码渲染与生成素材两条路径。HTML、Canvas、WebGL、Python 模板可以使用本地渲染环境；另外的生成素材模板会调用 Seedance、Kling、Veo、声音等服务。这些路径会产生不同账单，不能把本地模板的费用描述套用到整个仓库。仓库主体为 MIT，内置第三方代码遵循随附说明。

## Revideo

[当前仓库](https://github.com/midrender/revideo) · [官方文档](https://docs.re.video/)

![Revideo 官方 TypeScript 场景的魔方动画预览](../assets/upstream/revideo.gif)

*上游模板预览，MIT。这里只展示作者提供的 GIF，没有在本地重新渲染。*

Revideo 通过 TypeScript 场景描述图形、文字、媒体和动作，提供无界面渲染 API 与 React 预览播放器。它适合把视频工程接到自己的应用中，通过参数或数据生成不同版本。

图中的魔方示例包含明确的组件与运动过程。实际复用时，可以沿着这种方式把可重复出现的对象做成组件，再通过场景函数组织时间。它提供的是渲染与场景能力，脚本、声音和 Agent 编排可以由外层应用补充。

一些旧目录使用 redotvideo/revideo 地址；当前原始仓库已经迁到 midrender/revideo，本目录使用新地址。主体采用 MIT。README 还披露了匿名渲染计数及关闭设置，部署前可以查看当前遥测实现。模型调用、外部素材和托管计算另行计费。

## fframes

[原始仓库](https://github.com/dmtrKovalenko/fframes) · [1.5.0 API 文档](https://docs.rs/fframes/1.5.0/fframes/) · [固定提交的 Hello World 源码](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/examples/hello-world/src/hello_world.rs) · [示例运行及参数说明](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/examples/hello-world/README.md) · [作者的 4K 导出对比](https://fframes.studio/fframes-vs-remotion/)

这是独立的 Rust 代码视频框架：每个视频通过 `Video::render_frame` 返回 SVG 树，CPU 或 Skia GPU 后端绘制，FFmpeg 编码。固定示例是 1920×1080、30 fps、30 秒的无声动画，包含移动方块与帧号文字。标题、字体大小、颜色、方块大小和时间码开关集中于 `HelloWorldArgs`；CLI 和 WASM 桥接共用这组 Rust 参数。修改参数后可在原生播放器或浏览器预览，再由对应渲染器导出。作者还提供编程 Agent 技能。这里核对了示例源码及桥接，未运行预览或编译。

作者的导出测试在同一台 M4 Max 上对 10 秒、4K/30 fps、99,000 个运动圆和 1,000 个变化数字的 SVG 场景各执行一次；Skia GPU 为 4.07 秒，Remotion/FFmpeg 为 118.68 秒。两者都用 VideoToolbox，计时不含编译、准备素材、打包或浏览器启动，未比较画质；原测试构建还有本地改动，不能把固定提交当作精确复现。表现只适用于作者的该场景，不能推断一般视频都快约 29 倍。

仓库代码为 MIT。1.5.0 的 API 文档已公开；核对源码为 2027-01-02 的提交。GPU、编解码器、WASM 与浏览器环境须按实际平台配置，模型、素材另核成本与许可。本仓库未本地编译、渲染或运行作者测试。

## HyperFrames

[原始仓库](https://github.com/heygen-com/hyperframes) · [v0.10.45](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.45) · [时间线 JSON 规范](https://github.com/heygen-com/hyperframes/blob/v0.10.45/packages/core/schemas/timeline-import.json)

v0.10.45 发布了用于交接剪辑的 `hyperframes-timeline/1` JSON 规范和解析器，可用来检查片段、时长与转场是如何表达的。规范提到的 `hyperframes init --timeline` 尚未随该版本发布；将时间线导入为可编辑工程的命令和 OTIO 转换器是[上游分阶段开发计划](https://github.com/heygen-com/hyperframes/pull/9892)的后续步骤。

**证据：** 已核对 v0.10.45 的格式规范、命令行源码与上游 PR；未安装或试跑导入。

## givemotion

[原始仓库](https://github.com/givemotion/givemotion) · [作者发布的演示与生成记录](https://givemotion.org/#styles)

givemotion 让编程 Agent 用 HTML、CSS 和 JavaScript 写可编辑的视频，用无界面 Chrome 逐帧取图，再用 FFmpeg 导出 MP4。它也提供选帧预览和文本裁切、重叠等版式检查。适合需要反复改标题或字幕的短片，例如先做一段带字幕的图表解释，再查看文字最密集的帧。

代码采用 MIT。项目页列出的示例是作者发布的单次生成记录，不是本仓库实测或独立质量比较。本地渲染和外部编程模型费用应分开计算。

## OpenFilm

[原始仓库](https://github.com/openfilm/openfilm) · [格式规范](https://openfilm.dev/spec/) · [CLI 文档](https://openfilm.dev/docs/cli/) · [v0.5.5 发布记录](https://github.com/openfilm/openfilm/releases/tag/v0.5.5)

OpenFilm 把镜头和剪辑分开：网页负责画出镜头，`film.html` 负责把镜头、素材与音轨排到时间线上。比如 Agent 已经生成标题镜头，只想改标题时，可以用时间线中的元素覆盖保留源镜头，再用 `film look` 生成缩略图总览查看结果。官方文档还说明了同一时间点的重复取帧检查，但这不代表不同机器的渲染结果一致。

**证据：** 官方规范、CLI 文档和 2026-12-08 的 v0.5.5 发布记录；未安装或实跑。

## cinetic

[原始仓库与作者样片](https://github.com/Leonxlnx/cinetic#readme) · [v2.0.0 发布记录](https://github.com/Leonxlnx/cinetic/releases/tag/v2.0.0)

cinetic 是基于 Remotion 的 Agent 技能和动效组件库，适合做发布片、更新视频与界面演示。比如先用动态标题和产品界面做一段演示，再用作者文档中的逐帧工具检查一个转场，看看观众的注意力是否还能跟住界面里的目标。它依赖 Remotion，不是独立渲染器。

**证据：** 作者发布样片、README 和版本记录，未在本项目安装或渲染。仓库为 MIT，复用配乐、图标等素材时应另核许可。

## Huashu Motion

[原始仓库](https://github.com/alchaincyf/huashu-motion) · [v0.6.1](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.6.1) · [作者的画面批注演示](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/README.md#指着画面改)

一支片子以 `index.html` 为可编辑源文件。审阅发布片时，可以在浏览器编辑器里暂停到某一帧，点中要改的按钮或字幕。批注会附上时间点、场景、元素和源码位置，供 Agent 修改后回到同一处复查。作者的批注演示用重建界面呈现，代码细节是示意；仓库还提供作者发布的成片供参考。

它与同作者的 Huashu Art Motion 是两个仓库：前者适合在画面里批注、迭代发布片；后者的目录示例重点是用 JSON 调整解说图表与动效时间。这里依据 v0.6.1 的源码和作者文档，未本地安装或渲染。仓库采用 MIT；素材和配乐的复用许可需另核对。

## Huashu Art Motion

[原始仓库和作者样片](https://github.com/alchaincyf/huashu-art-motion#readme) · [可编辑的图表 JSON](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/scripts/engine/examples/t3_finance_chart.json) · [v1.3.2 发布记录](https://github.com/alchaincyf/huashu-art-motion/releases/tag/v1.3.2)

这是面向中文创作者的代码动画 Agent 技能。可以先用上游的七秒图表示例看清结构：标题、数据和动效时间点分开写。改一个柱子的数值或高亮出现的时间时，不必重写整幕。Open Design 内置的是这个上游项目的改编版本，不另算一个原始工具。

**证据：** 作者文档及固定版本示例；本项目未安装或渲染。v1.3.2 于 2026-12-11 发布，更新的是分镜色板检查，不是新渲染引擎。

## Editly

[原始仓库](https://github.com/mifi/editly) · [官方示例](https://github.com/mifi/editly/tree/master/examples)

Editly 是基于 Node.js 和 FFmpeg 的声明式剪辑工具。它可以接收现成视频、图片、标题和音频，用 JSON5 配置、命令行或 JavaScript API 组织片段、图层和转场。

它特别适合素材已经准备好的任务。例如，把一组产品图、几段演示录屏和固定片尾组合成不同长短的视频，剪辑规则可以保留在配置中。AI 可以帮助生成配置，重复运行同一规则时也可以直接使用已有配置。

这里的复用单位主要是剪辑说明和素材组织方式。复杂的自定义画面可结合 Canvas 等接口，但需要相应实现工作。项目采用 MIT，运行依赖 FFmpeg、ffprobe 及相关图形环境。没有额外调用生成服务的剪辑过程，主要消耗渲染计算与存储。

## Diffusion Studio Core

[当前仓库](https://github.com/diffusionstudio/core) · [官方文档](https://docs.diffusion.studio/docs)

Diffusion Studio Core 使用 TypeScript、Canvas 和 WebCodecs 在浏览器里处理时间轴、图层、文字、音频、关键帧和最终输出。项目名称含有 Diffusion，但它的核心定位是视频合成引擎。

开发者可以把这个引擎放进自己的编辑器，在界面中调整素材，再输出视频。它适合需要浏览器预览、交互编辑和媒体合成的应用。它不会自动替应用设计完整的时间轴界面，也不是直接根据一句提示词生成电影画面的模型。

代码许可证是 MPL-2.0；当前 README 另外说明了渲染水印和付费去水印密钥。评估成本时，应把源码许可、输出要求和实际采用的渲染方案分别核对。浏览器功能支持及部署所需的跨源隔离设置，也要按官方文档确认。

## Dojo Video Engine / Agent

[引擎 v1.2.3 发布记录](https://github.com/PansaLegrand/dojo-video-engine/releases/tag/v1.2.3) · [独立终端示例](https://github.com/PansaLegrand/dojo-video-engine/blob/c8ba5556617fcdc19a95d5f4cbe455a24c393c6c/examples/terminal-editing/README.md) · [编排与修订源码](https://github.com/PansaLegrand/dojo-video-engine/blob/c8ba5556617fcdc19a95d5f4cbe455a24c393c6c/examples/terminal-editing/author.mjs) · [配套本地剪辑 Agent](https://github.com/PansaLegrand/dojo-video-agent) · [财报可编辑工程说明](https://github.com/PansaLegrand/dojo-video-agent/blob/2686e6bf255d1d9ca2067ba1689a4c21c83a8389/examples/amd-earnings/README.md) · [编辑器实际引擎版本](https://github.com/PansaLegrand/dojo-video-agent/blob/2686e6bf255d1d9ca2067ba1689a4c21c83a8389/config/engine-release.json)

引擎把素材、图层、关键帧和时序表达为可保存的 TypeScript/JSON Scene，支持帧检查与兼容浏览器里的 MP4 导出；它不自带完整编辑器界面或模型循环。Dojo Video Agent 是配套的本地时间线编辑器，提供手工编辑、聊天工具与历史；托管版 DojoClip 的账号和在线服务不属于这套本地源码。

作者终端样例固定使用已发布的 v1.2.3：两个合成片段分别从原素材 1 秒和 0.5 秒开始取 2 秒，拼成 30 fps、120 帧。标题覆盖前 60 帧。作者源码用 `expectedRevision: 0` 改标题，拒绝重复使用旧版本的写入，并断言其他规范化 Scene 字段不变。文档还描述逐帧解码检查与独立重开工程；这些校验只针对合成样本，不等同通用画质评价。终端渲染仍需 Chromium，不是纯 Node 渲染，也不代表提供官方 Codex 插件。

另一作者案例是 AMD Q3 2026 的 63 秒财报解释片，六组可编辑图形、26 条已排时字幕和一条旁白。文档示范把 10 秒处的季度营收标题改掉再从同一工程导出；原片采用脚本化 Agent 工具调用和已有 ElevenLabs 录音，不是自主模型一次生成成功的证明。此处仅链接上游工程说明，不下载或复制媒体。

引擎 v1.2.3 发布于 11 月 9 日；12 月 13 日所审编辑器源码实际随仓库携带尚未发布的 1.3.2-rc.1 引擎候选包，不能当作正式发行。两仓库为 MIT 源码；本地编辑和兼容浏览器导出无需模型密钥，聊天及可选语音服务可能收费。Node 20.19+，终端示例还需 FFmpeg 和 Playwright Chromium。以上为版本、文档及源码核对，未安装或本地实跑。

## OpenVideoHarness

[项目仓库](https://github.com/ZLHad/OpenVideoHarness) · [v0.12.0 发布记录](https://github.com/ZLHad/OpenVideoHarness/releases/tag/v0.12.0) · [作者 Studio 演示](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) · [固定版本的版本对比文档](https://github.com/ZLHad/OpenVideoHarness/blob/d606fec469c57acf3c058e2757bef1b91ff95102/docs/project-format.md)

如果只想改 5–8 秒的画面、保留其他画面和原声，可以在 Studio 按时间段留意见，再对照修改前后的成片。v0.12.0 之后的 12 月 13 日源码提交记录了 `versions audit`：分别比较两版的画面、声音和时序，标出指定范围之外的差异，把无法确认的片段留给人复看。该命令的证据来自固定源码提交，不归入 v0.12.0 的已发布功能。

目录依据作者的发布记录、演示和源码文档，未安装或本地渲染。仓库源码为 MIT；配乐、素材及可选在线服务的费用和许可需另核对。

## OrkasVideoStudio

[独立项目仓库](https://github.com/Orkas-AI/Orkas-VideoStudio) · [固定版本的功能和安装说明](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/README.md) · [MIT 许可证](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/LICENSE)

如果已经录好一段产品演示，可以把录屏和剪辑说明交给现有编程 Agent。它可通过 CLI 或 MCP 调用时间线和媒体编辑工具，裁剪片段、添加字幕并渲染本地 MP4。检查每个场景和字幕的位置，再把确认后的版本交付。该例依据上游文档，没有本地实跑。

源码为 MIT。需要 Node.js 22 或更新版本以及 FFmpeg 和 ffprobe。剪辑和字幕制作无需媒体供应商密钥。可选的图片、视频或语音生成使用自行配置的供应商账户，可能另行计费。

## ViMax Code to Video

[固定版本文档](https://github.com/HKUDS/ViMax/blob/v1.4.1/web/README.md#code-to-video) · [v1.4.1 发布说明](https://github.com/HKUDS/ViMax/releases/tag/v1.4.1)

如果手上已有两张静帧，可以参考文档里的六秒叠化与慢推镜头。Pi 先做或修改分镜，再写代码逐镜渲染并合成，视频和源码都可在项目的 Files 面板找到。这里收录的是 v1.4.0 上线、v1.4.1 增加画幅锁定的 Code to Video 模式，不是 ViMax 的视频模型工作流。

代码渲染运行在 Linux 上的 Bubblewrap 沙箱，不需要视频生成模型的 API 密钥；对话和可选的图片生成仍可能计费。以上依据固定版本文档和示例指令，未本地实跑。

## reelme

[多平台渲染发布记录 v0.2.2](https://github.com/RubenGlez/reelme/releases/tag/v0.2.2) · [后续固定提交使用说明](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/README.md) · [Bun 发布片简报](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/gallery/bun/reelme.json)

例：维护开发者工具的版本宣传片。作者 Bun 示例把终端、代码和功能场景写在 JSON 简报中，选择 README、YouTube、X 三种发布格式。固定提交的更新模式要求对照新 changelog 和仓库，提出针对既有简报的修改，再由本地 Remotion 渲染 MP4/GIF。只改简报不等于局部重渲染；[固定提交的导出逻辑](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/cli/src/render.mjs)仍逐个渲染所选完整成片及适用的预告片。示例中的性能数字和终端文本是简报中的内容，不是独立实测结果，正式发片前应以自己的数据和实际输出替换或核对。这里核对了发布记录、文档及作者简报，未安装或渲染。

## Showtime

[v0.4.6 发布记录](https://github.com/FavioVazquez/showtime/releases/tag/v0.4.6) · [分段渲染文档](https://github.com/FavioVazquez/showtime/blob/v0.4.6/skills/showtime/references/render.md) · [作者 Black 发布片修订案例](https://github.com/FavioVazquez/showtime-examples/blob/e2c066a02bd30bb3f0ba70a6b0b324968a2ab277/examples/15-oss-release-black/README.md)

例：一条完整视频导出后发现第 12–18 秒的字幕有误。按文档可指定这段时间，向附近关键帧扩展后重新捕获并拼回同一项目、帧率、时长和尺寸相匹配的上一版成片；v0.4.6 也支持在已有匹配尺寸的变体上拼接。编码参数或 FFmpeg 版本不同可能仍需整片重新编码，音频变化可能需要重新混音；没有兼容的完整成片时，只会得到一个片段，不是可交付的完整视频。作者 Black 案例通过检查时间戳修正了终端结果先于回车出现的问题，但使用的是完整导出，不能当作局部拼接实测。固定版本文档与作者案例已核对，未本地实跑。

## reelsmith

[固定提交的时间线与检查规范](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/docs/editor-spec.md) · [作者海水解释短片工程](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/examples/sea/project.json) · [旁白时间文件](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/examples/sea/voice/voice.json)

例：重录一段解释旁白后，希望关联的数字卡片和镜头跟着时间变化。作者的海水短片中，数字卡片 `n1` 的起点写为 `line:4+5.5`；旁白文件第 4 句从 17.026 秒开始，按文档公式相当于 22.526 秒（帧取整前）。这一锚点表达与旁白的相对关系，而非写死绝对秒数。也可以锚定其他片段的终点；工具文档描述原子编辑、撤销、预览帧布局检查及交付门槛。重录后仍需复核时序、读字和完整成片；相对锚点不代表只重新渲染受影响片段，或自动解决所有重叠。

2026-12-22 固定源码提交的包清单标为 v0.2.3，代码许可证为 Apache-2.0；这里不将源码版本当作已发布的独立发行包。旧版本曾使用其他许可，Remotion 也有自己的许可条件。该上游样例包含生成素材与旁白，并非完全由代码绘制；生成素材、声音及模型调用可能另行计费。仅核对文档和结构化时间线，未获取样片媒体、安装或本地渲染。

## RoosterEdit

[v0.2.0 发布记录](https://github.com/WesleyQDev/RoosterEdit/releases/tag/v0.2.0) · [后续固定提交剪辑计划模板](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/templates/plan.example.json) · [剪辑软件交接文档](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/references/nle-handoff.md) · [导出实现](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/scripts/rooster.mjs#L9565-L9646)

例：剪辑师要接手一段采访的 Agent 粗剪。模板在 `edit/plan.json` 的结构中分别记录要删除的停顿（12.4–18.2 秒）、重录片段（41.0–46.5 秒）和原因，还记录图形与字幕等元素。先人工审查剪切计划，再生成工程或导出剪切列表。代码支持 CMX 3600 EDL 和基础 FCPXML 1.10；两者都只交接源素材剪切范围，后者把保留区间放在单一视频轨上，不包含叠层、配乐、字幕或复杂特效。应一起交付原素材和计划，导入时核对路径、帧率和切点，剩余元素需要另行制作。该固定提交的 FCPXML 使用原素材绝对路径，且时间分母取整：29.97 fps（30000/1001）下 1800 帧应为 60.060 秒，写成 1800/30s 则为 60.000 秒。搬迁后需要重新关联素材，分数帧率要单独核查时间偏差；这是源码计算，并非已实测的导入行为。模板是结构示例，不是已验证的采访成片或剪辑软件导入结果。

可选 FilmCraft 组装路径可将元素另外渲染为带透明通道的片段，并保留基础音视频轨，但不同于上述剪切列表，且没有自动把人工改动全部写回原计划。这里的后续源码提交日期为 2026-11-20，包清单标为 v0.3.0（GitHub 已核实的独立发布为 v0.2.0）；该提交已移除 Remotion，采用 HyperFrames 和 FFmpeg。MIT 源码；Node.js 22+、FFmpeg、浏览器及可选工具另有运行条件，外部模型服务可能收费。只核对作者文档、模板和导出实现，未安装、运行或测试 NLE 导入。

## cutscene

[原始仓库与作者演示](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/README.md) · [可编辑样例](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/examples/demo/lineup_reel.json) · [来源记录源码](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/src/cutscene/core/provenance.py) · [交付检查](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/docs/checks.md) · [作者测量](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/docs/measurements.md)

与生成新画面的工具不同，cutscene 让编程 Agent 把已有素材的剪切、变速、裁切和字幕写进 `edl/1` JSON，由 FFmpeg 渲染。相比只交付剪切列表，`provenance.csv` 还对每种输出规格的每一帧写入来源 ID、源帧号和变换 ID；转场可记录两个来源，片尾卡等非原片画面也有相应类型。交付时可以保留源素材、剪辑 JSON、校验报告和渲染记录，方便核对异常来自素材、计划还是渲染。

作者的 Lineup reel 示例包含五段视频、一张照片和片尾卡；其中一个 59.94 fps 镜头以 0.5 倍速度播放，输出时间线为 30 fps。作者记录的样例为 288×512、245 帧，18 项硬检查全部通过；另一组真实素材的来源核对报告显示，10 个抽样帧的标记源帧均比相邻候选帧更接近输出，PSNR 至少高 1 dB。这个结果不是对所有输出帧的像素级保证，检查也不评价审美或环境噪声；没有渲染记录的外部成片会跳过相关检查。

12 月 3 日固定提交的清单为 0.1.0.dev0（预 Alpha），不是已确认的正式发行版。MIT 代码，Python 3.10+、FFmpeg 6+、macOS/Linux；原始示例素材采用单独许可，Agent 的模型费用另计。可导出 OTIO、FCP 7 XML 等，但导出流程会报告近似或舍弃的元素，不应当作无损工程往返。仅阅读作者源码与上游报告，未本地渲染或导入剪辑软件。

## OpenMontage

[固定源码与作者演示](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/README.md) · [Agent 制作协议](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/AGENT_GUIDE.md) · [可编辑图表示例](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/public/demo-props/world-in-numbers.json) · [场景参数说明](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/SCENE_TYPES.md) · [结构契约测试](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/tests/contracts/test_edit_decisions_explainer_contract.py)

OpenMontage 由现有编程 Agent 按制作阶段调用工具，保存研究、脚本、分镜、素材与编辑决定等中间产物。与只交付 MP4 相比，可保留 `edit_decisions` 的剪辑时间、场景类型和图表数据，以及项目内其他产物。Remotion 路线包含文字、数据图表、对比卡、进度条和模拟终端等代码绘制场景；系统也有可选的生成式素材路线。

作者的 World in Numbers 示例参数定义了 0–22 秒内五个场景，其中 7.5–13 秒为柱状图，13–18 秒为饼图；两图分别含四项数据，五个场景的外部片段路径均为空，音频对象也为空。可从这个示例出发修改图表数值及时间范围，再核对图表与旁白或字幕是否一致。12 月 24 日提交修正了 `edit_decisions` 的场景字段验证，加入覆盖实际组件类型、作者示例参数及错误字段拒绝的契约测试。这是编辑结构的证据，不代表视觉效果或整条生成管线已通过独立验证。

本次依据 2026-12-24 固定源码，`setup.py` 标为 0.1.0，未核实独立标记发行版。仓库代码为 [AGPL-3.0](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/LICENSE)；Python 3.10+、受支持的 Node.js 与 FFmpeg 等运行条件另计，Agent 服务、第三方生成素材和渲染器许可也需分别确认。仅静态核对示例 JSON、组件实现、文档和测试源码；未安装、调用服务、渲染或复制作者媒体。

## LaunchClip

[v0.4.2 发布记录](https://github.com/ClutchCut/launchclip/releases/tag/v0.4.2) · [固定源码的 Studio 审阅流程](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/docs/guide/studio.md) · [反馈文件约定](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/docs/REVIEW_NOTES.md) · [独立 HTML 示例](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/examples/hyperframes-local/README.md) · [模拟产品录屏计划](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/examples/sso-app/demo/DEMO-PLAN.json)

例：先做一条产品介绍视频，把分镜保存在 `storyboard.json`。审阅时针对图表所在的 s3 场景，在 11.2–16.2 秒留下备注；作者协议将场景 ID、时间区间、草稿路径、处理状态与回复存入 `REVIEW-NOTES.json`。工作流文档描述 Agent 读取反馈、改分镜、按场景重渲染并拼回草稿。交付前应核对修改的时间区间、未修改场景与完整输出，不能仅凭备注状态确认局部渲染正确。另有基于浏览器操作的产品录屏路线；作者模拟订单应用的计划包含标记发货及筛选订单两个流程，使用本地模拟数据。

独立 HTML/GSAP 示例源码中，三张卡片分别在 0.3、2.3、4.3 秒开始出现，进度条持续 8 秒；作者报告在 Mac 上得到一段 1280×720、30 fps、240 帧的无声成片。该示例单独固定了较早的 HyperFrames 0.7.111，不等于后续完整工作流的渲染验证。v0.4.2 发布于 12 月 3 日，本次具体工作流依据 12 月 24 日的后续源码（包清单仍为 v0.4.2，HyperFrames 0.8.231、Remotion 4.0.543）。MIT 源码；Node.js 22+、FFmpeg 与浏览器，Remotion 许可另计；现有 Agent 订阅路线与按量 API 路线成本不同。仅核对作者文档和源码，未本地安装、调用服务、录屏或渲染。

## Product Demo Director

[固定版本 v1.0.0 与作者样片](https://github.com/crimeacs/product-demo-director/releases/tag/v1.0.0) · [一分钟发布片源工程](https://github.com/crimeacs/product-demo-director/blob/v1.0.0/examples/save-the-cat/README.md)

例：发布一个新功能时，先用实际录屏对照脚本中的功能说法，再用 Remotion 生成短片。交付时把构建计划和成片校验记录与 MP4 一起保留，可回查素材、帧数、解码与响度检查。作者样片里的工作台是标注过的重演，并非 Agent 界面的原始录屏。固定版本用 ElevenLabs 对齐旁白并生成配乐，可能产生费用。这里核对了发布说明与上游示例，未本地实跑。

## OpenMotion

[固定版本文档](https://github.com/nexu-io/openmotion/tree/v0.2.1) · [可编辑的产品宣传片 HTML 示例](https://github.com/nexu-io/openmotion/blob/v0.2.1/template-library/product-promo/index.html)

只有参考视频时，可先用 Motion.md 记录镜头顺序、时间、转场和可替换素材，再交给 Agent 重建。已有工程时，可以直接修改 HTML；例如固定版本仓库中的产品宣传片示例。这个版本依赖 HyperFrames；这里收录的是参考片拆解和编辑工作流。参考片用于指导重建，不代表能找回原工程。依据作者文档与示例源码，未本地渲染。

## Manim Video Agent

[原始仓库](https://github.com/aviasthana1/manim-video-agent)

这个项目把 Markdown brief 接到场景规划、代码生成、静态和视觉检查、渲染、配音及合成。其结构允许单独使用部分模块，也允许某个场景失败后局部重试。

对数学或算法解释而言，场景隔离很有用。比如傅里叶级数讲解可以依次组织单个波形、谐波叠加和频域解释；修改其中一段时，可以保留已经确认的其他场景。知识内容、标签与声音时序都需要在输出后检查。

它的 README 将项目标为 alpha 开发工具，并列出 Python、Manim、FFmpeg、OpenRouter 与 Inworld 等依赖。代码采用 MIT。生成的 Python 会在渲染时执行，上游文档为共享服务和不可信输入提供了隔离建议；模型与配音用量会形成外部费用。

## Show Lab Code2Video

[论文](https://arxiv.org/abs/2510.01174) · [代码](https://github.com/showlab/Code2Video) · [项目演示](https://showlab.github.io/Code2Video/)

![Show Lab Code2Video 官方方法图](../assets/upstream/code2video.png)

*原始方法图，MIT；点击图片可打开原尺寸。图中的案例和结果属于原作者展示。*

这项研究把知识讲解组织成规划、编码与视觉评价三个部分。规划阶段确定讲解顺序和素材，编码阶段生成 Manim 程序，评价阶段根据渲染结果反馈空间布局等问题。方法图展示了如何把运行错误和视觉问题接回修改过程。

它适合学习教育视频 Agent 怎样组织任务，以及怎样评价生成视频。复用时要核对模型配置、素材接口、Manim API 和论文中的任务范围。研究系统的实验表现与一套直接部署给普通用户的产品体验，需要分别评价。仓库采用 MIT，模型、素材服务和渲染会带来实际开销。

## Paper2Video PaperTalker

[论文](https://arxiv.org/abs/2510.05096) · [代码](https://github.com/showlab/Paper2Video) · [官方样例](https://showlab.github.io/Paper2Video/)

![PaperTalker 官方论文演讲视频制作流程](../assets/upstream/paper2video.png)

*原始方法图，MIT。人物讲解是上游展示的可选模块，不是本仓库生成的人物视频。*

Paper2Video 同时提供论文演讲视频评测和 PaperTalker 制作框架，处理幻灯片、字幕、指针、语音及可选人物讲解。它补充的是学术表达这一类具体任务。

README 中的制作管线使用 LaTeX 论文源文件及相关参考输入，不能据此把所有任意 PDF 都视为已经支持的一键输入。生成的幻灯片也要检查图表、公式、引用和讲解次序。人物模块可以跳过，使用时要单独准备其依赖环境。

研究中的代码主体采用 MIT。人物生成依赖、模型权重和参考媒体具有各自条件；模型调用、TTS、可选人物渲染与计算资源也会分别产生费用。它是相邻的演讲视频制作流程，和 Manim 或网页动效的侧重点不同。

## DATAREEL

[论文](https://arxiv.org/abs/2604.25220) · [数据与代码仓库](https://github.com/vis-nlp/DataReel) · [项目页](https://data-reel.github.io/)

DATAREEL 研究从数据表、表达意图、目标时长和风格参考出发，生成可执行的数据动画与同步字幕。它有助于讨论数据叙事：先选择需要表达的变化，再安排图表和解释的出现时间。

可沿时间线回看 2024 年的 Data Director，了解多个 Agent 怎样从数据安排叙事和动画，再看 DATAREEL 把哪些环节做成了可比较的任务。[Data Director 论文](https://arxiv.org/abs/2408.03876)

比如一段按季度变化的经营数据，视频可以依次强调趋势、拐点和对照。这是任务示例；实际生成过程必须使用准确数据，保持坐标和单位一致，并检查字幕是否与画面同步。

它首先是一项研究评测，包含数据、生成和评价相关工作。公开仓库不自动赋予所有数据的再分发权限，使用前应查看对应数据条款。它还可以与 Animation2Code 和 VibeVideoBench 一起阅读：三者分别补充数据叙事、参考动画重建和完整音视频交付的评价角度。

## CodingDINO

如果手上已有一段参考视频，目标是拿到可修改的场景代码，可以看 [CodingDINO](https://skywalker-yqz.github.io/CodingDINO/)。它重建的是新程序，并不恢复视频的原始工程。[论文图 9](https://arxiv.org/html/2611.40817#S9) 展示了一个局部修改：作者改一行 Three.js 代码加宽纸箱，机器人仍沿原路径运动。这是作者示例，未本地复现。想比较重建效果时，可搭配阅读 [Animation2Code](https://arxiv.org/abs/2606.28593)，把外观和时间动态分开检查。

## nanolize / nano-code2video

[nano-code2video 技能](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill)面向已经用编程 Agent 写程序化视频的人。它用共享函数、镜头表和统一渲染入口减少重复，覆盖 Three.js、GLSL、Blender 等。可以先拿同一份 brief 对照有无技能的两次结果。

[作者演示](https://nanolize.github.io/nanolize-code2video-page/)与[示例源码](https://github.com/nanolize/code2video-nano)涵盖 21 个项目、23 组对照。按演示页逐组百分比取算术平均，17 组 GPT-6.3 Astra（xhigh）对照中，代码 token 平均少约 43%，会话 token 少约 77%，费用少约 58%。部分费用是估算；代码 token 是衡量源码体积的口径，有别于会话 token。作者披露有开发集样例，不能据此断言成片等质或每次都省一半。未独立复现，未纳入榜单。

## 几项评测应该怎样搭配阅读

| 关注的问题 | 评测入口 | 评估重点 |
|---|---|---|
| 知识讲解是否有效 | MMMC / TeachQuiz | 教育场景及其知识传递代理指标 |
| 数学解题动画能否逐步讲对 | [VisualEDU](https://aclanthology.org/2025.findings-emnlp.889/) | 检查模型能否理解题意、编写 Manim 代码并生成连贯的分步解答 |
| 完整视频是否满足要求 | Code2Video-Compass | 多种输入、类型与复杂度 |
| 参考动画的运动是否还原 | [Animation2Code](https://arxiv.org/abs/2606.28593) | 分开检查外观和时间动态 |
| 在限制时间内能否交付含声音成片 | [VibeVideoBench](https://arxiv.org/abs/2610.35864) | 任务要求、音视频质量和交付可靠性 |
| 修改是否正确，其他内容是否保留 | AVCodeEdit | 局部与全局编辑、音画对应及保留情况 |
| 专业交付是否同时具备成片与可编辑工程 | [FrontierVideo](https://github.com/FrontierVideo/FrontierVideo) | 参考重建的对象级检查与创作任务的脚本遵循度 |
| 从视频重建源码后能否按要求局部编辑 | [ReelCodeBench](https://mrakas.github.io/reelcode/) | 编辑完成度、未指定内容的保留率、视觉质量 |

FrontierVideo 的研究共 100 道任务，五类各 20 道；截至 2026 年 12 月 28 日的[固定版本](https://github.com/FrontierVideo/FrontierVideo/tree/d31963c9906e4f11600f31892bec8b6691c3a033)，公开开发集只有 20 道（含验证器，16 道参考重建任务还给出参考工程），其余留出。比如 Motion Fusion 可按对象检查位置、时序和运动，再额外查看帧级诊断；Script Realization 则由视频模型按 brief 评分，需要外部评判服务。公开答案不可当作独立测试，榜单比较的是模型与 Harness 的组合。第三方素材有独立授权限制。这里仅审阅作者文档，没有运行评测或搬运媒体。

ReelCodeBench 的 [论文](https://arxiv.org/abs/2611.36565) 和 [数据卡](https://huggingface.co/datasets/marcuskwan/ReelCodeBench) 给出 420 段参考视频及各自的编辑任务，共 844 个改动要求。例如可指定某个时间区间停住运动中的对象，同时保持此前运动与其他画面元素；评估分开看这些改动和应保留项。模型先从像素重建新的 HTML 程序，再编辑自己的程序，重建错误可能延续到后续编辑。两种视觉语言模型对渲染画面评分，不能当成逐像素的无损验证。截至 [2026 年 12 月 3 日固定提交](https://github.com/Mrakas/reelcode/tree/610c11023f31e56b7ab64cc40cfb26cff1378b28)，数据与重建的 SSIM、DINOv2、CLIP 抽样指标脚本已公开，完整渲染器、求解器与判分脚本仍待发布；数据按片段授权，未核实统一代码许可证。这里只审阅资料，不复现成绩或下载素材。

这些任务的输入、工具环境和判分方式各不相同，应沿各自的任务定义阅读结果。[完整评测目录](../README.zh-CN.md#测评与反馈层)

## 学习资源

- [The Nature of Code](https://natureofcode.com/) 用可运行的 p5.js 例子讲力、振荡和粒子系统。可以先改重力或初速度，再用 [saveGif()](https://p5js.org/reference/p5/saveGif/) 导出动图观察差别。
- [The Book of Shaders](https://thebookofshaders.com/) 从片元着色器入门，页面中可以直接修改代码。做片头纹理时，可先试渐变和噪声，再用时间变量控制变化速度。
