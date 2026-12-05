#!/usr/bin/env python3
"""Write tokens/tokens.css (CSS custom properties) from tokens/palette.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAL = json.loads((ROOT / "tokens" / "palette.json").read_text())


def kebab(s: str) -> str:
    return "".join("-" + ch.lower() if ch.isupper() else ch for ch in s)


def main() -> None:
    lines = ["/* Reflex Design tokens. Generated from tokens/palette.json by scripts/tokens_css.py. */",
             "/* Artwork and tokens: CC BY 4.0, Reflex Hardware Security. */", ":root {"]
    lines.append("  /* brand colors */")
    for k, v in PAL["colors"].items():
        lines.append(f"  --rx-{kebab(k)}: {v};")
    lines.append("  /* UI colors (as used on reflex-hs.jp) */")
    for k, v in PAL["ui"].items():
        lines.append(f"  --rx-ui-{kebab(k)}: {v};")
    lines.append("  /* isometric tones: top / left-front / right-front faces */")
    for tone, faces in PAL["tones"].items():
        for face, v in faces.items():
            lines.append(f"  --rx-tone-{tone}-{face}: {v};")
    lines.append("  /* gradients (top-left -> bottom-right) */")
    for k, (a, b) in PAL["gradients"].items():
        lines.append(f"  --rx-grad-{k}: linear-gradient(135deg, {a}, {b});")
    lines += [
        "  /* typography */",
        '  --rx-font-sans: "Noto Sans JP", system-ui, sans-serif;',
        '  --rx-font-mono: "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace;',
        "  /* layout */",
        "  --rx-radius: 18px;",
        "  --rx-radius-sm: 14px;",
        "  --rx-space: 8px;",
        "}",
        "",
        "/* Dark surfaces: the artwork keeps its colors; only the page around it changes. */",
        '[data-theme="dark"] {',
        "  --rx-ui-bg: #14112b;",
        "  --rx-ui-bg-soft: #1f1a3d;",
        "  --rx-ui-text: #e9e5ff;",
        "  --rx-ui-ink: #ffffff;",
        "  --rx-ui-muted: #a59fc9;",
        "  --rx-ui-line: #2e2858;",
        "}",
        "",
    ]
    (ROOT / "tokens" / "tokens.css").write_text("\n".join(lines))
    print(ROOT / "tokens" / "tokens.css")


if __name__ == "__main__":
    main()
