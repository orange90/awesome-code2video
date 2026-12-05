# Related GitHub collections and discovery notes

Reviewed on **2026-12-03**. These collections helped identify gaps in this repository. Entries added here were then checked against their authors' repositories, papers or documentation; descriptions below are original summaries.

| Collection | Focus observed | What this repository adopted |
|---|---|---|
| [zsyverse/awesome-code2video](https://github.com/zsyverse/awesome-code2video) | Research taxonomy spanning educational agents, data storytelling, simulation, training and evaluation | Added Paper2Video, DATAREEL, Animation2Code and VibeVideoBench after checking their primary sources. Kept specialized-task scope explicit. |
| [imjszhang/awesome-code-video](https://github.com/imjszhang/awesome-code-video) | Visual browsing, editable examples, shot recipes and reuse notes | Added a visual gallery, links to editable templates and an explanation of what a creator must replace. |
| [ZanePoe/awesome_ai_video_creation](https://github.com/ZanePoe/awesome_ai_video_creation) | Creator workflows across editors, agents, code-video and adjacent media tools | Expanded practical rendering/compositing coverage and separated local rendering from paid asset-generation dependencies. |
| [wjlgatech/animate-anything](https://github.com/wjlgatech/animate-anything) | Animation-stack taxonomy and machine-readable discovery | Added a task-selection guide and an agent-readable index generated from the structured catalog. |

## 中文说明

这几类目录可以互相补充：论文目录适合查方法与评测，作品目录适合找视觉参考，创作者工具目录适合找制作流程，动画技术栈目录适合定位具体的实现层。

本轮更新从这些目录发现候选项，再回到原始项目确认用途、仓库迁移、输入要求和许可说明。没有沿用它们的星标排名、维护分数或未经复核的性能结论，也没有复制其作品缩略图作为本仓库原创。

例如，Revideo 的当前仓库是 midrender/revideo；Diffusion Studio Core 的当前地址是 diffusionstudio/core，其代码许可与渲染去水印费用分别记录。公开仓库、代码许可、模型权重和数据使用条件也按各自来源处理。

## How additions are maintained

The canonical records are in [resources.json](../data/resources.json). New records retain **discovered_via** links when applicable, then list primary sources under **links**. Related collections are labeled separately from renderers, models and benchmarks.

Run **python3 scripts/render_catalog.py** to refresh the bilingual managed tables and [llms.txt](../llms.txt), then **python3 scripts/validate_catalog.py**. Resource nominations are reviewed by contributors. The [daily leaderboards](leaderboards.md) follow the two official ranking sources independently of catalog reviews.

See [CONTRIBUTING.md](../CONTRIBUTING.md) and the [project guide](project-guide.zh-CN.md) for the selection and evidence requirements.
