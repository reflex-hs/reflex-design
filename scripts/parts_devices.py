"""Devices (IoT, vehicles, robots, consumer)."""

import math

from iso import C, T, WIRES, Canvas, f, rrect, circle


def router(c: Canvas):
    for x, y, lean in [(-34, -20, -6), (30, -20, 6)]:
        X, Y = c.P(x, y, 18)
        c.raw(f'<path d="M{f(X)} {f(Y)} L{f(X + lean)} {f(Y - 50)}" stroke="{T["lav"]["right"]}" stroke-width="6" stroke-linecap="round"/>')
        c.raw(f'<circle cx="{f(X + lean)}" cy="{f(Y - 50)}" r="4.2" fill="{C["violet"]}"/>')
    X, Y = c.P(-34, -20, 18)
    X -= 6
    for r, op in [(10, 1), (17, .7)]:
        c.raw(f'<path d="M{f(X - r)} {f(Y - 56)} a{r} {r} 0 0 1 {2 * r} 0" fill="none" stroke="{C["violet"]}" '
              f'stroke-width="2.4" stroke-linecap="round" opacity="{op}"/>')
    c.box(-52, -28, 0, 104, 56, 20, "lav", top=c.grad("lav"))
    for i in range(5):
        x = -30 + i * 10
        c.path(f"M{c.pt(x, -14, 20.1)} L{c.pt(x, 14, 20.1)}", stroke=T["lav"]["right"], stroke_width="2.4", stroke_linecap="round")
    for i, col in enumerate([C["green"], C["green"], C["violet"], C["green"]]):
        X, Y = c.P(-36 + i * 12, 28, 10)
        c.raw(f'<circle cx="{f(X)}" cy="{f(Y)}" r="2.6" fill="{col}"/>')
    for i in range(3):
        c.raw(f'<rect transform="{c.right_matrix(52, -18 + i * 13, 13)}" width="9" height="6" rx="1.2" fill="{T["lav"]["top"]}"/>')


def waves(c: Canvas, X, Y, n=2, color=None, r0=8, step=7, up=True):
    color = color or C["violet"]
    for k in range(n):
        r = r0 + k * step
        c.raw(f'<path d="M{f(X - r)} {f(Y)} a{r} {r} 0 0 1 {2 * r} 0" fill="none" stroke="{color}" '
              f'stroke-width="2.4" stroke-linecap="round" opacity="{1 - k * .3:.1f}"/>')


def ip_camera(c: Canvas):
    c.cyl(0, 0, 0, 16, 5, "lav")
    c.rod((0, 0, 5), (0, 0, 32), 8, "metal")
    c.box(-38, -14, 30, 64, 28, 26, "white", top=c.grad("top"))
    c.box(-42, -18, 56, 74, 36, 4, "lav", top=c.grad("lav"))
    m = c.right_matrix(26, 14, 56)
    c.raw(f'<circle transform="{m}" cx="14" cy="13" r="10.5" fill="{T["ink"]["top"]}"/>')
    c.raw(f'<circle transform="{m}" cx="14" cy="13" r="6" fill="{C["primary"]}" stroke="{C["violet"]}" stroke-width="1.5"/>')
    c.raw(f'<circle transform="{m}" cx="11.5" cy="10.5" r="2.2" fill="{C["white"]}"/>')
    ml = c.left_matrix(-38, 14, 56)
    for u in (10, 18, 26):
        c.raw(f'<path transform="{ml}" d="M{u} 9 v10" stroke="{T["white"]["right"]}" stroke-width="2.4" stroke-linecap="round"/>')
    c.raw(f'<circle transform="{ml}" cx="52" cy="10" r="2.8" fill="{C["red"]}"/>')
    X, Y = c.P(-20, -10, 62)
    waves(c, X, Y - 2)


def smart_speaker(c: Canvas):
    r, h = 30, 62
    c.cyl(0, 0, 0, r, h, "lav", top=c.grad("deep"))
    X, Y = c.P(0, 0, 0)
    rx, ry = r * math.sqrt(2), r * math.sqrt(2) / 2
    for z in range(10, h - 6, 7):
        c.raw(f'<path d="M{f(X - rx + 3)} {f(Y - z)} A{f(rx - 3)} {f(ry - 1.5)} 0 0 0 {f(X + rx - 3)} {f(Y - z)}" '
              f'fill="none" stroke="{T["lav"]["top"]}" stroke-width="1.6" stroke-dasharray="1.5 4" stroke-linecap="round" opacity=".9"/>')
    c.ellipse_top(0, 0, h, 22, fill="none", stroke=C["violet"], stroke_width="4", stroke_opacity=".5")
    c.ellipse_top(0, 0, h, 22, fill="none", stroke=C["white"], stroke_width="1.6")
    # two little eyes on the top
    for dx in (-6, 6):
        Xe, Ye = c.P(dx, -dx, h)
        c.raw(f'<ellipse cx="{f(Xe)}" cy="{f(Ye)}" rx="2.6" ry="3.4" fill="{C["white"]}"/>')
    Xs, Ys = c.P(28, -28, 40)
    for k, rr in enumerate((10, 18)):
        c.raw(f'<path d="M{f(Xs + 6 + k * 6)} {f(Ys - rr)} a{rr} {rr} 0 0 1 0 {2 * rr}" fill="none" stroke="{C["violet"]}" '
              f'stroke-width="2.4" stroke-linecap="round" opacity="{1 - k * .3:.1f}"/>')


def smart_lock(c: Canvas):
    x0, y0, z0 = -26, 10, 100
    m = c.plate(rrect(50, 94, 12), x0, y0, z0, 10, c.grad("lav"), T["lav"]["right"])
    c.raw(f'<path transform="{m}" d="{rrect(38, 12, 4, 6, 8)}" fill="{T["ink"]["top"]}"/>')
    c.raw(f'<circle transform="{m}" cx="12" cy="14" r="2.2" fill="{C["green"]}"/>')
    c.raw(f'<path transform="{m}" d="M20 14 h16" stroke="{C["violet"]}" stroke-width="2" stroke-linecap="round"/>')
    for i in range(3):
        for j in range(4):
            c.raw(f'<path transform="{m}" d="{rrect(10, 7, 2.2, 7 + i * 13, 26 + j * 10)}" fill="{C["white"]}"/>')
    # lever handle
    hx, hz = x0 + 25, z0 - 78
    c.rod((hx, y0, hz), (hx, y0 + 14, hz), 9, "metal")
    c.rod((hx, y0 + 14, hz), (hx + 34, y0 + 14, hz - 3), 8, "metal")


def ev_charger(c: Canvas):
    c.box(-28, -24, 0, 56, 48, 4, "lav", top=c.grad("lav"))
    c.box(-18, -14, 4, 36, 28, 96, "white", top=c.grad("top"))
    c.box(-22, -18, 100, 44, 36, 7, "lav", top=c.grad("lav"))
    m = c.left_matrix(-18, 14, 92)
    c.raw(f'<path transform="{m}" d="{rrect(26, 22, 3, 5, 4)}" fill="{T["ink"]["top"]}"/>')
    c.raw(f'<path transform="{m}" d="M19 8 L13 16 H18 L15 23 L22 13 H17 L20 8Z" fill="{C["green"]}"/>')
    c.raw(f'<path transform="{m}" d="{rrect(4, 34, 2, 16, 34)}" fill="{C["green"]}"/>')
    # cable from the side down to the floor and up to the holstered connector
    A = c.P(18, 6, 50)
    B = c.P(18, -8, 62)
    d = f"M{f(A[0])} {f(A[1])} C{f(A[0] + 30)} {f(A[1] + 70)} {f(B[0] + 60)} {f(B[1] + 60)} {f(B[0] + 12)} {f(B[1] + 2)}"
    c.path(d, fill="none", stroke=T["ink"]["left"], stroke_width="5", stroke_linecap="round")
    c.box(18, -14, 56, 10, 10, 14, "purple", top=c.grad("purple"))
    c.box(18, -10, 70, 6, 4, 8, "purple")


def drone(c: Canvas):
    z = 26
    c.rod((-8, -8, z), (-8, -8, 4), 3, "metal")
    c.rod((8, 8, z), (8, 8, 4), 3, "metal")
    c.rod((-8, 8, z), (-8, 12, 4), 3, "metal")
    c.rod((8, -8, z), (12, -8, 4), 3, "metal")

    def motor(x, y):
        c.cyl(x, y, z + 3, 6, 7, "purple")
        c.ellipse_top(x, y, z + 11, 18, fill=T["lav"]["top"], fill_opacity=".55", stroke=C["white"], stroke_width="1.2")
        c.line3([(x - 14, y + 4, z + 11.2), (x + 14, y - 4, z + 11.2)], stroke=T["lav"]["right"], stroke_width="2.4",
                stroke_linecap="round")
        c.ellipse_top(x, y, z + 11.4, 2.4, fill=C["primary"])

    for (x, y) in [(-32, -32), (32, -32), (-32, 32)]:
        c.rod((0, 0, z + 5), (x, y, z + 5), 6, "lav")
        motor(x, y)
    c.box(-14, -14, z, 28, 28, 12, "white", top=c.grad("top"))
    c.inset_top(-8, -8, z + 12.1, 16, 16, fill=T["lav"]["top"], stroke=T["white"]["right"])
    # eyes on the front corner faces
    c.raw(f'<circle transform="{c.left_matrix(-14, 14, z + 12)}" cx="20" cy="6" r="2.4" fill="{C["green"]}"/>')
    c.raw(f'<circle transform="{c.right_matrix(14, 14, z + 12)}" cx="8" cy="6" r="2.4" fill="{C["green"]}"/>')
    c.box(4, 4, z - 7, 8, 8, 7, "ink")
    c.raw(f'<circle transform="{c.right_matrix(12, 12, z - 1)}" cx="4" cy="3" r="2" fill="{C["violet"]}"/>')
    c.rod((14, 14, z + 5), (32, 32, z + 5), 6, "lav")
    motor(32, 32)


def robot_arm(c: Canvas):
    c.box(-30, -30, 0, 60, 60, 8, "lav", top=c.grad("lav"))
    c.cyl(0, 0, 8, 20, 14, "purple", top=c.grad("purple"))
    S, E, W = (0, 0, 30), (-12, 0, 84), (40, 0, 98)
    c.rod(S, E, 16, "white")
    c.plate(circle(0, 0, 12), S[0], 8, S[2], 4, c.grad("purple"), T["purple"]["right"])
    c.rod(E, W, 13, "white")
    c.plate(circle(0, 0, 10), E[0], 7, E[2], 4, c.grad("purple"), T["purple"]["right"])
    c.rod(W, (W[0] + 4, 0, W[2] - 14), 9, "white")
    c.plate(circle(0, 0, 8), W[0], 6, W[2], 4, c.grad("purple"), T["purple"]["right"])
    g = (W[0] + 4, 0, W[2] - 16)
    c.box(g[0] - 8, -6, g[2] - 6, 16, 12, 6, "ink")
    for dx in (-6, 4):
        c.box(g[0] + dx, -3, g[2] - 18, 3, 6, 12, "metal", soft=False)
    c.dot(W[0], 6, W[2] + 1, 2.4, C["green"])
    c.box(g[0] - 7, -7, 0, 14, 14, 5, "ink", top=c.grad("chip"))


def car_ecu(c: Canvas):
    c.box(-52, -26, 0, 10, 8, 3, "metal")
    c.box(-52, 18, 0, 10, 8, 3, "metal")
    c.ellipse_top(-48, -22, 3, 2, fill=T["metal"]["right"])
    c.ellipse_top(-48, 22, 3, 2, fill=T["metal"]["right"])
    c.box(-42, -30, 0, 78, 60, 16, "metal", top=c.grad("lav"))
    for y in range(-24, 24, 8):
        c.box(-34, y, 16, 60, 3, 6, "metal")
    m = c.left_matrix(-42, 30, 16)
    c.raw(f'<path transform="{m}" d="{rrect(34, 11, 2, 6, 2.5)}" fill="{C["white"]}"/>')
    c.text(m, 9, 11, "ECU", size=7.5, fill=C["primary"])
    for k in range(6):
        c.raw(f'<path transform="{m}" d="M{26 + k * 2} 5 v6" stroke="{T["ink"]["left"]}" stroke-width="1"/>')
    c.box(36, -22, 2, 9, 44, 12, "ink")
    mr = c.right_matrix(45, 22, 14)
    for i in range(8):
        for j in range(2):
            c.raw(f'<circle transform="{mr}" cx="{6 + i * 4.6}" cy="{4 + j * 4}" r="1.3" fill="{C["metal"]}"/>')
    for i, col in enumerate([C["red"], C["primary"]]):
        X, Y = c.P(45, 8 - i * 10, 8)
        c.wire(f"M{f(X)} {f(Y)} C{f(X + 18)} {f(Y + 2)} {f(X + 14)} {f(Y + 30)} {f(X + 34)} {f(Y + 34 - i * 4)}", col, 3)


def medical_device(c: Canvas):
    """Patient monitor (generic; no medical emblems)."""
    c.box(-26, -22, 0, 52, 40, 6, "lav", top=c.grad("lav"))
    c.rod((0, -4, 6), (0, -4, 34), 8, "metal")
    c.box(-46, -12, 32, 92, 14, 60, "white", top=c.grad("top"))
    m = c.left_matrix(-46, 2, 92)
    c.raw(f'<path transform="{m}" d="{rrect(64, 48, 4, 6, 6)}" fill="{T["ink"]["top"]}"/>')
    c.raw(f'<path transform="{m}" d="M10 26 H22 L26 16 L31 36 L35 22 L38 26 H66" fill="none" stroke="{C["green"]}" '
          f'stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="M10 44 C16 38 20 46 26 40 S36 44 42 40 S52 44 66 40" fill="none" stroke="{C["violet"]}" stroke-width="1.8"/>')
    c.text(m, 66, 18, "72", size=10, fill=C["red"], anchor="end")
    heart = "M0 2 C0 -1 4 -1 4 2 C4 -1 8 -1 8 2 C8 5 4 7 4 9 C4 7 0 5 0 2Z"
    c.raw(f'<path transform="{m} translate(74 12)" d="{heart}" fill="{C["red"]}"/>')
    for v, col in [(30, C["green"]), (40, T["lav"]["right"]), (50, T["lav"]["right"])]:
        c.raw(f'<circle transform="{m}" cx="80" cy="{v}" r="3" fill="{col}"/>')


def smartphone(c: Canvas):
    c.box(-28, -50, 0, 56, 100, 6, "purple", top=c.grad("purple"))
    m = c.top_matrix(-24, -46, 6.1)
    c.raw(f'<path transform="{m}" d="{rrect(48, 92, 6)}" fill="{c.grad("screen")}"/>')
    c.raw(f'<path transform="{m}" d="M4 12 H18" stroke="{T["ink"]["top"]}" stroke-width="2" stroke-linecap="round" opacity=".4"/>')
    # app card with a shield, list rows, alert pill
    c.raw(f'<path transform="{m}" d="{rrect(38, 30, 5, 5, 18)}" fill="{C["primary"]}"/>')
    sh = "M8 0 C11 1.6 13.5 1.6 16 2.4 V8 C16 13 12 15.4 8 17 C4 15.4 0 13 0 8 V2.4 C2.5 1.6 5 1.6 8 0Z"
    c.raw(f'<path transform="{m} translate(16 24.5)" d="{sh}" fill="{C["white"]}"/>')
    for i, w in enumerate([30, 22, 34]):
        c.raw(f'<path transform="{m}" d="M6 {58 + i * 8} h{w}" stroke="{T["lav"]["right"]}" stroke-width="3.4" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="{rrect(18, 7, 3.5, 6, 81)}" fill="{C["red"]}"/>')
    c.dot(4, -42, 6.2, 1.8, T["ink"]["top"])


def wearable(c: Canvas):
    c.box(-14, -58, 0, 28, 40, 3, "purple", top=c.grad("purple"))
    for y in (-50, -42, -34):
        c.ellipse_top(0, y, 3.1, 1.6, fill=T["purple"]["right"])
    c.box(-14, 18, 0, 28, 40, 3, "purple", top=c.grad("purple"))
    c.box(-22, -22, 0, 44, 44, 11, "white", top=c.grad("top"))
    c.box(22, -5, 4, 4, 10, 4, "metal")
    m = c.top_matrix(-17, -17, 11.1)
    c.raw(f'<path transform="{m}" d="{rrect(34, 34, 8)}" fill="{T["ink"]["top"]}"/>')
    c.raw(f'<path transform="{m}" d="M4 20 H11 L14 12 L18 27 L21 17 L23 20 H30" fill="none" stroke="{C["green"]}" '
          f'stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    c.raw(f'<circle transform="{m}" cx="9" cy="9" r="2.2" fill="{C["red"]}"/>')


PARTS = [
    ("router", "Router / IoT gateway", router, (0, 8)),
    ("ip-camera", "IP camera", ip_camera, (2, 28)),
    ("smart-speaker", "Smart speaker", smart_speaker, (0, 30)),
    ("smart-lock", "Smart lock with keypad", smart_lock, (-4, 40)),
    ("ev-charger", "EV charger", ev_charger, (-6, 44)),
    ("drone", "Drone", drone, (0, 6)),
    ("robot-arm", "Robot arm", robot_arm, (-8, 38)),
    ("car-ecu", "Car ECU", car_ecu, (0, 8)),
    ("medical-device", "Patient monitor (medical device)", medical_device, (0, 34)),
    ("smartphone", "Smartphone", smartphone, (0, 4)),
    ("wearable", "Smartwatch / wearable", wearable, (0, 0)),
]
