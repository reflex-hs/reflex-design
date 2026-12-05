#!/usr/bin/env python3
"""Render one contact sheet per category (docs/contact-<category>.png) with headless Chrome.

Usage: python3 scripts/contact_sheet.py [category ...] [--dark]
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_png import chrome  # noqa: E402
from iso import ROOT  # noqa: E402

COLS = 4


def sheet(cat: str, items: list[dict], dark: bool) -> Path:
    bg, card, fg = ("#14112b", "#1f1a3d", "#cfc6ff") if dark else ("#f7f5ff", "#ffffff", "#4b3fa8")
    scenes = cat == "scenes"
    cols = 1 if scenes else COLS
    cells = "".join(
        f'<figure><img src="{ROOT / i["svg"]}"><figcaption>{i["name"]}</figcaption></figure>' for i in items)
    label = items[0]["categoryLabel"]
    html = f'''<!doctype html><html><body style="margin:0;background:{bg};font:13px ui-monospace,Menlo,monospace;color:{fg}">
<div style="padding:24px 24px 4px"><b style="font-size:16px">Reflex Design &middot; {label}</b>
<span style="opacity:.7;margin-left:10px">{len(items)} pieces &middot; CC BY 4.0 &middot; Reflex Hardware Security</span></div>
<div style="display:grid;grid-template-columns:repeat({cols},{'760px' if scenes else '232px'});gap:12px;padding:12px 24px 24px">{cells}</div>
<style>figure{{margin:0;background:{card};border-radius:14px;padding:8px 16px 8px;text-align:center}}
img{{display:block;margin:0 auto}}figcaption{{margin-top:2px}}</style></body></html>'''
    rows = (len(items) + cols - 1) // cols
    height = 70 + rows * ((270 if scenes else 222)) + 20
    width = 24 * 2 + cols * (760 if scenes else 232) + (cols - 1) * 12
    suffix = "-dark" if dark else ""
    out = ROOT / "docs" / f"contact-{cat}{suffix}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as h:
        h.write(html)
    chrome(Path(h.name), out, width, height, scale=2, transparent=False)
    return out


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dark = "--dark" in sys.argv
    items = json.loads((ROOT / "catalog.json").read_text())
    cats = args or list(dict.fromkeys(i["category"] for i in items))
    for cat in cats:
        print(sheet(cat, [i for i in items if i["category"] == cat], dark))


if __name__ == "__main__":
    main()
