# Code2Video benchmark 对比：模型排名、评测方式、token 与费用

**核对日期：2026-12-04。** 这是原始论文与官方榜单的资料汇编，没有自行运行模型。网页榜单可能继续更新；论文结果固定到下列版本。金额均为 **USD**，K = 1,000 token。

[查看每日同步的 AA 与 Compass 排名](leaderboards.md) · [返回中文目录](../README.zh-CN.md) · [成本与 Seedance 对照](costs-and-tokens.md) · [下载结构化快照](../data/benchmarks-2026-12-04.json)

## 先选对评测，再看排名

| 评测 | 主要回答什么问题 | 本页采用的结果与规模 | 排名依据 | token 与费用公开程度 |
|---|---|---|---|---|
| [Code2Video-AA](#code2video-aa) | 一次生成的产品、品牌短视频是否好看、符合 brief？ | 2026-12-04 网页，114 briefs，30 个模型条目 | 五个维度 Elo 的均值，越高越好 | 取得 27 个条目的精确输出总量；部分费用可直接核对 |
| [Code2Video-Compass](#code2video-compass) | 文字、图片、视频参考能否变成通用视频代码？ | arXiv v2，2026-11-30；数据集 2,104 任务，实际比较固定子集 1,054 任务，18 模型 | Avg. Rank，越低越好 | 平均输出 token；另有估算费用图，未取得精确逐模型金额 |
| [VibeVideoBench](#vibevideobench) | 编程 Agent 能否独立调试、渲染并按时交付成片？ | arXiv v3，2026-12-01；239 任务 × 9 系统 | 未交付记零的 L3；另列 Strict 与 Human Elo | 输出 token 中位数、API 费用均值和中位数均有 |
| [MMMC / TeachQuiz](#mmmc-teachquiz) | Manim 教育动画是否清楚、美观、能传递知识？ | Code2Video 论文 v1，2025-10-01；6 个 Agent 配置 | 本页按 Aesthetics Avg 排序，另列 TeachQuiz | 每 topic 平均 token；未取得美元费用 |
| [Animation2Code](#animation2code) | 能否看参考动画并还原可运行的网页代码？ | arXiv v2，2026-11-08；数据集 1,069 动画 | 分别看外观与时序；本页限定 2 FPS 图像帧输入 | 未取得实际生成 token 或逐模型费用 |
| [DATAREEL](#datareel) | 能否将数据、叙事意图与样式变成动态图表故事？ | arXiv v2，2026-08-06；328 样本，8 模型 | 直接生成的代码级 Overall | 未取得逐模型 token／费用；论文有流程级粗略费用 |

这些榜单没有共同的总分。AA 的 Elo、Compass 的平均名次、Vibe 的 L3 和 DATAREEL 的代码评分不能换算后混排。同名底座也可能使用不同推理设置、工具、输入方式、调试次数和计费价格。

表中的 **—** 表示未从本次核对的原始资料中取得该口径的数据，**不表示免费或零消耗**。它也不意味着作者在所有渠道都未披露。JSON 中保留为 `null`。

## Code2Video-AA

### 评测方式

模型根据一份设计 brief 生成一个 HyperFrames HTML composition，用 HTML 排版、GSAP 动画，随后渲染。Gemini 4 Argon 在不知道模型名称的情况下，对同一 brief 的两个成片做五个维度的比较：吸引力、意图遵循、构图、时间一致性、完成度。各维度分别拟合 Elo，总分取其均值，GPT-5.5 (Xhigh) 锚定 1000。

它适合观察品牌／产品动效的一次生成质量。它是 Artificial Analysis 对 HeyGen Code2Video Bench 的独立实现；两者不能视为同一套排名。[官方榜单与流程](https://artificialanalysis.ai/evaluations/code2video-aa) · [HeyGen 原始 benchmark](https://www.heygen.com/research/introducing-code2video-benchmark)

### 排名与消耗

下表保留网页原榜顺序和显示精度。`±` 按原榜显示，置信区间重叠时不宜把邻近名次理解为确定胜负。

¹ 整套输出总量来自官方页面公开载荷中的 `canonicalEvalTokenCounts.code2video`，为 `answer + reasoning`；**每任务 K 是本仓库用总量 ÷ 114 ÷ 1000 推算的平均值**，不是逐题中位数。JSON 保留原始 input、answer、reasoning 字段，便于复核。没有取得精确用量的三项留空。

² 费用列仅填入本次网页摘要直接公布的均值。其余模型不使用当前 API 单价自行倒推；更多已公布的历史费用另列在下一张表。[当前榜单：排名、Cost、Token Usage](https://artificialanalysis.ai/evaluations/code2video-aa)

<!-- BENCH:aa:START -->

| 原榜序号 | 模型／推理设置 | Elo ± 原榜区间 | 整套输出 token | 输出 K／任务¹ | API $／任务² |
|---|---|---|---|---|---|
| 1 | Claude Opus 5.5 (Max, Default Fallback) | 1536 ± 26 | 17,345,587 | 152.2 | — |
| 2 | Claude Sonnet 5.5 (Max, Default Fallback) | 1443 ± 24 | 20,099,374 | 176.3 | — |
| 3 | GPT-6 Astra (Max) | 1427 ± 24 | 3,564,571 | 31.3 | — |
| 4 | GPT-6.1 Sol (Max) | 1369 ± 23 | 3,457,446 | 30.3 | — |
| 5 | Claude Fable 5.1 (Max, Default Fallback) | 1325 ± 22 | 8,661,645 | 76.0 | — |
| 6 | Gemini 4 Argon (High) | 1259 ± 22 | 2,891,785 | 25.4 | — |
| 7 | Claude Haiku 5.5 (Max) | 1192 ± 21 | 18,625,107 | 163.4 | — |
| 8 | Grok 4.7 (Xhigh) | 1127 ± 20 | 11,833,967 | 103.8 | — |
| 9 | DeepSeek V4.1 Flash (Max) | 1053 ± 20 | 7,394,601 | 64.9 | — |
| 10 | MiMo-V2.6-Flash | 1052 ± 20 | 4,015,769 | 35.2 | 0.0107 |
| 11 | MiMo-V2.6-Pro | 1052 ± 20 | 3,122,067 | 27.4 | — |
| 12 | Kimi K3 (Max) | 1041 ± 20 | 3,190,514 | 28.0 | — |
| 13 | GLM-5.3 (Max) | 1034 ± 20 | 9,005,038 | 79.0 | — |
| 14 | GPT-6 Luna (Max) | 1030 ± 20 | 5,267,019 | 46.2 | 0.0237 |
| 15 | Qwen3.8 Max (0902) | 1021 ± 20 | 4,523,391 | 39.7 | — |
| 16 | Inkling 2 Small | 1020 ± 15 | 4,675,054 | 41.0 | — |
| 17 | Muse Spark 1.3 (Max) | 1019 ± 20 | 3,551,718 | 31.2 | — |
| 18 | Step 5 | 1017 ± 20 | 3,677,955 | 32.3 | — |
| 19 | GPT-5.5 (Xhigh) | 1000 ± 0 | 3,018,525 | 26.5 | — |
| 20 | Muse Wonder (Max) | 997 ± 20 | 1,600,978 | 14.0 | — |
| 21 | GLM-5.3-Flash (Max) | 975 ± 20 | 5,131,035 | 45.0 | 0.0234 |
| 22 | Qwen3.8 27B (Xhigh) | 949 ± 20 | 5,139,093 | 45.1 | — |
| 23 | Mistral Large 4 Preview | 931 ± 20 | 5,644,325 | 49.5 | — |
| 24 | Gemini 3.8 Flash (High) | 899 ± 20 | 3,627,345 | 31.8 | — |
| 25 | Inkling 2 Mini | 870 ± 16 | 6,979,386 | 61.2 | — |
| 26 | Step 5 Preview | 821 ± 21 | 4,832,339 | 42.4 | — |
| 27 | MiniMax-M3 | 724 ± 23 | — | — | — |
| 28 | Beam 1.0 | 675 ± 25 | 2,400,509 | 21.1 | — |
| 29 | Inkling (Xhigh) | 467 ± 28 | — | — | — |
| 30 | Nemotron 3 Ultra 550B A55B (Reasoning) | 304 ± 33 | — | — | — |

<!-- BENCH:aa:END -->

网页另称 Nemotron 3 Ultra 的整套输出约 **1.27M token**。这是整套评测的近似总量，不能写成每个视频 127 万 token；由于没有取得该条目的精确字段，上表仍留空。[官方用量摘要](https://artificialanalysis.ai/evaluations/code2video-aa)

### 可直接核对的历史费用

以下是 **2026-10-26 发布文章的 27 模型快照**，与上面的 30 条目网页快照分开保存。它们是模型 API 的每任务费用，不是每分钟视频价格，也不包含完整制作预算。

| 模型／设置 | 发布快照 API $／任务 |
|---|---:|
| Claude Opus 5.5，Max with fallback | 3.08 |
| GPT-6 Astra，Max | 1.62 |
| GPT-6.1 Sol，Max | 0.31 |
| Claude Haiku 5.5，Max | 0.08 |
| MiMo-V2.6-Flash | 约 0.01 |

该快照全模型费用范围约 **$0.01–$3.89／任务**；包含 reasoning 的输出约 **11K–176K／任务**，最终代码答案约 **4K–12K／任务**。不要把最终代码长度当成全部计费输出。输入、缓存和推理的费用需要按各自口径计算。[官方发布文章与成本图](https://artificialanalysis.ai/articles/code2video-aa)

## Code2Video-Compass

### 评测方式

任务覆盖 T2V、I2V、V2V，以 HTML/CSS、SVG、Canvas、[Three.js](https://threejs.org/examples/) 编程，使用 Remotion 渲染。数据集有 2,104 任务，但论文实际对比使用统一的 **1,054 任务子集**，其中 T2V 360、I2V 347、V2V 347。

每题 **一次 API 调用**，使用提供商默认推理设置，不给予执行反馈或修复。评测含 12 个客观指标、5 个主观维度；失败输出的非运行指标记零。`ES` 是成功交付可播放视频的比例。`Avg. Rank` 对各指标名次求均值，**排除 ES 和 TC**，所以不是一个同时衡量质量、成功率和成本的综合分。[论文 §4.1 与 Table 2](https://arxiv.org/html/2610.28416v2#S4)

主观指标由 Gemini 3.8 Flash 判分，作者还做了人工一致性、重复评分稳定性与跨模型裁判验证；因此主观得分仍需连同裁判设置阅读。[论文 §5.7](https://arxiv.org/html/2610.28416v2#S5.SS7)

### 排名与消耗

为便于阅读，下表将原站分开的 proprietary／open-weight 两组按原有 Avg. Rank 合并排序，没有重算分数。所有模型的 Avg. Rank 本来就在 18 个模型间计算。`TC` 是平均 API 输出 token，包含已报告的 reasoning；官网说明分母采用有用量记录的任务。**它不是输入加输出总量**。

[原站 Overall 榜单与列定义](https://code2video-compass.github.io/#leaderboard) · [原站公开榜单数据](https://code2video-compass.github.io/benchmark-data.js?v=arxiv-v2-board) · [论文 Table 2](https://arxiv.org/html/2610.28416v2#S4.T2)

<!-- BENCH:compass:START -->

| 模型 | Avg. Rank ↓ | ES ↑ | 平均输出 token ↓ | API $／任务 |
|---|---|---|---|---|
| Claude Opus 5.5 | 1.067 | 0.958 | 26,159 | — |
| Claude Sonnet 5.5 | 1.933 | 0.951 | 37,460 | — |
| GPT-6 Astra | 4.500 | 0.862 | 13,867 | — |
| Gemini 4 Argon | 4.600 | 0.921 | 16,411 | — |
| GPT-6.1 Sol | 5.233 | 0.870 | 10,993 | — |
| Claude Haiku 5.5 | 6.733 | 0.895 | 40,549 | — |
| Gemini 3.8 Flash | 6.800 | 0.919 | 15,541 | — |
| GPT-6 Luna | 8.600 | 0.897 | 8,619 | — |
| MiMo-V2.6-Pro | 8.733 | 0.870 | 28,769 | — |
| Kimi K3.1 Pro | 9.067 | 0.817 | 30,092 | — |
| DeepSeek-V4.1-Flash | 9.667 | 0.834 | 64,159 | — |
| Kimi K3 | 11.800 | 0.815 | 39,135 | — |
| GLM-5.3-Flash | 12.533 | 0.742 | 90,005 | — |
| Qwen3.8-Max | 14.133 | 0.741 | 48,646 | — |
| Qwen3.8-Flash | 14.933 | 0.739 | 49,246 | — |
| Qwen3.8-27B | 15.800 | 0.705 | 62,086 | — |
| MiniMax M3.1 Flash | 16.867 | 0.646 | 41,370 | — |
| MiniMax M3 | 18.000 | 0.597 | 13,167 | — |

<!-- BENCH:compass:END -->

论文 §5.5 / Figure 8 **另有估算 API 费用与延迟的散点图**：GPT-6.1 Sol 的费用约为 Astra 的六分之一，Opus 5.5 质量更高且费用低于 Astra。本页未从原始机器可读数据取得该图全部模型的精确美元金额，因此费用列保留空值，不把图上坐标读数当作精确账单。[成本分析与原始 Figure 8](https://arxiv.org/html/2610.28416v2#S5.SS5)

原站数据文件仍有较早的 `updated` 字段，本页采用论文 v2 及与其 Table 2 一致的数值，未把该字段当成全部实验日期。数据集统计里的 prompt 长度也不能当作实际模型调用消耗。费用还需要输入、缓存、reasoning 计费方式和实验时价格，不能只拿 TC 乘今天的输出单价。

## VibeVideoBench

### 评测方式

这是 **模型 + 原生 Agent harness** 的系统评测。相同任务与容器内，允许自主使用工具、查看和调试，在一小时内交付成片，按要求带音频；不提供生图或生视频模型。239 个任务、12 类内容，共 2,151 次运行。

L1 检查交付与规格，L2 检查任务细则，L3 评估整体音视频质量，使用三个裁判面板。下面按主文 headline L3 排序，**没有交付视频记零**；Human Elo 是独立的人类盲选结果，Strict 是更严格的任务成功率。[论文 §3–5、Table 2](https://arxiv.org/html/2610.35864v3#S4.T2)

三个面板分别为：J1 Gemini 4 Argon、J2 Gemini 3.8 Flash 观看带声音的视频；J3 由 GPT-5.6 Sol 评视觉、Qwen3.8-Omni-Flash 评音频及音画关系，再按模态汇合。先分别计算各面板指标，再求均值；人工偏好另做验证。[论文 §4 裁判协议](https://arxiv.org/html/2610.35864v3#S4)

### 排名、token 和费用

**输出 K 是每次运行的中位数，费用同时列均值和中位数。** 它们不是同一统计量，不能用“平均费用 ÷ 中位 token”反推单价。输出包含 reasoning；费用使用日志用量的 API 标价等价值，并计入适用的缓存读写。

[用量 Table F.1](https://arxiv.org/html/2610.35864v3#A6.T1) · [费用 Appendix G / Table G.1](https://arxiv.org/html/2610.35864v3#A7) · [完整结果 Appendix E](https://arxiv.org/html/2610.35864v3#A5)

<!-- BENCH:vibe:START -->

| L3 名次 | 模型 | L3 ↑ | Strict % ↑ | Human Elo ↑ | 输出 K 中位数 | 平均 $／任务 | 中位 $／任务 |
|---|---|---|---|---|---|---|---|
| 1 | GPT-6 Astra | 4.109 | 74.5 | 1,242 | 60.9 | 8.19 | 7.88 |
| 2 | Claude Opus 5.5 | 4.074 | 76.3 | 1,203 | 130.7 | 15.38 | 10.19 |
| 3 | DeepSeek-V4.1-Flash | 3.911 | 57.6 | 1,022 | 166.8 | 0.47 | 0.45 |
| 4 | Claude Sonnet 5.5 | 3.880 | 66.9 | 1,121 | 254.7 | 8.26 | 7.09 |
| 5 | Kimi K3 | 3.440 | 46.3 | 997 | 75.6 | 3.53 | 3.53 |
| 6 | GPT-5.6 Sol | 3.317 | 39.1 | 705 | 129.7 | 11.84 | 11.49 |
| 7 | Gemini 4 Argon | 3.069 | 55.2 | 1,081 | 125.5 | 2.94 | 2.84 |
| 8 | Gemini 3.8 Flash | 2.798 | 26.6 | 723 | 106.9 | 2.44 | 2.09 |
| 9 | GLM-5.3-Flash | 2.790 | 33.5 | 905 | 103.3 | 0.32 | 0.30 |

<!-- BENCH:vibe:END -->

| 系统 | Harness | 推理设置 |
|---|---|---|
| GPT-6 Astra、GPT-5.6 Sol | Codex CLI 0.162 | max |
| Claude Opus 5.5、Sonnet 5.5 | Claude Code 2.1.301 | max |
| Gemini 4 Argon、3.8 Flash | Antigravity CLI | high |
| DeepSeek-V4.1-Flash | DSH 0.2.1 | max |
| Kimi K3 | Kimi Code 2.2.0 | max |
| GLM-5.3-Flash | ZCode 0.17.0 | max |

Harness 版本与推理档位取自 [论文 Appendix C](https://arxiv.org/html/2610.35864v3#A3)。因此这里的名次包含工具系统与执行策略的影响。

### 费用如何理解

费用表是 API 日志用量的价格等价值，不是包含沙箱、渲染硬件、存储与人工的全包价格。失败运行也会消耗 API 费用；JSON 另存原表的“每个可播放视频费用”，例如 Gemini 4 Argon 从平均 **$2.94／任务**变为 **$3.82／可播放视频**。

论文指出 Opus 的费用有 **76% 来自缓存写入**。Gemini 的表中价格含促销口径，按其公布的常规价格，Argon 和 Flash 分别约 **$5.9、$4.9／任务**。这些差异说明，只比输出 token 容易误判预算。[论文 Appendix G 的价格、缓存与促销说明](https://arxiv.org/html/2610.35864v3#A7)

## MMMC TeachQuiz

### 评测方式

Show Lab 的 Code2Video 由 Planner、Coder、Critic 组织 Manim 教育视频。MMMC 提供教育内容评测；Aesthetics 使用布局、美观、逻辑、视觉一致性、准确性与深度等维度。TeachQuiz 通过让模型遗忘概念、再观察视频后的答题恢复情况衡量知识传递，是**模型代理指标**，不能等同于真实学生的学习收益。[论文 §3、Table 1](https://arxiv.org/html/2510.01174v1#S3)

相邻评测 VisualEDU 关注另一道问题：给定一道题，模型能否编写 Manim 代码，把解题推理逐步画对？TeachQuiz 则观察观看教学片后的答题变化。两者可分别用于检查解题过程与知识传递。[VisualEDU 论文](https://aclanthology.org/2025.findings-emnlp.889/)

### Agent 配置排名与消耗

本表仅比较 **Code2Video Agent** 行，并按 Aesthetics Avg 降序排列；这是本页选择的阅读顺序，原论文没有发布跨所有指标的统一名次。Token 为 **每 topic 平均消耗**，Table 1 未拆输入／输出／reasoning，不能把它改称平均输出 token。[原论文 Table 1](https://arxiv.org/html/2510.01174v1#S5.T1)

<!-- BENCH:mmmc:START -->

| Code2Video Agent 的底座 | AES Avg ↑ | TeachQuiz ↑ | 平均分钟／topic | 平均 token K／topic | API $／topic |
|---|---|---|---|---|---|
| Claude Opus 4.1 | 87.9 | 86.0 | 13.8 | 43.1 | — |
| GPT-4.1 | 79.0 | 82.0 | 15.4 | 30.8 | — |
| GPT-5 | 72.2 | 80.0 | 8.8 | 19.3 | — |
| GPT-o4 mini | 67.8 | 48.5 | 16.8 | 49.2 | — |
| GPT-4o | 60.0 | 44.0 | 14.1 | 32.7 | — |
| Gemini-2.5 Pro | 57.4 | 72.0 | 15.5 | 41.8 | — |

<!-- BENCH:mmmc:END -->

作为差别说明，同一 Table 1 中，直接生成代码的 Opus 4.1、GPT-4.1、GPT-5 分别只用 **2.3K、1.2K、1.1K token／topic**，但 Aesthetics Avg 仅 **37.8、34.2、32.7**。Agent 改善结果的同时增加了多轮消耗。这些直接生成行不应与 Agent 行合并成“底座模型能力排名”。[Table 1 的直接代码与 Agent 对照](https://arxiv.org/html/2510.01174v1#S5.T1)

这个版本测试的是 2025 年模型配置；不能用它断言这些模型今天仍领先。后续正式发表信息见 [ICML 2026 页面](https://proceedings.mlr.press/v306/chen26bx.html)，本页数字仍固定到上述 arXiv v1，方便复核。

## Animation2Code

### 评测方式

输入参考动画，输出能执行的 HTML/CSS/JavaScript。Appearance 使用 DreamSim 与 DTW 对齐后的外观相似度；Temporal 使用 CoTracker3 的运动轨迹度量。还有执行成功率。它侧重“看动画还原代码”，与从 brief 创作故事的任务不同。[项目页](https://anya-ji.github.io/animation2code-website/) · [论文评测方法](https://arxiv.org/html/2606.28593v2#S3)

### 在同一输入设置下比较

下面只列 **Image frames input、2 FPS**，按 Appearance 降序排列，保留 Temporal。不能混入原生视频 4／16／24 FPS 输入的结果当作同条件对比。[论文主结果 Table 2](https://arxiv.org/html/2606.28593v2#S4.T2)

<!-- BENCH:animation:START -->

| 模型，均为 2 FPS 图像帧输入 | Exec % ↑ | Appearance ↑ | Temporal ↑ | 实际 token／任务 | API $／任务 |
|---|---|---|---|---|---|
| GPT-5.4 | 100.0 | 0.84 | 0.29 | — | — |
| Claude Sonnet 4.6 | 99.5 | 0.82 | 0.29 | — | — |
| Gemini 3 Flash Preview | 100.0 | 0.80 | 0.30 | — | — |
| Qwen3-VL-8B-Instruct | 80.4 | 0.70 | 0.24 | — | — |
| LLaMA 4 Scout | 97.7 | 0.62 | 0.21 | — | — |

<!-- BENCH:animation:END -->

该设置下，GPT-5.4 外观分最高，Gemini 3 Flash Preview 时序分最高，所以没有一个同时胜出所有指标的冠军。原论文还报告原生视频输入、SFT 与迭代修订结果，应按对应设置分别阅读。

没有取得实际生成 token 或逐模型美元成本。文中某些实验的 **2048 最大输出长度**、**16384 序列截断上限**是配置预算，不是已经花掉的 token；输入帧数和训练 token 也不是推理费用。[原始论文与实验附录](https://arxiv.org/html/2606.28593v2)

## DATAREEL

### 评测方式

输入数据表、叙事意图、时长与样式参考，生成带字幕的 D3／HTML 数据故事。主表对 328 个样本的**直接生成代码**做评测：Gemini 3 Pro 按叙事、信息量、字幕含义保留、代码正确性四项打分，范围 0–5，另外统计 JavaScript 错误率。

作者再选择表现最好的模型搭建 Agent，渲染成片，做视频两两盲比与人工验证。该 Agent 对照使用 **150 个样本子集**；不能把它当成同样 328 题的第九个模型接在下面。[论文 §4.4、§5.2](https://arxiv.org/html/2604.25220v2#S4.SS4)

### 直接生成排名

按原表 Overall 降序排列，保留标准差和错误率。这个排名衡量的是代码级裁判分；不是对所有成片进行人类盲选后的质量排名。[论文 Table 1](https://arxiv.org/html/2604.25220v2#S4.T1)

<!-- BENCH:datareel:START -->

| 模型，直接生成 | Overall ↑ | 标准差 | JS 错误率 % ↓ | 实际 token／样本 | 逐模型 $／样本 |
|---|---|---|---|---|---|
| Gemini 2.5 Pro | 4.28 | 0.87 | 7.67 | — | — |
| GPT 4.1 mini | 3.86 | 0.88 | 6.71 | — | — |
| GPT 5.4 mini | 3.79 | 0.73 | 4.57 | — | — |
| Claude Opus 4.5 | 3.78 | 1.25 | 0.00 | — | — |
| Qwen 2.5 VL–32B | 2.67 | 0.82 | 12.80 | — | — |
| InternVL 3.5–14B | 1.79 | 0.77 | 26.30 | — | — |
| InternVL 3.5–8B | 1.28 | 0.90 | 37.20 | — | — |
| Qwen 2.5 VL–7B | 0.97 | 0.79 | 39.81 | — | — |

<!-- BENCH:datareel:END -->

### 费用确实有披露，但不是逐模型账单

论文 Limitations 称，每个样本需生成、渲染和观看，约 **$0.20／样本**；多 Agent baseline 约 **$1.50／样本**，其 Video Critic 会读取渲染帧。这是作者给出的流程级近似值，没有对应上表八个模型逐一拆账，也未清楚拆分 API、渲染、观看等各部分成本，所以上表逐模型费用仍留空。[原文 Limitations / Benchmark scale](https://arxiv.org/html/2604.25220v2#Sx1)

论文的数据集 transcript／intent token 分布描述的是素材长度，不能用来替代生成系统的实际 token 消耗。[原文 Appendix C](https://arxiv.org/html/2604.25220v2#A3)

## 怎样据此选模型、做预算

- **产品宣发、品牌动效：** 先看 AA，再用 Compass 检查不同输入与类型的表现。
- **希望 Agent 自己调试并交成片：** 优先看 Vibe 的 L3、Strict、可播放率和每个可播放视频费用；同时记下 harness。
- **数学／知识讲解：** 看 MMMC 的准确性、逻辑与 TeachQuiz，并自己检查知识错误。
- **还原已有动画：** 看 Animation2Code，保持参考输入方式、采样 FPS 与输出要求一致。
- **数据新闻、动态图表：** 看 DATAREEL，特别检查数据准确性、字幕同步、裁切与叙事。

实际采购或制作前，固定内容、时长、分辨率、素材许可、修改轮次与验收标准，记录输入、缓存读写、reasoning、答案、视觉复核、渲染和人工成本。**比较“验收通过的一份交付物成本”**，比比较裸 token 数更有意义。

这些评测主要测代码驱动的制作能力，没有提供与 Seedance 同题、同规格、同验收标准的全成本对打，不能从这些名次推导谁占据多少视频市场。视频模型的 video token 与 LLM 的文本／视觉 token 也不能按个数直接相除。具体计费结构与示例见 [token 与费用说明](costs-and-tokens.md)。

## 原始链接与维护方式

| 工作 | 原始榜单／项目 | 本页采用的固定论文 |
|---|---|---|
| Code2Video-AA | [AA 榜单](https://artificialanalysis.ai/evaluations/code2video-aa)、[AA 发布文章](https://artificialanalysis.ai/articles/code2video-aa)、[HeyGen 原始评测](https://www.heygen.com/research/introducing-code2video-benchmark) | 网页动态结果，采集于 2026-12-04 |
| Code2Video-Compass | [项目与榜单](https://code2video-compass.github.io/)、[代码](https://github.com/code2video-compass/Code2Video-Compass) | [arXiv v2](https://arxiv.org/abs/2610.28416v2) |
| VibeVideoBench | [项目页](https://vibevideobench.github.io/) | [arXiv v3](https://arxiv.org/abs/2610.35864v3) |
| MMMC / TeachQuiz | [Show Lab Code2Video](https://github.com/showlab/Code2Video) | [arXiv v1](https://arxiv.org/abs/2510.01174v1) |
| Animation2Code | [项目页](https://anya-ji.github.io/animation2code-website/)、[代码](https://github.com/anya-ji/animation2code) | [arXiv v2](https://arxiv.org/abs/2606.28593v2) |
| DATAREEL | [项目页](https://data-reel.github.io/)、[代码](https://github.com/vis-nlp/DataReel) | [arXiv v2](https://arxiv.org/abs/2604.25220v2) |

主表共 **76 个模型／设置条目**。一个底座可以出现在不同设置或评测中。数值与口径保存于 [JSON 快照](../data/benchmarks-2026-12-04.json)。表格由 [render_benchmarks.py](../scripts/render_benchmarks.py) 生成；修改 JSON 后运行 `python3 scripts/render_benchmarks.py`，再运行 `python3 scripts/render_benchmarks.py --check` 检查排序、缺失值、AA 推算与页面一致性。文字说明和历史费用表另外维护。

新增结果时请保留日期、论文版本、输入设置、Agent harness、统计分母与费用范围；不要把不同快照悄悄合并成一个“最新综合排名”。
