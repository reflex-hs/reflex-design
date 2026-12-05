"""Infra & AI."""

import math

from iso import C, T, Canvas, f, rrect


def server(c: Canvas):
    for i in range(3):
        z = i * 30
        c.box(-34, -30, z, 68, 60, 26, "white", top=c.grad("top"))
        X0, Y0 = c.P(-26, 30, z + 15)
        X1, Y1 = c.P(4, 30, z + 15)
        c.raw(f'<path d="M{f(X0)} {f(Y0)} L{f(X1)} {f(Y1)}" stroke="{T["lav"]["right"]}" stroke-width="3.2" stroke-linecap="round"/>')
        for j, col in enumerate([C["green"], C["violet"] if i != 1 else C["red"]]):
            X, Y = c.P(14 + j * 9, 30, z + 13)
            c.raw(f'<circle cx="{f(X)}" cy="{f(Y)}" r="2.5" fill="{col}"/>')
        for j in range(3):
            X0, Y0 = c.P(34, 4, z + 7 + j * 6)
            c.raw(f'<path d="M{f(X0)} {f(Y0)} l20 -10" stroke="{T["lav"]["left"]}" stroke-width="2.2" stroke-linecap="round"/>')


def fan(c: Canvas, x, y, z, r):
    c.ellipse_top(x, y, z, r, fill=T["ink"]["top"], stroke=T["white"]["right"], stroke_width="2")
    m = c.top_matrix(x, y, z)
    blades = "".join(
        f'<path d="M0 0 Q{f(r * .7 * math.cos(a + .6))} {f(r * .7 * math.sin(a + .6))} {f(r * .86 * math.cos(a))} {f(r * .86 * math.sin(a))}" '
        f'fill="none" stroke="{C["violet"]}" stroke-width="3" stroke-linecap="round"/>'
        for a in [k * 2 * math.pi / 5 for k in range(5)])
    c.on(m, blades)
    c.ellipse_top(x, y, z + .1, r * .28, fill=C["violet"])


def gpu_card(c: Canvas):
    """Graphics / compute card (generic, unbranded)."""
    c.box(-66, -26, 0, 4, 52, 26, "metal")
    for z in (8, 16):
        c.raw(f'<rect transform="{c.right_matrix(-62, 18, z + 4)}" width="34" height="3" rx="1.5" fill="{T["metal"]["right"]}"/>')
    c.box(-62, -22, 0, 122, 44, 4, "deep", top=c.grad("deep"))
    for i in range(10):
        X, Y = c.P(-20 + i * 6, 22, 1.5)
        c.raw(f'<path d="M{f(X)} {f(Y)} l3.6 1.8" stroke="{C["metal"]}" stroke-width="2.4"/>')
    c.box(-58, -20, 4, 112, 40, 14, "white", top=c.grad("top"))
    fan(c, -30, 0, 18.1, 15)
    fan(c, 14, 0, 18.1, 15)
    ml = c.left_matrix(-58, 20, 18)
    c.raw(f'<path transform="{ml}" d="M8 7 H104" stroke="{C["violet"]}" stroke-width="3" stroke-linecap="round"/>')
    c.box(40, -18, 18, 10, 8, 4, "ink")


def ai_accelerator(c: Canvas):
    c.box(-50, -50, 0, 100, 100, 4, "white", top=c.grad("top"))
    z = 4
    nodes = [(-40, -36), (-40, 34), (38, 40), (40, -30), (-6, 42), (42, 6)]
    for x, y in nodes:
        sx = max(-30, min(30, x))
        sy = max(-30, min(30, y))
        c.line3([(x, y, z), (sx, sy, z)], stroke=T["lav"]["right"], stroke_width="2", stroke_linecap="round")
        c.ellipse_top(x, y, z, 2.6, fill=C["green"] if (x + y) % 3 else C["violet"])
    c.box(-32, -32, z, 64, 64, 3, "deep", top=c.grad("deep"))
    for (x, y) in [(-28, -26), (-28, 6), (18, -26), (18, 6)]:
        c.box(x, y, z + 3, 10, 20, 7, "ink", top=c.grad("chip"))
        for k in range(1, 3):
            c.line3([(x, y + 20, z + 3 + k * 2.4), (x + 10, y + 20, z + 3 + k * 2.4)], stroke=T["ink"]["right"],
                    stroke_width="1")
    c.box(-14, -20, z + 3, 28, 40, 6, "purple", top=c.grad("purple"))
    c.raw(f'<text transform="{c.top_matrix(-8, 9, z + 9.1)}" font-family="Noto Sans JP,sans-serif" font-weight="500" '
          f'font-size="15" fill="{C["white"]}">AI</text>')


CLOUD = "M20 60 A15 15 0 0 1 18 30 A24 24 0 0 1 62 20 A19 19 0 0 1 96 38 A11 11 0 0 1 94 60 Z"


def cloud_shape(c: Canvas, x0=-50, y0=10, z0=112):
    m = c.plate(CLOUD, x0, y0, z0, 12, c.grad("top"), T["lav"]["right"])
    c.raw(f'<path transform="{m}" d="M44 52 V34 m-6 6 l6 -6 l6 6" fill="none" stroke="{C["primary"]}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
    c.raw(f'<path transform="{m}" d="M62 34 V52 m-6 -6 l6 6 l6 -6" fill="none" stroke="{C["violet"]}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>')
    return m


def cloud(c: Canvas):
    x0, y0, z0 = -50, 10, 112
    # devices below, wired up to the cloud
    pts = [(-40, 34), (-4, 46), (34, 34)]
    for i, (x, y) in enumerate(pts):
        top = c.P(-50 + 26 + i * 26, y0, z0 - 60)
        bot = c.P(x + 6, y + 6, 10)
        c.raw(f'<path d="M{f(top[0])} {f(top[1])} L{f(bot[0])} {f(bot[1])}" stroke="{C["violet"]}" stroke-width="2" '
              f'stroke-dasharray="3 4" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(pts):
        c.box(x, y, 0, 12, 12, 10, ["lav", "deep", "lav"][i], top=c.grad("lav"))
        c.dot(x + 6, y + 12, 6, 1.8, C["green"])
    cloud_shape(c, x0, y0, z0)


PARTS = [
    ("server", "Server rack", server, (0, 34)),
    ("gpu-card", "GPU / compute card", gpu_card, (0, 0)),
    ("ai-accelerator", "AI accelerator chip with HBM stacks", ai_accelerator, (0, 0)),
    ("cloud", "Cloud with connected devices", cloud, (0, 14)),
]
