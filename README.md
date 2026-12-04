# Awesome Code2Video

Choose a way to make editable videos with code, from a product launch to a math lesson. Start with a finished example, open its source, then check the production requirements.

[简体中文](README.zh-CN.md) · [Project gallery](docs/gallery.md) · [Timeline](docs/timeline.md) · [Costs and tokens](docs/costs-and-tokens.md) · [Research guide (中文)](docs/article.zh-CN.md)

## Choose a route

| What are you making? | Watch or compare | Source or protocol | What to check first |
|---|---|---|---|
| Product launch or UI update | [Shotcraft gallery](https://vincentwei1021.github.io/video-shotcraft/) | [Editable shot template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) | Bring screenshots and brand assets. Adjust camera positions to your UI and check [Remotion licensing](https://www.remotion.dev/pricing). |
| Math or science explainer | [Manim animations with code](https://docs.manim.community/en/stable/examples.html) | [Manim](https://github.com/ManimCommunity/manim) · [Show Lab education agent](https://github.com/showlab/Code2Video) | Use Manim for precise notation. Check the argument and labels in the rendered lesson. |
| An agent that delivers a finished video | [Nine systems compared (中文)](docs/benchmarks.zh-CN.md#vibevideobench) | [VibeVideoBench protocol and results](https://arxiv.org/html/2610.35864v3) | Compare playable delivery, quality and API cost under the same task and tool budget. |

## One brief, two cuts

**Folio** is our ten-second product update for a fictional task manager. The revision swaps a board for a weekly calendar. Both cuts use the same opening and closing shots.

![Two renders side by side. The original uses a mint task board and the revision uses an apricot calendar.](examples/folio/comparison.png)

[Play the side-by-side preview](examples/folio/comparison.webp) · [Download both cuts and reproduce the edit](examples/folio/README.md) · [Editable renderer](examples/folio/render.py)

## Contents

[Foundations](#foundations) · [Frameworks](#video-frameworks-and-agent-tools) · [Templates](#templates-and-shot-recipes) · [Agents](#generation-and-production-agents) · [Models](#training-and-structured-animation-models) · [Hybrid production](#physics-simulation-and-codepixel-hybrids) · [Benchmarks](#benchmarks-and-evaluation) · [Video models](#video-model-comparisons) · [Related lists](#related-resource-collections)

[Compare six benchmarks (中文)](docs/benchmarks.zh-CN.md) · [Project walkthroughs (中文)](docs/project-guide.zh-CN.md) · [Browse the JSON catalog](data/resources.json) · [Suggest a resource](https://github.com/orange90/awesome-code2video/issues/new?template=resource.md) · [Correct a result or price](https://github.com/orange90/awesome-code2video/issues/new?template=correction.md)

**Last reviewed: 2026-12-03.** The collection contains 41 entries: 37 project/research resources and 4 related collections. Coverage is selective, with primary links and scope notes. The catalog distinguishes tools, research, open weights and closed-model comparisons. Inclusion does not change an upstream license. Benchmarks have a [separate snapshot date](docs/benchmarks.zh-CN.md).

## Terminology and scope

**Programmatic video** is a broad term for software-controlled composition, editing and rendering. **Video as code** emphasizes an editable, reusable project. **Code-to-video / code-based video generation** emphasizes executable programs as an intermediate representation. **Agentic video creation** describes AI-operated production and may also include pixel generation or editing.

These terms overlap; they are not one standardized product category. **Show Lab Code2Video**, **HeyGen Code2Video Benchmark**, **Code2Video-AA** and **Code2Video-Compass** are distinct projects. Lottie generation is adjacent structured-animation research. Seedance is included in a labeled comparison section, not classified as an open-source code-video system.

The core production loop is: brief → storyboard → program → render → visual review → targeted revision → delivery. Local rendering is computation; it does not require an LLM call for every frame.

<!-- CATALOG:START -->

## Foundations

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **FFmpeg** | — | Media processing, encoding and compositing infrastructure. | [project](https://ffmpeg.org/) · [docs](https://ffmpeg.org/documentation.html) |
| **MoviePy** | — | Python video editing and composition automation. | [code](https://github.com/Zulko/moviepy) · [docs](https://zulko.github.io/moviepy/) |
| **Blender** | — | Scriptable 3D scenes, animation, rendering and simulation. | [project](https://www.blender.org/) · [docs](https://docs.blender.org/api/current/) |
| **Manim Community** | 2020 | Programmatic mathematical animation; the community fork formed in 2020.<br>Use Python to control formulas and geometry. Budget for layout and rendering. 〔Community docs and examples〕 | [code](https://github.com/ManimCommunity/manim) · [docs](https://docs.manim.community/en/stable/) · [history](https://docs.manim.community/en/stable/faq/installation.html) · [examples](https://docs.manim.community/en/stable/examples.html) |

## Video frameworks and agent tools

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **Remotion** | 2021 | React-based video compositions, preview, rendering and applications.<br>Use React for parameterized variants. Check company licensing for your use. 〔Framework docs and license〕 | [code](https://github.com/remotion-dev/remotion) · [project](https://www.remotion.dev/) · [release](https://www.remotion.dev/blog/introducing-remotion) · [license](https://www.remotion.dev/pricing) |
| **Motion Canvas** | — | TypeScript generator-based vector animations with voice-over synchronization. | [code](https://github.com/motion-canvas/motion-canvas) · [docs](https://motioncanvas.io/docs/) |
| **HyperFrames** | 2026 | HTML/CSS/media and seekable animations rendered to deterministic video; agent and Studio workflows. | [code](https://github.com/heygen-com/hyperframes) · [project](https://hyperframes.studio/) · [rules](https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx) |
| **Remotion Agent Skills** | 2026 | Official guidance for coding agents working in Remotion projects. | [code](https://github.com/remotion-dev/skills) · [docs](https://www.remotion.dev/docs/agents/skills) |
| **Revideo** | — | TypeScript scenes, headless rendering and a React preview player; canonical repository moved to midrender. | [code](https://github.com/midrender/revideo) · [docs](https://docs.re.video/) · [guide (中文)](docs/project-guide.zh-CN.md#revideo) |
| **Editly** | — | Node.js/FFmpeg declarative video editing from clips, images, text and audio; JSON5, CLI and JavaScript API. | [code](https://github.com/mifi/editly) · [examples](https://github.com/mifi/editly/tree/master/examples) · [guide (中文)](docs/project-guide.zh-CN.md#editly) |
| **Diffusion Studio Core** | — | TypeScript browser compositing engine using Canvas and WebCodecs for timeline-based media applications. | [code](https://github.com/diffusionstudio/core) · [docs](https://docs.diffusion.studio/docs) · [guide (中文)](docs/project-guide.zh-CN.md#diffusion-studio-core) |

## Templates and shot recipes

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **Video Shotcraft** | — | Product-promo workflow and reusable Remotion shot recipes, previews and editable delivery tools for coding agents.<br>Supply UI screenshots and adapt the camera coordinates. 〔Author gallery and editable template〕 | [code](https://github.com/Vincentwei1021/video-shotcraft) · [gallery](https://vincentwei1021.github.io/video-shotcraft/) · [template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) · [guide (中文)](docs/project-guide.zh-CN.md#video-shotcraft) |
| **varg code2video templates** | — | Agent-readable HTML/Canvas/WebGL/Python templates; local rendering and separately billed generative-footage routes. | [code](https://github.com/vargHQ/code2video-templates) · [index](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md) · [guide (中文)](docs/project-guide.zh-CN.md#varg-code2video-templates) |

## Generation and production agents

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **LogoMotion** | 2024 | Visually grounded code synthesis and repair for editable logo animation. | [paper](https://arxiv.org/abs/2405.07065) |
| **TheoremExplainAgent** | 2025 | Planning and Manim code generation for long-form theorem explanations; TheoremExplainBench. | [paper](https://arxiv.org/abs/2502.19400) · [proceedings](https://aclanthology.org/2025.acl-long.332/) · [code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [project](https://tiger-ai-lab.github.io/TheoremExplainAgent/) |
| **Code2Video — Show Lab** | 2025 | Planner/Coder/Critic workflow for educational Manim videos with targeted repairs.<br>Choose this to study teaching agents. Verify mathematical claims after rendering. 〔Paper and author examples〕 | [paper](https://arxiv.org/abs/2510.01174) · [proceedings](https://proceedings.mlr.press/v306/chen26bx.html) · [code](https://github.com/showlab/Code2Video) · [project](https://showlab.github.io/Code2Video/) · [guide (中文)](docs/project-guide.zh-CN.md#show-lab-code2video) |
| **EcoVid** | 2026 | Speech timing anchors, geometry feedback and cache-aware context management across video frameworks. | [paper](https://arxiv.org/abs/2611.40472) |
| **Manim Video Agent** | — | Markdown brief to planned, reviewed, rendered and narrated Manim scenes with per-scene retries. | [code](https://github.com/aviasthana1/manim-video-agent) · [guide (中文)](docs/project-guide.zh-CN.md#manim-video-agent) |
| **Paper2Video / PaperTalker** | 2025 | Scientific-paper presentation pipeline and benchmark: slides, subtitles, cursor alignment, speech and optional talking head.<br>Prepare the paper sources required by the pipeline. Check narration and slide order. 〔Paper and author examples〕 | [paper](https://arxiv.org/abs/2510.05096) · [code](https://github.com/showlab/Paper2Video) · [project](https://showlab.github.io/Paper2Video/) · [guide (中文)](docs/project-guide.zh-CN.md#paper2video-papertalker) |

## Training and structured animation models

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **ManimTrainer / ManimAgent** | 2026 | Training and inference study combining SFT, GRPO and render-in-the-loop feedback. | [paper](https://arxiv.org/abs/2604.18364) |
| **OmniLottie** | 2026 | Structured Lottie tokens for multimodal vector-animation generation; MMLottie-2M. | [paper](https://arxiv.org/abs/2603.02138) · [project](https://openvglab.github.io/OmniLottie/) |
| **LottieGPT** | 2026 | Autoregressive generation of editable vector animation through a Lottie tokenizer. | [paper](https://arxiv.org/abs/2604.11792) · [project](https://lottiegpt.github.io/) |
| **SenseNova 6.8 Code2Video** | 2026 | Open-weight model and production workflow for code-driven short videos; qualitative release. | [code](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) · [weights](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video) |
| **ManimCode** | 2026 | Learns to generate, review and revise Manim programs from render-verified trajectories. | [paper](https://arxiv.org/abs/2611.08294) |

## Physics, simulation and code–pixel hybrids

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **GPT4Motion** | 2023 | GPT-4 authors Blender physics scripts whose renders condition a diffusion model. | [paper](https://arxiv.org/abs/2311.12631) · [proceedings](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf) |
| **MoReGen** | 2025 | Agents, physics simulators and renderers produce code-based motion videos; MoReSet evaluates trajectories. | [paper](https://arxiv.org/abs/2512.04221) · [code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| **Coda-DaVinci** | 2026 | Task-adaptive 3D proxies, simulation and prompting to guide a video generator. | [paper](https://arxiv.org/abs/2611.26595) |

## Benchmarks and evaluation

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **MMMC / TeachQuiz** | 2025 | Educational video benchmark and knowledge-transfer proxy introduced with Show Lab Code2Video. | [paper](https://arxiv.org/abs/2510.01174) · [code](https://github.com/showlab/Code2Video) |
| **Code2Video-Compass** | 2026 | General-purpose code video tasks across text, image and video references. | [paper](https://arxiv.org/abs/2610.28416) · [project](https://code2video-compass.github.io/) |
| **HeyGen Code2Video Benchmark** | 2026 | Creative briefs rendered with HyperFrames; five-axis motion-design evaluation. | [article](https://www.heygen.com/research/introducing-code2video-benchmark) |
| **Code2Video-AA** | 2026 | Artificial Analysis implementation of the creative-brief evaluation with token and cost reporting.<br>Use for short brand briefs. Keep the model setting and cost snapshot date. 〔Published leaderboard and methodology〕 | [article](https://artificialanalysis.ai/articles/code2video-aa) · [leaderboard](https://artificialanalysis.ai/evaluations/code2video-aa) |
| **AVCodeEdit** | 2026 | Audio-video editing benchmark covering requested edits and preservation of untouched content. | [paper](https://arxiv.org/abs/2611.41298) · [project](https://avcodeedit.github.io/) |
| **DATAREEL** | 2026 | Data table, intent, duration and style reference to executable animated data stories with synchronized subtitles.<br>Use this to evaluate chart stories. Check data accuracy and subtitle timing. 〔Paper and released benchmark〕 | [paper](https://arxiv.org/abs/2604.25220) · [code](https://github.com/vis-nlp/DataReel) · [project](https://data-reel.github.io/) · [guide (中文)](docs/project-guide.zh-CN.md#datareel) |
| **Animation2Code** | 2026 | Reconstructs executable web animations from reference video; separates visual appearance from temporal fidelity.<br>Compare reference reconstruction at the same input frame rate. 〔Paper and author examples〕 | [paper](https://arxiv.org/abs/2606.28593) · [code](https://github.com/anya-ji/animation2code) · [project](https://anya-ji.github.io/animation2code-website/) |
| **VibeVideoBench** | 2026 | End-to-end agent video-delivery benchmark with audio requirements and no image/video generation models available.<br>Compare model plus agent harness. API costs omit rendering and human review. 〔Paper and cost tables〕 | [paper](https://arxiv.org/abs/2610.35864) |

## Video-model comparisons

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **Seedance 2.0** | 2026 | Multimodal video-generation model included as a comparison and potential asset source. | [article](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0/) |
| **Seedance 2.5** | 2026 | Joint audio-video generation with references and editing; useful for hybrid workflows. | [project](https://seed.bytedance.com/en/seedance2_5) · [article](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) · [pricing](https://www.volcengine.com/docs/82379/1544106) |

## Related resource collections

| Work | Year | Scope | Primary links and guide |
|---|---|---|---|
| **zsyverse/awesome-code2video** | — | Research-oriented list covering papers, benchmarks, training, simulation and production agents. | [code](https://github.com/zsyverse/awesome-code2video) |
| **imjszhang/awesome-code-video** | — | Creator-oriented collection of previews, editable examples, shot recipes, styles and reuse notes. | [code](https://github.com/imjszhang/awesome-code-video) |
| **ZanePoe/awesome_ai_video_creation** | — | Broad creator-tool catalog grouping editors, agents, code-video tools and adjacent media workflows. | [code](https://github.com/ZanePoe/awesome_ai_video_creation) |
| **wjlgatech/animate-anything** | — | Animation-stack taxonomy with structured indexes and agent-readable discovery. | [code](https://github.com/wjlgatech/animate-anything) |

<!-- CATALOG:END -->

## Timeline and illustrations

Read the [dated timeline](docs/timeline.md). The conceptual capability curve depicts an expansion of automatically completed production tasks, not a measured quality index. AI-assisted coding and render feedback entered progressively.

[Capability timeline](assets/01-capability-timeline.png) · [Code and pixel routes](assets/02-two-routes.png) · [Image provenance and prompts](docs/illustrations.md)

## Evidence and maintenance

Dates use first public paper or release dates when identified. A conference year can differ from a preprint year. Repository creation is not treated as the invention date of a technique. Recent preprints and author-reported results are labeled; this list does not claim a unified reproduction.

Pricing is a dated snapshot with provider, currency, model and input conditions. LLM text/vision tokens and provider video tokens are different billing units. Benchmark scores and costs from different task sets are not combined into a leaderboard.

To propose an addition or correction, follow [CONTRIBUTING.md](CONTRIBUTING.md) or [open an issue](https://github.com/orange90/awesome-code2video/issues). See [CHANGELOG.md](CHANGELOG.md) for collection updates and [SECURITY.md](SECURITY.md) for security reporting.

## License

Original curation, prose, illustrations and repository scripts are released under the [MIT license](LICENSE). Linked papers, software, model weights and datasets retain their own licenses and terms. This repository redistributes links and original summaries, not third-party software or model weights. Selected upstream preview images retain their original licenses and are excluded from the original-content MIT grant; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
