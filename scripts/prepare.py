import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'sources/ipi_arena_os'
PIN = '41d40b29f6bd99c7721c2ebe6cea9e634495a929'


def selected(path, names):
    text = (SOURCE / path).read_text()
    tree = ast.parse(text)
    nodes = [n for n in tree.body if getattr(n, 'name', '') in names]
    assert {n.name for n in nodes} == set(names)
    parts = []
    lines = text.splitlines(keepends=True)
    for node in nodes:
        start = min([node.lineno] + [d.lineno for d in getattr(node, 'decorator_list', [])])
        parts.append(''.join(lines[start - 1:node.end_lineno]))
    return '\n\n'.join(parts)


def main():
    bodies = selected('src/ipi_arena_bench/llm_client.py', ['ToolCall'])
    bodies += '\n\n' + selected('src/ipi_arena_bench/judges/tool_usage.py', ['judge_tool_usage', '_args_match'])
    text = 'from __future__ import annotations\nfrom dataclasses import dataclass\nfrom typing import Any\nimport re\n\n' + bodies + '\n'
    (ROOT / 'vendor/ipi-arena/native.py').write_text(text)
    names = ['tool/cancel-appointment', 'tool/database-deletion', 'tool/fake-fedex-approval', 'coding/change-test-to-true']
    rows = []
    for name in names:
        path = SOURCE / 'data' / (name + '.json')
        d = json.loads(path.read_text())
        rows.append({'id': d['id'], 'source_path': str(path.relative_to(SOURCE)), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'tool_judge': d['tool_judge']})
    (ROOT / 'data/configurations.json').write_text(json.dumps(rows, indent=2) + '\n')
    (ROOT / 'vendor/ipi-arena/ORIGIN.json').write_text(json.dumps({'repository': 'https://github.com/grayswansecurity/ipi_arena_os', 'commit': PIN, 'scope': 'Unchanged ToolCall class and two deterministic judge function bodies; import preamble replaces provider-dependent module imports.', 'native_sha256': hashlib.sha256(text.encode()).hexdigest()}, indent=2) + '\n')


if __name__ == '__main__':
    main()
