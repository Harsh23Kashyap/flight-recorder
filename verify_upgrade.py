"""Verify unchanged originals and complete saved execution projection."""
import json
from build_upgrade import ROOT,OUT,digest,originals
s=originals();freeze=json.loads((ROOT/'results/freeze.json').read_text())
for row in freeze['files']:assert digest(ROOT/row['path'])==row['sha256'],row['path']
manifest=json.loads((OUT/'release-manifest.json').read_text());assert set(manifest)|{'release-manifest.json'}=={str(p.relative_to(OUT))for p in OUT.rglob('*')if p.is_file()}
for n,h in manifest.items():assert digest(OUT/n)==h,n
source=[json.loads(line)for line in (ROOT/'results/cases.jsonl').read_text().splitlines()];d=json.loads((OUT/'review-index.json').read_text());assert source==d['cases'];assert digest(OUT/'review-index.json')==digest(OUT/'original/data.json');assert len(source)==384
print(json.dumps({'baseline_unchanged':len(s['files']),'scientific_seals':len(freeze['files']),'runtime_files':len(manifest)+1,'exact_cases':384}))
