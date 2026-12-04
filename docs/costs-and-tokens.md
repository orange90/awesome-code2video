# Tokens, costs and workflow comparison

Seedance prices reviewed on **2026-12-04**. Chinese discussion: [article](article.zh-CN.md). This guide compares billing structures and worked estimates, not matched end-to-end benchmark results.

For dated model rankings and observed evaluation consumption, see the [six-benchmark comparison (中文)](benchmarks.zh-CN.md). It distinguishes AA total output, Compass mean output, Vibe per-run medians and paper-specific cost scopes.

For a small measured local render, see [Folio](../examples/folio/README.md). It separates the cost of rendering a previously written composition from the unmetered cost of authoring it.

## When to use generated footage

A character performance or location shot can be a separate video asset. Generate that shot, then place it on the code timeline so the product UI, labels and timing can still be revised independently.

需要人物表演或实景氛围镜头时，可以单独生成一段素材，再把它接入代码时间线。后续修改产品截图、字幕或剪辑点时，可以继续沿用这段素材。

<!-- CATALOG:START -->

- [Seedance 2.0](https://seed.bytedance.com/en/blog/official-launch-of-seedance-2-0/) - Multimodal video-generation model included as a comparison and potential asset source. Consider it for a reference-guided footage insert. Keep the resulting clip as a replaceable asset on the code timeline (2026 · Official release).<br>
  需要按参考素材生成一段插入镜头时可考虑 2.0，把成片作为可替换素材放回代码时间线。
- [Seedance 2.5](https://seed.bytedance.com/en/seedance2_5) - Joint audio-video generation with references and editing; useful for hybrid workflows. Consider it when an insert needs coordinated picture and sound or a reference-guided edit. Budget for the selected resolution and any video input (2026 · Model page and provider pricing · [article](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5) · [pricing](https://www.volcengine.com/docs/82379/1544106)).<br>
  插入镜头需要声画配合，或要按参考视频改镜头时，可考虑 2.5。预算要同时计入输出分辨率和视频输入。

<!-- CATALOG:END -->

## What is being generated

| Dimension | Code-driven production | Seedance-style model generation |
|---|---|---|
| Intermediate artifact | Executable composition with objects, assets and timing | Model representations; commonly delivered as generated audio-video |
| Typical controls | Explicit data, fonts, object transforms, trajectories and timelines | Prompting, supported references, model editing and extension |
| Workflow | Plan → code → preview → review → revise → render | Supply prompt/references → generate → select → edit/extend |
| Strong candidate tasks | UI motion, graphs, formula animation, branded templates, variants | Characters, performances, environments, cinematic shots and story assets |
| Revisions | Change source parameters or components, then render | Request a supported edit or generate a new result |

Both routes can accept natural language through an interface. Both can participate in editing. A code project may import generated footage, and a video model may accept a rendered 3D reference. [Seedance 2.5 official overview](https://seed.bytedance.com/en/seedance2_5)

## Code-video token accounting

An AI-operated composition can consume text input, code output, reasoning, image/video input and repeated repair context. Cache reads/writes can have separate prices. Rendering the program does not require a new LLM call per frame: a ten-second 30fps composition can render 300 frames from the same program.

The **2026-10-26 Code2Video-AA launch snapshot** reported approximately **4k–12k final-answer tokens** per task across models, and **11k–176k output tokens including reasoning**. It reported **$0.01–$3.89 in model API cost per task**. Input/context billing also contributes to cost. These are benchmark-specific product/brand creative briefs, not per-minute prices or complete commercial production budgets. [Artificial Analysis methodology and launch results](https://artificialanalysis.ai/articles/code2video-aa)

The complete budget can include:

- Text, reasoning and visual model calls, including repairs.
- Local computation or cloud rendering, storage and transfer.
- Images, generated footage, TTS, music and other assets.
- Software licenses when applicable; check [Remotion licensing](https://www.remotion.dev/license) and each upstream project.
- Human review, corrections and unused successful generations.

Longer footage or higher resolution can increase rendering costs without proportionally increasing the code length. Expensive visual review and repeated context can dominate an agent run even when the final file is short.

## Seedance billing snapshot and worked estimate

Volcengine Ark published the following online inference rates in mainland China. Prices checked on **2026-12-04**, in CNY per million video tokens, for the standard versions. The rates exclude discounts. [Provider price table](https://www.volcengine.com/docs/82379/1544106#video-generation-models)

| Output resolution | 2.0 without video input | 2.0 with video input | 2.5 without video input | 2.5 with video input |
|---|---:|---:|---:|---:|
| 480p / 720p | 46 | 28 | 70 | 42 |
| 1080p | 51 | 31 | 77 | 46 |
| 4K | 26 | 16 | 31 | 19 |

同样输出 10 秒、1280 × 720、24 fps，且无视频输入时，按下方公式估算约 216,000 个视频 token。按两款标准版的公开价，2.0 约 **9.94 元**，2.5 约 **15.12 元**。表内为每百万视频 token 的单价，每条成片的费用还取决于时长、分辨率和实际用量。

Published estimate: **video tokens ≈ (input-video seconds + output-video seconds) × output width × output height × output fps ÷ 1024**. With video input, minimum-usage rules also apply. Actual usage is the API's **usage.completion_tokens**. [Official prices, formula and minimum-usage rules](https://www.volcengine.com/docs/82379/1544106)

For an explicitly assumed **1280 × 720, 24fps, 10-second output, no video input**:

- Estimated usage: 10 × 1280 × 720 × 24 ÷ 1024 = **216,000 video tokens**.
- Estimated charge for Seedance 2.0 is **CNY 9.94** at CNY 46 per million tokens. Seedance 2.5 is **CNY 15.12** at CNY 70 per million.
- If five successful Seedance 2.5 calls at those same settings yield one accepted shot, the hypothetical generation total is **CNY 75.60**. Five attempts is an illustrative assumption, not an observed acceptance rate.

The provider charges successful generations; a successfully returned shot may still be rejected by its creator. A lower with-video token rate can be offset by input duration and minimum usage. Draft and final-generation steps can be separately billed. Check the current official page before making a production budget.

## Why token counts are not interchangeable

LLM text/vision tokens and provider video tokens encode different objects under different accounting rules. Comparing 216k video tokens with 216k code-model tokens says little about price, compute or output quality. Compare **total cost for an accepted, specified deliverable**, including revisions and required assets.

An informative comparison fixes the content, duration, output format, quality target, allowed inputs, revision request, acceptance criteria, region/currency and model version. Report generated duration separately from accepted duration.

## Market interpretation

Code can substitute for video-generation calls on structured shots such as UI motion and charts. Reusable projects can also create new video demand. A product film or lesson may combine procedural explanation with generated characters and environments. These mechanisms do not by themselves establish current market shares; no market-share percentage is asserted here.
