"""Interfaces & tools."""

from iso import C, T, WIRES, Canvas, f, rrect, circle
from parts_boards import header_pins, soic_legs


def cable(c: Canvas, d: str, tone="lav", width=7):
    t = T[tone]
    c.path(d, fill="none", stroke=t["right"], stroke_width=f(width), stroke_linecap="round", stroke_linejoin="round")
    c.raw(f'<path d="{d}" transform="translate(0 -1)" fill="none" stroke="{t["left"]}" stroke-width="{f(width * .5)}" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')


def probe_tip(c: Canvas, x, y, color):
    """A small probe / dupont end hanging down at screen point (x, y)."""
    c.raw(f'<rect x="{f(x - 3)}" y="{f(y - 2)}" width="6" height="10" rx="3" fill="{color}"/>')
    c.raw(f'<path d="M{f(x)} {f(y + 8)} v4" stroke="{C["metal"]}" stroke-width="2" stroke-linecap="round"/>')


def uart_adapter(c: Canvas, wires=True, reverse=False):
    """USB-UART dongle. USB plug at the far (-x) end, pin header at the near (+x) end;
    reverse=True swaps the ends."""
    if reverse:
        header_pins(c, -53, -14, 3, 4, pitch=7)
    else:
        c.box(-62, -8, 4, 18, 16, 8, "metal")
        c.box(-58, -4, 8.5, 8, 8, 0.1, "ink", soft=False, edge=False)
    c.box(-46, -16, 0, 62, 32, 14, "lav", top=c.grad("lav"))
    lx = (-26, 4) if reverse else (-36, -6)
    c.poly([(lx[0], -8, 14.2), (lx[1], -8, 14.2), (lx[1], 8, 14.2), (lx[0], 8, 14.2)],
           fill=T["lav"]["left"], stroke=C["white"], stroke_width="1.2", stroke_linejoin="round")
    ex = -36 if reverse else 4
    c.ellipse_top(ex, -6, 14.2, 2.4, fill=C["green"])
    c.ellipse_top(ex, 4, 14.2, 2.4, fill=C["red"])
    if reverse:
        c.box(16, -8, 4, 18, 16, 8, "metal")
        return
    header_pins(c, 16, -14, 3, 4, pitch=7)
    if wires:
        for i, col in enumerate(WIRES):
            px, py = 19.5, -14 + 7 * (i + .5)
            X, Y = c.P(px, py, 3 + 5 + 9)
            ex2, ey = X + 30 - i * 7, Y + 40 - i * 2
            c.wire(f"M{f(X)} {f(Y)} C{f(X + 20)} {f(Y - 14)} {f(ex2 + 4)} {f(ey - 30)} {f(ex2)} {f(ey)}", col)
            c.raw(f'<rect x="{f(ex2 - 2.6)}" y="{f(ey - 1)}" width="5.2" height="9" rx="1.6" fill="{T["ink"]["top"]}"/>')
            c.raw(f'<circle cx="{f(ex2)}" cy="{f(ey + 9.5)}" r="1.6" fill="{C["metal"]}"/>')


def jtag_debugger(c: Canvas):
    c.box(-38, -24, 0, 76, 50, 18, "lav", top=c.grad("lav"))
    c.poly([(-28, -14, 18.2), (16, -14, 18.2), (16, 14, 18.2), (-28, 14, 18.2)],
           fill=c.grad("deep"), stroke=C["white"], stroke_width="1.2", stroke_linejoin="round")
    c.text(c.top_matrix(-24, 4, 18.3), 0, 0, "JTAG", size=10)
    c.ellipse_top(26, -8, 18.2, 2.6, fill=C["green"])
    c.ellipse_top(26, 4, 18.2, 2.6, fill=C["red"])
    c.raw(f'<rect transform="{c.right_matrix(38, 6, 12)}" width="12" height="6" rx="1.5" fill="{T["ink"]["left"]}"/>')
    X0, Y0 = c.P(-12, 26, 9)
    X1, Y1 = c.P(-30, 62, 9)
    d = f"M{f(X0)} {f(Y0)} C{f(X0 - 4)} {f(Y0 + 26)} {f(X1 + 26)} {f(Y1 - 10)} {f(X1)} {f(Y1)}"
    c.path(d, fill="none", stroke=T["white"]["right"], stroke_width="13", stroke_linecap="butt")
    c.path(d, fill="none", stroke=T["white"]["left"], stroke_width="10", stroke_linecap="butt")
    c.raw(f'<path d="{d}" transform="translate(-4 -2)" fill="none" stroke="{C["red"]}" stroke-width="2"/>')
    c.raw(f'<rect transform="{c.left_matrix(-22, 26, 15)}" width="20" height="8" rx="1.5" fill="{T["ink"]["left"]}"/>')
    c.box(-42, 56, 0, 24, 12, 10, "ink", top=c.grad("chip"))


def logic_analyzer(c: Canvas):
    cx, cy, cz = -50, -64, 26
    c.box(cx, cy, cz, 4, 60, 42, "lav", top=c.grad("lav"))
    m = c.right_matrix(cx + 4, cy + 56, cz + 38)
    pts, u = [], 0
    for i, b in enumerate([0, 1, 1, 0, 1, 0, 0, 1, 1, 0]):
        v = 8 if b else 20
        if i:
            pts.append((u, v))
        u += 5.2
        pts.append((u, v))
    d = "M0 20 L" + " L".join(f"{f(a)} {f(b)}" for a, b in pts)
    c.raw(f'<path transform="{m}" d="{d}" fill="none" stroke="{C["primary"]}" '
          f'stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="M0 32 H8 V26 H20 V32 H30 V26 H36 V32 H52" fill="none" stroke="{C["red"]}" '
          f'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    c.box(-30, -20, 0, 60, 40, 14, "purple", top=c.grad("purple"))
    c.poly([(-20, -10, 14.2), (14, -10, 14.2), (14, 10, 14.2), (-20, 10, 14.2)],
           fill="none", stroke=C["white"], stroke_width="1.2", stroke_opacity=".6")
    c.ellipse_top(22, -12, 14.2, 2.4, fill=C["green"])
    c.raw(f'<path transform="{c.top_matrix(-16, 0, 14.3)}" d="M0 0 h5 v-5 h6 v5 h4 v-5 h8 v5 h5" fill="none" '
          f'stroke="{C["white"]}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, col in enumerate(WIRES):
        X, Y = c.P(30, -14 + i * 9, 6)
        ex, ey = X + 30 + i * 2, Y + 30 - i * 2
        c.wire(f"M{f(X)} {f(Y)} C{f(X + 10)} {f(Y + 4)} {f(ex - 6)} {f(ey - 18)} {f(ex)} {f(ey)}", col, 3)
        c.raw(f'<rect x="{f(ex - 3)}" y="{f(ey - 2)}" width="6" height="10" rx="3" fill="{col}"/>')
        c.raw(f'<path d="M{f(ex)} {f(ey + 8)} v4" stroke="{C["metal"]}" stroke-width="2" stroke-linecap="round"/>')


def oscilloscope(c: Canvas):
    c.box(-46, -24, 0, 84, 44, 50, "white", top=c.grad("top"))
    # vents + handle on top
    for i in range(4):
        c.line3([(-34 + i * 8, -14, 50.1), (-34 + i * 8, 10, 50.1)], stroke=T["white"]["right"],
                stroke_width="2.2", stroke_linecap="round")
    m = c.left_matrix(-46, 20, 50)
    c.raw(f'<path transform="{m}" d="{rrect(52, 34, 4, 6, 6)}" fill="{T["ink"]["top"]}"/>')
    grid = "".join(f"M{6 + k * 13} 6 V40 " for k in range(1, 4)) + "M6 23 H58"
    c.raw(f'<path transform="{m}" d="{grid}" stroke="{C["violet"]}" stroke-opacity=".35" stroke-width="1"/>')
    wave = "M8 23 C12 9 16 9 20 23 S28 37 32 23 S40 9 44 23 S52 37 56 23"
    c.raw(f'<path transform="{m}" d="{wave}" fill="none" stroke="{C["green"]}" stroke-width="2.2" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="M8 32 H20 V28 H34 V32 H56" fill="none" stroke="{C["red"]}" stroke-width="1.8" stroke-linejoin="round"/>')
    for u, v, r, col in [(68, 12, 5, T["lav"]["right"]), (68, 26, 5, T["lav"]["right"]), (78, 12, 2.6, C["green"]),
                         (78, 20, 2.6, C["red"])]:
        c.raw(f'<circle transform="{m}" cx="{u}" cy="{v}" r="{r}" fill="{col}"/>')
    for u in (14, 30, 46):
        c.raw(f'<circle transform="{m}" cx="{u}" cy="45" r="2.6" fill="{T["lav"]["right"]}"/>')
    # BNC jack + probe
    c.raw(f'<circle transform="{m}" cx="72" cy="42" r="4" fill="{C["metal"]}" stroke="{T["metal"]["right"]}" stroke-width="1.5"/>')
    X, Y = c.P(-46 + 72, 20, 50 - 42)
    ex, ey = X + 40, Y + 26
    c.wire(f"M{f(X)} {f(Y)} C{f(X + 6)} {f(Y + 30)} {f(ex - 30)} {f(ey + 10)} {f(ex)} {f(ey)}", T["ink"]["left"], 3.4)
    c.raw(f'<path d="M{f(ex)} {f(ey)} l12 -6" stroke="{C["primary"]}" stroke-width="7" stroke-linecap="round"/>')
    c.raw(f'<path d="M{f(ex + 12)} {f(ey - 6)} l8 -4" stroke="{C["metal"]}" stroke-width="2.4" stroke-linecap="round"/>')


def multimeter(c: Canvas):
    W, H = 54, 86
    x0, y0, z0 = -34, 10, 94
    m = c.plate(rrect(W, H, 10), x0, y0, z0, 9, c.grad("purple"), T["purple"]["right"])
    c.raw(f'<path transform="{m}" d="{rrect(44, 76, 7, 5, 5)}" fill="{T["lav"]["top"]}"/>')
    c.raw(f'<path transform="{m}" d="{rrect(36, 18, 3, 9, 10)}" fill="{c.grad("screen")}" stroke="{T["lav"]["right"]}" stroke-width="1"/>')
    c.text(m, 41, 24, "3.30", size=12, fill=C["primary"], anchor="end")
    c.raw(f'<circle transform="{m}" cx="27" cy="47" r="11" fill="{C["white"]}" stroke="{T["lav"]["right"]}" stroke-width="1.6"/>')
    c.raw(f'<path transform="{m}" d="M27 47 L33 40" stroke="{C["primary"]}" stroke-width="3" stroke-linecap="round"/>')
    for u, col in [(15, T["ink"]["top"]), (27, T["ink"]["top"]), (39, C["red"])]:
        c.raw(f'<circle transform="{m}" cx="{u}" cy="70" r="3.6" fill="{col}"/>')
    # leads from the jacks to probes lying on the floor
    for u, col, ex, ey in [(27, T["ink"]["top"], c.ox + 34, c.oy + 16), (39, C["red"], c.ox + 64, c.oy + 8)]:
        X, Y = c.P(x0 + u, y0, z0 - 70)
        c.wire(f"M{f(X)} {f(Y)} C{f(X)} {f(Y + 30)} {f(ex - 30)} {f(ey + 4)} {f(ex - 16)} {f(ey)}", col, 3)
        c.raw(f'<path d="M{f(ex - 16)} {f(ey)} l12 -6" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
        c.raw(f'<path d="M{f(ex - 4)} {f(ey - 6)} l9 -4.5" stroke="{C["metal"]}" stroke-width="2.4" stroke-linecap="round"/>')


def soldering_iron(c: Canvas):
    c.box(-50, -26, 0, 92, 44, 7, "purple", top=c.grad("purple"))
    c.box(-42, -18, 7, 22, 18, 4, "lav", top=c.grad("lav"))
    c.cyl(22, -10, 7, 10, 12, "metal")
    c.ellipse_top(22, -10, 19, 3.6, fill=T["metal"]["right"])
    # cradle posts
    for x in (-24, 14):
        c.rod((x, 4, 7), (x, 4, 22), 3.6, "metal")
    # the iron, resting along x
    c.rod((-62, 4, 26), (-14, 4, 24), 13, "purple")
    c.rod((-14, 4, 24), (24, 4, 22.5), 6, "metal")
    c.rod((24, 4, 22.5), (40, 4, 21), 3.2, "ink")
    c.glow(41, 4, 21, 2.6, C["red"])
    X, Y = c.P(41, 4, 21)
    c.raw(f'<path d="M{f(X + 2)} {f(Y - 8)} c-6 -8 6 -12 0 -20 c-5 -7 4 -10 2 -16" fill="none" stroke="{T["lav"]["right"]}" '
          f'stroke-width="2.4" stroke-linecap="round" opacity=".8"/>')


def hook_clips(c: Canvas):
    """Two spring-loaded test hooks grabbing the legs of a chip."""
    soic_legs(c, -20, 20, -12, 0, 4, -6)
    c.box(-22, -12, 0, 44, 24, 8, "ink", top=c.grad("chip"))
    c.ellipse_top(-15, -6, 8, 2.2, fill=T["ink"]["left"])
    soic_legs(c, -20, 20, 12, 0, 4, 6)
    for lx, tone, col, ex, ey in [(-15, "red", C["red"], c.ox + 84, c.oy - 16), (5, "purple", C["primary"], c.ox + 92, c.oy + 2)]:
        leg = (lx, 17, 3)
        X0, Y0 = c.P(*leg)
        X1, Y1 = c.P(lx, 17, 18)
        c.raw(f'<path d="M{f(X0)} {f(Y0 - 1)} q-4 -3 0 -7 L{f(X1)} {f(Y1)}" fill="none" stroke="{C["metal"]}" stroke-width="2" stroke-linecap="round"/>')
        c.rod((lx, 17, 18), (lx, 17, 58), 10, tone)
        c.rod((lx, 17, 58), (lx, 17, 70), 4, "metal")
        X2, Y2 = c.P(lx, 17, 72)
        c.raw(f'<circle cx="{f(X2)}" cy="{f(Y2)}" r="4" fill="none" stroke="{C["metal"]}" stroke-width="2.4"/>')
        Xw, Yw = c.P(lx, 17, 36)
        c.wire(f"M{f(Xw + 4)} {f(Yw)} C{f(Xw + 40)} {f(Yw - 10)} {f(ex - 10)} {f(ey - 40)} {f(ex)} {f(ey)}", col, 3)
        probe_tip(c, ex, ey, col)


def breadboard(c: Canvas):
    """Breadboard with jumper wires."""
    c.box(-58, -34, 0, 116, 68, 8, "white", top=c.grad("top"))
    z = 8
    c.inset_top(-54, -2, z + .1, 108, 4, fill=T["white"]["right"])
    for row in (-26, -20, -14, -8, 8, 14, 20, 26):
        for k in range(17):
            c.ellipse_top(-48 + k * 6, row, z + .1, 1.3, fill=T["lav"]["left"])
    jumps = [((-42, -20), (-24, 14), C["red"]), ((-30, -26), (6, -26), C["primary"]),
             ((-12, -8), (18, 20), C["green"]), ((12, -14), (36, 8), WIRES[1]), ((30, -20), (42, 26), WIRES[2])]
    for (ax, ay), (bx, by), col in jumps:
        A, B = c.P(ax, ay, z), c.P(bx, by, z)
        h = 26 + abs(ax - bx) * .3
        c.wire(f"M{f(A[0])} {f(A[1])} C{f(A[0])} {f(A[1] - h)} {f(B[0])} {f(B[1] - h)} {f(B[0])} {f(B[1])}", col, 3)
        for P in (A, B):
            c.raw(f'<rect x="{f(P[0] - 2.4)}" y="{f(P[1] - 7)}" width="4.8" height="7" rx="1.4" fill="{T["ink"]["top"]}"/>')
    c.box(44, -30, z, 6, 6, 4, "green", soft=False, edge=False)


def usb_cable(c: Canvas):
    """USB cable with a USB-C plug and a USB-A plug (generic, unbranded)."""
    A0, A1 = c.P(-26, -24, 4), c.P(18, 2, 5)
    d = f"M{f(A0[0])} {f(A0[1])} C{f(A0[0] + 60)} {f(A0[1] + 6)} {f(A1[0] - 80)} {f(A1[1] + 40)} {f(A1[0])} {f(A1[1])}"
    cable(c, d, "deep", 7)
    # USB-C plug (far)
    c.box(-62, -29, 1.5, 12, 10, 6, "metal")
    c.box(-50, -31, 0, 24, 14, 9, "purple", top=c.grad("purple"))
    # USB-A plug (near)
    c.box(18, -5, 0, 26, 14, 10, "purple", top=c.grad("purple"))
    c.box(44, -4, 1, 18, 12, 8, "metal")
    for v in (2, 6):
        c.raw(f'<rect transform="{c.right_matrix(62, 6 - v, 7)}" width="3.6" height="2.2" fill="{T["ink"]["left"]}"/>')
    # trident-free generic mark: two chevrons
    c.raw(f'<path transform="{c.top_matrix(24, -1, 10.1)}" d="M2 3 l4 3 l-4 3 M8 3 l4 3 l-4 3" fill="none" stroke="{C["white"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')


def glitcher(c: Canvas):
    """Fault-injection (voltage glitch) board with SMA outputs and a lightning bolt."""
    c.box(-50, -36, 0, 100, 72, 5, "deep", top=c.grad("deep"))
    z = 5
    for pts in [[(-40, -26), (-20, -26), (-20, -12)], [(-6, 10), (20, 10), (20, 22), (38, 22)], [(-40, 24), (-24, 24)]]:
        c.line3([(x, y, z) for x, y in pts], stroke=C["white"], stroke_width="2", stroke_opacity=".8",
                stroke_linecap="round", stroke_linejoin="round")
    c.box(-24, -14, z, 28, 28, 5, "ink", top=c.grad("chip"))
    c.ellipse_top(-19, -9, z + 5.1, 1.6, fill=T["ink"]["left"])
    c.box(14, -22, z, 12, 14, 7, "ink")
    c.box(14, -24, z, 12, 3, 13, "metal", soft=False)
    for y in (10, 24):
        c.box(36, y - 6, z, 10, 12, 4, "metal")
        c.cyl(44, y, z + 2, 5, 9, "metal")
        c.ellipse_top(44, y, z + 11, 2, fill=T["ink"]["left"])
    c.box(-42, 26, z, 5, 5, 3, "green", soft=False, edge=False)
    c.box(-32, 26, z, 5, 5, 3, "red", soft=False, edge=False)
    bolt = "M16 0 L0 30 H13 L6 54 L30 18 H16 L24 0Z"
    c.plate(bolt, -16, -6, 104, 6, c.grad("alert"), T["red"]["right"])
    X, Y = c.P(24, -6, 82)
    c.raw(f'<path d="M{f(X)} {f(Y)} h10 v-14 h6 v14 h14" fill="none" stroke="{C["red"]}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')


def laptop(c: Canvas, screen="wave"):
    c.box(-56, -40, 0, 112, 80, 6, "white", top=c.grad("top"))
    for i in range(4):
        d = f"M{c.pt(-36, -26 + i * 10, 6.1)} L{c.pt(22, -26 + i * 10, 6.1)}"
        c.path(d, stroke=T["white"]["right"], stroke_width="2.6", stroke_linecap="round", stroke_dasharray="3 4")
    c.poly([(30, -18, 6.1), (46, -18, 6.1), (46, 10, 6.1), (30, 10, 6.1)], fill=T["white"]["left"])
    c.box(-62, -40, 6, 6, 80, 62, "lav", top=None)
    m = c.right_matrix(-56, 36, 64)
    c.raw(f'<rect transform="{m}" width="72" height="52" rx="3" fill="{c.grad("screen")}"/>')
    if screen == "wave":
        c.raw(f'<polyline transform="{m}" points="6,36 12,28 18,42 25,14 32,36 38,22 44,30 52,10 58,24 66,18" '
              f'fill="none" stroke="{C["primary"]}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
        c.raw(f'<rect transform="{m}" x="46" y="34" width="18" height="12" rx="2.5" fill="{T["ink"]["top"]}"/>')
        c.raw(f'<path transform="{m}" d="M49 40 h12 M55 35 v10" stroke="{C["violet"]}" stroke-width="1.4"/>')
    elif screen == "hex":
        for i in range(5):
            for k in range(4):
                col = C["red"] if (i, k) in ((1, 2), (3, 1)) else C["violet"]
                c.raw(f'<path transform="{m}" d="M{8 + k * 15} {9 + i * 8} h10" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
        c.raw(f'<path transform="{m}" d="M6 48 h60" stroke="{T["lav"]["right"]}" stroke-width="1"/>')
    elif screen == "ai":
        nodes = [(14, 14), (14, 38), (36, 10), (36, 26), (36, 42), (58, 26)]
        for a in nodes[:2]:
            for b in nodes[2:5]:
                c.raw(f'<path transform="{m}" d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="{C["violet"]}" stroke-width="1.2"/>')
        for b in nodes[2:5]:
            c.raw(f'<path transform="{m}" d="M{b[0]} {b[1]} L58 26" stroke="{C["violet"]}" stroke-width="1.2"/>')
        for i, (u, v) in enumerate(nodes):
            col = C["red"] if i == 3 else C["primary"]
            c.raw(f'<circle transform="{m}" cx="{u}" cy="{v}" r="4" fill="{col}"/>')
    else:  # terminal
        for i, w in enumerate([30, 46, 22, 38]):
            col = C["violet"] if i != 2 else C["red"]
            c.raw(f'<path transform="{m}" d="M8 {10 + i * 8} h{w}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
        c.text(m, 8, 46, "=&gt; _", size=9, fill=C["primary"])


PARTS = [
    ("uart-adapter", "USB-UART adapter with probe wires", uart_adapter, (4, -4)),
    ("jtag-debugger", "JTAG / SWD debugger with a ribbon cable", jtag_debugger, (10, -10)),
    ("logic-analyzer", "Logic analyzer with a waveform", logic_analyzer, (-8, 18)),
    ("oscilloscope", "Oscilloscope with a probe", oscilloscope, (-6, 22)),
    ("multimeter", "Multimeter with test leads", multimeter, (-22, 34)),
    ("soldering-iron", "Soldering iron on its stand", soldering_iron, (4, 12)),
    ("hook-clips", "Test hook clips on chip legs", hook_clips, (-30, 22)),
    ("jumper-wires", "Breadboard with jumper wires", breadboard, (0, 14)),
    ("usb-cable", "USB cable (USB-C and USB-A plugs)", usb_cable, (4, -6)),
    ("glitcher", "Voltage-glitch / fault-injection board", glitcher, (0, 20)),
    ("laptop", "Laptop showing a waveform", laptop, (8, 18)),
]
