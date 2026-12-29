"""Prepare all release assets with independently pinned hashes. No upstream fallback in the app."""
import concurrent.futures
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
manifest = json.loads((ROOT / 'manifest.json').read_text())
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
assets = manifest['assets']
assert len(assets) == len({a['name'] for a in assets})
hf = manifest['upstream']['models']
prefix = f"https://huggingface.co/{hf['repo']}/resolve/{hf['revision']}/models/"
def verified_asset(a):
    name = a['name']
    assert re.fullmatch(r'[a-z0-9_.-]+', name)
    assert re.fullmatch(r'[0-9a-f]{64}',a['sha256'])
    assert 0 < a['sizeBytes'] < 2*(1024**3)
    target = OUT / name
    if a['kind'] == 'source':
        shutil.copyfile(ROOT / name, target)
    else:
        assert a['upstreamUrl'] == prefix + name
        subprocess.run(['curl','--fail','--location','--silent','--show-error',
                        '--retry','5','--retry-all-errors','--connect-timeout','30',
                        '--max-time','600','--output',str(target),a['upstreamUrl']],check=True)
    with target.open('rb') as src:
        digest=hashlib.file_digest(src,'sha256').hexdigest()
    if target.stat().st_size != a['sizeBytes'] or digest != a['sha256']:
        target.unlink(missing_ok=True)
        raise ValueError(f'Integrity check failed: {name}')
    print('Verified', name, digest, flush=True)

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    list(pool.map(verified_asset, assets))
(OUT/'SHA256SUMS').write_text(''.join(f"{a['sha256']}  {a['name']}\n" for a in assets))
for name in ('manifest.json','MODELS-LICENSE','MODELS-README.md','source-files.json'):
    shutil.copyfile(ROOT/name,OUT/name)
