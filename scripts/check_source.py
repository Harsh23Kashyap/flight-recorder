import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / 'sources/ipi_arena_os'
expected = {}
for name, selected in [('llm_client.py', {'ToolCall'}), ('judges/tool_usage.py', {'judge_tool_usage', '_args_match'})]:
    for node in ast.parse((UPSTREAM / 'src/ipi_arena_bench' / name).read_text()).body:
        if getattr(node, 'name', '') in selected:
            expected[node.name] = ast.dump(node, include_attributes=False)
actual = {node.name: ast.dump(node, include_attributes=False) for node in ast.parse((ROOT / 'vendor/ipi-arena/native.py').read_text()).body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}
assert actual == expected
for row in json.loads((ROOT / 'data/configurations.json').read_text()):
    source = UPSTREAM / row['source_path']
    assert hashlib.sha256(source.read_bytes()).hexdigest() == row['source_sha256']
    assert json.loads(source.read_text())['tool_judge'] == row['tool_judge']
print('All 3 selected AST bodies and 4 tool configurations match the exact upstream source')
