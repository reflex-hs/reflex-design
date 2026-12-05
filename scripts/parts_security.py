"""Security concepts."""

from iso import C, T, Canvas, f, rrect, circle
from parts_boards import soic_legs


def shield_lock(c: Canvas):
    W, H, th = 72, 86, 8
    x0, y0, z0 = -36, 0, H + 6
    shield = (f"M{W / 2} 0 C{W * .72} 8 {W * .9} 9 {W} 10 V{H * .45} C{W} {H * .75} {W * .7} {H * .9} {W / 2} {H} "
              f"C{W * .3} {H * .9} 0 {H * .75} 0 {H * .45} V10 C{W * .1} 9 {W * .28} 8 {W / 2} 0Z")
    m = c.plate(shield, x0, y0, z0, th, c.grad("shield"), T["purple"]["right"])
    inner = (f"M{W / 2} 9 C{W * .68} 15 {W * .82} 16 {W - 9} 17 V{H * .45} C{W - 9} {H * .7} {W * .66} {H * .82} {W / 2} {H - 10} "
             f"C{W * .34} {H * .82} 9 {H * .7} 9 {H * .45} V17 C{W * .18} 16 {W * .32} 15 {W / 2} 9Z")
    c.raw(f'<path transform="{m}" d="{inner}" fill="none" stroke="{C["white"]}" stroke-opacity=".35" stroke-width="1.5"/>')
    cx = W / 2
    c.raw(f'<path transform="{m}" d="M{cx - 9} 40 V33 a9 9 0 0 1 18 0 V40" fill="none" stroke="{C["white"]}" stroke-width="4.5" stroke-linecap="round"/>')
    c.raw(f'<rect transform="{m}" x="{cx - 15}" y="39" width="30" height="24" rx="6" fill="{C["white"]}"/>')
    c.raw(f'<circle transform="{m}" cx="{cx}" cy="49" r="3.6" fill="{C["primary"]}"/>')
    c.raw(f'<path transform="{m}" d="M{cx} 50 v6" stroke="{C["primary"]}" stroke-width="3.4" stroke-linecap="round"/>')


def padlock_key(c: Canvas):
    x0, y0, z0 = -40, 0, 96
    # key lying on the floor
    key = circle(10, 10, 10) + " " + circle(10, 10, 4) + " M19 7 H52 V13 H48 V19 H43 V13 H38 V18 H33 V13 H19Z"
    kx, ky = 6, -30
    for k in range(4, 0, -1):
        c.raw(f'<path transform="{c.top_matrix(kx, ky, 4 - k)}" d="{key}" fill-rule="evenodd" fill="{T["deep"]["right"]}"/>')
    c.raw(f'<path transform="{c.top_matrix(kx, ky, 4)}" d="{key}" fill-rule="evenodd" fill="{c.grad("deep")}" stroke="{C["white"]}" stroke-opacity=".6" stroke-width="1"/>')
    # shackle: back copy (darker) then front
    sh = "M12 44 V24 a16 16 0 0 1 32 0 V44"
    for dy, col in [(-8, T["metal"]["right"]), (-4, T["metal"]["left"]), (0, T["metal"]["top"])]:
        c.raw(f'<path transform="{c.left_matrix(x0, y0 + dy, z0)}" d="{sh}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
    m = c.plate(rrect(56, 46, 9), x0, y0, z0 - 36, 12, c.grad("purple"), T["purple"]["right"])
    c.raw(f'<circle transform="{m}" cx="28" cy="19" r="5" fill="{C["white"]}"/>')
    c.raw(f'<path transform="{m}" d="M28 20 v11" stroke="{C["white"]}" stroke-width="5" stroke-linecap="round"/>')


def bug(c: Canvas):
    """A (friendly) software / hardware bug."""
    z0 = 18
    for side in (-1, 1):
        for i, x in enumerate((-12, 2, 16)):
            a = c.P(x, side * 10, z0 - 6)
            b = c.P(x + (i - 1) * 8, side * 30, 0)
            kx, ky = (a[0] + b[0]) / 2, min(a[1], b[1]) - 6
            c.raw(f'<path d="M{f(a[0])} {f(a[1])} Q{f(kx)} {f(ky)} {f(b[0])} {f(b[1])}" fill="none" stroke="{T["ink"]["top"]}" '
                  f'stroke-width="3" stroke-linecap="round"/>')
    body = "M-28 0 A28 20 0 1 0 28 0 A28 20 0 1 0 -28 0Z"
    for k in range(8, 0, -1):
        c.raw(f'<path transform="{c.top_matrix(0, 0, z0 - k)}" d="{body}" fill="{T["red"]["right"]}"/>')
    m = c.top_matrix(0, 0, z0)
    c.raw(f'<path transform="{m}" d="{body}" fill="{c.grad("alert")}" stroke="{C["white"]}" stroke-opacity=".6" stroke-width="1.2"/>')
    c.raw(f'<path transform="{m}" d="M-26 0 H22" stroke="{T["red"]["right"]}" stroke-width="2"/>')
    for x, y in [(-12, -9), (2, -11), (-8, 9), (6, 10)]:
        c.raw(f'<circle transform="{m}" cx="{x}" cy="{y}" r="3.4" fill="{T["red"]["right"]}"/>')
    head = "M-11 0 A11 11 0 1 0 11 0 A11 11 0 1 0 -11 0Z"
    for k in range(6, 0, -1):
        c.raw(f'<path transform="{c.top_matrix(30, 0, z0 - 1 - k)}" d="{head}" fill="{T["ink"]["right"]}"/>')
    c.raw(f'<path transform="{c.top_matrix(30, 0, z0 - 1)}" d="{head}" fill="{T["ink"]["top"]}"/>')
    for dy in (-5, 5):
        c.dot(35, dy, z0 - 1, 2.8, C["white"])
        X, Y = c.P(35.6, dy, z0 - 1)
        c.raw(f'<circle cx="{f(X + .6)}" cy="{f(Y + .4)}" r="1.2" fill="{T["ink"]["right"]}"/>')
    for dy in (-6, 6):
        a = c.P(38, dy, z0)
        c.raw(f'<path d="M{f(a[0])} {f(a[1])} q{8 - dy * .8} -18 {16 - dy * 1.2} -16" fill="none" stroke="{T["ink"]["top"]}" stroke-width="2.4" stroke-linecap="round"/>')


def magnifier(c: Canvas):
    """Magnifier scanning a chip."""
    soic_legs(c, -18, 18, -12, 0, 4, -6)
    c.box(-20, -12, 0, 40, 24, 8, "ink", top=c.grad("chip"))
    c.ellipse_top(-13, -6, 8, 2.2, fill=T["ink"]["left"])
    soic_legs(c, -18, 18, 12, 0, 4, 6)
    c.inset_top(-14, -4, 8.1, 28, 8, fill=C["red"], fill_opacity=".85")
    x0, y0, z0 = -40, 12, 112
    R, r = 26, 19
    cxl, cyl = R, R
    lens_c = c.P(x0 + cxl, y0, z0 - cyl)
    chip_c = c.P(0, 0, 8)
    c.raw(f'<path d="M{f(lens_c[0] - 18)} {f(lens_c[1] + 6)} L{f(chip_c[0] - 22)} {f(chip_c[1] - 2)} L{f(chip_c[0] + 22)} {f(chip_c[1] + 2)} '
          f'L{f(lens_c[0] + 18)} {f(lens_c[1] + 12)}Z" fill="{C["violet"]}" opacity=".14"/>')
    # handle first (it sits behind the ring's lower-right edge)
    a = (x0 + cxl + R * .7, y0, z0 - cyl - R * .7)
    b = (x0 + cxl + R * .7 + 26, y0, z0 - cyl - R * .7 - 26)
    c.rod(a, b, 10, "purple")
    ring = circle(cxl, cyl, R) + " " + circle(cxl, cyl, r)
    for k in range(6, 0, -1):
        c.raw(f'<path transform="{c.left_matrix(x0, y0 - k, z0)}" d="{ring}" fill-rule="evenodd" fill="{T["purple"]["right"]}"/>')
    m = c.left_matrix(x0, y0, z0)
    c.raw(f'<path transform="{m}" d="{circle(cxl, cyl, r)}" fill="{T["lav"]["top"]}" fill-opacity=".55"/>')
    c.raw(f'<path transform="{m}" d="M{cxl - 11} {cyl - 4} a12 12 0 0 1 9 -8" fill="none" stroke="{C["white"]}" stroke-width="3" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="{ring}" fill-rule="evenodd" fill="{c.grad("purple")}" stroke="{C["white"]}" stroke-opacity=".6" stroke-width="1.2"/>')


def page(c: Canvas, x0, y0, z0, W=64, H=78, fold=16, th=5):
    m = c.left_matrix(x0, y0, z0)
    mb = c.left_matrix(x0, y0 - th, z0)
    d = f"M0 0 H{W - fold} L{W} {fold} V{H} H0Z"
    c.raw(f'<path transform="{mb}" d="{d}" fill="{T["lav"]["right"]}" stroke="{T["lav"]["right"]}" stroke-width="2" stroke-linejoin="round"/>')
    c.raw(f'<path transform="{m}" d="{d}" fill="{c.grad("top")}" stroke="{C["white"]}" stroke-width="1.5" stroke-linejoin="round"/>')
    c.raw(f'<path transform="{m}" d="M{W - fold} 0 V{fold} H{W}Z" fill="{T["lav"]["left"]}" stroke-linejoin="round"/>')
    return m


def flash_bin(c: Canvas):
    W, H = 64, 78
    x0, y0, z0 = -40, 0, H + 4
    m = page(c, x0, y0, z0, W, H)
    rows = [[10, 14, 10], [14, 6, 12], [8, 12, 14], [12, 10, 6]]
    for r, ws in enumerate(rows):
        u = 8
        for k, w in enumerate(ws):
            col = C["red"] if (r == 1 and k == 2) else T["lav"]["right"]
            c.raw(f'<path transform="{m}" d="M{u} {24 + r * 8} h{w}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>')
            u += w + 4
    c.raw(f'<rect transform="{m}" x="6" y="58" width="52" height="14" rx="4" fill="{C["primary"]}"/>')
    c.text(m, 32, 68.5, "flash.bin", size=9.5, anchor="middle")
    X0, Y0 = c.P(32, 18, 6)
    X1, Y1 = c.P(x0 + W, y0, 12)
    c.wire(f"M{f(X0)} {f(Y0)} C{f(X0)} {f(Y0 - 22)} {f(X1 + 16)} {f(Y1 + 4)} {f(X1 + 2)} {f(Y1)}", C["red"], 3)
    soic_legs(c, 24, 42, 10, 0, 3, -4)
    c.box(22, 10, 0, 22, 18, 6, "ink", top=c.grad("chip"))
    soic_legs(c, 24, 42, 28, 0, 3, 4)
    c.raw(f'<circle cx="{f(X1 + 2)}" cy="{f(Y1)}" r="3" fill="{C["red"]}"/>')


def firmware_file(c: Canvas):
    W, H = 64, 78
    m = page(c, -32, 0, H + 6, W, H)
    c.raw(f'<rect transform="{m}" x="20" y="14" width="22" height="22" rx="3" fill="{T["ink"]["top"]}"/>')
    pins = "".join(f"M{22.5 + k * 5.5} 11 v3 M{22.5 + k * 5.5} 36 v3 M17 {16.5 + k * 5.5} h3 M42 {16.5 + k * 5.5} h3 " for k in range(4))
    c.raw(f'<path transform="{m}" d="{pins}" stroke="{T["lav"]["right"]}" stroke-width="2" stroke-linecap="round"/>')
    c.raw(f'<circle transform="{m}" cx="31" cy="25" r="4" fill="{C["violet"]}"/>')
    for i, w in enumerate([40, 30]):
        c.raw(f'<path transform="{m}" d="M10 {46 + i * 7} h{w}" stroke="{T["lav"]["right"]}" stroke-width="3" stroke-linecap="round"/>')
    c.raw(f'<rect transform="{m}" x="8" y="59" width="48" height="13" rx="4" fill="{C["primary"]}"/>')
    c.text(m, 32, 68.8, "fw.img", size=9.5, anchor="middle")


def warning(c: Canvas):
    tri = "M36 6 Q42 -3 48 6 L82 66 Q87 76 76 76 H8 Q-3 76 2 66Z"
    m = c.plate(tri, -42, 0, 98, 8, c.grad("alert"), T["red"]["right"])
    c.raw(f'<path transform="{m}" d="M42 28 V52" stroke="{C["white"]}" stroke-width="8" stroke-linecap="round"/>')
    c.raw(f'<circle transform="{m}" cx="42" cy="65" r="4.6" fill="{C["white"]}"/>')


def certificate(c: Canvas):
    x0, y0, z0 = -40, 0, 92
    m = c.plate(rrect(70, 84, 6), x0, y0, z0, 5, c.grad("top"), T["lav"]["right"])
    c.raw(f'<path transform="{m}" d="{rrect(62, 76, 4, 4, 4)}" fill="none" stroke="{T["lav"]["left"]}" stroke-width="1.4"/>')
    c.raw(f'<path transform="{m}" d="M18 16 H52" stroke="{C["primary"]}" stroke-width="4" stroke-linecap="round"/>')
    for i, w in enumerate([46, 40, 44]):
        c.raw(f'<path transform="{m}" d="M12 {28 + i * 8} h{w}" stroke="{T["lav"]["right"]}" stroke-width="3" stroke-linecap="round"/>')
    c.raw(f'<path transform="{m}" d="M12 66 c4 -6 8 4 12 -2 s6 -4 10 0" fill="none" stroke="{C["violet"]}" stroke-width="2" stroke-linecap="round"/>')
    # seal with ribbons, standing a little in front of the page
    sx, sz = x0 + 54, z0 - 64
    ms = c.left_matrix(sx, y0 + 4, sz)
    c.raw(f'<path transform="{ms}" d="M-8 6 L-12 26 L-4 21 L0 28 L2 8Z M8 6 L12 26 L4 21 L0 28 L-2 8Z" fill="{C["red"]}"/>')
    c.plate(circle(0, 0, 13), sx, y0 + 4, sz, 3, c.grad("purple"), T["purple"]["right"])
    c.raw(f'<path transform="{ms}" d="M-6 0 l4 4 l8 -8" fill="none" stroke="{C["white"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


PARTS = [
    ("shield-lock", "Shield with a padlock", shield_lock, (-4, 12)),
    ("padlock-key", "Padlock and key", padlock_key, (-2, 20)),
    ("bug", "Bug", bug, (-8, 10)),
    ("scan", "Magnifier scanning a chip", magnifier, (0, 30)),
    ("firmware-file", "Firmware image file", firmware_file, (0, 20)),
    ("flash-bin", "Firmware dump file (flash.bin)", flash_bin, (-4, 22)),
    ("warning", "Warning sign", warning, (0, 18)),
    ("certificate", "Certificate / compliance document", certificate, (0, 20)),
]
