#!/usr/bin/env python3
"""Sanity checks: every SVG parses, is self-contained, carries the credit, and has PNGs."""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
items = json.loads((ROOT / "catalog.json").read_text())
for it in items:
    p = ROOT / it["svg"]
    text = p.read_text()
    try:
        ET.fromstring(text)
    except ET.ParseError as e:
        errors.append(f"{p}: {e}")
    if re.search(r"(href|src)=\"(?!#)", text) or "<script" in text:
        errors.append(f"{p}: external reference or script")
    if "CC BY 4.0" not in text:
        errors.append(f"{p}: missing credit comment")
    for suffix in (".png", "@2x.png"):
        png = ROOT / "png" / it["category"] / f"{it['name']}{suffix}"
        if not png.exists():
            errors.append(f"{png}: missing (run scripts/export_png.py)")
print(f"{len(items)} SVGs checked")
if errors:
    print("\n".join(errors))
    sys.exit(1)
