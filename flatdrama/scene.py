"""Flat-cartoon drama scene: original characters, thick outlines, half-lidded eyes,
mitten hands, dark moody room, bold condensed thumbnail title.

  python3 scene.py thumb              -> thumbnail.png
  python3 scene.py stills 1 3 5 7     -> still_<t>.png
  python3 scene.py                    -> not_my_house.mp4 (8s, 1920x1080, 30fps)
"""
import cairo, math, random, subprocess, sys
import numpy as np

W, H, FPS, DUR = 1920, 1080, 30, 8.0
LINE = (0.09, 0.08, 0.10)
OW = 5.0  # outline width in character units


def clamp(t, a=0.0, b=1.0): return max(a, min(b, t))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def back_out(t): t = clamp(t); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k
def lerp_pt(p, q, k): return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))
def darker(col, f=0.78): return tuple(x * f for x in col[:3])


# ---------------------------------------------------------------- characters
DEV = dict(skin=(0.78, 0.56, 0.40), hair=(0.12, 0.09, 0.08), top=(0.86, 0.64, 0.17),
           pants=(0.20, 0.22, 0.29), shoes=(0.15, 0.13, 0.13), hairstyle="curly", outfit="hoodie")
NORA = dict(skin=(0.95, 0.79, 0.65), hair=(0.30, 0.17, 0.11), top=(0.66, 0.16, 0.19),
            shirt=(0.90, 0.88, 0.82), pants=(0.18, 0.18, 0.22), shoes=(0.12, 0.10, 0.10),
            hairstyle="long", outfit="cardigan")

HEAD_Y = -620  # head centre, feet at 0


def outline_fill(c, path_fn, col, width=OW):
    """Outline-under-fill: stroke thick, then fill. Lets overlapping shapes merge."""
    path_fn(); c.set_source_rgb(*LINE); c.set_line_width(width * 2); c.set_line_join(1); c.stroke()
    path_fn(); c.set_source_rgb(*col); c.fill()


def head_path(c):
    c.move_to(-85, 10); c.line_to(-85, -40)
    c.curve_to(-85, -95, -50, -100, 0, -100); c.curve_to(50, -100, 85, -95, 85, -40)
    c.line_to(85, 10); c.curve_to(85, 62, 45, 96, 0, 96); c.curve_to(-45, 96, -85, 62, -85, 10)
    c.close_path()


def soft_shade(c, path_fn, cx, cy, r0, r1, alpha=0.38):
    c.save(); path_fn(); c.clip()
    g = cairo.RadialGradient(cx, cy, r0, cx, cy, r1)
    g.add_color_stop_rgba(0, 0.25, 0.10, 0.08, 0); g.add_color_stop_rgba(1, 0.25, 0.10, 0.08, alpha)
    c.set_source(g); c.paint(); c.restore()


def eye(c, x, y, lid, look, skin, wide=False):
    w, h = (27, 19) if wide else (27, 16)
    def almond():
        c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y)
        c.curve_to(x + w * 0.5, y + h * 1.15, x - w * 0.5, y + h * 1.15, x - w, y); c.close_path()
    almond(); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); almond(); c.clip()
    ix, iy = x + look[0] * w * 0.42, y + 2 + look[1] * 4
    ir = 8 if wide else 11
    c.arc(ix, iy, ir, 0, 2 * math.pi); c.set_source_rgb(0.33, 0.20, 0.12); c.fill()
    c.arc(ix, iy, ir * 0.5, 0, 2 * math.pi); c.set_source_rgb(0.05, 0.04, 0.04); c.fill()
    c.arc(ix + ir * 0.35, iy - ir * 0.35, ir * 0.25, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    ly = y - h * 1.1 + lid * h * 2.3
    if lid > 0.02:
        c.rectangle(x - w - 2, y - h * 2, w * 2 + 4, ly - (y - h * 2)); c.set_source_rgb(*skin); c.fill()
    c.restore()
    almond(); c.set_source_rgb(*LINE); c.set_line_width(2.5); c.stroke()
    # heavy upper lid line
    c.set_line_width(6.5); c.set_line_cap(1)
    if lid > 0.02:
        c.move_to(x - w + 2, ly + 1); c.curve_to(x - 8, ly - 3, x + 8, ly - 3, x + w - 1, ly + 1)
    else:
        c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y)
    c.stroke()


def face(c, spec, ex):
    skin = spec["skin"]
    lid = 1.0 if ex["blink"] else ex["lid"]
    for sx in (-1, 1):
        eye(c, sx * 38, -6, lid, ex["look"], skin, ex.get("wide", False))
    # brows: (inner lift, outer lift) — positive = up
    bi, bo = ex["brow"]
    c.set_source_rgb(*darker(spec["hair"], 0.9)); c.set_line_width(10); c.set_line_cap(1)
    for sx in (-1, 1):
        c.move_to(sx * 14, -40 - bi); c.curve_to(sx * 30, -46 - (bi + bo) / 2, sx * 45, -46 - (bi + bo) / 2, sx * 62, -38 - bo)
        c.stroke()
    # nose
    c.set_source_rgb(*darker(skin, 0.55)); c.set_line_width(4)
    c.move_to(5, 4); c.curve_to(6, 18, 9, 28, 2, 31); c.curve_to(-2, 32, -6, 31, -8, 29); c.stroke()
    # stubble
    if ex.get("stubble"):
        rnd = random.Random(7)
        c.set_source_rgba(0.25, 0.18, 0.15, 0.35)
        for _ in range(70):
            a = rnd.uniform(0.15, math.pi - 0.15); r = rnd.uniform(0.62, 0.95)
            c.arc(math.cos(a) * 80 * r, 40 + math.sin(a) * 52 * r, 1.6, 0, 2 * math.pi); c.fill()
    # mouth
    m = ex["mouth"]
    if m > 0.05:
        mw, mh = 13 + m * 4, 7 + m * 14
        c.save(); c.translate(0, 60); c.scale(mw, mh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.42, 0.10, 0.12); c.fill_preserve()
        c.save(); c.clip(); c.arc(0, 60 + mh * 0.9, mw * 0.8, 0, 2 * math.pi)
        c.set_source_rgb(0.92, 0.50, 0.55); c.fill(); c.restore()
        c.save(); c.translate(0, 60); c.scale(mw, mh); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*LINE); c.set_line_width(3.5); c.stroke()
    else:
        c.set_source_rgb(*LINE); c.set_line_width(4.5); c.set_line_cap(1)
        c.move_to(-14, 62); c.curve_to(-6, 57, 6, 57, 14, 62); c.stroke()


def hair_front(c, spec):
    col = spec["hair"]
    if spec["hairstyle"] == "curly":
        bumps = [(math.cos(a) * 84, -52 - math.sin(a) * 52) for a in np.linspace(0.05, math.pi - 0.05, 9)]
        def p():
            c.move_to(-88, -30); c.curve_to(-92, -120, 92, -120, 88, -30)
            c.curve_to(60, -58, -60, -58, -88, -30); c.close_path()
            for bx, by in bumps: c.new_sub_path(); c.arc(bx, by, 23, 0, 2 * math.pi)
        outline_fill(c, p, col)
        c.set_source_rgb(*darker(col, 0.6)); c.set_line_width(3)
        for bx, by in bumps[1:-1]:
            c.arc(bx, by + 4, 11, 0.3, 2.6); c.stroke()
    else:
        def p():
            c.move_to(-92, 0); c.curve_to(-104, -150, 74, -158, 93, -15)
            c.curve_to(64, -70, 14, -76, -22, -60); c.curve_to(-55, -45, -78, -25, -92, 0); c.close_path()
        outline_fill(c, p, col)
        c.set_source_rgb(*darker(col, 1.35)); c.set_line_width(4); c.set_line_cap(1)
        c.move_to(-50, -88); c.curve_to(-20, -100, 20, -100, 50, -86); c.stroke()


def hair_back(c, spec):
    if spec["hairstyle"] != "long": return
    def p():
        c.move_to(-92, HEAD_Y - 40); c.curve_to(-108, HEAD_Y + 60, -118, HEAD_Y + 150, -100, HEAD_Y + 200)
        c.line_to(100, HEAD_Y + 200); c.curve_to(118, HEAD_Y + 150, 108, HEAD_Y + 60, 92, HEAD_Y - 40); c.close_path()
    outline_fill(c, p, darker(spec["hair"], 0.85))


def torso(c, spec):
    top = spec["top"]
    def p():
        c.move_to(-96, -462); c.curve_to(-96, -492, -80, -500, -58, -500); c.line_to(58, -500)
        c.curve_to(80, -500, 96, -492, 96, -462); c.line_to(82, -250); c.line_to(-82, -250); c.close_path()
    if spec["outfit"] == "hoodie":
        outline_fill(c, p, top)
        c.save(); p(); c.clip(); c.rectangle(42, -520, 80, 300); c.set_source_rgb(*darker(top)); c.fill(); c.restore()
        # pocket + strings
        c.set_source_rgb(*LINE); c.set_line_width(4)
        c.move_to(-55, -265); c.line_to(-42, -340); c.line_to(42, -340); c.line_to(55, -265); c.stroke()
        def hood():
            c.save(); c.translate(0, -490); c.scale(72, 26); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        outline_fill(c, hood, darker(top, 0.85))
        c.set_source_rgb(0.95, 0.93, 0.88); c.set_line_width(5); c.set_line_cap(1)
        for sx in (-1, 1):
            c.move_to(sx * 20, -470); c.line_to(sx * 25, -395); c.stroke()
    else:
        outline_fill(c, p, spec["shirt"])
        for sx in (-1, 1):
            def panel(sx=sx):
                c.move_to(sx * 96, -462); c.curve_to(sx * 96, -492, sx * 80, -500, sx * 58, -500)
                c.line_to(sx * 28, -500); c.line_to(sx * 4, -380); c.line_to(sx * 6, -250); c.line_to(sx * 82, -250)
                c.close_path()
            outline_fill(c, panel, top, OW * 0.8)
        c.save(); p(); c.clip(); c.rectangle(46, -520, 80, 300); c.set_source_rgba(0, 0, 0, 0.18); c.fill(); c.restore()
        for by in (-350, -310, -270):
            c.arc(-14, by, 5, 0, 2 * math.pi); c.set_source_rgb(0.92, 0.85, 0.70); c.fill_preserve()
            c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()


def legs(c, spec):
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: c.rectangle(sx * 38 - 32, -258, 64, 245), spec["pants"])
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: (c.save(), c.translate(sx * 44, -6), c.scale(48, 18),
                                       c.arc(0, 0, 1, 0, 2 * math.pi), c.restore()), spec["shoes"])


def arm(c, spec, pts):
    sh, el, hd = pts
    def p(): c.move_to(*sh); c.line_to(*el); c.line_to(*hd)
    c.set_line_cap(1); c.set_line_join(1)
    p(); c.set_source_rgb(*LINE); c.set_line_width(46 + OW * 2); c.stroke()
    p(); c.set_source_rgb(*darker(spec["top"], 0.92)); c.set_line_width(46); c.stroke()
    outline_fill(c, lambda: c.arc(hd[0], hd[1], 24, 0, 2 * math.pi), spec["skin"])


def character(c, spec, x, y, s, ex, arms, t, sweat=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    br = 1 + math.sin(t * 2.1) * 0.010
    hair_back(c, spec)
    legs(c, spec)
    c.save(); c.translate(0, -250); c.scale(1, br); c.translate(0, 250); torso(c, spec); c.restore()
    bob = math.sin(t * 2.1 + 0.6) * 2.2
    # neck
    def neck(): c.rectangle(-24, -540 + bob, 48, 50)
    outline_fill(c, neck, spec["skin"])
    c.rectangle(-24, -540 + bob, 48, 22); c.set_source_rgba(0.3, 0.12, 0.1, 0.25); c.fill()
    # head
    c.save(); c.translate(0, HEAD_Y + bob); c.rotate(math.sin(t * 0.9) * 0.02)
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: c.arc(sx * 86, 8, 17, 0, 2 * math.pi), spec["skin"])
    outline_fill(c, lambda: head_path(c), spec["skin"])
    soft_shade(c, lambda: head_path(c), -48, -50, 85, 175, 0.3)
    face(c, spec, ex)
    hair_front(c, spec)
    if sweat:
        for i, (sx, sy, ph) in enumerate([(-100, -40, 0.0), (104, -55, 0.55), (-112, 30, 0.3)]):
            k = ((t * 0.8 + ph) % 1.0)
            dy, a = k * 45, 1 - ease((k - 0.6) / 0.4)
            c.save(); c.translate(sx, sy + dy); c.scale(0.9, 0.9)
            c.move_to(0, -24); c.curve_to(6, -10, 14, 0, 14, 8); c.curve_to(14, 18, -14, 18, -14, 8)
            c.curve_to(-14, 0, -6, -10, 0, -24); c.close_path()
            c.set_source_rgba(0.62, 0.85, 1.0, a); c.fill_preserve()
            c.set_source_rgba(*LINE, a); c.set_line_width(3); c.stroke()
            c.arc(-5, 6, 3.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
            c.restore()
    c.restore()
    for pts in arms: arm(c, spec, pts)
    c.restore()


# ---------------------------------------------------------------- set
DOOR = (1160, 150, 1540, 880)


def room(c, t):
    c.set_source_rgb(0.11, 0.15, 0.25); c.paint()
    for y in range(0, 880, 46):
        c.rectangle(0, y, W, 4); c.set_source_rgb(0.06, 0.08, 0.15); c.fill()
        c.rectangle(0, y + 4, W, 2); c.set_source_rgba(1, 1, 1, 0.04); c.fill()
    x0, y0, x1, y1 = DOOR
    g = cairo.RadialGradient((x0 + x1) / 2, y0 + 300, 50, (x0 + x1) / 2, y0 + 300, 700)
    g.add_color_stop_rgba(0, 1.0, 0.72, 0.35, 0.35); g.add_color_stop_rgba(1, 1.0, 0.72, 0.35, 0)
    c.set_source(g); c.paint()
    # floor
    c.rectangle(0, 880, W, H - 880); c.set_source_rgb(0.15, 0.11, 0.11); c.fill()
    for y in (905, 945, 1000, 1065):
        c.rectangle(0, y, W, 3); c.set_source_rgb(0.09, 0.06, 0.07); c.fill()
    # door frame + glow
    c.rectangle(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 26); c.set_source_rgb(0.22, 0.16, 0.12); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    lg = cairo.LinearGradient(0, y0, 0, y1)
    lg.add_color_stop_rgb(0, 0.98, 0.78, 0.45); lg.add_color_stop_rgb(1, 0.86, 0.52, 0.22)
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(lg); c.fill()
    c.rectangle(x0 + 40, y0 + 60, 150, 190); c.set_source_rgba(0.8, 0.45, 0.18, 0.35); c.fill()
    # light spill on floor
    c.move_to(x0, y1); c.line_to(x1, y1); c.line_to(1780, H); c.line_to(980, H); c.close_path()
    sg = cairo.LinearGradient(0, y1, 0, H)
    sg.add_color_stop_rgba(0, 1, 0.75, 0.4, 0.45); sg.add_color_stop_rgba(1, 1, 0.75, 0.4, 0.05)
    c.set_source(sg); c.fill()


def vignette(c):
    g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.68)
    c.set_source(g); c.paint()


_rng = np.random.default_rng(3)
_n = _rng.integers(0, 256, (256, 256), dtype=np.uint8)
_arr = np.zeros((256, 256, 4), np.uint8)
_arr[..., 0] = _arr[..., 1] = _arr[..., 2] = _n; _arr[..., 3] = 255
GRAIN = cairo.ImageSurface.create_for_data(_arr, cairo.FORMAT_ARGB32, 256, 256)


def grain(c, i):
    pat = cairo.SurfacePattern(GRAIN); pat.set_extend(cairo.EXTEND_REPEAT)
    m = cairo.Matrix(); m.translate((i * 37) % 256, (i * 91) % 256); pat.set_matrix(m)
    c.save(); c.set_operator(cairo.OPERATOR_OVERLAY); c.set_source(pat); c.paint_with_alpha(0.07); c.restore()


# ---------------------------------------------------------------- overlays
def title(c, t, words=(("NOT", (1, 1, 1)), ("MY", (1, 1, 1)), ("HOUSE.", (0.91, 0.15, 0.16))), x=70, y=225):
    c.select_font_face("Anton", 0, 0); c.set_font_size(170)
    for k, (word, col) in enumerate(words):
        e = c.text_extents(word)
        s = back_out((t - 0.3 - k * 0.18) / 0.3)
        if s > 0.001:
            c.save(); c.translate(x + e.width / 2, y - e.height / 2); c.rotate(-0.03); c.scale(s, s)
            c.translate(-e.width / 2 - e.x_bearing, e.height / 2)
            c.move_to(9, 9); c.text_path(word); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
            c.move_to(0, 0); c.text_path(word); c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(16)
            c.set_line_join(1); c.stroke()
            c.move_to(0, 0); c.text_path(word); c.set_source_rgb(*col); c.fill()
            c.restore()
        x += e.x_advance + 30


def bubble(c, t, t0, t1, text, x, y, w, h, tail):
    if t < t0 or t > t1 + 0.25: return
    s = back_out((t - t0) / 0.28) if t < t1 else 1 - ease((t - t1) / 0.25)
    if s <= 0.001: return
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(s, s); c.translate(-x - w / 2, -y - h / 2)
    r = 28
    def p():
        c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
        c.move_to(x + 40, y + h - 40); c.line_to(*tail); c.line_to(x + 80, y + h - 5); c.close_path()
    p(); c.set_source_rgb(*LINE); c.set_line_width(8); c.set_line_join(1); c.stroke()
    c.set_source_rgb(1, 1, 1)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.fill()
    c.move_to(x + 40, y + h - 40); c.line_to(*tail); c.line_to(x + 80, y + h - 5); c.close_path(); c.fill()
    c.select_font_face("Inter", 0, 1); c.set_font_size(38); c.set_source_rgb(*LINE)
    n = int(len(text) * clamp((t - t0) / 1.0))
    shown = text[:n]
    for li, line in enumerate(shown.split("\n")):
        c.move_to(x + 30, y + 58 + li * 48); c.show_text(line)
    c.restore()


# ---------------------------------------------------------------- shot
DEV_CHEEKS = [((-88, -470), (-150, -360), (-82, -575)), ((88, -470), (150, -360), (82, -575))]
DEV_HEAD = [((-88, -470), (-175, -600), (-70, -735)), ((88, -470), (175, -600), (70, -735))]
NORA_CROSS = [((88, -470), (100, -330), (-48, -372)), ((-88, -470), (-100, -330), (50, -380))]


def blink(t, times):
    return any(0 <= t - b < 0.14 for b in times)


def frame(i, thumb=False):
    t = i / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    z = 1.0 + 0.07 * ease(t / DUR)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2 + math.sin(t * 0.4) * 6, -H / 2)
    room(c, t)
    # Nora in the doorway
    talking = 3.6 <= t <= 6.0
    nora_ex = dict(lid=0.42, look=(-0.6, 0.1), brow=(-6 - 4 * ease((t - 3.2) / 0.4), 4), blink=blink(t, [2.2, 6.6]),
                   mouth=(0.35 + 0.35 * abs(math.sin(t * 13))) if talking else 0.0)
    character(c, NORA, 1350, 878, 0.95, nora_ex, NORA_CROSS, t)
    # Dev in the foreground
    k = ease((t - 6.3) / 0.45)
    arms = [(lerp_pt(a[0], b[0], k), lerp_pt(a[1], b[1], k), lerp_pt(a[2], b[2], k)) for a, b in zip(DEV_CHEEKS, DEV_HEAD)]
    lookx = 0.7 if 1.8 < t < 6.2 else (-0.2 if t > 6.4 else 0.2)
    dev_ex = dict(lid=0.0, look=(lookx, 0.0), brow=(16, 6), blink=blink(t, [1.5, 4.9]), mouth=0.75, wide=True,
                  stubble=True)
    character(c, DEV, 580, 1460, 1.55, dev_ex, arms, t, sweat=True)
    c.restore()
    vignette(c)
    if not thumb:
        bubble(c, t, 3.6, 6.2, "You don't live\nhere anymore.", 1545, 150, 335, 140, (1420, 310))
    title(c, t if not thumb else 9)
    grain(c, i)
    if not thumb:
        if t < 0.5: c.set_source_rgba(0, 0, 0, 1 - ease(t / 0.5)); c.paint()
        if t > DUR - 0.6: c.set_source_rgba(0, 0, 0, ease((t - DUR + 0.6) / 0.6)); c.paint()
    return surf


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    if mode == "thumb":
        frame(int(2.6 * FPS), thumb=True).write_to_png("thumbnail.png"); sys.exit()
    if mode == "stills":
        for ts in map(float, sys.argv[2:]): frame(int(ts * FPS)).write_to_png(f"still_{ts}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "not_my_house.mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(bytes(frame(i).get_data()))
    p.stdin.close(); p.wait()
