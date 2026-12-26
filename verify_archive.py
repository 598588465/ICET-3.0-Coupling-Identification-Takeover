"""Check the downloaded files against the two SHA-256 manifests before replotting."""
import hashlib
import json
from pathlib import Path


def verify():
    root = Path(__file__).resolve().parent
    for base, file in [('simulation', 'results/manifest_sha256.json'), ('English', 'manifest.json')]:
        folder = root / base
        entries = json.loads((folder / file).read_text(encoding='utf8'))['files']
        if len(entries) != 6:
            raise ValueError(f'Unexpected entry count in {file}')
        for name, details in entries.items():
            data = (folder / name).read_bytes()
            if len(data) != details['bytes'] or hashlib.sha256(data).hexdigest() != details['sha256']:
                raise ValueError(f'Checksum mismatch in {base}/{name}')
        print(f'{base} verified ({len(entries)} files)')


if __name__ == '__main__':
    verify()
