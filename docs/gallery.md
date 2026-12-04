# Project gallery and visual walkthrough

[中文项目详解](project-guide.zh-CN.md) · [Main catalog](../README.md) · [Media notices](../THIRD_PARTY_NOTICES.md)

The entries under Video Shotcraft, Revideo, Show Lab and PaperTalker are **upstream author previews and method figures**, not videos rendered or benchmarked by this repository. Images are stored locally at their original bytes with pinned source commits, attribution and license files. Click an image for its original size; follow the demonstration links to see motion.

## Made here · Folio

[Watch both ten-second cuts, inspect the editable inputs and reproduce the comparison](../examples/folio/README.md). The two original product screens show the same tasks in board and calendar views.

![Folio board and calendar in the same shot](../examples/folio/comparison.png)

## Product promotion — Video Shotcraft

![Upstream Video Shotcraft shot previews](../assets/upstream/shotcraft.webp)

**What to observe:** page-camera moves, product composition, emphasis and an ending. The upstream gallery lets you inspect timing, which a still image cannot communicate. A recipe has to be adapted to the new page geometry, branding, assets and message.

**中文：** 适合找产品界面、标题、卡片和数据镜头的视觉参考。复用时要替换自己的截图、文案和品牌样式，并调整镜头坐标与节奏。

[Live gallery](https://vincentwei1021.github.io/video-shotcraft/) · [Editable template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) · [Project guide](project-guide.zh-CN.md#video-shotcraft)

Source: Vincentwei1021/video-shotcraft, Apache-2.0. [Pinned source and license](../THIRD_PARTY_NOTICES.md)

## Programmatic animation — Revideo

![Upstream Revideo Rubik's cube animation](../assets/upstream/revideo.gif)

**What to observe:** a component encodes the cube and a TypeScript scene sequences its turns. This is an executable-scene example, rather than a promise that every prompt yields a polished film.

**中文：** 这个示例展示组件、运动与场景编排怎样结合。它提供了可检查的源代码，可作为理解程序化动画的起点。

[Template source](https://github.com/midrender/revideo/tree/main/packages/template) · [Documentation](https://docs.re.video/) · [Project guide](project-guide.zh-CN.md#revideo)

Source: midrender/revideo, MIT. [Pinned source and license](../THIRD_PARTY_NOTICES.md)

## Educational generation — Show Lab Code2Video

![Upstream Code2Video planner, coder and critic method diagram](../assets/upstream/code2video.png)

**What to observe:** knowledge is organized before coding, runtime errors are repaired, and rendered layout is reviewed. The diagram shows how code and visual feedback connect; it is not an independent quality comparison.

**中文：** 重点看规划、编码和视觉评价怎样衔接，以及布局问题怎样回到程序修改过程。

[Official demonstrations](https://showlab.github.io/Code2Video/) · [Paper](https://arxiv.org/abs/2510.01174) · [Project guide](project-guide.zh-CN.md#show-lab-code2video)

Source: showlab/Code2Video, MIT. [Pinned source and license](../THIRD_PARTY_NOTICES.md)

## Academic presentations — Paper2Video / PaperTalker

![Upstream PaperTalker slides, subtitles, cursor and speech pipeline](../assets/upstream/paper2video.png)

**What to observe:** slide layout, subtitles, speech and cursor timing are separate coordinated stages; a talking head is an optional module. This is an adjacent presentation-production workflow.

**中文：** 这个流程把论文表达拆成幻灯片、字幕、语音和指针等环节。文档里的管线输入有具体要求，人物模块也有独立依赖。

[Official examples](https://showlab.github.io/Paper2Video/) · [Repository](https://github.com/showlab/Paper2Video) · [Project guide](project-guide.zh-CN.md#paper2video-papertalker)

Source: showlab/Paper2Video, MIT. [Pinned source and license](../THIRD_PARTY_NOTICES.md)

## Further visual references

- [varg code2video templates](https://github.com/vargHQ/code2video-templates): chat stories, phone/product presentation and caption templates; local and generative routes are documented separately.
- [Animation2Code examples](https://anya-ji.github.io/animation2code-website/): compare appearance with motion reconstruction, using the author's stated evaluation setting.
- [DATAREEL](https://data-reel.github.io/): data stories and the relationship between chart animation and synchronized narration.

Original conceptual illustrations for our explainer remain in [illustrations.md](illustrations.md), with their generation prompts. They depict production routes and a qualitative capability timeline, not measured output samples.
