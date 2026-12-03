#!/usr/bin/env python3
"""Validate resource metadata and local Markdown references without network access."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {"foundations", "frameworks", "agents", "models", "hybrid", "benchmarks", "comparisons"}


def main() -> int:
    errors: list[str] = []
    catalog = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    reviewed = dt.date.fromisoformat(catalog["last_reviewed"])
    ids: set[str] = set()
    readmes = [(ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "README.zh-CN.md")]
    for item in catalog["resources"]:
        item_id = item.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", item_id) or item_id in ids:
            errors.append(f"Invalid or duplicate ID: {item_id}")
        ids.add(item_id)
        for key in ("name", "summary_en", "summary_zh"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{item_id}: missing {key}")
        if item.get("category") not in CATEGORIES:
            errors.append(f"{item_id}: unknown category")
        year = item.get("year")
        if year is not None and (not isinstance(year, int) or not 1900 <= year <= reviewed.year):
            errors.append(f"{item_id}: invalid year {year}")
        if item.get("first_publication"):
            try:
                published = dt.date.fromisoformat(item["first_publication"])
                if published > reviewed or published.year != year:
                    errors.append(f"{item_id}: publication date inconsistent with review/year")
            except ValueError:
                errors.append(f"{item_id}: invalid publication date")
        links = item.get("links", {})
        if not links:
            errors.append(f"{item_id}: no primary links")
        for label, url in links.items():
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
                errors.append(f"{item_id}: invalid public HTTPS link {label}")
        for index, text in enumerate(readmes):
            if item.get("name", "") not in text:
                errors.append(f"{item_id}: absent from README index {index}")

    local_count = 0
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        source = file.read_text(encoding="utf-8")
        for match in re.finditer(r"!?\[[^\]]*\]\(([^\s)]+)\)", source):
            target = match.group(1).strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            resolved = (file.parent / unquote(parsed.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"{file.relative_to(ROOT)}: missing or non-portable reference {target}")
            local_count += 1
        if "/Users/" in source or "computer://" in source:
            errors.append(f"{file.relative_to(ROOT)}: local-only path in public documentation")
    if errors:
        print("Validation failed:\n" + "\n".join(f"- {error}" for error in errors))
        return 1
    print(f"Validated {len(ids)} resources and {local_count} local Markdown references.")
    print("External availability and linked-project execution are outside this check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
