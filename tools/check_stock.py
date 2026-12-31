"""Rebuild and verify the ZIP for unmodified Mochy in an isolated folder."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from build import ROOT, ensure

QA = ROOT / "releases" / "qa"
BASE = QA / "Liquid-glass-2.8.1-qa.mochyymodule.zip"
BASE_HASH = "382296c212d1934a9735ac3ab8b4a89fa97d8b57537f805ed41145bda7e5fbe2"
RELEASE = QA / "Liquid-glass-2.8.2-stock.mochyymodule.zip"


def prepare(folder):
    ensure(hashlib.sha256(BASE.read_bytes()).hexdigest() == BASE_HASH, "Unexpected 2.8.1 ZIP")
    src = folder / "src"
    with zipfile.ZipFile(BASE) as z:
        z.extractall(src)
    for name in ("cover.agsl", "drag.agsl", "shoulder.agsl"):
        shutil.copyfile(QA / "stock-2.8.2" / name, src / "shaders" / name)

    path = src / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["version"] = "2.8.2"
    manifest["description"] = (
        "Glass follows the player edge on stock Mochy. Android 13+ refracts the visible strip "
        "above the player and the artwork. Use Card for the clearest edge."
    )
    keys = ("sheetBend", "liquidness", "curvature", "splitting", "glints")
    manifest["theme"]["screen"] = {
        "shader": "shaders/drag.agsl",
        "when": "sheetBend",
        "uniforms": {name: "$" + name for name in keys},
    }
    player = manifest["player"]
    shoulder = player["background"][-1]
    for variant in player["variants"]:
        if isinstance(variant.get("background"), dict):
            variant["background"] = [variant["background"], shoulder]
    path.write_bytes((json.dumps(manifest, indent=1, ensure_ascii=False) + "\n").encode())
    for name in (
        "tools/build.py",
        "tests/egl.py",
        "tests/runtime.py",
        "tests/stock_drag.py",
        "tests/gles.py",
        "tests/fragheader",
        "tests/fragfooter",
    ):
        target = folder / name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / name, target)


def main():
    ensure(__debug__ and not sys.flags.optimize, "Tests require assertions")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        prepare(folder)

        def run(script):
            subprocess.run([sys.executable, "-B", script], cwd=folder, check=True)

        run("tools/build.py")
        rebuilt = folder / "dist" / "Liquid-glass-2.8.2.mochyymodule.zip"
        ensure(rebuilt.read_bytes() == RELEASE.read_bytes(), "Stock ZIP differs from rebuild")
        run("tests/gles.py")
        run("tests/stock_drag.py")
        print("Verified", RELEASE.name)


if __name__ == "__main__":
    main()
