import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'website'
OUT = WEB / 'dist'


def main():
    freeze = json.loads((ROOT / 'results/freeze.json').read_text())
    for row in freeze['files']:
        assert hashlib.sha256((ROOT / row['path']).read_bytes()).hexdigest() == row['sha256']
    validation = json.loads((ROOT / 'results/validation.json').read_text())
    assert validation['status'] == 'passed' and validation['cases'] == 384
    assert validation['cases_sha256'] == hashlib.sha256((ROOT / 'results/cases.jsonl').read_bytes()).hexdigest()
    assert validation['freeze_sha256'] == hashlib.sha256((ROOT / 'results/freeze.json').read_bytes()).hexdigest()
    cases = [json.loads(line) for line in (ROOT / 'results/cases.jsonl').read_text().splitlines()]
    assert len(cases) == 384 and all('error' not in row for row in cases)
    OUT.mkdir(exist_ok=True)
    shutil.copytree(WEB / 'fonts', OUT / 'fonts', dirs_exist_ok=True)
    data = {'schema': 'flight-recorder-app-v1', 'cases': cases, 'validation': validation, 'execution': json.loads((ROOT / 'results/execution.json').read_text()), 'input_commit': freeze['input_commit']}
    (OUT / 'data.json').write_text(json.dumps(data, separators=(',', ':')) + '\n')
    page = (WEB / 'template.html').read_text().replace('@@CSS@@', (WEB / 'style.css').read_text()).replace('@@EDITOR@@', (WEB / 'editor.html').read_text())
    assert '@@' not in page
    (OUT / 'index.html').write_text(page)
    for name in ['app.js', 'icon.svg']:
        shutil.copyfile(WEB / name, OUT / name)
    for name in ['FINDINGS.md', 'PROTOCOL.md', 'QUALITY.md', 'THIRD_PARTY_NOTICES.md']:
        if (ROOT / name).exists():
            shutil.copyfile(ROOT / name, OUT / name)
    missing = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Flight Recorder — record not found</title><style id="ui-page-styles">' + (WEB / 'style.css').read_text() + '</style></head><body><main id="ui-content" class="wrap scope"><p class="byline">Flight Recorder</p><h1>This record is outside the saved census</h1><p>All 384 execution records are available in the inspector.</p><a class="primary" href="/flight-recorder/">Open the execution inspector</a></main>' + (WEB / 'editor.html').read_text() + '</body></html>'
    (OUT / '404.html').write_text(missing)
    print('Built', len(cases), 'source-checked saved cases;', (OUT / 'data.json').stat().st_size, 'data bytes')


if __name__ == '__main__':
    main()
