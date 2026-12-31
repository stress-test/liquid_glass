"""Build an installable Liquid glass module. Run with Python 3.10+."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src'


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def verify_archive(path, files):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        ensure(names[:1] == ['manifest.json'], 'Expected root manifest.json as the first entry')
        ensure(len(names) == len(set(names)), 'Duplicate ZIP entry')
        ensure(set(names) == files.keys(), 'Unexpected or missing module files')
        ensure(z.testzip() is None, 'ZIP CRC failure')
        for name in names:
            ensure(z.read(name) == files[name], f'ZIP content differs: {name}')


def compile_module():
    paths = [SRC/'manifest.json', *sorted((SRC/'shaders').glob('*.agsl')),
             *sorted((SRC/'images').glob('*.png'))]
    ensure(all(p.is_file() and not p.is_symlink() and SRC.resolve() in p.resolve().parents
               for p in paths), 'Unexpected module path')
    files = {p.relative_to(SRC).as_posix(): p.read_bytes() for p in paths}
    raw = files['manifest.json'].decode()
    m = json.loads(raw)
    ensure(m['id'] == 'liquid_glass' and m['name'] == 'Liquid glass', 'Module identity changed')
    ensure(re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', m['version']), 'Use x.y.z')
    ensure(len(files['manifest.json']) <= 256*1024 and len(files) < 200, 'Check module limits')
    required = set(re.findall(r'"((?:shaders|images|fonts)/[^"]+)"', raw))
    ensure(required <= files.keys(), f'Missing files: {required - files.keys()}')
    settings = {s['key'] for s in m['settings']}
    ensure(len(settings) == len(m['settings']), 'Duplicate setting')
    ensure(set(re.findall(r'\$(\w+)', raw)) <= settings, 'Undefined setting')
    ensure(m['player']['open'] == 'morph' and m['bar']['drag'] and m['glass']['tabs'],
           'Check drag, tabs and morph')
    ensure(m['theme']['colors']['background'] == '#000000', 'Check pure black background')
    ensure(m['glass']['uniforms']['sheetBend'] == '$sheetBend', 'Broken Android binding')
    pages = {p['id'] for p in m['pages']}
    ensure(len(pages) == len(m['pages']) and m['player']['editor'] in pages, 'Invalid page')
    def check_refs(item):
        if isinstance(item, dict):
            if 'page' in item:
                ensure(item['page'] in pages, f"Missing page {item['page']}")
            for value in item.values():
                check_refs(value)
        elif isinstance(item, list):
            for child in item:
                check_refs(child)
    check_refs(m)
    for name, data in files.items():
        if name.endswith('.agsl'):
            ensure(len(data) <= 65536 and len(re.findall(rb'\.\s*eval\s*\(', data)) <= 32,
                   f'Shader limit exceeded in {name}')
        elif name.endswith('.png'):
            ensure(data.startswith(b'\x89PNG\r\n\x1a\n'), f'Invalid PNG: {name}')
    out = ROOT/'dist'/f"Liquid-glass-{m['version']}.mochyymodule.zip"
    out.parent.mkdir(exist_ok=True)
    tmp = out.with_suffix('.tmp')
    with zipfile.ZipFile(tmp, 'w') as z:
        for name, data in files.items():
            entry = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    verify_archive(tmp, files)
    tmp.replace(out)
    print(out.relative_to(ROOT), len(files), 'files')
    print('SHA256', hashlib.sha256(out.read_bytes()).hexdigest())
    return out


if __name__ == '__main__':
    compile_module()
