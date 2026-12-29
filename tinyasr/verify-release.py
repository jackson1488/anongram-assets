"""Fail unless every published asset metadata size and (when available) digest match."""
import json
import pathlib
import sys
actual = {asset['name']: asset for asset in json.loads(pathlib.Path(sys.argv[1]).read_text())['assets']}
manifest = json.loads(pathlib.Path(__file__).with_name('manifest.json').read_text())
expected = manifest['assets']
for asset in expected:
    received=actual[asset['name']]
    if received['size'] != asset['sizeBytes']:
        raise ValueError(f"Wrong size for {asset['name']}")
    if received.get('digest') and received['digest'] != 'sha256:'+asset['sha256']:
        raise ValueError(f"Wrong digest for {asset['name']}")
for name in ('SHA256SUMS','manifest.json','MODELS-LICENSE','MODELS-README.md','source-files.json'):
    assert name in actual and actual[name]['size']>0
print(f"Verified metadata for {len(expected)} pinned assets and 5 provenance files.")
