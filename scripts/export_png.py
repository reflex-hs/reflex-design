#!/usr/bin/env python3
"""Export every SVG to png/<category>/<name>.png (@1x) and <name>@2x.png with headless Chrome.

Usage: python3 scripts/export_png.py [--chrome /path/to/chrome]
Set CHROME=/path/to/chrome if Chrome is not in a standard location.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from iso import ROOT  # noqa: E402

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
]


def find_chrome() -> str:
    env = os.environ.get("CHROME")
    if env:
        return env
    for c in CANDIDATES:
        if Path(c).exists() or shutil.which(c):
            return c
    sys.exit("Chrome / Chromium not found. Set CHROME=/path/to/chrome.")


def chrome(src: Path, out: Path, w: int, h: int, scale: int = 1, transparent: bool = True) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    args = [find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
            f"--force-device-scale-factor={scale}", f"--window-size={w},{h}", f"--screenshot={out}"]
    if transparent:
        args.append("--default-background-color=00000000")
    subprocess.run(args + [f"file://{src}"], check=True, capture_output=True)


def main() -> None:
    svgs = sorted((ROOT / "svg").glob("*/*.svg"))
    tmp = Path(tempfile.mkdtemp())
    for svg in svgs:
        m = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg.read_text())
        w, h = int(m.group(1)), int(m.group(2))
        page = tmp / f"{svg.parent.name}-{svg.stem}.html"
        page.write_text(f'<!doctype html><html><body style="margin:0;background:transparent">'
                        f'<img src="{svg}" width="{w}" height="{h}" style="display:block"></body></html>')
        base = ROOT / "png" / svg.parent.name / svg.stem
        chrome(page, base.with_suffix(".png"), w, h, 1)
        chrome(page, base.parent / f"{svg.stem}@2x.png", w, h, 2)
        print(base.relative_to(ROOT))


if __name__ == "__main__":
    main()
