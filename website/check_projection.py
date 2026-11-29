import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = [json.loads(line) for line in (ROOT / 'results/cases.jsonl').read_text().splitlines()]
app = json.loads((ROOT / 'website/dist/data.json').read_text())
assert app['schema'] == 'flight-recorder-app-v1'
assert app['cases'] == source and len(source) == 384
assert app['validation'] == json.loads((ROOT / 'results/validation.json').read_text())
assert app['execution'] == json.loads((ROOT / 'results/execution.json').read_text())
assert app['input_commit'] == json.loads((ROOT / 'results/freeze.json').read_text())['input_commit']
assert app['validation']['cases_sha256'] == hashlib.sha256((ROOT / 'results/cases.jsonl').read_bytes()).hexdigest()
print('All 384 full records and validation/execution/input identity match their saved sources')
