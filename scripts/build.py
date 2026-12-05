#!/usr/bin/env python3
"""Write every illustration to svg/<category>/<name>.svg and a catalog.json.

Usage: python3 scripts/build.py
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from iso import ROOT, Canvas  # noqa: E402

CATEGORIES = [
    ("boards", "Boards & chips", "parts_boards"),
    ("tools", "Interfaces & tools", "parts_tools"),
    ("devices", "Devices", "parts_devices"),
    ("infra", "Infra & AI", "parts_infra"),
    ("security", "Security concepts", "parts_security"),
]
PART_W, PART_H = 200, 180


def build_part(title, fn, off) -> str:
    c = Canvas(PART_W, PART_H, PART_W / 2 + off[0], 112 + off[1], title)
    c.shadow()
    fn(c)
    return c.svg()


def catalog():
    """Yield (category, label, name, title, svg_text)."""
    for cat, label, mod in CATEGORIES:
        m = importlib.import_module(mod)
        for name, title, fn, off in m.PARTS:
            yield cat, label, name, title, build_part(title, fn, off)
    scenes = importlib.import_module("scenes")
    for name, title, fn in scenes.SCENES:
        yield "scenes", "Scenes", name, title, fn()


def main() -> None:
    out = ROOT / "svg"
    items = []
    for cat, label, name, title, svg in catalog():
        d = out / cat
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.svg").write_text(svg)
        items.append({"category": cat, "categoryLabel": label, "name": name, "title": title,
                      "svg": f"svg/{cat}/{name}.svg"})
    (ROOT / "catalog.json").write_text(json.dumps(items, indent=2) + "\n")
    print(f"{len(items)} illustrations -> {out}")


if __name__ == "__main__":
    main()
