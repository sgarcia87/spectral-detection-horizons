"""Integrity checker; optional exact finite rank replay. No RH certificate."""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def manifest_entries(data):
    for line in data.decode('utf-8').splitlines():
        if line.strip():
            value, name = line.split(maxsplit=1)
            name = name.lstrip('*').strip()
            assert len(value) == 64, line
            yield value, name

def safe_relative(name):
    p = PurePosixPath(name)
    assert not p.is_absolute() and '..' not in p.parts, name
    return p

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay-rank', action='store_true')
    args = parser.parse_args()
    snapshot_count = 0
    for expected, name in manifest_entries((ROOT/'SHA256SUMS').read_bytes()):
        file = ROOT / safe_relative(name)
        assert digest(file.read_bytes()) == expected, name
        snapshot_count += 1
    archive_count = 0
    internal_count = 0
    for archive in sorted((ROOT/'archive').rglob('*.zip')):
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None, archive
            manifests = [n for n in z.namelist() if PurePosixPath(n).name == 'SHA256SUMS']
            assert manifests, archive
            for mf in manifests:
                base = PurePosixPath(mf).parent
                for expected, name in manifest_entries(z.read(mf)):
                    member = str(base / safe_relative(name))
                    assert digest(z.read(member)) == expected, (archive.name, member)
                    internal_count += 1
        archive_count += 1
    print(f'Snapshot: {snapshot_count} hashes OK')
    print(f'Original archives: {archive_count}; direct manifest entries: {internal_count} OK')
    if args.replay_rank:
        with tempfile.TemporaryDirectory() as tmp:
            exact = Path(tmp)/'exact.py'
            with zipfile.ZipFile(ROOT/'archive/pilots/AIv1_Riemann_horizonte_radial.zip') as z:
                exact.write_bytes(z.read('exact.py'))
            subprocess.run([sys.executable, '-I', str(exact)], cwd=tmp, check=True)
    print('Integrity and requested finite checks complete (not a proof of RH).')

if __name__ == '__main__':
    main()
