"""Shared isometric canvas and drawing primitives for Reflex Design.

Every illustration is drawn on the same 2:1 isometric grid
(x runs right-down, y runs left-down, z runs up) with the palette in
tokens/palette.json. Only three faces of a box are ever visible: the top,
the left-front face (normal +y) and the right-front face (normal +x).

Artwork: CC BY 4.0, Reflex Hardware Security. Code: MIT. See LICENSE / LICENSE-CODE.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAL = json.loads((ROOT / "tokens" / "palette.json").read_text())
C = PAL["colors"]
T = PAL["tones"]
G = PAL["gradients"]
WIRES = PAL["wires"]
MONO = "JetBrains Mono,ui-monospace,Menlo,Consolas,monospace"
CREDIT = "Reflex Design (https://github.com/reflex-hs/reflex-design) by Reflex Hardware Security, CC BY 4.0"


def f(n: float) -> str:
    s = f"{n:.1f}"
    if s == "-0.0":
        s = "0.0"
    return s[:-2] if s.endswith(".0") else s


def _attrs(a: dict) -> str:
    return "".join(f' {k.replace("_", "-")}="{v}"' for k, v in a.items() if v is not None)


def _lin(name, a, b, x2="1", y2="1"):
    return (f'<linearGradient id="rx-{name}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')


GRADS = {k: _lin(k, *v) for k, v in G.items()}


class Canvas:
    def __init__(self, w: int, h: int, ox: float, oy: float, title: str):
        self.w, self.h, self.ox, self.oy, self.title = w, h, ox, oy, title
        self.els: list[str] = []
        self.defs: set[str] = set()
        self.tone_map: dict[str, str] = {}
        self.grad_map: dict[str, str] = {}

    def at(self, ox: float, oy: float) -> None:
        self.ox, self.oy = ox, oy

    def mark(self) -> int:
        return len(self.els)

    def wrap(self, start: int, transform: str) -> None:
        """Group everything drawn since `start` under one transform."""
        self.els[start:] = [f'<g transform="{transform}">' + "".join(self.els[start:]) + "</g>"]

    # projection -------------------------------------------------------
    def P(self, x: float, y: float, z: float = 0) -> tuple[float, float]:
        return self.ox + (x - y), self.oy + (x + y) / 2 - z

    def pt(self, x: float, y: float, z: float = 0) -> str:
        X, Y = self.P(x, y, z)
        return f"{f(X)} {f(Y)}"

    def poly(self, pts, **attrs) -> None:
        d = "M" + " L".join(self.pt(*p) for p in pts) + "Z"
        self.path(d, **attrs)

    def line3(self, pts, **attrs) -> None:
        d = "M" + " L".join(self.pt(*p) for p in pts)
        attrs.setdefault("fill", "none")
        self.path(d, **attrs)

    def path(self, d: str, **attrs) -> None:
        self.els.append(f'<path d="{d}"{_attrs(attrs)}/>')

    def raw(self, s: str) -> None:
        self.els.append(s)

    def tone(self, name: str) -> dict:
        return T[self.tone_map.get(name, name)]

    def grad(self, name: str) -> str:
        name = self.grad_map.get(name, name)
        self.defs.add(name)
        return f"url(#rx-{name})"

    # face transforms (local u right, v down) ----------------------------
    def top_matrix(self, x, y, z) -> str:
        """u -> +x, v -> +y on the plane z."""
        X, Y = self.P(x, y, z)
        return f"matrix(1 .5 -1 .5 {f(X)} {f(Y)})"

    def left_matrix(self, x, y, z) -> str:
        """Face with normal +y (left-front). u -> +x, v -> down."""
        X, Y = self.P(x, y, z)
        return f"matrix(1 .5 0 1 {f(X)} {f(Y)})"

    def right_matrix(self, x, y, z) -> str:
        """Face with normal +x (right-front). u -> -y, v -> down."""
        X, Y = self.P(x, y, z)
        return f"matrix(1 -.5 0 1 {f(X)} {f(Y)})"

    def on(self, matrix: str, inner: str) -> None:
        self.raw(f'<g transform="{matrix}">{inner}</g>')

    # primitives -------------------------------------------------------
    def box(self, x, y, z, w, d, h, tone="lav", top=None, soft=True, edge=True):
        t = self.tone(tone)
        top_fill = top or t["top"]
        sw = 1.6 if soft else None
        lj = "round" if soft else None
        self.poly([(x + w, y, z + h), (x + w, y + d, z + h), (x + w, y + d, z), (x + w, y, z)],
                  fill=t["right"], stroke=t["right"] if soft else None, stroke_width=sw, stroke_linejoin=lj)
        self.poly([(x, y + d, z + h), (x + w, y + d, z + h), (x + w, y + d, z), (x, y + d, z)],
                  fill=t["left"], stroke=t["left"] if soft else None, stroke_width=sw, stroke_linejoin=lj)
        self.poly([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)],
                  fill=top_fill, stroke=C["white"] if edge else (t["top"] if soft else None),
                  stroke_opacity=".85" if edge else None, stroke_width=sw, stroke_linejoin=lj)

    def inset_top(self, x, y, z, w, d, fill, stroke=None, sw="1.2", **kw):
        self.poly([(x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z)], fill=fill,
                  stroke=stroke, stroke_width=sw if stroke else None, stroke_linejoin="round", **kw)

    def ellipse_top(self, x, y, z, r, **attrs):
        X, Y = self.P(x, y, z)
        self.els.append(f'<ellipse cx="{f(X)}" cy="{f(Y)}" rx="{f(r * math.sqrt(2))}" '
                        f'ry="{f(r * math.sqrt(2) / 2)}"{_attrs(attrs)}/>')

    def dot(self, x, y, z, r, fill):
        """A round LED / screw head that always reads as a circle (a little 'eye')."""
        X, Y = self.P(x, y, z)
        self.els.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(r)}" fill="{fill}"/>')

    def glow(self, x, y, z, r, color):
        X, Y = self.P(x, y, z)
        self.els.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(r * 2.4)}" fill="{color}" opacity=".18"/>')
        self.els.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{f(r)}" fill="{color}"/>')

    def cyl(self, x, y, z, r, h, tone="lav", top=None, edge=True):
        """Upright cylinder (axis = z)."""
        t = self.tone(tone)
        X, Y = self.P(x, y, z)
        rx, ry = r * math.sqrt(2), r * math.sqrt(2) / 2
        self.path(f"M{f(X - rx)} {f(Y - h)} V{f(Y)} A{f(rx)} {f(ry)} 0 0 0 {f(X + rx)} {f(Y)} V{f(Y - h)}Z",
                  fill=t["left"])
        self.path(f"M{f(X)} {f(Y - h + ry)} V{f(Y + ry)} A{f(rx)} {f(ry)} 0 0 0 {f(X + rx)} {f(Y)} V{f(Y - h)}"
                  f" A{f(rx)} {f(ry)} 0 0 1 {f(X)} {f(Y - h + ry)}Z", fill=t["right"])
        self.ellipse_top(x, y, z + h, r, fill=top or t["top"],
                         stroke=C["white"] if edge else None, stroke_opacity=".85" if edge else None)

    def rod(self, p0, p1, width, tone="lav", cap="round"):
        """A round bar between two 3D points, drawn as a shaded stroke."""
        t = self.tone(tone)
        a, b = self.P(*p0), self.P(*p1)
        d = f"M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])}"
        self.path(d, stroke=t["right"], stroke_width=f(width), stroke_linecap=cap, fill="none")
        self.raw(f'<path d="{d}" transform="translate(0 {f(-width * .18)})" stroke="{t["left"]}" '
                 f'stroke-width="{f(width * .62)}" stroke-linecap="{cap}" fill="none"/>')
        self.raw(f'<path d="{d}" transform="translate(0 {f(-width * .3)})" stroke="{t["top"]}" '
                 f'stroke-width="{f(width * .22)}" stroke-linecap="{cap}" fill="none" opacity=".9"/>')

    def plate(self, shape: str, x0, y0, z0, th, face, side, axis="y", stroke=C["white"], step=1.0):
        """Extrude a 2D path `shape` (local u right, v down) into a slab.

        axis="y": the face sits on the plane y=y0 and looks left-front (+y).
        axis="x": the face sits on the plane x=x0 and looks right-front (+x).
        axis="z": the face sits on the plane z=z0 and looks up; thickness goes down.
        """
        n = max(1, int(round(th / step)))
        for k in range(n, 0, -1):
            o = th * k / n
            if axis == "y":
                m = self.left_matrix(x0, y0 - o, z0)
            elif axis == "x":
                m = self.right_matrix(x0 - o, y0, z0)
            else:
                m = self.top_matrix(x0, y0, z0 - o)
            self.raw(f'<path transform="{m}" d="{shape}" fill="{side}" stroke="{side}" stroke-width="1.4" stroke-linejoin="round"/>')
        m = self.face(x0, y0, z0, axis)
        self.raw(f'<path transform="{m}" d="{shape}" fill="{face}"'
                 + (f' stroke="{stroke}" stroke-opacity=".7" stroke-width="1.4" stroke-linejoin="round"' if stroke else "")
                 + "/>")
        return m

    def face(self, x0, y0, z0, axis):
        return {"y": self.left_matrix, "x": self.right_matrix, "z": self.top_matrix}[axis](x0, y0, z0)

    def shadow(self, cx=None, cy=None, rx=74, ry=13):
        cx = self.w / 2 if cx is None else cx
        cy = self.h - 18 if cy is None else cy
        self.els.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" '
                        f'fill="{C["primary"]}" opacity=".09"/>')

    def wire(self, d: str, color=None, width=3.2, **kw):
        self.path(d, fill="none", stroke=color or C["red"], stroke_width=f(width),
                  stroke_linecap="round", stroke_linejoin="round", **kw)

    def text(self, matrix, x, y, s, size=9, fill=None, anchor=None, weight=700, family=MONO):
        self.raw(f'<text transform="{matrix}" x="{f(x)}" y="{f(y)}"'
                 + (f' text-anchor="{anchor}"' if anchor else "")
                 + f' font-family="{family}" font-size="{f(size)}" font-weight="{weight}" fill="{fill or C["white"]}">{s}</text>')

    # output -----------------------------------------------------------
    def svg(self) -> str:
        defs = "".join(GRADS[n] for n in sorted(self.defs))
        body = "\n  ".join(self.els)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-label="{self.title}">\n'
                f"  <title>{self.title}</title>\n"
                f"  <!-- {CREDIT} -->\n"
                + (f"  <defs>{defs}</defs>\n" if defs else "")
                + f"  {body}\n</svg>\n")


def lpath(pts) -> str:
    """Local 2D polyline -> path data."""
    return "M" + " L".join(f"{f(a)} {f(b)}" for a, b in pts)


def rrect(w, h, r, x=0, y=0) -> str:
    """Rounded rectangle path in local 2D coordinates."""
    return (f"M{f(x + r)} {f(y)} H{f(x + w - r)} A{f(r)} {f(r)} 0 0 1 {f(x + w)} {f(y + r)} V{f(y + h - r)} "
            f"A{f(r)} {f(r)} 0 0 1 {f(x + w - r)} {f(y + h)} H{f(x + r)} A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y + h - r)} "
            f"V{f(y + r)} A{f(r)} {f(r)} 0 0 1 {f(x + r)} {f(y)}Z")


def circle(cx, cy, r) -> str:
    return f"M{f(cx - r)} {f(cy)} A{f(r)} {f(r)} 0 1 0 {f(cx + r)} {f(cy)} A{f(r)} {f(r)} 0 1 0 {f(cx - r)} {f(cy)}Z"
