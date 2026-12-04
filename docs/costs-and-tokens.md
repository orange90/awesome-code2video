# Tokens, costs and workflow comparison

Reviewed on **2026-12-03**. Chinese discussion: [article](article.zh-CN.md). This guide compares billing structures and worked estimates, not matched end-to-end benchmark results.

For dated model rankings and observed evaluation consumption, see the [six-benchmark comparison (中文)](benchmarks.zh-CN.md). It distinguishes AA total output, Compass mean output, Vibe per-run medians and paper-specific cost scopes.

For a small measured local render, see [Folio](../examples/folio/README.md). It separates the cost of rendering a previously written composition from the unmetered cost of authoring it.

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

Provider: **Volcengine Ark**, mainland China published API rates, **CNY**, Seedance **2.5**. No promotional discount or resource-pack discount is assumed. This is separate from consumer subscriptions and international BytePlus pricing.

| Output setting | No video input | With video input |
|---|---:|---:|
| 480p / 720p | CNY 70 per million video tokens | CNY 42 per million video tokens |
| 1080p | CNY 77 per million video tokens | CNY 46 per million video tokens |

Published estimate: **video tokens ≈ (input-video seconds + output-video seconds) × output width × output height × output fps ÷ 1024**. With video input, minimum-usage rules also apply. Actual usage is the API's **usage.completion_tokens**. [Official prices, formula and minimum-usage rules](https://www.volcengine.com/docs/82379/1544106)

For an explicitly assumed **1280 × 720, 24fps, 10-second output, no video input**:

- Estimated usage: 10 × 1280 × 720 × 24 ÷ 1024 = **216,000 video tokens**.
- Estimated generation charge: 216,000 ÷ 1,000,000 × CNY 70 = **CNY 15.12**.
- If five successful calls at those same settings yield one accepted shot, the hypothetical generation total is **CNY 75.60**. Five attempts is an illustrative assumption, not an observed acceptance rate.

The provider charges successful generations; a successfully returned shot may still be rejected by its creator. A lower with-video token rate can be offset by input duration and minimum usage. Draft and final-generation steps can be separately billed. Check the current official page before making a production budget.

## Why token counts are not interchangeable

LLM text/vision tokens and provider video tokens encode different objects under different accounting rules. Comparing 216k video tokens with 216k code-model tokens says little about price, compute or output quality. Compare **total cost for an accepted, specified deliverable**, including revisions and required assets.

An informative comparison fixes the content, duration, output format, quality target, allowed inputs, revision request, acceptance criteria, region/currency and model version. Report generated duration separately from accepted duration.

## Market interpretation

Code can substitute for video-generation calls on structured shots such as UI motion and charts. Reusable projects can also create new video demand. A product film or lesson may combine procedural explanation with generated characters and environments. These mechanisms do not by themselves establish current market shares; no market-share percentage is asserted here.
