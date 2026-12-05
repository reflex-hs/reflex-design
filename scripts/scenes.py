"""Hero compositions: several parts placed on one wide canvas."""

from iso import C, T, WIRES, Canvas, f
from parts_boards import pcb, spi_flash
from parts_tools import uart_adapter, laptop, glitcher, logic_analyzer
from parts_devices import router, ip_camera, smart_speaker, smart_lock
from parts_infra import server, ai_accelerator, cloud_shape
from parts_security import flash_bin, bug, shield_lock

W, H = 720, 240


def floor(c: Canvas, cx=360, cy=196, rx=310, ry=26):
    c.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{C["primary"]}" opacity=".06"/>')


def place(c: Canvas, fn, X, Y, s=1.0, *args, **kw):
    """Draw part `fn` with its iso origin at screen (X, Y), scaled by s.
    Returns a function mapping a local iso point to final screen coordinates."""
    c.at(X, Y)
    i = c.mark()
    fn(c, *args, **kw)
    if s != 1:
        c.wrap(i, f"translate({f(X)} {f(Y)}) scale({s}) translate({f(-X)} {f(-Y)})")

    def to_screen(x, y, z=0):
        c.at(X, Y)
        px, py = c.P(x, y, z)
        return X + (px - X) * s, Y + (py - Y) * s
    return to_screen


def curve(c, a, b, color, lift=60, width=3.2, dash=None):
    (x0, y0), (x1, y1) = a, b
    c.wire(f"M{f(x0)} {f(y0)} C{f(x0 + (x1 - x0) * .3)} {f(min(y0, y1) - lift)} {f(x1 - (x1 - x0) * .3)} "
           f"{f(min(y0, y1) - lift)} {f(x1)} {f(y1)}", color, width,
           stroke_dasharray=dash)


def uart_debug():
    c = Canvas(W, H, 0, 0, "A circuit board wired through a UART adapter to a laptop")
    floor(c, 370, 190, 300, 24)
    b = place(c, pcb, 150, 138)
    starts = [b(47.5, -20 + 10 * (i + .5), 6 + 5 + 11) for i in range(4)]
    u = place(c, uart_adapter, 390, 120, 1, reverse=True)
    ends = [u(-49.5, -14 + 7 * (i + .5), 3 + 5 + 11) for i in range(4)]
    plug = u(34, 0, 8)
    c.at(590, 138)
    jack = c.P(-24, 40, 3)
    c.path(f"M{f(plug[0])} {f(plug[1])} C{f(plug[0] + 30)} {f(plug[1] + 18)} {f(jack[0] - 50)} {f(jack[1] + 6)} {f(jack[0])} {f(jack[1])}",
           fill="none", stroke=T["lav"]["right"], stroke_width="6", stroke_linecap="round")
    place(c, laptop, 590, 138, 1, screen="term")
    for i, col in enumerate(WIRES):
        (x0, y0), (x1, y1) = starts[i], ends[i]
        c.wire(f"M{f(x0)} {f(y0)} C{f(x0 + 20)} {f(y0 - 64 + i * 5)} {f(x1 - 30)} {f(y1 - 60 + i * 5)} {f(x1)} {f(y1)}", col, 3.2)
        c.raw(f'<circle cx="{f(x0)}" cy="{f(y0)}" r="2.4" fill="{col}"/>')
        c.raw(f'<circle cx="{f(x1)}" cy="{f(y1)}" r="2.4" fill="{col}"/>')
    return c.svg()


def firmware_analysis():
    c = Canvas(W, H, 0, 0, "Dumping a SPI flash to a laptop and finding a bug in the firmware")
    floor(c)
    s = place(c, spi_flash, 110, 170, .95)
    cx, cy = s(0, 0, 50)
    end = (cx + 48 * .95, cy - 22 * .95)
    lap = place(c, laptop, 320, 168, 1, screen="hex")
    port = lap(-30, 40, 3)
    c.wire(f"M{f(end[0])} {f(end[1])} C{f(end[0] + 40)} {f(end[1] - 10)} {f(port[0] - 60)} {f(port[1] - 10)} {f(port[0])} {f(port[1])}",
           C["red"], 3)
    fb = place(c, flash_bin, 530, 176, .95)
    a0, a1 = lap(-59, -40, 48), fb(-44, 0, 46)
    c.raw(f'<path d="M{f(a0[0] + 10)} {f(a0[1])} Q{f((a0[0] + a1[0]) / 2)} {f(min(a0[1], a1[1]) - 34)} {f(a1[0] - 8)} {f(a1[1])}" fill="none" '
          f'stroke="{C["violet"]}" stroke-width="2.4" stroke-dasharray="3 5" stroke-linecap="round"/>')
    c.raw(f'<path d="M{f(a1[0] - 16)} {f(a1[1] - 6)} l8 6 l-8 6" fill="none" stroke="{C["violet"]}" stroke-width="2.4" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')
    place(c, bug, 650, 196, .62)
    return c.svg()


def ai_device_test():
    c = Canvas(W, H, 0, 0, "Fault injection and probing on an AI accelerator board")
    floor(c)
    g = place(c, glitcher, 120, 170, .9)
    a = place(c, ai_accelerator, 360, 170, 1.05)
    coax0, coax1 = g(44, 24, 12), a(-50, 20, 4)
    c.wire(f"M{f(coax0[0])} {f(coax0[1])} C{f(coax0[0] + 40)} {f(coax0[1] + 30)} {f(coax1[0] - 60)} {f(coax1[1] + 20)} {f(coax1[0])} {f(coax1[1])}",
           T["ink"]["left"], 4)
    lap = place(c, laptop, 600, 168, 1, screen="ai")
    for i, col in enumerate(WIRES):
        p0 = a(40 - i * 4, -44 + i * 6, 4)
        p1 = lap(-50, 10 + i * 8, 6)
        curve(c, p0, p1, col, lift=50 - i * 6, width=3)
        c.raw(f'<circle cx="{f(p0[0])}" cy="{f(p0[1])}" r="2.4" fill="{col}"/>')
    return c.svg()


def iot_to_cloud():
    c = Canvas(W, H, 0, 0, "IoT devices talking through a router to the cloud and a server, protected by a shield")
    floor(c, 360, 206, 320, 24)
    cl_x, cl_y = 380, 150
    c.at(cl_x, cl_y)
    cloud_bottom = c.P(0, 10, 60)
    devs = [(96, 190, .72, ip_camera), (214, 206, .62, smart_speaker), (560, 206, .6, smart_lock)]
    hubs = []
    r = place(c, router, 330, 200, .72)
    hub = r(0, 0, 20)
    for X, Y, s, fn in devs:
        hubs.append((X, Y - 60 * s))
    sv = place(c, server, 650, 196, .7)
    srv = sv(0, -30, 90)
    for (X, Y) in hubs:
        curve(c, (X, Y), hub, C["violet"], lift=30, width=2, dash="3 5")
    curve(c, hub, cloud_bottom, C["violet"], lift=10, width=2.2, dash="3 5")
    curve(c, cloud_bottom, srv, C["primary"], lift=40, width=2.2, dash="3 5")
    for X, Y, s, fn in devs:
        place(c, fn, X, Y, s)
    c.at(cl_x, cl_y)
    i = c.mark()
    cloud_shape(c, -50, 10, 112)
    c.wrap(i, f"translate({cl_x} {cl_y}) scale(.9) translate({-cl_x} {-cl_y})")
    place(c, shield_lock, 470, 210, .55)
    return c.svg()


SCENES = [
    ("hero-uart-debug", "A circuit board wired through a UART adapter to a laptop", uart_debug),
    ("hero-firmware-analysis", "Dumping a SPI flash and finding a bug in the firmware", firmware_analysis),
    ("hero-ai-device-test", "Fault injection and probing on an AI accelerator board", ai_device_test),
    ("hero-iot-to-cloud", "IoT devices, router, cloud and server under a shield", iot_to_cloud),
]
