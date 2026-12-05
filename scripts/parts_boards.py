"""Boards & chips."""

from iso import C, T, Canvas, f, MONO, rrect


def header_pins(c: Canvas, x, y, z, n, pitch=10, along="y"):
    """A row of pin-header pins: dark strip with metal pins."""
    if along == "y":
        c.box(x, y, z, 7, n * pitch, 5, "ink", soft=True, edge=False)
        pts = [(x + 3.5, y + pitch * (i + .5)) for i in range(n)]
    else:
        c.box(x, y, z, n * pitch, 7, 5, "ink", soft=True, edge=False)
        pts = [(x + pitch * (i + .5), y + 3.5) for i in range(n)]
    for px, py in pts:
        X, Y = c.P(px, py, z + 5)
        c.raw(f'<path d="M{f(X)} {f(Y)} v-11" stroke="{C["metal"]}" stroke-width="2.6" stroke-linecap="round"/>')


def soic_legs(c: Canvas, x0, x1, y_edge, z, n, out, tone="metal"):
    """Gull-wing legs along x on the y_edge side, sticking out by `out` (+/-)."""
    pitch = (x1 - x0) / n
    for i in range(n):
        lx = x0 + pitch * (i + .5) - 1.8
        if out > 0:
            c.box(lx, y_edge, z, 3.6, out, 3, tone, soft=False, edge=False)
        else:
            c.box(lx, y_edge + out, z, 3.6, -out, 3, tone, soft=False, edge=False)


def qfp_legs(c: Canvas, s, z, n, side):
    """Legs of a square QFP of half-size s. side in {'back','front'}."""
    pitch = 2 * s / n * 0.82
    start = -s * 0.82
    for i in range(n):
        o = start + pitch * (i + .5) - 1.6
        if side == "back":
            c.box(-s - 5, o, z, 5, 3.2, 2, "metal", soft=False, edge=False)
            c.box(o, -s - 5, z, 3.2, 5, 2, "metal", soft=False, edge=False)
        else:
            c.box(s, o, z, 5, 3.2, 2, "metal", soft=False, edge=False)
            c.box(o, s, z, 3.2, 5, 2, "metal", soft=False, edge=False)


def traces(c: Canvas, paths, z, color=None, opacity=".9", ends=True):
    color = color or C["white"]
    for pts in paths:
        d = "M" + " L".join(c.pt(x, y, z) for x, y in pts)
        c.path(d, fill="none", stroke=color, stroke_width="2", stroke_opacity=opacity,
               stroke_linecap="round", stroke_linejoin="round")
        if ends:
            c.ellipse_top(*pts[0], z, 2.2, fill=color, fill_opacity=opacity)


def caps(c: Canvas, spots, z, tone="deep"):
    """Tiny SMD parts (capacitors / resistors)."""
    for x, y in spots:
        c.box(x, y, z, 6, 3.6, 2.6, tone, soft=False, edge=False)
        c.box(x, y, z, 1.4, 3.6, 2.8, "metal", soft=False, edge=False)
        c.box(x + 4.6, y, z, 1.4, 3.6, 2.8, "metal", soft=False, edge=False)


def pcb(c: Canvas, uart=True, hacked=False):
    if hacked:
        c.tone_map = {"lav": "night"}
        c.grad_map = {"board": "night"}
    c.box(-56, -40, 0, 112, 80, 6, "lav", top=c.grad("board"))
    z = 6
    tr = [
        [(-40, -26), (-14, -26), (-14, -8)],
        [(-40, 26), (-24, 26), (-24, 6), (-14, 6)],
        [(42, -22), (30, -22), (30, -2), (18, -2)],
        [(34, 30), (34, 6), (18, 6)],
        [(14, 30), (-2, 30), (-2, 18)],
    ]
    traces(c, tr, z, color=C["red"] if hacked else C["white"], opacity=".75" if hacked else ".9")
    for x, y in [(-48, -32), (48, -32), (-48, 32), (48, 32)]:
        c.ellipse_top(x, y, z, 3.4, fill=c.tone("lav")["right"], stroke=C["white"], stroke_width="1.4",
                      stroke_opacity=".5" if hacked else None)
    c.box(-14, -16, z, 32, 32, 6, "ink", top=c.grad("chip"))
    c.ellipse_top(-8, -10, z + 6, 1.8, fill=T["ink"]["left"])
    c.poly([(-6, -8, z + 6.1), (10, -8, z + 6.1), (10, 8, z + 6.1), (-6, 8, z + 6.1)],
           fill="none", stroke=C["red"] if hacked else C["violet"], stroke_width="1.4", stroke_opacity=".9")
    c.box(-40, -6, z, 16, 10, 4, "ink", top=c.grad("chip"))
    if hacked:
        c.box(28, 14, z, 5, 5, 3, "red", soft=False, edge=False)
        c.glow(30.5, 16.5, z + 3, 2.2, C["red"])
    else:
        c.box(28, 14, z, 5, 5, 3, "green", soft=False, edge=False)
    if uart:
        header_pins(c, 44, -20, z, 4)
    if hacked:
        # broken-open state: a red alert bubble and glitch marks
        X, Y = c.P(2, 0, z + 6)
        bx, by = X + 2, Y - 64
        c.raw(f'<circle cx="{f(bx)}" cy="{f(by)}" r="15" fill="{C["red"]}"/>')
        c.raw(f'<path d="M{f(bx - 6)} {f(by + 12)} l-4 9 l11 -6z" fill="{C["red"]}"/>')
        c.raw(f'<path d="M{f(bx)} {f(by - 8)} v9" stroke="{C["white"]}" stroke-width="4" stroke-linecap="round"/>')
        c.raw(f'<circle cx="{f(bx)}" cy="{f(by + 7)}" r="2.4" fill="{C["white"]}"/>')
        c.tone_map, c.grad_map = {}, {}


def pcb_hacked(c: Canvas):
    pcb(c, hacked=True)


def mcu(c: Canvas):
    s = 26
    c.box(-40, -40, 0, 80, 80, 4, "white", top=c.grad("top"))
    z = 4
    qfp_legs(c, s, z, 6, "back")
    c.box(-s, -s, z, 2 * s, 2 * s, 7, "ink", top=c.grad("chip"))
    qfp_legs(c, s, z, 6, "front")
    zt = z + 7
    c.ellipse_top(-s + 7, -s + 7, zt, 2.6, fill=T["ink"]["left"])
    c.ellipse_top(4, 4, zt, 9, fill="none", stroke=C["violet"], stroke_width="1.6")
    c.ellipse_top(4, 4, zt, 3.4, fill=C["violet"])
    c.box(28, -34, z, 5, 5, 3, "green", soft=False, edge=False)
    c.box(28, -24, z, 5, 5, 3, "red", soft=False, edge=False)


def soc(c: Canvas):
    """Application SoC (BGA) with a metal lid and decoupling caps around it."""
    c.box(-46, -46, 0, 92, 92, 4, "lav", top=c.grad("board"))
    z = 4
    traces(c, [[(-40, -30), (-30, -30)], [(-40, 30), (-24, 30), (-24, 24)], [(30, 40), (30, 24)]], z)
    caps(c, [(-34, -38), (-22, -38), (30, -38), (-38, 18), (34, 6), (34, 16)], z)
    c.box(-24, -24, z, 48, 48, 3, "deep", top=c.grad("deep"))
    c.box(-17, -17, z + 3, 34, 34, 5, "metal")
    c.inset_top(-11, -11, z + 8.1, 22, 22, fill="none", stroke=T["metal"]["right"], sw="1.4")
    c.ellipse_top(-13, -13, z + 8.1, 1.6, fill=T["metal"]["right"])
    c.text(c.top_matrix(-6, -1, z + 8.1), 0, 0, "SoC", size=8, fill=C["primary"])
    c.box(36, 30, z, 5, 5, 3, "green", soft=False, edge=False)


def spi_flash(c: Canvas):
    soic_legs(c, -20, 20, -14, 0, 4, -6)
    c.box(-22, -14, 0, 44, 28, 9, "ink", top=c.grad("chip"))
    c.ellipse_top(-15, -7, 9, 2.4, fill=T["ink"]["left"])
    c.text(c.top_matrix(-6, 2, 9), 0, 0, "25Q128", size=7.5, fill=C["violet"])
    soic_legs(c, -20, 20, 14, 0, 4, 6)
    zc = 42
    for i in range(4):
        lx = -20 + 10 * (i + .5)
        X0, Y0 = c.P(lx, 21, 3)
        X1, Y1 = c.P(lx, 20, zc)
        c.raw(f'<path d="M{f(X0)} {f(Y0)} L{f(X1)} {f(Y1)}" stroke="{C["metal"]}" stroke-width="2" stroke-linecap="round" stroke-dasharray="2 3"/>')
    c.box(-24, -20, zc, 48, 40, 8, "lav", top=c.grad("lav"))
    c.poly([(-16, -10, zc + 8.1), (16, -10, zc + 8.1), (16, 10, zc + 8.1), (-16, 10, zc + 8.1)],
           fill=T["lav"]["left"], stroke=C["white"], stroke_width="1.2")
    X, Y = c.P(0, 0, zc + 8)
    from iso import WIRES
    for i, col in enumerate(WIRES):
        dx = (i - 1.5) * 5
        c.wire(f"M{f(X + dx)} {f(Y - 2)} C{f(X + dx)} {f(Y - 24)} {f(X + 30 + dx)} {f(Y - 34)} {f(X + 48 + dx)} {f(Y - 22 + dx * .4)}", col, 3)


def eeprom(c: Canvas):
    """I2C EEPROM in a DIP-8 package on a little breakout board."""
    c.box(-44, -30, 0, 88, 60, 4, "white", top=c.grad("top"))
    z = 4
    # holes for the DIP legs + a 4-pin header (SDA SCL VCC GND)
    for i in range(4):
        for y in (-13, 13):
            c.ellipse_top(-15 + i * 10, y, z, 2, fill=T["white"]["right"])
    c.box(-24, -10, z + 3, 48, 20, 9, "ink", top=c.grad("chip"))
    # bent legs going down into the board, front row visible
    for i in range(4):
        x = -16.6 + i * 10
        c.box(x, 10, z, 3.2, 3, 7, "metal", soft=False, edge=False)
    # notch + label
    c.ellipse_top(-20, 0, z + 12.1, 3, fill=T["ink"]["left"])
    c.text(c.top_matrix(-12, 4, z + 12.1), 0, 0, "24C02", size=7.5, fill=C["violet"])
    header_pins(c, 32, -20, z, 4)
    c.box(-38, 20, z, 5, 5, 3, "green", soft=False, edge=False)


def emmc(c: Canvas):
    """eMMC (BGA) lifted off the board for a chip-off read: pad grid below."""
    c.box(-46, -40, 0, 92, 80, 5, "lav", top=c.grad("board"))
    z = 5
    c.inset_top(-20, -18, z + .1, 40, 36, fill=T["lav"]["left"], stroke=C["white"], sw="1.2")
    for i in range(5):
        for j in range(4):
            c.ellipse_top(-14 + i * 7, -11 + j * 7.4, z + .2, 1.6, fill=C["metal"])
    caps(c, [(-40, -30), (28, -32), (30, 26)], z)
    zc = 38
    for x, y in [(-18, 16), (18, 16)]:
        X0, Y0 = c.P(x, y, z)
        X1, Y1 = c.P(x, y, zc)
        c.raw(f'<path d="M{f(X0)} {f(Y0)} L{f(X1)} {f(Y1)}" stroke="{C["violet"]}" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="2 3"/>')
    c.box(-18, -16, zc, 36, 32, 5, "ink", top=c.grad("chip"))
    c.ellipse_top(-12, -10, zc + 5.1, 1.8, fill=T["ink"]["left"])
    c.text(c.top_matrix(-8, 4, zc + 5.1), 0, 0, "eMMC", size=8, fill=C["violet"])
    # up arrow: lifted
    X, Y = c.P(26, -26, zc + 6)
    c.raw(f'<path d="M{f(X)} {f(Y + 14)} v-18 m-6 6 l6 -6 l6 6" fill="none" stroke="{C["red"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


def fpga(c: Canvas):
    """FPGA: a large chip with a grid of logic blocks."""
    c.box(-50, -50, 0, 100, 100, 4, "white", top=c.grad("top"))
    z = 4
    traces(c, [[(-44, -36), (-34, -36)], [(-44, 36), (-34, 36)], [(36, 44), (36, 34)], [(-36, 44), (-36, 34)]],
           z, color=T["lav"]["right"])
    c.box(-30, -30, z, 60, 60, 3, "deep", top=c.grad("deep"))
    c.box(-24, -24, z + 3, 48, 48, 5, "ink", top=c.grad("chip"))
    zt = z + 8.1
    for i in range(4):
        for j in range(4):
            col = C["violet"] if (i + j) % 3 else C["green"]
            c.inset_top(-17 + i * 9, -17 + j * 9, zt, 6, 6, fill=col, fill_opacity=".85" if col == C["violet"] else None)
    c.box(38, -44, z, 5, 5, 3, "green", soft=False, edge=False)
    c.box(38, -34, z, 5, 5, 3, "red", soft=False, edge=False)


def secure_element(c: Canvas):
    """TPM / secure element: a small QFN with a shield mark, on a module."""
    c.box(-40, -34, 0, 80, 68, 4, "deep", top=c.grad("deep"))
    z = 4
    traces(c, [[(-34, -24), (-22, -24), (-22, -12)], [(-34, 24), (-22, 24), (-22, 12)], [(30, 26), (20, 26), (20, 14)]], z)
    for i in range(5):
        c.ellipse_top(32, -20 + i * 8, z, 2.2, fill=C["metal"])
    c.box(-18, -18, z, 36, 36, 6, "ink", top=c.grad("chip"))
    zt = z + 6.1
    sh = "M10 0 C14 2 17 2 20 3 V10 C20 16 15 19 10 21 C5 19 0 16 0 10 V3 C3 2 6 2 10 0Z"
    m = c.top_matrix(-13, -13.6, zt) + " scale(1.3)"
    c.raw(f'<path transform="{m}" d="{sh}" fill="{T["lav"]["top"]}"/>')
    c.raw(f'<path transform="{m}" d="M6 10 l3 3 l6 -6" fill="none" stroke="{C["primary"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
    c.ellipse_top(-13, -13, zt, 1.6, fill=T["ink"]["left"])
    c.box(-34, 26, z, 5, 5, 3, "green", soft=False, edge=False)


PARTS = [
    ("pcb", "Circuit board with a UART header", pcb, (0, 6)),
    ("pcb-hacked", "Compromised circuit board (dark / alert variant)", pcb_hacked, (0, 12)),
    ("mcu", "Microcontroller (QFP)", mcu, (0, 4)),
    ("soc", "Application SoC (BGA) with a metal lid", soc, (0, 2)),
    ("spi-flash", "SPI flash chip (SOIC-8) with a test clip", spi_flash, (-8, 26)),
    ("i2c-eeprom", "I2C EEPROM (DIP-8) on a breakout board", eeprom, (0, 4)),
    ("emmc", "eMMC lifted for a chip-off read", emmc, (0, 12)),
    ("fpga", "FPGA with a grid of logic blocks", fpga, (0, 0)),
    ("secure-element", "TPM / secure element", secure_element, (0, 4)),
]
