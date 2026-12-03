# Awesome Code2Video

A curated guide to **programmatic video, video as code, code-based video generation and agentic video production**: frameworks, research, models, benchmarks and production economics.

[简体中文](README.zh-CN.md) · [Chinese explainer](docs/article.zh-CN.md) · [Timeline](docs/timeline.md) · [Costs and tokens](docs/costs-and-tokens.md) · [Structured catalog](data/resources.json)

**Last reviewed: 2026-12-03.** The initial collection contains 27 resources. Coverage is selective, with primary links and scope notes. The catalog distinguishes tools, research, open weights and closed-model comparisons. Inclusion does not change an upstream license.

## Start here

- **Build a video with web technologies:** start with [Remotion](https://www.remotion.dev/) or [HyperFrames](https://github.com/heygen-com/hyperframes), then follow the respective official agent guidance.
- **Explain mathematical or algorithmic relationships:** start with [Manim](https://docs.manim.community/en/stable/) and the educational-agent papers.
- **Understand the research progression:** read [LogoMotion](https://arxiv.org/abs/2405.07065), [TheoremExplainAgent](https://aclanthology.org/2025.acl-long.332/), then [Code2Video](https://arxiv.org/abs/2510.01174).
- **Evaluate complete output:** separate execution success, visual design, temporal coherence, factual correctness and editing fidelity. See the benchmark section.
- **Choose between code and a video model:** read the [cost and workflow comparison](docs/costs-and-tokens.md). A hybrid pipeline can use both.

## Terminology and scope

**Programmatic video** is a broad term for software-controlled composition, editing and rendering. **Video as code** emphasizes an editable, reusable project. **Code-to-video / code-based video generation** emphasizes executable programs as an intermediate representation. **Agentic video creation** describes AI-operated production and may also include pixel generation or editing.

These terms overlap; they are not one standardized product category. **Show Lab Code2Video**, **HeyGen Code2Video Benchmark**, **Code2Video-AA** and **Code2Video-Compass** are distinct projects. Lottie generation is adjacent structured-animation research. Seedance is included in a labeled comparison section, not classified as an open-source code-video system.

The core production loop is: brief → storyboard → program → render → visual review → targeted revision → delivery. Local rendering is computation; it does not require an LLM call for every frame.

## Foundations

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **FFmpeg** | — | Media processing, encoding and compositing infrastructure. | [project](https://ffmpeg.org/) · [docs](https://ffmpeg.org/documentation.html) |
| **MoviePy** | — | Python video editing and composition automation. | [code](https://github.com/Zulko/moviepy) · [docs](https://zulko.github.io/moviepy/) |
| **Blender** | — | Scriptable 3D scenes, animation, rendering and simulation. | [project](https://www.blender.org/) · [docs](https://docs.blender.org/api/current/) |
| **Manim Community** | 2020 | Programmatic mathematical animation; the community fork formed in 2020. | [code](https://github.com/ManimCommunity/manim) · [docs](https://docs.manim.community/en/stable/) · [history](https://docs.manim.community/en/stable/faq/installation.html) |

## Video frameworks and agent tools

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **Remotion** | 2021 | React-based video compositions, preview, rendering and applications. | [code](https://github.com/remotion-dev/remotion) · [project](https://www.remotion.dev/) · [release](https://www.remotion.dev/blog/introducing-remotion) |
| **Motion Canvas** | — | TypeScript generator-based vector animations with voice-over synchronization. | [code](https://github.com/motion-canvas/motion-canvas) · [docs](https://motioncanvas.io/docs/) |
| **HyperFrames** | 2026 | HTML/CSS/media and seekable animations rendered to deterministic video; agent and Studio workflows. | [code](https://github.com/heygen-com/hyperframes) · [project](https://hyperframes.studio/) · [rules](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes-core/references/determinism-rules.md) |
| **Remotion Agent Skills** | 2026 | Official guidance for coding agents working in Remotion projects. | [code](https://github.com/remotion-dev/skills) · [docs](https://www.remotion.dev/docs/agents/skills) |

## Generation and production agents

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **LogoMotion** | 2024 | Visually grounded code synthesis and repair for editable logo animation. | [paper](https://arxiv.org/abs/2405.07065) |
| **TheoremExplainAgent** | 2025 | Planning and Manim code generation for long-form theorem explanations; TheoremExplainBench. | [paper](https://arxiv.org/abs/2502.19400) · [proceedings](https://aclanthology.org/2025.acl-long.332/) · [code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [project](https://tiger-ai-lab.github.io/TheoremExplainAgent/) |
| **Code2Video — Show Lab** | 2025 | Planner/Coder/Critic workflow for educational Manim videos with targeted repairs. | [paper](https://arxiv.org/abs/2510.01174) · [proceedings](https://proceedings.mlr.press/v306/chen26bx.html) · [code](https://github.com/showlab/Code2Video) · [project](https://showlab.github.io/Code2Video/) |
| **EcoVid** | 2026 | Speech timing anchors, geometry feedback and cache-aware context management across video frameworks. | [paper](https://arxiv.org/abs/2611.40472) |

## Training and structured animation models

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **ManimTrainer / ManimAgent** | 2026 | Training and inference study combining SFT, GRPO and render-in-the-loop feedback. | [paper](https://arxiv.org/abs/2604.18364) |
| **OmniLottie** | 2026 | Structured Lottie tokens for multimodal vector-animation generation; MMLottie-2M. | [paper](https://arxiv.org/abs/2603.02138) · [project](https://openvglab.github.io/OmniLottie/) |
| **LottieGPT** | 2026 | Autoregressive generation of editable vector animation through a Lottie tokenizer. | [paper](https://arxiv.org/abs/2604.11792) · [project](https://lottiegpt.github.io/) |
| **SenseNova 6.8 Code2Video** | 2026 | Open-weight model and production workflow for code-driven short videos; qualitative release. | [code](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) · [weights](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video) |
| **ManimCode** | 2026 | Learns to generate, review and revise Manim programs from render-verified trajectories. | [paper](https://arxiv.org/abs/2611.08294) |

## Physics, simulation and code–pixel hybrids

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **GPT4Motion** | 2023 | GPT-4 authors Blender physics scripts whose renders condition a diffusion model. | [paper](https://arxiv.org/abs/2311.12631) · [proceedings](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf) |
| **MoReGen** | 2025 | Agents, physics simulators and renderers produce code-based motion videos; MoReSet evaluates trajectories. | [paper](https://arxiv.org/abs/2512.04221) · [code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| **Coda-DaVinci** | 2026 | Task-adaptive 3D proxies, simulation and prompting to guide a video generator. | [paper](https://arxiv.org/abs/2611.26595) |

## Benchmarks and evaluation

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **MMMC / TeachQuiz** | 2025 | Educational video benchmark and knowledge-transfer proxy introduced with Show Lab Code2Video. | [paper](https://arxiv.org/abs/2510.01174) · [code](https://github.com/showlab/Code2Video) |
| **Code2Video-Compass** | 2026 | General-purpose code video tasks across text, image and video references. | [paper](https://arxiv.org/abs/2610.28416) · [project](https://code2video-compass.github.io/) |
| **HeyGen Code2Video Benchmark** | 2026 | Creative briefs rendered with HyperFrames; five-axis motion-design evaluation. | [article](https://www.heygen.com/research/introducing-code2video-benchmark) · [arena](https://www.kaggle.com/benchmarks/heygen/code2video-arena) |
| **Code2Video-AA** | 2026 | Artificial Analysis implementation of the creative-brief evaluation with token and cost reporting. | [article](https://artificialanalysis.ai/articles/code2video-aa) |
| **AVCodeEdit** | 2026 | Audio-video editing benchmark covering requested edits and preservation of untouched content. | [paper](https://arxiv.org/abs/2611.41298) · [project](https://avcodeedit.github.io/) |

## Video-model comparisons

| Work | Year | Scope | Primary links |
|---|---|---|---|
| **Seedance 2.0** | 2026 | Multimodal video-generation model included as a comparison and potential asset source. | [article](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0/) |
| **Seedance 2.5** | 2026 | Joint audio-video generation with references and editing; useful for hybrid workflows. | [project](https://seed.bytedance.com/en/seedance2_5) · [article](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) · [pricing](https://www.volcengine.com/docs/82379/1544106) |

## Timeline and illustrations

Read the [dated timeline](docs/timeline.md). The conceptual capability curve depicts an expansion of automatically completed production tasks, not a measured quality index. AI-assisted coding and render feedback entered progressively.

[Capability timeline](assets/01-capability-timeline.png) · [Code and pixel routes](assets/02-two-routes.png) · [Image provenance and prompts](docs/illustrations.md)

## Quick start

Read the catalog directly on GitHub, or clone the documentation and run its local validator:

```bash
git clone https://github.com/orange90/awesome-code2video.git
cd awesome-code2video
python3 scripts/validate_catalog.py
```

Prerequisite for the validator: Python 3.10 or newer. No package installation or API key is required. Expected output includes **Validated 27 resources** and a successful local Markdown-reference check. To update a local checkout, run **git pull --ff-only**. To remove it, delete the cloned directory after preserving any local edits. If Python is unavailable, read the Markdown and JSON files directly on GitHub.

## Use the catalog

Browse this README or open [resources.json](data/resources.json). Each record carries its category, primary links, a short bilingual scope description, and date or availability notes where needed.

For a local metadata and relative-link check, run **python3 scripts/validate_catalog.py** from the repository root. It uses the Python standard library, requires no API keys, and does not install or execute any linked project. Expected result: a catalog count and a successful local-reference check. External availability is a separate check.

## Evidence and maintenance

Dates use first public paper or release dates when identified. A conference year can differ from a preprint year. Repository creation is not treated as the invention date of a technique. Recent preprints and author-reported results are labeled; this list does not claim a unified reproduction.

Pricing is a dated snapshot with provider, currency, model and input conditions. LLM text/vision tokens and provider video tokens are different billing units. Benchmark scores and costs from different task sets are not combined into a leaderboard.

To propose an addition or correction, follow [CONTRIBUTING.md](CONTRIBUTING.md) or [open an issue](https://github.com/orange90/awesome-code2video/issues). See [CHANGELOG.md](CHANGELOG.md) for collection updates and [SECURITY.md](SECURITY.md) for security reporting.

## License

Original curation, prose, illustrations and repository scripts are released under the [MIT license](LICENSE). Linked papers, software, model weights and datasets retain their own licenses and terms. This repository redistributes links and original summaries, not third-party software or model weights.
