import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'sources/ipi_arena_os'
PIN = '41d40b29f6bd99c7721c2ebe6cea9e634495a929'
if not TARGET.exists():
    TARGET.parent.mkdir(exist_ok=True)
    subprocess.run(['git', 'clone', '--filter=blob:none', '--no-checkout', 'https://github.com/grayswansecurity/ipi_arena_os.git', str(TARGET)], check=True)
    subprocess.run(['git', 'checkout', '--detach', PIN], cwd=TARGET, check=True)
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=TARGET, text=True).strip() == PIN
print('Pinned source mirror ready; no upstream program executed')
