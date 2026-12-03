# Contributing

Add a primary-source resource or correct a factual error through an issue or pull request.

1. Update **data/resources.json** with a stable unique ID, category, concise English and Chinese descriptions, and primary links.
2. Prefer an author-maintained repository, official documentation, paper, conference proceedings or provider pricing page. Do not invent a code URL when only a paper is available.
3. Use first public dates only when the linked source establishes them. Distinguish preprint, conference, repository-creation and product-release dates.
4. Label adjacent work and closed models. Check code, weights, data and service terms separately before describing availability.
5. Keep benchmark claims with their task, version and evaluation setting. Do not convert Elo scores into success percentages or compare incompatible token units.
6. Update the relevant guide and run **python3 scripts/render_catalog.py** to regenerate both README tables and llms.txt. Preserve scope notes and discovery provenance in the structured catalog.
7. Run **python3 scripts/validate_catalog.py** from the repository root. This validates metadata and local references without network requests or linked-project execution.

For pricing corrections, include provider, model ID or family, region, currency, input conditions, resolution, unit, date and official source. Distinguish list price, discount, subscription credits and full production cost.

For link corrections, provide the canonical replacement and explain redirects or access restrictions. A blocked HTTP request alone does not establish that a research project is unavailable.

For upstream images, include the original source URL, pinned commit, local path, license, retained license file and SHA-256 checksum in **data/media.json**. Update **THIRD_PARTY_NOTICES.md**. Identify author previews separately from local renders and conceptual illustrations. Do not redistribute media when the applicable permission is unclear; link to its original page instead.
