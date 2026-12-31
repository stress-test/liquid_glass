"""Build and test the module. Only --release copies a new version to releases/."""
import argparse
import hashlib
import json
import subprocess
import sys
import zipfile

from build import ROOT, compile_module, ensure, verify_archive

RELEASES = ROOT / 'releases'
BASELINE = RELEASES / 'Liquid-glass-2.8.0.mochyymodule.zip'
BASE_SHA256 = 'e82e0ba7ef6c143101923818f543212fe547c9115933d4de0045a2195f9f796b'


def version(path):
    with zipfile.ZipFile(path) as z:
        return tuple(map(int, json.loads(z.read('manifest.json'))['version'].split('.')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--baseline', action='store_true', help='Compare every entry to 2.8.0')
    modes.add_argument('--release', action='store_true', help='Save a new, higher version after tests')
    args = parser.parse_args()
    ensure(__debug__, 'Run without -O so the shader assertions are active')
    ensure(hashlib.sha256(BASELINE.read_bytes()).hexdigest() == BASE_SHA256, 'Original 2.8.0 ZIP changed')
    archive = compile_module()
    data = archive.read_bytes()
    if args.baseline:
        with zipfile.ZipFile(archive) as z:
            verify_archive(BASELINE, {name: z.read(name) for name in z.namelist()})
        print('2.8.0 payload matches the original ZIP')
    if args.release:
        latest = max(version(p) for p in RELEASES.glob('Liquid-glass-*.mochyymodule.zip'))
        ensure(version(archive) > latest, 'Bump the integrated manifest version before release')
    sys.stdout.flush()
    failed = []
    for test in ('render', 'motion', 'gles', 'test_frames'):
        result = subprocess.run([sys.executable, '-B', f'tests/{test}.py'], cwd=ROOT)
        if result.returncode:
            failed.append(test)
    ensure(not failed, 'Failed checks: ' + ', '.join(failed))
    ensure(archive.read_bytes() == data, 'ZIP changed during tests')
    if args.release:
        target = RELEASES / archive.name
        with target.open('xb') as out:
            out.write(data)
        print('Saved', target.relative_to(ROOT))


if __name__ == '__main__':
    main()
