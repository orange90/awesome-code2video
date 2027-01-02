# Awesome Code2Video [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Tools and research for generating, revising and evaluating videos with code. Start with a product launch, a math lesson or an agent evaluation, then inspect the output and its source.

[简体中文](README.zh-CN.md) · [Daily model rankings](docs/leaderboards.md) · [Creative coding tutorials](docs/project-guide.zh-CN.md#学习资源) · [Project gallery](docs/gallery.md) · [Timeline](docs/timeline.md) · [Research guide (中文)](docs/article.zh-CN.md)

## Project trailer

**This video was made by GPT-6.3 Astra.** · 60 seconds · [中文版](README.zh-CN.md#项目宣传片)

https://github.com/user-attachments/assets/fbe7169b-f013-4b4a-aae4-4482d721097c

## Contents

- [Top five models](#top-five-models)
- [Choose a route](#choose-a-route)
- [Terminology and scope](#terminology-and-scope)

<!-- LAYERS:START -->

- [Models](#models)
- [Agents](#agents)
- [Knowledge and resources](#knowledge-and-resources)
- [Authoring frameworks](#authoring-frameworks)
- [Execution and rendering](#execution-and-rendering)
- [Evaluation and feedback](#evaluation-and-feedback)

<!-- LAYERS:END -->

- [Timeline and illustrations](#timeline-and-illustrations)
- [Evidence and maintenance](#evidence-and-maintenance)
- [License](#license)

## Top five models

<!-- LEADERBOARDS:START -->

**Rapidata LLM to Animation · Overall**

**2026-12-12 snapshot** · 36 models. Viewers compared the first 7 seconds of Three.js animations made from the same prompt. [Full leaderboard](https://www.benchmark.ai/llm-to-animation)

| Rank | Model | Provider | Score ↑ (95% CI) |
|---:|---|---|---:|
| 1 | gpt-6.3-astra | OpenAI | 1500 ± 24 |
| 2 | gemini-4-neon | Google | 1454 ± 21 |
| 3 | gemini-4-carbon | Google | 1385 ± 20 |
| 4 | claude-fable-5.2 | Anthropic | 1384 ± 18 |
| 5 | gemini-4-argon | Google | 1290 ± 16 |

AA and Compass last synced **2027-01-01 14:58:28 (Beijing time, UTC+8)**. [Full rankings and metric definitions](docs/leaderboards.md)

**Code2Video-AA**

| Rank | Model and settings | Provider | Elo ↑ |
|---:|---|---|---:|
| 1 | Claude Opus 5.5 (Max, Default Fallback) | Anthropic | 1533 ± 25 |
| 2 | Claude Sonnet 5.5 (Max, Default Fallback) | Anthropic | 1440 ± 23 |
| 3 | GPT-6 Astra (Max) | OpenAI | 1423 ± 23 |
| 4 | GPT-6.1 Sol (Max) | OpenAI | 1365 ± 23 |
| 5 | Claude Fable 5.1 (Max, Default Fallback) | Anthropic | 1324 ± 21 |

**Code2Video-Compass · Overall**

| Model | Average rank ↓ | Execution success rate ↑ | Mean output tokens per task |
|---|---:|---:|---:|
| Claude Opus 5.5 | 1.067 | 0.958 | 26,159 |
| Claude Sonnet 5.5 | 1.933 | 0.951 | 37,460 |
| GPT-6 Astra | 4.500 | 0.862 | 13,867 |
| Gemini 4 Argon | 4.600 | 0.921 | 16,411 |
| GPT-6.1 Sol | 5.233 | 0.870 | 10,993 |

<!-- LEADERBOARDS:END -->

## Choose a route

| What are you making? | Watch or compare | Source or protocol | What to check first |
|---|---|---|---|
| Product launch or UI update | [Shotcraft gallery](https://vincentwei1021.github.io/video-shotcraft/) | [Editable shot template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) | Bring screenshots and brand assets. Adjust camera positions to your UI and check [Remotion licensing](https://www.remotion.dev/pricing). |
| Math or science explainer | [Manim animations with code](https://docs.manim.community/en/stable/examples.html) | [Manim](https://github.com/ManimCommunity/manim) · [Show Lab education agent](https://github.com/showlab/Code2Video) | Use Manim for precise notation. Check the argument and labels in the rendered lesson. |
| An agent that delivers a finished video | [Nine systems compared (中文)](docs/benchmarks.zh-CN.md#vibevideobench) | [VibeVideoBench protocol and results](https://arxiv.org/html/2610.35864v3) | Compare playable delivery, quality and API cost under the same task and tool budget. |

[When to use generated footage and what Seedance costs](docs/costs-and-tokens.md#when-to-use-generated-footage)

## Terminology and scope

**Programmatic video** is a broad term for software-controlled composition, editing and rendering. **Video as code** emphasizes an editable, reusable project. **Code-to-video / code-based video generation** emphasizes executable programs as an intermediate representation. **Agentic video creation** describes AI-operated production and may also include pixel generation or editing.

These terms overlap; they are not one standardized product category. **Show Lab Code2Video**, **HeyGen Code2Video Benchmark**, **Code2Video-AA** and **Code2Video-Compass** are distinct projects. Lottie generation is adjacent structured-animation research.

The core production loop is: brief → storyboard → program → render → visual review → targeted revision → delivery. Local rendering is computation; it does not require an LLM call for every frame.

<!-- CATALOG:START -->

The main list covers 64 tools and research projects. Catalog review dated 2026-12-05. [Later additions](CHANGELOG.md).

Each project appears once, grouped by its primary role across six layers. For example, [HyperFrames](#authoring-frameworks) supports scene authoring and also offers a [Studio agent](https://hyperframes.studio/) and [reusable components](https://hyperframes.heygen.com/catalog).

<a name="training-and-structured-animation-models"></a>

## Models

Models learn to turn prompts and references into animation code or editable graphics.

- [CodingDINO](https://github.com/Skywalker-yqz/CodingDINO) - Vision-to-code model with render feedback that reconstructs reference images and videos as editable programs. Use as a research starting point for turning a reference clip into an editable scene. In Figure 9, a one-line edit widens a carton in the reconstructed Three.js scene while the robot keeps its path (2026 · Paper, author code and weights, and an author edit example; not run locally · [paper](https://arxiv.org/abs/2611.40817) · [project](https://skywalker-yqz.github.io/CodingDINO/) · [weights](https://huggingface.co/Skywalker0410/CodingDINO)).
- [ManimTrainer / ManimAgent](https://arxiv.org/abs/2604.18364) - Training and inference study combining SFT, GRPO and render-in-the-loop feedback. Read the training experiments when deciding whether to add render feedback to a Manim training pipeline (2026 · Research paper).
- [OmniLottie](https://arxiv.org/abs/2603.02138) - Structured Lottie tokens for multimodal vector-animation generation; MMLottie-2M. Start with the dataset and author examples when building training pairs for editable vector animation (2026 · Paper and project page · [project](https://openvglab.github.io/OmniLottie/)).
- [LottieGPT](https://arxiv.org/abs/2604.11792) - Autoregressive generation of editable vector animation through a Lottie tokenizer. Study its tokenizer if you need a model to emit vector-animation data that a designer can edit afterward (2026 · Paper and project page · [project](https://lottiegpt.github.io/)).
- [SenseNova 6.8 Code2Video](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) - Open-weight model and production workflow for code-driven short videos; qualitative release. Start here to experiment with downloadable weights for short-video code generation. Use the release examples to set up your own evaluation (2026 · Release repository and weights · [weights](https://huggingface.co/sensenova/SenseNova-6.8-Code2Video)).
- [ManimCode](https://arxiv.org/abs/2611.08294) - Learns to generate, review and revise Manim programs from render-verified trajectories. Consult the revision trajectories when building training examples that connect an error in a rendered scene to a specific code change (2026 · Research paper).

<a name="generation-and-production-agents"></a>

## Agents

Agents plan shots, run tools and revise scenes using previews and error reports.

- [LogoMotion](https://arxiv.org/abs/2405.07065) - Visually grounded code synthesis and repair for editable logo animation. Use this study to design a review loop for logo reveals. Compare the rendered movement with the shapes and lettering it should preserve (2024 · Research paper).
- [TheoremExplainAgent](https://arxiv.org/abs/2502.19400) - Planning and Manim code generation for long-form theorem explanations; TheoremExplainBench. Study its examples when a proof needs several scenes. Check where each assumption and intermediate step enters the explanation (2025 · Paper and project page · [proceedings](https://aclanthology.org/2025.acl-long.332/) · [code](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) · [project](https://tiger-ai-lab.github.io/TheoremExplainAgent/)).
- [Code2Video — Show Lab](https://arxiv.org/abs/2510.01174) - Planner/Coder/Critic workflow for educational Manim videos with targeted repairs. Choose this to study teaching agents. Verify mathematical claims after rendering (2025 · Paper and author examples · [proceedings](https://proceedings.mlr.press/v306/chen26bx.html) · [code](https://github.com/showlab/Code2Video) · [project](https://showlab.github.io/Code2Video/) · [Guide (中文)](docs/project-guide.zh-CN.md#show-lab-code2video)).
- [Coda-DaVinci](https://arxiv.org/abs/2611.26595) - Task-adaptive 3D proxies, simulation and prompting to guide a video generator. Read this when a shot needs explicit 3D layout or motion guidance. The paper shows how the choice of proxy depends on the task (2026 · Research paper).
- [EcoVid](https://arxiv.org/abs/2611.40472) - Speech timing anchors, geometry feedback and cache-aware context management across video frameworks. Consult the timing and geometry feedback methods when a narrated sequence drifts out of sync or its objects overlap (2026 · Research paper).
- [OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness) - A multi-engine video workspace for coding agents that keeps editable source and exports together and supports review by shot or time range. Use it when you need to revise only one shot. The pinned source after v0.12.0 documents separate picture and audio comparisons against the requested time range; uncertain differences still need human review (2026 · Tagged release, author Studio demo and pinned revision docs; not run locally · [release](https://github.com/ZLHad/OpenVideoHarness/releases/tag/v0.12.0) · [demo](https://zlhad.top/OpenVideoHarness/docs/site/?lang=en#studio) · [revision_docs](https://github.com/ZLHad/OpenVideoHarness/blob/d606fec469c57acf3c058e2757bef1b91ff95102/docs/project-format.md) · [Guide (中文)](docs/project-guide.zh-CN.md#openvideoharness)).
- [ViMax Code to Video](https://github.com/HKUDS/ViMax) - A Web UI mode that lets the Pi agent plan a storyboard, write code to render individual shots locally, and assemble the final video while keeping the source. Use it when you have stills and want a storyboard-driven edit that keeps the shot code. The docs walk through turning two uploaded stills into a six-second dissolve and camera push without calling a video generator (2026 · Tagged release and author workflow example; not run locally · [release](https://github.com/HKUDS/ViMax/releases/tag/v1.4.1) · [docs](https://github.com/HKUDS/ViMax/blob/v1.4.1/web/README.md#code-to-video) · [Guide (中文)](docs/project-guide.zh-CN.md#vimax-code-to-video)).
- [OpenMotion](https://github.com/nexu-io/openmotion) - An agent video studio that uses Motion.md to describe shots and timing, retains editable HTML projects, and renders them to MP4. Start from the product-promo HTML example if you want editable source. For a reference clip without source, use Motion.md to mark the timing to keep and the assets to replace (2026 · Tagged documentation and editable HTML example; not run locally · [release](https://github.com/nexu-io/openmotion/releases/tag/v0.2.1) · [example](https://github.com/nexu-io/openmotion/blob/v0.2.1/template-library/product-promo/index.html) · [Guide (中文)](docs/project-guide.zh-CN.md#openmotion)).
- [Product Demo Director](https://github.com/crimeacs/product-demo-director) - A coding-agent workflow that turns product footage and evidence into an editable Remotion launch video, with a build plan and final-file QA. For a release clip with verifiable product claims, pair the script with real footage and keep the build plan and QA report alongside the MP4 (2026 · v1.0.0 release and author-published announcement with source example; not run locally · [release](https://github.com/crimeacs/product-demo-director/releases/tag/v1.0.0) · [example](https://github.com/crimeacs/product-demo-director/blob/v1.0.0/examples/save-the-cat/README.md) · [Guide (中文)](docs/project-guide.zh-CN.md#product-demo-director)).
- [reelme](https://github.com/RubenGlez/reelme) - A coding-agent skill that turns a repository or changelog into editable JSON video briefs for local Remotion rendering across social formats. For recurring developer release announcements, update only affected scenes in the JSON brief; export still renders each selected full composition (2026 · Tagged platform-rendering release, pinned skill docs and author Bun example brief; not run locally · [release](https://github.com/RubenGlez/reelme/releases/tag/v0.2.2) · [docs](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/README.md) · [example](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/gallery/bun/reelme.json) · [render](https://github.com/RubenGlez/reelme/blob/778b4c6252b17307d2b7b2822ea55fdc358ea430/cli/src/render.mjs) · [Guide (中文)](docs/project-guide.zh-CN.md#reelme)).
- [Showtime](https://github.com/FavioVazquez/showtime) - A local coding-agent video studio that renders HTML, CSS and canvas and can splice a selected time span into a compatible prior full export. When only a few seconds of a previously rendered video need a fix, choose an explicit time range and compare the new full export with the original at the seam (2026 · Tagged span-render documentation and author release-video revision example; not run locally · [release](https://github.com/FavioVazquez/showtime/releases/tag/v0.4.6) · [docs](https://github.com/FavioVazquez/showtime/blob/v0.4.6/skills/showtime/references/render.md) · [example](https://github.com/FavioVazquez/showtime-examples/blob/e2c066a02bd30bb3f0ba70a6b0b324968a2ab277/examples/15-oss-release-black/README.md) · [Guide (中文)](docs/project-guide.zh-CN.md#showtime)).
- [reelsmith](https://github.com/wangkant/reelsmith) - A Remotion-based editing harness for coding agents with editable JSON timelines, relative cue anchors, undoable edits and rendered-frame delivery checks. If rerecording narration should move dependent graphics, anchor the clips to narration or other clips, then inspect the resulting timing and delivery checks (2026 · Pinned Dec 22 source snapshot (manifest v0.2.3), author timeline and narration timing files; not run locally · [docs](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/docs/editor-spec.md) · [example](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/examples/sea/project.json) · [timing](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/examples/sea/voice/voice.json) · [license](https://github.com/wangkant/reelsmith/blob/92f2abbf0384a9df2094f50571b58da89bd62f04/LICENSE) · [Guide (中文)](docs/project-guide.zh-CN.md#reelsmith)).
- [RoosterEdit](https://github.com/WesleyQDev/RoosterEdit) - A plan-first coding-agent editor that builds editable HyperFrames projects from existing footage and exports basic EDL/FCPXML cut lists for NLE handoff. If an editor will finish an agent's rough cut by hand, review the cut plan first, then hand off the cuts and original footage with the plan for remaining visual/audio work (2026 · Tagged release, pinned later plan template, handoff docs and export implementation; not run locally · [release](https://github.com/WesleyQDev/RoosterEdit/releases/tag/v0.2.0) · [docs](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/references/nle-handoff.md) · [example](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/templates/plan.example.json) · [export](https://github.com/WesleyQDev/RoosterEdit/blob/fdebac6c3c81e52216cab34dc284cbda5e98e635/scripts/rooster.mjs#L9565-L9646) · [Guide (中文)](docs/project-guide.zh-CN.md#roosteredit)).
- [cutscene](https://github.com/BryceOB13/cutscene) - A non-generative MCP/CLI editor for existing footage: agents author JSON edits, FFmpeg renders them, and frame-level receipts and delivery checks accompany the result. For an agent's real-footage edit that must be audited, keep the EDL, originals and per-frame receipt, inspect the sampled checks, and review export omissions before handoff (2026 · Pinned source manifest, editable example and author-reported render/readback and sample comparison; not run locally · [docs](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/README.md) · [example](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/examples/demo/lineup_reel.json) · [quickstart](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/docs/quickstart.md) · [provenance](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/src/cutscene/core/provenance.py) · [checks](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/docs/checks.md) · [measurements](https://github.com/BryceOB13/cutscene/blob/f1b011dd253f25dcd2048ab1198321e6c3de7fa5/docs/measurements.md) · [Guide (中文)](docs/project-guide.zh-CN.md#cutscene)).
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) - A coding-agent production system with staged JSON artifacts, editable Remotion scene parameters, and optional generated-footage routes. For a data explainer, revise the chart values and scene timing in the structured cut plan, validate the artifact, then review the rendered charts (2026 · Pinned source, author demo props and schema contract tests; not installed or rendered locally · [docs](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/AGENT_GUIDE.md) · [example](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/public/demo-props/world-in-numbers.json) · [scenes](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/remotion-composer/SCENE_TYPES.md) · [contract](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/tests/contracts/test_edit_decisions_explainer_contract.py) · [license](https://github.com/OpenMontageInc/OpenMontage/blob/cdf36a075870201b164c1d865c00dbf7243c9ac0/LICENSE) · [Guide (中文)](docs/project-guide.zh-CN.md#openmontage)).
- [LaunchClip](https://github.com/ClutchCut/launchclip) - A coding-agent video production harness with editable storyboards, Remotion and HyperFrames paths, local preview and scene-linked review notes. For a developer product explainer, keep the storyboard and review notes together; review and approve a draft, then verify both the edited scene and the stitched output (2026 · Tagged release, pinned later workflow and review-note contract, editable HTML example with author-reported render; not run locally · [release](https://github.com/ClutchCut/launchclip/releases/tag/v0.4.2) · [docs](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/docs/guide/studio.md) · [example](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/examples/hyperframes-local/README.md) · [notes](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/docs/REVIEW_NOTES.md) · [demo](https://github.com/ClutchCut/launchclip/blob/48593a708862d5e343777f2866cc0d6a62f4fe6a/examples/sso-app/demo/DEMO-PLAN.json) · [Guide (中文)](docs/project-guide.zh-CN.md#launchclip)).
- [OrkasVideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) - A local video toolkit that lets a coding agent trim footage, compose scenes, add captions and render MP4 via CLI or MCP. Use it when an existing coding agent needs to trim and caption supplied footage, then check and deliver a local MP4. Editing and captions do not require provider keys (Pinned official README and MIT license; no local reproduction · [docs](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/README.md) · [license](https://github.com/Orkas-AI/Orkas-VideoStudio/blob/3bedf938fa23e3cbaa62791accc55853d61dbf7e/LICENSE) · [Guide (中文)](docs/project-guide.zh-CN.md#orkasvideostudio)).
- [Manim Video Agent](https://github.com/aviasthana1/manim-video-agent) - Markdown brief to planned, reviewed, rendered and narrated Manim scenes with per-scene retries. Use it when a narrated lesson needs scene-by-scene revision. Inspect the script and math before retrying an individual scene (Project repository · [Guide (中文)](docs/project-guide.zh-CN.md#manim-video-agent)).
- [Paper2Video / PaperTalker](https://arxiv.org/abs/2510.05096) - Scientific-paper presentation pipeline and benchmark: slides, subtitles, cursor alignment, speech and optional talking head. Prepare the paper sources required by the pipeline. Check narration and slide order (2025 · Paper and author examples · [code](https://github.com/showlab/Paper2Video) · [project](https://showlab.github.io/Paper2Video/) · [Guide (中文)](docs/project-guide.zh-CN.md#paper2video-papertalker)).
- [ALGOGEN](https://arxiv.org/abs/2605.12159) - Turns algorithm execution traces into animations with a deterministic renderer. For a sorting or traversal lesson, inspect the sequence of states before adjusting the drawing (2026 · Research paper).
- [LAVE](https://arxiv.org/abs/2402.10294) - Research prototype for editing existing footage with a language-guided agent. Study how footage descriptions help an editor turn a request into a sequence of timeline edits (2024 · Research paper).

<a name="templates-and-shot-recipes"></a>

## Knowledge and resources

Skills guide production decisions. Templates and components provide editable shots to reuse.

- [Remotion Agent Skills](https://github.com/remotion-dev/skills) - Official guidance for coding agents working in Remotion projects. Give these instructions to a coding agent that edits an existing Remotion composition. Pick the rules that match the task, such as captions or sequencing (2026 · Official documentation · [docs](https://www.remotion.dev/docs/agents/skills)).
- [nanolize / nano-code2video](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill) - A coding-agent skill from NVIDIA Research for writing compact procedural video source, using shared helpers, declarative shot tables, and a single render path. Use it when a coding agent's renders already meet the brief but the source or session is getting too large. Compare the same brief with and without the skill, and check video quality separately from session tokens, code size and cost (2026 · Official skill, author comparisons and released example code; not run locally · [project](https://github.com/NVlabs/nanolize) · [demo](https://nanolize.github.io/nanolize-code2video-page/) · [examples](https://github.com/nanolize/code2video-nano) · [Guide (中文)](docs/project-guide.zh-CN.md#nanolize--nano-code2video)).
- [cinetic](https://github.com/Leonxlnx/cinetic) - An agent skill and Remotion component kit for launch and update films, with frame and transition review tools. For a launch clip, build a short UI walkthrough with the kit and inspect the frames around one transition before rendering the final cut (2026 · Author README, launch sample and v2.0.0 release notes; not rendered locally · [examples](https://github.com/Leonxlnx/cinetic#readme) · [release](https://github.com/Leonxlnx/cinetic/releases/tag/v2.0.0) · [Guide (中文)](docs/project-guide.zh-CN.md#cinetic)).
- [Huashu Motion](https://github.com/alchaincyf/huashu-motion) - A coding-agent skill and browser editor for product launch films built as editable HTML, with on-frame review comments. Use it when reviewing an agent-made launch clip: point to an element on a paused frame and send a timestamped note so the agent knows where to revise the HTML (2026 · Tagged skill, author documentation and sample; not run locally · [demo](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/README.md#指着画面改) · [release](https://github.com/alchaincyf/huashu-motion/releases/tag/v0.6.1) · [license](https://github.com/alchaincyf/huashu-motion/blob/v0.6.1/LICENSE) · [Guide (中文)](docs/project-guide.zh-CN.md#huashu-motion)).
- [Huashu Art Motion](https://github.com/alchaincyf/huashu-art-motion) - A Chinese-first agent skill for code-driven art animation and narrated explainers, with editable scene specifications and timed cues. For a narrated chart, start from the editable JSON and change a value or a cue without rewriting the whole scene (2026 · Author documentation and pinned example source; not rendered locally · [example](https://github.com/alchaincyf/huashu-art-motion/blob/ca7faa69ef7fd4e811a097ed4363d04810767157/scripts/engine/examples/t3_finance_chart.json) · [release](https://github.com/alchaincyf/huashu-art-motion/releases/tag/v1.3.2) · [Guide (中文)](docs/project-guide.zh-CN.md#huashu-art-motion)).
- [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) - Product-promo workflow and reusable Remotion shot recipes, previews and editable delivery tools for coding agents. Supply UI screenshots and adapt the camera coordinates (Author gallery and editable template · [gallery](https://vincentwei1021.github.io/video-shotcraft/) · [template](https://github.com/Vincentwei1021/video-shotcraft/tree/main/template) · [Guide (中文)](docs/project-guide.zh-CN.md#video-shotcraft)).
- [varg code2video templates](https://github.com/vargHQ/code2video-templates) - Agent-readable HTML/Canvas/WebGL/Python templates; local rendering and separately billed generative-footage routes. Match your source material to a template first, such as a message thread for a chat scene. Check whether that template calls a paid media service (Template index · [index](https://github.com/vargHQ/code2video-templates/blob/master/AGENTS.md) · [Guide (中文)](docs/project-guide.zh-CN.md#varg-code2video-templates)).

<a name="video-frameworks-and-agent-tools"></a>

## Authoring frameworks

Frameworks let authors express scenes, motion and timing in code.

- [MoviePy](https://github.com/Zulko/moviepy) - Python video editing and composition automation. If each variant uses a different clip, caption or voice-over, put the edit in a Python function and pass in the assets for each cut (Official documentation · [docs](https://zulko.github.io/moviepy/)).
- [Blender](https://www.blender.org/) - Scriptable 3D scenes, animation, rendering and simulation. For a product turntable, script the camera path once and reuse it when the product model changes (Official documentation · [docs](https://docs.blender.org/api/current/)).
- [Manim Community](https://github.com/ManimCommunity/manim) - Programmatic mathematical animation; the community fork formed in 2020. Use Python to control formulas and geometry. Budget for layout and rendering (2020 · Community docs and examples · [docs](https://docs.manim.community/en/stable/) · [history](https://docs.manim.community/en/stable/faq/installation.html) · [examples](https://docs.manim.community/en/stable/examples.html)).
- [Remotion](https://github.com/remotion-dev/remotion) - React-based video compositions, preview, rendering and applications. Use React for parameterized variants. Check company licensing for your use (2021 · Framework docs and license · [project](https://www.remotion.dev/) · [release](https://www.remotion.dev/blog/introducing-remotion) · [license](https://www.remotion.dev/pricing)).
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) - TypeScript generator-based vector animations with voice-over synchronization. Choose it for narrated diagrams when an arrow or label must appear on a particular word. Mark the cues against the recorded narration (Official documentation · [docs](https://motioncanvas.io/docs/)).
- [HyperFrames](https://github.com/heygen-com/hyperframes) - HTML/CSS/media and seekable animations rendered to deterministic video; agent and Studio workflows. Use it for HTML/CSS motion graphics. v0.10.45 publishes a timeline JSON format for handing off edits; CLI import into an editable project is still in development (2026 · Official documentation and v0.10.45 schema; CLI import is not in this release · [project](https://hyperframes.studio/) · [rules](https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx) · [timeline_schema](https://github.com/heygen-com/hyperframes/blob/v0.10.45/packages/core/schemas/timeline-import.json) · [release](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.45) · [Guide (中文)](docs/project-guide.zh-CN.md#hyperframes)).
- [givemotion](https://github.com/givemotion/givemotion) - HTML/CSS/JavaScript video engine for coding agents, with frame previews, automated layout checks and local MP4 export. For a short explainer, inspect selected frames for clipped captions before exporting the editable HTML project to MP4 (2026 · Author docs and published demos; not locally rendered · [examples](https://givemotion.org/#styles) · [Guide (中文)](docs/project-guide.zh-CN.md#givemotion)).
- [OpenFilm](https://github.com/openfilm/openfilm) - An HTML film format and toolchain for coding agents, with a hand-editable timeline, reusable web-page shots and CLI previews. When an agent drafts a web-page shot, override the title in film.html without rewriting the shot, then use the CLI contact sheet to review the edit (2026 · Official format spec, CLI docs and v0.5.5 release notes; not locally rendered · [spec](https://openfilm.dev/spec/) · [guide](https://openfilm.dev/docs/cli/) · [release](https://github.com/openfilm/openfilm/releases/tag/v0.5.5) · [Guide (中文)](docs/project-guide.zh-CN.md#openfilm)).
- [fframes](https://github.com/dmtrKovalenko/fframes) - Rust frame-function video framework with SVG scene trees, CPU/Skia GPU rendering, native preview and shared typed CLI/browser parameters. Choose for Rust-native motion graphics or repeated parameterized renders; benchmark your own scene and include cold setup and output-quality checks (Pinned Rust example, shared CLI/WASM parameter bridge, published API docs and author export benchmark; not compiled or rendered locally · [docs](https://docs.rs/fframes/1.5.0/fframes/) · [example](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/examples/hello-world/src/hello_world.rs) · [example_guide](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/examples/hello-world/README.md) · [editor_bridge](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/examples/hello-world/editor/editor-bridge/lib.rs) · [skill](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/skills/fframes-video/SKILL.md) · [benchmark](https://fframes.studio/fframes-vs-remotion/) · [license](https://github.com/dmtrKovalenko/fframes/blob/ba5565b44f36c2a2b48793f0f476ce228e254f3f/LICENSE.txt) · [Guide (中文)](docs/project-guide.zh-CN.md#fframes)).
- [Revideo](https://github.com/midrender/revideo) - TypeScript scenes, headless rendering and a React preview player; canonical repository moved to midrender. Choose it when an app needs both an interactive React preview and unattended rendering of the same TypeScript scene (Official documentation · [docs](https://docs.re.video/) · [Guide (中文)](docs/project-guide.zh-CN.md#revideo)).
- [Editly](https://github.com/mifi/editly) - Node.js/FFmpeg declarative video editing from clips, images, text and audio; JSON5, CLI and JavaScript API. Use the example cut lists when your edit is a sequence of supplied clips and transitions that can be described in a configuration file (Repository examples · [examples](https://github.com/mifi/editly/tree/master/examples) · [Guide (中文)](docs/project-guide.zh-CN.md#editly)).
- [Dojo Video Engine / Agent](https://github.com/PansaLegrand/dojo-video-engine) - Browser-native TypeScript/JSON Scene authoring, frame inspection and MP4 export, with a companion local timeline editor and bounded editing agent. For a browser editor or repeatable code-based video edit, keep the saved Scene, apply revision-checked commands, and verify rendered frames and unaffected scene fields separately (2026 · Tagged engine release, pinned authoring code, documented synthetic fixture checks and an author-published editable project; not run locally · [release](https://github.com/PansaLegrand/dojo-video-engine/releases/tag/v1.2.3) · [example](https://github.com/PansaLegrand/dojo-video-engine/blob/c8ba5556617fcdc19a95d5f4cbe455a24c393c6c/examples/terminal-editing/README.md) · [edit](https://github.com/PansaLegrand/dojo-video-engine/blob/c8ba5556617fcdc19a95d5f4cbe455a24c393c6c/examples/terminal-editing/author.mjs) · [agent](https://github.com/PansaLegrand/dojo-video-agent) · [finance_example](https://github.com/PansaLegrand/dojo-video-agent/blob/2686e6bf255d1d9ca2067ba1689a4c21c83a8389/examples/amd-earnings/README.md) · [engine_manifest](https://github.com/PansaLegrand/dojo-video-agent/blob/2686e6bf255d1d9ca2067ba1689a4c21c83a8389/config/engine-release.json) · [Guide (中文)](docs/project-guide.zh-CN.md#dojo-video-engine--agent)).
- [canvas-sketch](https://github.com/mattdesl/canvas-sketch) - Renders JavaScript sketches in the browser and exports numbered frames or video. Keep individual frames for compositing, or stream them to FFmpeg to write an MP4 directly (Official export examples · [export](https://github.com/mattdesl/canvas-sketch/blob/master/docs/exporting-artwork.md)).
- [p5.js](https://p5js.org/) - JavaScript library for drawing and animating sketches. Try a force or particle sketch from The Nature of Code, change one parameter, then export a short loop with saveGif() (Library reference and author textbook · [book](https://natureofcode.com/) · [export](https://p5js.org/reference/p5/saveGif/)).

<a name="foundations"></a>
<a name="physics-simulation-and-codepixel-hybrids"></a>

## Execution and rendering

Simulators compute motion. Rendering and media engines turn scenes into frames and combine audio and video.

- [FFmpeg](https://ffmpeg.org/) - Media processing, encoding and compositing infrastructure. When every cut needs the same output format, put the encoding step in a repeatable command (Official documentation · [docs](https://ffmpeg.org/documentation.html)).
- [GPT4Motion](https://arxiv.org/abs/2311.12631) - GPT-4 authors Blender physics scripts whose renders condition a diffusion model. Read this when you want the motion of a falling or colliding object to come from a simulation and its appearance from a video model (2023 · Research paper · [proceedings](https://openaccess.thecvf.com/content/CVPR2024W/PBDL/papers/Lv_GPT4Motion_Scripting_Physical_Motions_in_Text-to-Video_Generation_via_Blender-Oriented_GPT_CVPRW_2024_paper.pdf)).
- [MoReGen](https://arxiv.org/abs/2512.04221) - Agents, physics simulators and renderers produce code-based motion videos; MoReSet evaluates trajectories. Use MoReSet when the acceptance criterion is an object's trajectory. Compare the simulated movement with the requested path (2025 · Paper and code · [code](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine)).
- [Diffusion Studio Core](https://github.com/diffusionstudio/core) - TypeScript browser compositing engine using Canvas and WebCodecs for timeline-based media applications. Use it to build a timeline editor in the browser. Check the target browsers’ media support and the terms for exporting without a watermark (Official documentation · [docs](https://docs.diffusion.studio/docs) · [Guide (中文)](docs/project-guide.zh-CN.md#diffusion-studio-core)).

<a name="benchmarks-and-evaluation"></a>

## Evaluation and feedback

Benchmarks check delivery, fidelity to the brief and visual quality. Results guide model selection and revisions.

- [MMMC / TeachQuiz](https://arxiv.org/abs/2510.01174) - Educational video benchmark and knowledge-transfer proxy introduced with Show Lab Code2Video. Use TeachQuiz when evaluating what information a lesson conveys. Treat its quiz score as a proxy when discussing learning outcomes (2025 · Paper and code · [code](https://github.com/showlab/Code2Video)).
- [Code2Video-Compass](https://arxiv.org/abs/2610.28416) - General-purpose code video tasks across text, image and video references. Use it to check how a model handles different reference inputs. Compare results on the same task subset and inspect execution success separately (2026 · Paper and project page · [project](https://code2video-compass.github.io/)).
- [HeyGen Code2Video Benchmark](https://www.heygen.com/research/introducing-code2video-benchmark) - Creative briefs rendered with HyperFrames; five-axis motion-design evaluation. Use the creative briefs and judging axes to design a motion-design review for a HyperFrames project (2026 · Author evaluation report).
- [Code2Video-AA](https://artificialanalysis.ai/articles/code2video-aa) - Artificial Analysis implementation of the creative-brief evaluation with token and cost reporting. Use for short brand briefs. Keep the model setting and cost snapshot date (2026 · Published leaderboard and methodology · [leaderboard](https://artificialanalysis.ai/evaluations/code2video-aa)).
- [AVCodeEdit](https://arxiv.org/abs/2611.41298) - Audio-video editing benchmark covering requested edits and preservation of untouched content. Use it for revision tests where the requested change must land and the surrounding audio and shots must stay intact (2026 · Paper and project page · [project](https://avcodeedit.github.io/)).
- [FrontierVideo](https://www.alphaxiv.org/abs/2611.frontier-video) - Professional video-production benchmark for coding agents delivering a rendered film and editable source; separates program-level reconstruction checks from script-adherence judging. Use the development tasks to inspect whether an agent delivers source and film, then check the required objects, layout, timing and motion. Frame diagnostics are separate from reward; script scoring measures brief adherence, not overall visual quality. Do not treat public tasks as held-out tests (2026 · Technical report, pinned author repository and release-scope documentation; upstream examples only · [code](https://github.com/FrontierVideo/FrontierVideo) · [project](https://frontiervideo.github.io/) · [docs](https://github.com/FrontierVideo/FrontierVideo/blob/d31963c9906e4f11600f31892bec8b6691c3a033/docs/RELEASE_SCOPE.md)).
- [ReelCodeBench](https://arxiv.org/abs/2611.36565) - Two-stage motion-graphics benchmark: rebuild a reference video as executable code, then edit the model’s own reconstruction and score requested changes, preserved content and quality separately. Use it to study an edit after video-to-code reconstruction, not editing a known-good original project. Check time-window completion against must-stay items; the published objective metrics sample reconstruction frames and do not verify exact edit preservation (2026 · Paper, author dataset card, pinned README and objective-metrics documentation; not run locally · [code](https://github.com/Mrakas/reelcode) · [project](https://mrakas.github.io/reelcode/) · [dataset](https://huggingface.co/datasets/marcuskwan/ReelCodeBench) · [docs](https://github.com/Mrakas/reelcode/blob/610c11023f31e56b7ab64cc40cfb26cff1378b28/eval/objective/README.md)).
- [DATAREEL](https://arxiv.org/abs/2604.25220) - Data table, intent, duration and style reference to executable animated data stories with synchronized subtitles. Use this to evaluate chart stories. Check data accuracy and subtitle timing (2026 · Paper and released benchmark · [code](https://github.com/vis-nlp/DataReel) · [project](https://data-reel.github.io/) · [Data Director](https://arxiv.org/abs/2408.03876) · [Guide (中文)](docs/project-guide.zh-CN.md#datareel)).
- [Animation2Code](https://arxiv.org/abs/2606.28593) - Reconstructs executable web animations from reference video; separates visual appearance from temporal fidelity. Compare reference reconstruction at the same input frame rate (2026 · Paper and author examples · [code](https://github.com/anya-ji/animation2code) · [project](https://anya-ji.github.io/animation2code-website/)).
- [VibeVideoBench](https://arxiv.org/abs/2610.35864) - End-to-end agent video-delivery benchmark with audio requirements and no image/video generation models available. Compare model plus agent harness. API costs omit rendering and human review (2026 · Paper and cost tables).
- [VisPhyWorld / VisPhyBench](https://github.com/TIGER-AI-Lab/VisPhyWorld) - Reconstructs observed motion as executable simulation code. Use the reference scenes to check both appearance and motion when objects collide or pass behind one another (2026 · Author repository and benchmark · [paper](https://arxiv.org/abs/2602.13294) · [dataset](https://huggingface.co/datasets/TIGER-Lab/VisPhyBench-Data)).
- [Rapidata LLM to Animation](https://www.benchmark.ai/llm-to-animation) - People compare the opening seven seconds of Three.js animations generated from the same prompt. Use it to compare visual appeal. Check adherence to the brief and audio separately (2026 · Human preference leaderboard and evaluation protocol · [methodology](https://www.benchmark.ai/llm-to-animation/methodology)).

<!-- CATALOG:END -->

## Timeline and illustrations

Read the [dated timeline](docs/timeline.md). The conceptual capability curve depicts an expansion of automatically completed production tasks, not a measured quality index. AI-assisted coding and render feedback entered progressively.

[Capability timeline](assets/01-capability-timeline.png) · [Code and pixel routes](assets/02-two-routes.png) · [Image provenance and prompts](docs/illustrations.md)

## Evidence and maintenance

[Compare six benchmarks (中文)](docs/benchmarks.zh-CN.md) · [Project walkthroughs (中文)](docs/project-guide.zh-CN.md) · [Browse the JSON catalog](data/resources.json) · [Suggest a resource](https://github.com/orange90/awesome-code2video/issues/new?template=resource.md) · [Correct a result or price](https://github.com/orange90/awesome-code2video/issues/new?template=correction.md)

Dates use first public paper or release dates when identified. A conference year can differ from a preprint year. Repository creation is not treated as the invention date of a technique. Recent preprints and author-reported results are labeled; this list does not claim a unified reproduction.

Pricing is a dated snapshot with provider, currency, model and input conditions. LLM text/vision tokens and provider video tokens are different billing units. Benchmark scores and costs from different task sets are not combined into a leaderboard.

To propose an addition or correction, follow [CONTRIBUTING.md](CONTRIBUTING.md) or [open an issue](https://github.com/orange90/awesome-code2video/issues). See [CHANGELOG.md](CHANGELOG.md) for collection updates and [SECURITY.md](SECURITY.md) for security reporting.

## License

Original curation, prose, illustrations and repository scripts are released under the [MIT license](LICENSE). Linked papers, software, model weights and datasets retain their own licenses and terms. This repository redistributes links and original summaries, not third-party software or model weights. Selected upstream preview images retain their original licenses and are excluded from the original-content MIT grant; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
