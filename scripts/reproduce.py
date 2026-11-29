import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
freeze = json.loads((ROOT / 'results/freeze.json').read_text())
with tempfile.TemporaryDirectory(prefix='flight-recorder-reproduction-') as name:
    fresh = Path(name)
    for row in freeze['files']:
        target = fresh / row['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / row['path'], target)
    (fresh / 'results').mkdir(exist_ok=True)
    shutil.copyfile(ROOT / 'results/freeze.json', fresh / 'results/freeze.json')
    subprocess.run([sys.executable, str(fresh / 'scripts/run.py')], cwd=fresh, check=True)
    subprocess.run([sys.executable, str(fresh / 'scripts/validate.py')], cwd=fresh, check=True)
    assert (fresh / 'results/cases.jsonl').read_bytes() == (ROOT / 'results/cases.jsonl').read_bytes()
    print('Fresh execution and independent validation passed; all 384 case bytes equal the preserved first run')
