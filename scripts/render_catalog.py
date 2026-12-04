#!/usr/bin/env python3
"""Generate bilingual catalog tables and llms.txt from the primary JSON index."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- CATALOG:START -->'
END = '<!-- CATALOG:END -->'
CATEGORIES = [
    ('foundations', 'Foundations', '媒体与动画基础'),
    ('frameworks', 'Video frameworks and agent tools', '视频框架与 Agent 工具'),
    ('templates', 'Templates and shot recipes', '模板与镜头配方'),
    ('agents', 'Generation and production agents', '生成与制作 Agent'),
    ('models', 'Training and structured animation models', '训练与结构化动画模型'),
    ('hybrid', 'Physics, simulation and code–pixel hybrids', '物理模拟与代码和像素混合路线'),
    ('benchmarks', 'Benchmarks and evaluation', '基准与评测'),
    ('comparisons', 'Video-model comparisons', '视频生成模型对照'),
    ('related', 'Related resource collections', '相关资料库'),
]


def catalog_markdown(records: list[dict], chinese: bool) -> str:
    parts = []
    for category, en, zh in CATEGORIES:
        selected = [r for r in records if r['category'] == category]
        if not selected:
            continue
        title = zh if chinese else en
        columns = ('工作', '时间', '内容', '原始链接与详解') if chinese else ('Work', 'Year', 'Scope', 'Primary links and guide')
        lines = [f'## {title}', '', '| ' + ' | '.join(columns) + ' |', '|---|---|---|---|']
        for item in selected:
            links = [f'[{label}]({url})' for label, url in item['links'].items()]
            if item.get('profile'):
                links.append(f'[{"详解" if chinese else "guide (中文)"}]({item["profile"]})')
            summary = item['summary_zh' if chinese else 'summary_en'].replace('|', '\\|')
            if note := item.get('selection'):
                lang = 'zh' if chinese else 'en'
                summary += '<br>' + note['use_note_' + lang] + ' 〔' + note['evidence_' + lang] + '〕'
            lines.append(f'| **{item["name"]}** | {item.get("year") or "—"} | {summary} | {" · ".join(links)} |')
        parts.append('\n'.join(lines))
    return '\n\n'.join(parts)


def expected_outputs() -> dict[Path, str]:
    data = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    records = data['resources']
    related = sum(r['category'] == 'related' for r in records)
    count = len(records)
    outputs = {}
    for file, chinese in [('README.md', False), ('README.zh-CN.md', True)]:
        path = ROOT / file
        current = path.read_text(encoding='utf-8')
        if START not in current or END not in current:
            raise ValueError(f'{file}: managed catalog markers are missing')
        prefix, rest = current.split(START, 1)
        _, suffix = rest.split(END, 1)
        text = prefix + START + '\n\n' + catalog_markdown(records, chinese) + '\n\n' + END + suffix
        if chinese:
            text = re.sub(r'\*\*资料核对日期：.*?\*\*', f'**资料核对日期：{data["last_reviewed"]}。共 {count} 项，其中 {related} 项为相关资料库。**', text, count=1)
        else:
            text = re.sub(r'\*\*Last reviewed:.*?\*\*.*? Coverage is selective', f'**Last reviewed: {data["last_reviewed"]}.** The collection contains {count} entries: {count-related} project/research resources and {related} related collections. Coverage is selective', text, count=1)
        text = re.sub(r'Validated \d+ resources', f'Validated {count} resources', text)
        outputs[path] = text.rstrip() + '\n'
    llms = ['# Awesome Code2Video', '',
            '> Curated primary-source resources for programmatic video, code-based generation and agentic production.', '',
            f'Last reviewed: {data["last_reviewed"]}. Metadata and documentation review; not a unified runtime evaluation.', '',
            'Repository: https://github.com/orange90/awesome-code2video',
            'Structured catalog: https://github.com/orange90/awesome-code2video/blob/main/data/resources.json',
            'Visual guide: https://github.com/orange90/awesome-code2video/blob/main/docs/gallery.md',
            'Locally rendered revision example: https://github.com/orange90/awesome-code2video/tree/main/examples/folio',
            'Chinese project guide: https://github.com/orange90/awesome-code2video/blob/main/docs/project-guide.zh-CN.md',
            'Benchmark comparison: https://github.com/orange90/awesome-code2video/blob/main/docs/benchmarks.zh-CN.md', '',
            'Text/vision and provider video tokens are distinct billing units. Check upstream licenses, dependencies and dated pricing.']
    for category, en, _ in CATEGORIES:
        llms.extend(['', f'## {en}', ''])
        for item in records:
            if item['category'] == category:
                url = next(iter(item['links'].values()))
                llms.append(f'- [{item["name"]}]({url}): {item["summary_en"]}')
    outputs[ROOT / 'llms.txt'] = '\n'.join(llms) + '\n'
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed = []
    for path, expected in expected_outputs().items():
        if not path.exists() or path.read_text(encoding='utf-8') != expected:
            changed.append(path.name)
            if not args.check:
                path.write_text(expected, encoding='utf-8')
    if args.check and changed:
        print('Generated indexes need refresh: ' + ', '.join(changed))
        return 1
    print(('Checked' if args.check else 'Updated') + ' bilingual catalog tables and llms.txt.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
