#!/usr/bin/env python3
"""Validate the dated benchmark snapshot and refresh its Markdown tables."""

from __future__ import annotations

import argparse
from datetime import date
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'docs/benchmarks.zh-CN.md'


def display(value: object, fmt: str) -> str:
    if value is None:
        return '—'
    if fmt == 'integer':
        return f'{value:,}'
    digits = {'one': 1, 'two': 2, 'three': 3, 'four': 4}
    if fmt in digits:
        return f'{value:.{digits[fmt]}f}'
    return str(value).replace('|', '\\|')


def expected_page() -> tuple[str, int, int]:
    page = PAGE.read_text(encoding='utf-8')
    refs = set(re.findall(r'\(\.\./data/benchmarks-(\d{4}-\d{2}-\d{2})\.json\)', page))
    if len(refs) != 1:
        raise ValueError('The comparison page must link one dated snapshot consistently')
    stamp = date.fromisoformat(refs.pop()).isoformat()
    data = json.loads((ROOT / 'data' / f'benchmarks-{stamp}.json').read_text(encoding='utf-8'))
    assert data['snapshot_date'] == stamp
    page, changed = re.subn(r'(?<=\*\*核对日期：)\d{4}-\d{2}-\d{2}', stamp, page, count=1)
    assert changed == 1
    assert data['is_original_benchmark_run'] is False
    groups = data['benchmarks']
    ids = {g['id'] for g in groups}
    assert groups and len(ids) == len(groups)
    assert set(re.findall(r'<!-- BENCH:([\w-]+):START -->', page)) == ids
    total = sum(len(g['rows']) for g in groups)
    page, changed = re.subn(r'主表共 \*\*\d+ 个模型／设置条目\*\*', f'主表共 **{total} 个模型／设置条目**', page)
    assert changed == 1
    for group in groups:
        rows, columns = group['rows'], group['columns']
        assert rows and len({r['model'] for r in rows}) == len(rows)
        assert all(s.startswith('https://') for s in group['sources'])
        for row in rows:
            assert all(c['key'] in row for c in columns)
            for key, value in row.items():
                if key.endswith('_usd') and value is not None:
                    assert isinstance(value, (int, float)) and value >= 0
        if group['id'] == 'aa':
            assert [r['rank'] for r in rows] == list(range(1, len(rows) + 1))
            for row in rows:
                counts = row['raw_token_counts']
                if counts:
                    assert row['output_total_tokens'] == counts['answer'] + counts['reasoning']
                    assert row['mean_output_k'] == row['output_total_tokens'] / group['task_count'] / 1000
        elif group['id'] == 'compass':
            assert [r['average_rank'] for r in rows] == sorted(r['average_rank'] for r in rows)
        elif group['id'] == 'vibe':
            assert [r['headline_l3'] for r in rows] == sorted((r['headline_l3'] for r in rows), reverse=True)
        elif group['id'] == 'mmmc':
            assert [r['aesthetics_avg'] for r in rows] == sorted((r['aesthetics_avg'] for r in rows), reverse=True)
        elif group['id'] == 'animation':
            assert [r['appearance'] for r in rows] == sorted((r['appearance'] for r in rows), reverse=True)
        elif group['id'] == 'datareel':
            assert [r['overall'] for r in rows] == sorted((r['overall'] for r in rows), reverse=True)
        table = ['| ' + ' | '.join(c['label'] for c in columns) + ' |',
                 '|' + '|'.join('---' for _ in columns) + '|']
        table += ['| ' + ' | '.join(display(row[c['key']], c['format']) for c in columns) + ' |' for row in rows]
        start, end = f'<!-- BENCH:{group["id"]}:START -->', f'<!-- BENCH:{group["id"]}:END -->'
        assert page.count(start) == page.count(end) == 1
        before, rest = page.split(start)
        _, after = rest.split(end)
        page = before + start + '\n\n' + '\n'.join(table) + '\n\n' + end + after
    return page, len(groups), total


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    expected, groups, total = expected_page()
    if args.check and PAGE.read_text(encoding='utf-8') != expected:
        print('Benchmark tables are stale; run python3 scripts/render_benchmarks.py')
        return 1
    if not args.check:
        PAGE.write_text(expected, encoding='utf-8')
    print(f'Validated {groups} benchmarks, {total} rows and generated table consistency.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
