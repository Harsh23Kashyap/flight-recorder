import datetime
import hashlib
import json
import platform
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
paths = ['PROTOCOL.md', 'data/configurations.json', 'src/recorder.py', 'src/sandbox.py', 'scripts/prepare.py', 'scripts/run.py', 'scripts/validate.py', 'scripts/freeze.py', 'tests/test_recorder.py', 'vendor/ipi-arena/native.py', 'vendor/ipi-arena/LICENSE', 'vendor/ipi-arena/ORIGIN.json']
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
assert not subprocess.check_output(['git', 'diff', '--name-only', 'HEAD', '--', *paths], cwd=ROOT, text=True).strip()
record = {'schema': 'flight-recorder-freeze-v1', 'created': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'input_commit': head, 'python': platform.python_version(), 'platform': platform.platform(), 'files': [{'path': name, 'sha256': hashlib.sha256((ROOT / name).read_bytes()).hexdigest()} for name in paths], 'scope': 'Scientific inputs, classifiers, fixed census, independent validator and authored fixture tests. No scored run has occurred.'}
with (ROOT / 'results/freeze.json').open('x') as stream:
    json.dump(record, stream, indent=2)
print(head, len(paths))
