"""flat-drama-cartoons engine.

Flat cartoon drama look: big rounded heads, thick dark outlines, heavy eyelids,
thick brows, mitten hands, dark moody rooms, bold condensed thumbnail titles.
Everything is drawn with pycairo and piped to ffmpeg. Stage is 1920x1080 (16:9).

Typical use (see examples/episode_demo.py):

    from engine import *
    DEV = make_char("Dev", skin=SKIN["tan"], hair=HAIR["black"], hairstyle="curly",
                    top=COL["mustard"], outfit="hoodie", stubble=True)
    def s1(c, t): hallway(c, t); character(c, DEV, 600, FLOOR, 1.0, t, "shocked", "cheeks", sweat=True)
    shots = [Shot(4, s1, overlay=lambda c, t: bubble(c, t, 0.5, 3.5, "Who are you?", 1300, 120, (1200, 300)))]
    main(shots, "episode.mp4")
"""
import cairo, math, random, subprocess, sys, os, shutil
from contextlib import contextmanager
import numpy as np

W, H, FPS = 1920, 1080, 30
FLOOR = 880                     # default floor line for full-body characters
HORIZON = FLOOR - 55           # where wall meets floor in the sets; feet at FLOOR stand inside the floor plane
LINE = (0.09, 0.08, 0.10)       # outline colour (near-black, never pure black)
OW = 5.0                        # outline half-width in character units
TITLE_FONT, TEXT_FONT = "Anton", "Inter"


# ======================================================================= utils
def clamp(t, a=0.0, b=1.0): return max(a, min(b, t))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def back_out(t): t = clamp(t); c = 2.2; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k
def lerp_pt(p, q, k): return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))
def shade(col, f=0.78): return tuple(clamp(x * f) for x in col[:3])
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def window(t, t0, t1, fin=0.25, fout=0.25):
    """0->1->0 envelope for something visible between t0 and t1."""
    return min(ease((t - t0) / fin), 1 - ease((t - t1) / fout))


def outline_fill(c, path_fn, col, width=OW):
    """Stroke the path thick in LINE, then fill on top. Overlapping parts merge cleanly."""
    path_fn(); c.set_source_rgb(*LINE); c.set_line_width(width * 2); c.set_line_join(1); c.set_line_cap(1); c.stroke()
    path_fn(); c.set_source_rgb(*col); c.fill()


def ellipse(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(max(rx, 0.001), max(ry, 0.001)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def check_fonts():
    try:
        out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        return
    if TITLE_FONT not in out:
        print(f"[engine] warning: font '{TITLE_FONT}' not installed; run scripts/setup_fonts.sh", file=sys.stderr)


# ======================================================================= palettes
SKIN = dict(pale=(0.97, 0.84, 0.72), light=(0.95, 0.79, 0.65), tan=(0.80, 0.58, 0.42),
            brown=(0.62, 0.42, 0.28), dark=(0.40, 0.26, 0.18))
HAIR = dict(black=(0.12, 0.09, 0.08), brown=(0.30, 0.17, 0.11), lightbrown=(0.48, 0.32, 0.18),
            blonde=(0.86, 0.70, 0.40), red=(0.62, 0.26, 0.12), grey=(0.62, 0.62, 0.64))
COL = dict(mustard=(0.86, 0.64, 0.17), red=(0.66, 0.16, 0.19), navy=(0.18, 0.26, 0.52),
           blue=(0.24, 0.36, 0.66), green=(0.30, 0.42, 0.30), olive=(0.42, 0.44, 0.26),
           black=(0.14, 0.14, 0.16), grey=(0.46, 0.47, 0.50), white=(0.92, 0.91, 0.88),
           purple=(0.42, 0.26, 0.52), teal=(0.16, 0.50, 0.52), pink=(0.88, 0.52, 0.62),
           brown=(0.45, 0.30, 0.20), denim=(0.22, 0.28, 0.42), charcoal=(0.20, 0.22, 0.27))


def make_char(name, skin=SKIN["light"], hair=HAIR["brown"], hairstyle="short", top=COL["blue"],
              outfit="sweater", shirt=COL["white"], pants=COL["charcoal"], shoes=(0.13, 0.11, 0.11),
              stubble=False, brow=None, build=1.0, face_shade=0.3):
    """hairstyle: short, curly, spiky, long, bun, bald.  outfit: sweater, hoodie, cardigan, jacket, tshirt.
    build: torso width multiplier (0.85 slim .. 1.2 broad). face_shade: 0 flat .. 0.5 strong side shadow."""
    return dict(name=name, skin=skin, hair=hair, hairstyle=hairstyle, top=top, outfit=outfit, shirt=shirt,
                pants=pants, shoes=shoes, stubble=stubble, brow=brow or shade(hair, 0.85), build=build,
                seed=sum(map(ord, name)), face_shade=face_shade, iris=(0.33, 0.20, 0.12))


# ======================================================================= expressions
# lid: 0 open .. 1 closed.  brow: (inner lift, outer lift), +up.  mouth: line/frown/smile/smirk/grin/o
EXPR = {
    "neutral":     dict(lid=0.15, brow=(0, 0), mouth="line"),
    "unimpressed": dict(lid=0.42, brow=(-6, 4), mouth="frown"),
    "angry":       dict(lid=0.30, brow=(-14, 8), mouth="frown"),
    "furious":     dict(lid=0.20, brow=(-16, 10), mouth="o", open=0.6),
    "shocked":     dict(lid=0.0, brow=(16, 6), mouth="o", open=0.75, wide=True),
    "scared":      dict(lid=0.0, brow=(18, -2), mouth="o", open=0.4, wide=True),
    "sad":         dict(lid=0.35, brow=(14, -4), mouth="frown"),
    "crying":      dict(lid=0.45, brow=(16, -4), mouth="o", open=0.35, tears=True),
    "smug":        dict(lid=0.38, brow=(-2, 10), mouth="smirk"),
    "happy":       dict(lid=0.10, brow=(6, 4), mouth="grin"),
    "smile":       dict(lid=0.15, brow=(4, 2), mouth="smile"),
    "confused":    dict(lid=0.15, brow=(10, -8), mouth="line"),
    "tired":       dict(lid=0.55, brow=(4, -2), mouth="line"),
}


# ======================================================================= poses
# Each pose = [screen-left arm, screen-right arm], each arm = (shoulder, elbow, hand) in char units.
_SL, _SR = (-88, -470), (88, -470)
POSES = {
    "idle":      [(_SL, (-104, -352), (-100, -238)), (_SR, (104, -352), (100, -238))],
    "hips":      [(_SL, (-158, -372), (-84, -278)), (_SR, (158, -372), (84, -278))],
    "cheeks":    [(_SL, (-150, -360), (-82, -575)), (_SR, (150, -360), (82, -575))],
    "head":      [(_SL, (-175, -600), (-70, -735)), (_SR, (175, -600), (70, -735))],
    "crossed":   [(_SR, (100, -330), (-48, -372)), (_SL, (-100, -330), (50, -380))],
    "point_r":   [(_SL, (-104, -352), (-100, -238)), (_SR, (205, -462), (325, -455))],
    "point_l":   [(_SR, (104, -352), (100, -238)), (_SL, (-205, -462), (-325, -455))],
    "point_out": [(_SL, (-104, -352), (-100, -238)), (_SR, (150, -380), (40, -330))],
    "wave":      [(_SL, (-104, -352), (-100, -238)), (_SR, (180, -540), (200, -690))],
    "shrug":     [(_SL, (-150, -372), (-225, -448)), (_SR, (150, -372), (225, -448))],
    "phone":     [(_SL, (-104, -352), (-100, -238)), (_SR, (130, -345), (30, -405))],
    "phone_ear": [(_SL, (-104, -352), (-100, -238)), (_SR, (165, -470), (92, -600))],
    "facepalm":  [(_SL, (-104, -352), (-100, -238)), (_SR, (135, -440), (22, -610))],
    "fists":     [(_SL, (-140, -360), (-120, -250)), (_SR, (140, -360), (120, -250))],
    "beg":       [(_SL, (-120, -350), (-25, -400)), (_SR, (120, -350), (25, -400))],
}


def pose_blend(a, b, k):
    a = POSES[a] if isinstance(a, str) else a
    b = POSES[b] if isinstance(b, str) else b
    return [tuple(lerp_pt(p, q, k) for p, q in zip(arm_a, arm_b)) for arm_a, arm_b in zip(a, b)]


def pose_track(t, keys, dur=0.45):
    """keys = [(time, pose_name), ...] sorted. Eases dur seconds into each new pose."""
    cur = keys[0][1]; out = POSES[cur] if isinstance(cur, str) else cur
    for i in range(1, len(keys)):
        tk, pk = keys[i]
        if t >= tk:
            out = pose_blend(keys[i - 1][1], pk, ease((t - tk) / dur)) if t < tk + dur else (POSES[pk] if isinstance(pk, str) else pk)
    return out


def expr_track(t, keys):
    """keys = [(time, expr_name), ...]; hard switches (cartoon style)."""
    cur = keys[0][1]
    for tk, ek in keys:
        if t >= tk: cur = ek
    return cur


# ======================================================================= character parts
HEAD_Y = -620


def head_path(c):
    c.move_to(-85, 10); c.line_to(-85, -40)
    c.curve_to(-85, -95, -50, -100, 0, -100); c.curve_to(50, -100, 85, -95, 85, -40)
    c.line_to(85, 10); c.curve_to(85, 62, 45, 96, 0, 96); c.curve_to(-45, 96, -85, 62, -85, 10)
    c.close_path()


def soft_shade(c, path_fn, cx, cy, r0, r1, alpha=0.38, col=(0.25, 0.10, 0.08)):
    c.save(); path_fn(); c.clip()
    g = cairo.RadialGradient(cx, cy, r0, cx, cy, r1)
    g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, alpha)
    c.set_source(g); c.paint(); c.restore()


def _eye(c, x, y, lid, look, skin, wide, iris=(0.33, 0.20, 0.12)):
    w, h = (27, 19) if wide else (27, 16)
    def almond():
        c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y)
        c.curve_to(x + w * 0.5, y + h * 1.15, x - w * 0.5, y + h * 1.15, x - w, y); c.close_path()
    almond(); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); almond(); c.clip()
    ix, iy = x + look[0] * w * 0.42, y + 2 + look[1] * 5
    ir = 8 if wide else 11
    c.arc(ix, iy, ir, 0, 2 * math.pi); c.set_source_rgb(*iris); c.fill()
    c.arc(ix, iy, ir * 0.5, 0, 2 * math.pi); c.set_source_rgb(0.05, 0.04, 0.04); c.fill()
    c.arc(ix + ir * 0.35, iy - ir * 0.35, ir * 0.25, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    ly = y - h * 1.1 + lid * h * 2.3
    if lid > 0.02:
        c.rectangle(x - w - 2, y - h * 2, w * 2 + 4, ly - (y - h * 2)); c.set_source_rgb(*skin); c.fill()
    c.restore()
    almond(); c.set_source_rgb(*LINE); c.set_line_width(2.5); c.stroke()
    c.set_line_width(6.5); c.set_line_cap(1)
    if lid > 0.02:
        c.move_to(x - w + 2, ly + 1); c.curve_to(x - 8, ly - 3, x + 8, ly - 3, x + w - 1, ly + 1)
    else:
        c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y)
    c.stroke()


def _mouth(c, ex, talk_open):
    kind = "o" if talk_open is not None else ex.get("mouth", "line")
    opn = talk_open if talk_open is not None else ex.get("open", 0.5)
    c.set_line_cap(1); c.set_line_join(1)
    if kind == "o":
        mw, mh = 13 + opn * 4, 5 + opn * 16
        ellipse(c, 0, 60, mw, mh); c.set_source_rgb(0.42, 0.10, 0.12); c.fill_preserve()
        c.save(); c.clip(); c.arc(0, 60 + mh * 0.9, mw * 0.8, 0, 2 * math.pi)
        c.set_source_rgb(0.92, 0.50, 0.55); c.fill(); c.restore()
        ellipse(c, 0, 60, mw, mh); c.set_source_rgb(*LINE); c.set_line_width(3.5); c.stroke()
    elif kind == "grin":
        c.move_to(-26, 54); c.curve_to(-18, 84, 18, 84, 26, 54); c.close_path()
        c.set_source_rgb(0.42, 0.10, 0.12); c.fill_preserve()
        c.save(); c.clip(); c.rectangle(-30, 50, 60, 11); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        c.move_to(-26, 54); c.curve_to(-18, 84, 18, 84, 26, 54); c.close_path()
        c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
    else:
        c.set_source_rgb(*LINE); c.set_line_width(4.5)
        if kind == "frown": c.move_to(-15, 64); c.curve_to(-6, 56, 6, 56, 15, 64)
        elif kind == "smile": c.move_to(-20, 56); c.curve_to(-8, 68, 8, 68, 20, 56)
        elif kind == "smirk": c.move_to(-16, 62); c.curve_to(-2, 64, 10, 60, 20, 52)
        else: c.move_to(-14, 61); c.line_to(14, 61)
        c.stroke()


def _face(c, spec, ex, blink, look, talk_open, t):
    skin = spec["skin"]
    lid = 1.0 if blink else ex.get("lid", 0.15)
    for sx in (-1, 1):
        _eye(c, sx * 38, -6, lid, look, skin, ex.get("wide", False), spec.get("iris", (0.33, 0.20, 0.12)))
    bi, bo = ex.get("brow", (0, 0))
    c.set_source_rgb(*spec["brow"]); c.set_line_width(10); c.set_line_cap(1)
    for sx in (-1, 1):
        mid = (bi + bo) / 2
        c.move_to(sx * 14, -40 - bi); c.curve_to(sx * 30, -46 - mid, sx * 45, -46 - mid, sx * 62, -38 - bo); c.stroke()
    c.set_source_rgb(*shade(skin, 0.55)); c.set_line_width(4)
    c.move_to(5, 4); c.curve_to(6, 18, 9, 28, 2, 31); c.curve_to(-2, 32, -6, 31, -8, 29); c.stroke()
    if spec["stubble"]:
        rnd = random.Random(spec["seed"])
        c.set_source_rgba(0.22, 0.16, 0.14, 0.33)
        for _ in range(75):
            a = rnd.uniform(0.15, math.pi - 0.15); r = rnd.uniform(0.62, 0.95)
            c.arc(math.cos(a) * 80 * r, 40 + math.sin(a) * 52 * r, 1.6, 0, 2 * math.pi); c.fill()
    _mouth(c, ex, talk_open)
    if ex.get("tears"):
        for sx in (-1, 1):
            k = (t * 0.9 + (0.5 if sx > 0 else 0)) % 1.0
            c.set_source_rgba(0.55, 0.80, 1.0, 0.9); c.set_line_width(7); c.set_line_cap(1)
            c.move_to(sx * 40, 12); c.line_to(sx * 42, 12 + 18 + k * 45); c.stroke()


def _hair_front(c, spec):
    col, st = spec["hair"], spec["hairstyle"]
    if st == "bald":
        c.set_source_rgba(1, 1, 1, 0.18); ellipse(c, -30, -75, 24, 10); c.fill(); return
    if st == "curly":
        bumps = [(math.cos(a) * 84, -52 - math.sin(a) * 52) for a in np.linspace(0.05, math.pi - 0.05, 9)]
        def p():
            c.move_to(-88, -30); c.curve_to(-92, -120, 92, -120, 88, -30)
            c.curve_to(60, -58, -60, -58, -88, -30); c.close_path()
            for bx, by in bumps: c.new_sub_path(); c.arc(bx, by, 23, 0, 2 * math.pi)
        outline_fill(c, p, col)
        c.set_source_rgb(*shade(col, 0.6)); c.set_line_width(3)
        for bx, by in bumps[1:-1]: c.arc(bx, by + 4, 11, 0.3, 2.6); c.stroke()
    elif st == "spiky":
        def p():
            c.move_to(-92, -20)
            pts = [(-100, -95), (-70, -85), (-62, -160), (-30, -105), (-5, -175), (20, -110),
                   (55, -165), (60, -100), (105, -120), (92, -20)]
            for px, py in pts: c.line_to(px, py)
            c.curve_to(60, -62, -30, -55, -92, -20); c.close_path()
        outline_fill(c, p, col)
    elif st in ("long", "bun"):
        def p():
            c.move_to(-92, 0); c.curve_to(-104, -150, 74, -158, 93, -15)
            c.curve_to(64, -70, 14, -76, -22, -60); c.curve_to(-55, -45, -78, -25, -92, 0); c.close_path()
        if st == "bun":
            outline_fill(c, lambda: c.arc(0, -125, 42, 0, 2 * math.pi), col)
        outline_fill(c, p, col)
        c.set_source_rgb(*shade(col, 1.35)); c.set_line_width(4); c.set_line_cap(1)
        c.move_to(-50, -90); c.curve_to(-20, -102, 20, -102, 50, -88); c.stroke()
    else:  # short, neat with side fringe
        def p():
            c.move_to(-90, -15); c.curve_to(-100, -140, 100, -140, 90, -15)
            c.curve_to(80, -55, 40, -70, 10, -62); c.curve_to(-20, -72, -60, -60, -90, -15); c.close_path()
        outline_fill(c, p, col)
        c.set_source_rgb(*shade(col, 0.65)); c.set_line_width(3.5); c.set_line_cap(1)
        c.move_to(-35, -100); c.curve_to(-20, -85, 0, -72, 10, -64); c.stroke()


def _hair_back(c, spec):
    if spec["hairstyle"] != "long": return
    def p():
        c.move_to(-92, HEAD_Y - 40); c.curve_to(-108, HEAD_Y + 60, -118, HEAD_Y + 150, -100, HEAD_Y + 200)
        c.line_to(100, HEAD_Y + 200); c.curve_to(118, HEAD_Y + 150, 108, HEAD_Y + 60, 92, HEAD_Y - 40); c.close_path()
    outline_fill(c, p, shade(spec["hair"], 0.85))


def _torso(c, spec):
    top, b = spec["top"], spec["build"]
    sw, hw = 96 * b, 82 * b
    def p():
        c.move_to(-sw, -462); c.curve_to(-sw, -492, -sw + 16, -500, -sw + 38, -500); c.line_to(sw - 38, -500)
        c.curve_to(sw - 16, -500, sw, -492, sw, -462); c.line_to(hw, -250); c.line_to(-hw, -250); c.close_path()
    def side_shadow(alpha=None):
        c.save(); p(); c.clip(); c.rectangle(sw * 0.45, -520, 200, 300)
        if alpha: c.set_source_rgba(0, 0, 0, alpha)
        else: c.set_source_rgb(*shade(top))
        c.fill(); c.restore()
    o = spec["outfit"]
    if o in ("cardigan", "jacket"):
        outline_fill(c, p, spec["shirt"])
        for sx in (-1, 1):
            def panel(sx=sx):
                c.move_to(sx * sw, -462); c.curve_to(sx * sw, -492, sx * (sw - 16), -500, sx * (sw - 38), -500)
                c.line_to(sx * 28, -500); c.line_to(sx * (4 if o == "cardigan" else 30), -380)
                c.line_to(sx * (6 if o == "cardigan" else 38), -250); c.line_to(sx * hw, -250); c.close_path()
            outline_fill(c, panel, top, OW * 0.8)
        side_shadow(0.18)
        if o == "cardigan":
            for by in (-350, -310, -270):
                c.arc(-14, by, 5, 0, 2 * math.pi); c.set_source_rgb(0.92, 0.85, 0.70); c.fill_preserve()
                c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
        else:
            c.set_source_rgb(*LINE); c.set_line_width(3)
            for sx in (-1, 1): c.move_to(sx * 28, -500); c.line_to(sx * 55, -440); c.line_to(sx * 22, -420); c.stroke()
    else:
        outline_fill(c, p, top); side_shadow()
        c.set_source_rgb(*LINE); c.set_line_width(4); c.set_line_cap(1)
        if o == "hoodie":
            c.move_to(-55, -265); c.line_to(-42, -340); c.line_to(42, -340); c.line_to(55, -265); c.stroke()
            outline_fill(c, lambda: ellipse(c, 0, -490, 72, 26), shade(top, 0.85))
            c.set_source_rgb(0.95, 0.93, 0.88); c.set_line_width(5)
            for sx in (-1, 1): c.move_to(sx * 20, -470); c.line_to(sx * 25, -395); c.stroke()
        elif o == "sweater":
            for by in (-470, -440, -410):
                c.arc(0, by, 4.5, 0, 2 * math.pi); c.set_source_rgb(*shade(top, 1.6)); c.fill_preserve()
                c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
            c.set_source_rgb(*shade(top, 0.7)); c.set_line_width(6)
            c.move_to(-hw + 6, -262); c.line_to(hw - 6, -262); c.stroke()
        elif o == "tshirt":
            c.move_to(-30, -500); c.curve_to(-20, -478, 20, -478, 30, -500); c.stroke()


def _legs(c, spec, walk):
    for i, sx in enumerate((-1, 1)):
        a = 0 if walk is None else math.sin(walk + i * math.pi) * 0.22
        c.save(); c.translate(sx * 38, -250); c.rotate(a)
        outline_fill(c, lambda: c.rectangle(-32, -8, 64, 245), spec["pants"])
        outline_fill(c, lambda: ellipse(c, sx * 6, 244, 48, 18), spec["shoes"])
        c.restore()


def _legs_seated(c, spec):
    for sx in (-1, 1):
        def p(sx=sx): c.move_to(sx * 38, -62); c.line_to(sx * 165, -34); c.line_to(-sx * 20, -20)
        c.set_line_cap(1); c.set_line_join(1)
        p(); c.set_source_rgb(*LINE); c.set_line_width(62 + OW * 2); c.stroke()
        p(); c.set_source_rgb(*spec["pants"]); c.set_line_width(62); c.stroke()
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: ellipse(c, -sx * 38, -16, 36, 16), spec["shoes"])


def _arm(c, spec, arm, prop=None):
    sh, el, hd = arm
    def p(): c.move_to(*sh); c.line_to(*el); c.line_to(*hd)
    c.set_line_cap(1); c.set_line_join(1)
    p(); c.set_source_rgb(*LINE); c.set_line_width(46 + OW * 2); c.stroke()
    if spec["outfit"] == "tshirt":
        p(); c.set_source_rgb(*spec["skin"]); c.set_line_width(42); c.stroke()
        mid = lerp_pt(sh, el, 0.55)
        c.move_to(*sh); c.line_to(*mid); c.set_source_rgb(*LINE); c.set_line_width(54); c.stroke()
        c.move_to(*sh); c.line_to(*mid); c.set_source_rgb(*shade(spec["top"], 0.92)); c.set_line_width(46); c.stroke()
    else:
        p(); c.set_source_rgb(*shade(spec["top"], 0.92)); c.set_line_width(46); c.stroke()
    if prop in ("phone", "phone_off"):
        c.save(); c.translate(hd[0], hd[1] - 10); c.rotate(-0.15)
        outline_fill(c, lambda: rrect(c, -22, -40, 44, 76, 8), (0.12, 0.12, 0.14), 3)
        rrect(c, -16, -33, 32, 60, 4)
        c.set_source_rgb(*((0.55, 0.78, 0.98) if prop == "phone" else (0.06, 0.06, 0.08))); c.fill()
        c.restore()
    outline_fill(c, lambda: c.arc(hd[0], hd[1], 24, 0, 2 * math.pi), spec["skin"])


def character(c, spec, x, y=FLOOR, s=1.0, t=0.0, expr="neutral", pose="idle", look=(0, 0), talking=False,
              sweat=False, blinks=None, walk=None, prop=None, flip=False, light=None, seated=False):
    """Draw a character with feet at (x, y). s=1 -> about 720px tall.
    expr: EXPR name or dict.  pose: POSES name or arm list (see pose_blend/pose_track).
    look: (-1..1, -1..1) eye + face direction.  talking: animate mouth.  walk: phase (e.g. t*7) or None.
    prop: 'phone' puts a phone in the screen-right hand.  flip: mirror horizontally.
    light: optional (r,g,b,alpha) colour wash, e.g. warm rim from a doorway.
    seated: True -> sitting cross-legged on the floor at y (about 530px tall at s=1)."""
    ex = EXPR[expr] if isinstance(expr, str) else expr
    arms = POSES[pose] if isinstance(pose, str) else pose
    if blinks is None:
        off = (spec["seed"] % 30) / 10
        blink = ((t + off) % 3.4) < 0.14
    else:
        blink = any(0 <= t - b < 0.14 for b in blinks)
    talk_open = (0.25 + 0.45 * abs(math.sin(t * 13 + spec["seed"]))) if talking else None
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    # contact shadow so feet read as planted on the floor
    c.save(); c.translate(0, 6 if not seated else 4); c.scale(1, 0.16)
    c.arc(0, 0, 150 if not seated else 210, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, 0.32); c.fill()
    if walk is not None: c.translate(0, -abs(math.sin(walk)) * 8)
    if seated:
        _legs_seated(c, spec); c.translate(0, 190)
    _hair_back(c, spec)
    if not seated: _legs(c, spec, walk)
    br = 1 + math.sin(t * 2.1 + spec["seed"]) * 0.010
    c.save(); c.translate(0, -250); c.scale(1, br); c.translate(0, 250); _torso(c, spec); c.restore()
    bob = math.sin(t * 2.1 + 0.6 + spec["seed"]) * 2.2
    outline_fill(c, lambda: c.rectangle(-24, -540 + bob, 48, 50), spec["skin"])
    c.rectangle(-24, -540 + bob, 48, 22); c.set_source_rgba(0.3, 0.12, 0.1, 0.25); c.fill()
    c.save(); c.translate(0, HEAD_Y + bob); c.rotate(math.sin(t * 0.9 + spec["seed"]) * 0.02)
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: c.arc(sx * 86, 8, 17, 0, 2 * math.pi), spec["skin"])
    outline_fill(c, lambda: head_path(c), spec["skin"])
    # light from upper-left: soft shadow falls on the far cheek/side, not as a ring round the jaw
    soft_shade(c, lambda: head_path(c), -48 + look[0] * 15, -50, 85, 175, spec["face_shade"], shade(spec["skin"], 0.45))
    lx = -look[0] if flip else look[0]
    c.save(); c.translate(lx * 7, look[1] * 4)
    _face(c, spec, ex, blink, (lx, look[1]), talk_open, t)
    c.restore()
    _hair_front(c, spec)
    if sweat:
        for sx, sy, ph in [(-100, -40, 0.0), (104, -55, 0.55), (-112, 30, 0.3)]:
            k = (t * 0.8 + ph) % 1.0
            a = 1 - ease((k - 0.6) / 0.4)
            c.save(); c.translate(sx, sy + k * 45); c.scale(0.9, 0.9)
            c.move_to(0, -24); c.curve_to(6, -10, 14, 0, 14, 8); c.curve_to(14, 18, -14, 18, -14, 8)
            c.curve_to(-14, 0, -6, -10, 0, -24); c.close_path()
            c.set_source_rgba(0.62, 0.85, 1.0, a); c.fill_preserve()
            c.set_source_rgba(*LINE, a); c.set_line_width(3); c.stroke()
            c.arc(-5, 6, 3.5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
            c.restore()
    c.restore()
    for i, arm in enumerate(arms):
        _arm(c, spec, arm, prop if i == len(arms) - 1 else None)
    c.restore()


# ======================================================================= sets (1920x1080 stage)
def _floor(c, y0, col=(0.15, 0.11, 0.11), lines=(0.09, 0.06, 0.07)):
    c.rectangle(0, y0, W, H - y0); c.set_source_rgb(*col); c.fill()
    for k, y in enumerate((y0 + 25, y0 + 65, y0 + 120, y0 + 185)):
        if y < H: c.rectangle(0, y, W, 3); c.set_source_rgb(*lines); c.fill()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()


def hallway(c, t=0, door_x=1160, door_w=380, open_door=True, wall=(0.11, 0.15, 0.25)):
    """Dark blue plank wall, warm glowing doorway with light spilling on the floor."""
    c.set_source_rgb(*wall); c.paint()
    for y in range(0, HORIZON, 46):
        c.rectangle(0, y, W, 4); c.set_source_rgb(*shade(wall, 0.55)); c.fill()
        c.rectangle(0, y + 4, W, 2); c.set_source_rgba(1, 1, 1, 0.04); c.fill()
    x0, y0, x1, y1 = door_x, 150, door_x + door_w, HORIZON
    if open_door: _glow(c, (x0 + x1) / 2, 450, 700, (1.0, 0.72, 0.35), 0.35)
    _floor(c, HORIZON)
    c.rectangle(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 26); c.set_source_rgb(0.22, 0.16, 0.12); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    if open_door:
        lg = cairo.LinearGradient(0, y0, 0, y1)
        lg.add_color_stop_rgb(0, 0.98, 0.78, 0.45); lg.add_color_stop_rgb(1, 0.86, 0.52, 0.22)
        c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(lg); c.fill()
        c.rectangle(x0 + 40, y0 + 60, 150, 190); c.set_source_rgba(0.8, 0.45, 0.18, 0.35); c.fill()
        c.move_to(x0, y1); c.line_to(x1, y1); c.line_to(x1 + 240, H); c.line_to(x0 - 180, H); c.close_path()
        sg = cairo.LinearGradient(0, y1, 0, H)
        sg.add_color_stop_rgba(0, 1, 0.75, 0.4, 0.45); sg.add_color_stop_rgba(1, 1, 0.75, 0.4, 0.05)
        c.set_source(sg); c.fill()
    else:
        c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(0.30, 0.20, 0.14); c.fill()
        for py in (y0 + 40, y0 + 380):
            c.rectangle(x0 + 40, py, x1 - x0 - 80, 280); c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
        c.arc(x1 - 45, (y0 + y1) / 2, 12, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.70, 0.35); c.fill()


def living_room(c, t=0):
    """Dim teal wallpaper, night window with blinds, couch, floor lamp glow, picture frame."""
    wall = (0.13, 0.20, 0.22)
    c.set_source_rgb(*wall); c.paint()
    for x in range(0, W, 60):
        c.rectangle(x, 0, 22, HORIZON); c.set_source_rgba(0, 0, 0, 0.07); c.fill()
    # window
    wx, wy, ww, wh = 1220, 170, 420, 400
    c.rectangle(wx - 18, wy - 18, ww + 36, wh + 36); c.set_source_rgb(0.85, 0.83, 0.78); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgb(0, 0.05, 0.08, 0.20); g.add_color_stop_rgb(1, 0.14, 0.18, 0.36)
    c.rectangle(wx, wy, ww, wh); c.set_source(g); c.fill()
    c.arc(wx + 300, wy + 110, 45, 0, 2 * math.pi); c.set_source_rgb(0.96, 0.94, 0.82); c.fill()
    for y in range(wy, wy + 170, 17):
        c.rectangle(wx, y, ww, 11); c.set_source_rgb(0.80, 0.78, 0.72); c.fill()
    c.rectangle(wx + ww / 2 - 4, wy, 8, wh); c.set_source_rgb(0.85, 0.83, 0.78); c.fill()
    # lamp
    _glow(c, 1790, 330, 520, (1.0, 0.78, 0.45), 0.30)
    c.rectangle(1784, 380, 12, HORIZON - 380); c.set_source_rgb(*LINE); c.fill()
    c.move_to(1730, 380); c.line_to(1850, 380); c.line_to(1820, 290); c.line_to(1760, 290); c.close_path()
    c.set_source_rgb(0.98, 0.86, 0.60); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    # picture frame
    c.rectangle(400, 180, 300, 210); c.set_source_rgb(0.35, 0.24, 0.16); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    c.rectangle(425, 205, 250, 160); c.set_source_rgb(0.55, 0.66, 0.70); c.fill()
    c.move_to(425, 365); c.line_to(520, 260); c.line_to(590, 330); c.line_to(630, 290); c.line_to(675, 365); c.close_path()
    c.set_source_rgb(0.32, 0.45, 0.38); c.fill()
    _floor(c, HORIZON, (0.20, 0.14, 0.11), (0.12, 0.08, 0.07))
    c.rectangle(0, HORIZON - 18, W, 18); c.set_source_rgb(*shade(wall, 0.6)); c.fill()
    # couch
    cc = (0.44, 0.20, 0.22)
    outline_fill(c, lambda: rrect(c, 230, 560, 640, 220, 40), shade(cc, 0.85))
    outline_fill(c, lambda: rrect(c, 230, 700, 640, 150, 30), cc)
    for ax in (190, 820):
        outline_fill(c, lambda ax=ax: rrect(c, ax, 640, 90, 210, 35), shade(cc, 0.92))
    c.rectangle(260, 850, 20, 30); c.rectangle(820, 850, 20, 30); c.set_source_rgb(*LINE); c.fill()


def kitchen(c, t=0, fridge_open=False, fridge_items=False):
    """Teal checker tile wall, upper cabinets, counter, fridge, cool ceiling light.
    fridge_open: shows the lit (empty unless fridge_items) inside, door swung right."""
    a, b = (0.20, 0.36, 0.38), (0.17, 0.31, 0.33)
    for yi, y in enumerate(range(0, HORIZON, 64)):
        for xi, x in enumerate(range(0, W, 64)):
            c.rectangle(x, y, 64, 64); c.set_source_rgb(*(a if (xi + yi) % 2 else b)); c.fill()
    for y in range(0, HORIZON, 64): c.rectangle(0, y, W, 2); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    for x in range(0, W, 64): c.rectangle(x, 0, 2, HORIZON); c.set_source_rgba(0, 0, 0, 0.25); c.fill()
    _glow(c, W / 2, 0, 900, (0.85, 0.95, 1.0), 0.18)
    wood = (0.38, 0.26, 0.18)
    for x in range(60, 1500, 240):
        outline_fill(c, lambda x=x: c.rectangle(x, 60, 220, 230), wood, 3)
        c.arc(x + 190, 250, 7, 0, 2 * math.pi); c.set_source_rgb(0.8, 0.7, 0.4); c.fill()
    _floor(c, HORIZON, (0.24, 0.22, 0.24), (0.16, 0.15, 0.17))
    outline_fill(c, lambda: c.rectangle(0, 640, 1540, HORIZON - 640), shade(wood, 0.9), 3)
    outline_fill(c, lambda: c.rectangle(0, 620, 1560, 30), (0.82, 0.80, 0.76), 3)
    for x in range(30, 1500, 250):
        c.rectangle(x, 680, 220, 180); c.set_source_rgb(*LINE); c.set_line_width(3); c.stroke()
    if not fridge_open:
        outline_fill(c, lambda: rrect(c, 1600, 180, 280, HORIZON - 180, 18), (0.86, 0.87, 0.88), 3)
        c.rectangle(1600, 440, 280, 6); c.set_source_rgb(*LINE); c.fill()
        for y0, y1 in ((260, 400), (480, 640)):
            c.rectangle(1620, y0, 12, y1 - y0); c.set_source_rgb(0.55, 0.56, 0.58); c.fill()
    else:
        _glow(c, 1700, 500, 600, (0.85, 0.95, 1.0), 0.35)
        outline_fill(c, lambda: rrect(c, 1560, 180, 300, HORIZON - 180, 14), (0.70, 0.72, 0.75), 3)
        c.rectangle(1580, 200, 260, HORIZON - 220); c.set_source_rgb(0.92, 0.96, 1.0); c.fill()
        for y in (330, 470, 610, 740):
            c.rectangle(1580, y, 260, 7); c.set_source_rgb(0.70, 0.78, 0.85); c.fill()
        c.rectangle(1580, 200, 260, HORIZON - 220); c.set_source_rgb(*LINE); c.set_line_width(3); c.stroke()
        if fridge_items:
            for k, (x, y, col) in enumerate([(1630, 330, (0.9, 0.3, 0.2)), (1720, 330, (0.95, 0.9, 0.6)), (1650, 470, (0.4, 0.7, 0.3))]):
                outline_fill(c, lambda x=x, y=y: rrect(c, x - 30, y - 70, 60, 70, 8), col, 3)
        c.move_to(1860, 180); c.line_to(1920, 150); c.line_to(1920, 910); c.line_to(1860, HORIZON); c.close_path()
        c.set_source_rgb(0.80, 0.82, 0.84); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()


def street_night(c, t=0, dawn=0.0):
    """Navy sky, stars, building silhouettes with lit windows, streetlight cone, sidewalk.
    dawn 0..1 fades to an early-morning sky (no stars, streetlight off)."""
    g = cairo.LinearGradient(0, 0, 0, HORIZON)
    g.add_color_stop_rgb(0, *[lerp(a, b, dawn) for a, b in zip((0.05, 0.06, 0.16), (0.45, 0.58, 0.82))])
    g.add_color_stop_rgb(1, *[lerp(a, b, dawn) for a, b in zip((0.17, 0.20, 0.38), (1.00, 0.74, 0.50))])
    c.rectangle(0, 0, W, HORIZON); c.set_source(g); c.fill()
    rnd = random.Random(4)
    for _ in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 420)
        c.arc(x, y, rnd.uniform(1, 2.4), 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, (0.4 + 0.4 * abs(math.sin(t * 1.5 + x))) * (1 - dawn)); c.fill()
    x = -20
    while x < W:
        bw, bh = rnd.uniform(220, 380), rnd.uniform(300, 620)
        c.rectangle(x, HORIZON - bh, bw, bh)
        c.set_source_rgb(*[lerp(a, b, dawn) for a, b in zip((0.07, 0.08, 0.15), (0.30, 0.26, 0.34))]); c.fill()
        for wy in np.arange(HORIZON - bh + 40, HORIZON - 80, 70):
            for wx in np.arange(x + 30, x + bw - 40, 60):
                if rnd.random() < 0.35 * (1 - 0.7 * dawn):
                    c.rectangle(wx, wy, 30, 40); c.set_source_rgb(0.98, 0.82, 0.45); c.fill()
        x += bw + rnd.uniform(10, 40)
    _floor(c, HORIZON, (0.20, 0.20, 0.24), (0.12, 0.12, 0.15))
    c.rectangle(0, HORIZON, W, 14); c.set_source_rgb(0.32, 0.32, 0.36); c.fill()
    lx = 1500
    if dawn > 0.5:
        c.rectangle(lx - 7, 200, 14, HORIZON - 200); c.set_source_rgb(*LINE); c.fill()
        outline_fill(c, lambda: rrect(c, lx - 45, 185, 90, 30, 10), (0.25, 0.25, 0.28), 3)
        return
    c.move_to(lx - 40, 210); c.line_to(lx + 40, 210); c.line_to(lx + 330, H); c.line_to(lx - 330, H); c.close_path()
    cg = cairo.LinearGradient(0, 210, 0, H)
    cg.add_color_stop_rgba(0, 1, 0.90, 0.60, 0.35); cg.add_color_stop_rgba(1, 1, 0.90, 0.60, 0.05)
    c.set_source(cg); c.fill()
    c.rectangle(lx - 7, 200, 14, HORIZON - 200); c.set_source_rgb(*LINE); c.fill()
    outline_fill(c, lambda: rrect(c, lx - 45, 185, 90, 30, 10), (0.25, 0.25, 0.28), 3)
    _glow(c, lx, 215, 160, (1, 0.9, 0.6), 0.6)


EMPTY_WIN = (1150, 160, 520, 430)   # window rect of empty_room, for reflections


def empty_room(c, t=0, dawn=0.0):
    """Bare apartment: plain wall, big window (night -> dawn with dawn 0..1), light patch on the floor."""
    wall = tuple(lerp(a, b, dawn) for a, b in zip((0.15, 0.17, 0.23), (0.30, 0.25, 0.24)))
    c.set_source_rgb(*wall); c.paint()
    wx, wy, ww, wh = EMPTY_WIN
    c.rectangle(wx - 18, wy - 18, ww + 36, wh + 36); c.set_source_rgb(*shade(wall, 1.6)); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    top = tuple(lerp(a, b, dawn) for a, b in zip((0.04, 0.06, 0.16), (0.45, 0.55, 0.80)))
    bot = tuple(lerp(a, b, dawn) for a, b in zip((0.14, 0.17, 0.34), (1.00, 0.70, 0.45)))
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.rectangle(wx, wy, ww, wh); c.set_source(g); c.fill()
    rnd = random.Random(9)
    for _ in range(14):  # far skyline
        bx, bh = rnd.uniform(wx, wx + ww), rnd.uniform(40, 150)
        c.rectangle(bx, wy + wh - bh, rnd.uniform(40, 90), bh); c.set_source_rgba(*shade(bot, 0.35), 1); c.fill()
    if dawn < 0.5:
        c.arc(wx + 390, wy + 100, 34, 0, 2 * math.pi); c.set_source_rgba(0.96, 0.94, 0.82, 1 - dawn * 2); c.fill()
    c.rectangle(wx + ww / 2 - 5, wy, 10, wh); c.rectangle(wx, wy + wh / 2 - 5, ww, 10)
    c.set_source_rgb(*shade(wall, 1.6)); c.fill()
    _glow(c, wx + ww / 2, wy + wh / 2, 650, bot, 0.18 + 0.2 * dawn)
    _floor(c, HORIZON, shade(wall, 0.75), shade(wall, 0.5))
    c.move_to(wx, HORIZON); c.line_to(wx + ww, HORIZON); c.line_to(wx + ww + 160, H); c.line_to(wx - 160, H); c.close_path()
    c.set_source_rgba(*bot, 0.10 + 0.15 * dawn); c.fill()


SETS = dict(hallway=hallway, living_room=living_room, kitchen=kitchen, street_night=street_night, empty_room=empty_room)


# ======================================================================= props (bottom-centre at x, y)
CARDBOARD = (0.72, 0.53, 0.33)


def box(c, x, y, w=150, h=110, open_flaps=False, col=CARDBOARD):
    """Cardboard delivery box."""
    x0, y0 = x - w / 2, y - h
    if open_flaps:
        for sx in (-1, 1):
            def flap(sx=sx):
                bx = x0 if sx < 0 else x0 + w
                c.move_to(x, y0); c.line_to(bx, y0); c.line_to(bx + sx * w * 0.18, y0 - h * 0.32); c.line_to(x + sx * w * 0.08, y0 - h * 0.38); c.close_path()
            outline_fill(c, flap, shade(col, 0.88), 3)
    outline_fill(c, lambda: c.rectangle(x0, y0, w, h), col, 3)
    c.rectangle(x0 + w * 0.64, y0, w * 0.36, h); c.set_source_rgba(0, 0, 0, 0.13); c.fill()
    if not open_flaps:
        c.rectangle(x - w * 0.07, y0, w * 0.14, h * 0.45); c.set_source_rgba(0.88, 0.76, 0.55, 0.9); c.fill()
    c.rectangle(x0 + w * 0.12, y0 + h * 0.55, w * 0.3, h * 0.22); c.set_source_rgb(0.95, 0.95, 0.92); c.fill()
    for k in range(2):
        c.rectangle(x0 + w * 0.15, y0 + h * (0.6 + k * 0.08), w * 0.22, 2); c.set_source_rgb(0.4, 0.4, 0.4); c.fill()
    c.rectangle(x0, y0, w, h); c.set_source_rgb(*LINE); c.set_line_width(3); c.stroke()


def tv(c, x, y, w=400, on=True, t=0):
    """Flat TV on short feet."""
    h = w * 0.58
    for sx in (-1, 1):
        c.move_to(x + sx * w * 0.35, y - 30); c.line_to(x + sx * w * 0.4, y); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke()
    outline_fill(c, lambda: rrect(c, x - w / 2, y - 30 - h, w, h, 8), (0.08, 0.08, 0.10), 3)
    sx0, sy0, sw, sh = x - w / 2 + 12, y - 30 - h + 12, w - 24, h - 24
    if on:
        g = cairo.LinearGradient(sx0, sy0, sx0 + sw, sy0 + sh)
        k = 0.5 + 0.5 * math.sin(t * 1.3)
        g.add_color_stop_rgb(0, 0.20, 0.45 + 0.2 * k, 0.85); g.add_color_stop_rgb(1, 0.65, 0.30, 0.80)
        c.rectangle(sx0, sy0, sw, sh); c.set_source(g); c.fill()
        c.move_to(sx0 + sw * 0.15, sy0); c.line_to(sx0 + sw * 0.35, sy0); c.line_to(sx0 + sw * 0.15, sy0 + sh); c.line_to(sx0 - sw * 0.05, sy0 + sh); c.close_path()
        c.save(); c.rectangle(sx0, sy0, sw, sh); c.clip(); c.set_source_rgba(1, 1, 1, 0.12); c.fill(); c.restore()
    else:
        c.rectangle(sx0, sy0, sw, sh); c.set_source_rgb(0.04, 0.04, 0.06); c.fill()


def gaming_pc(c, x, y, s=1.0, t=0):
    """Tower PC with cycling RGB fans."""
    c.save(); c.translate(x, y); c.scale(s, s)
    outline_fill(c, lambda: rrect(c, -65, -240, 130, 240, 10), (0.10, 0.10, 0.13), 3)
    c.rectangle(-50, -225, 100, 190); c.set_source_rgba(0.5, 0.6, 0.9, 0.15); c.fill()
    for k, fy in enumerate((-180, -110)):
        hue = (t * 0.4 + k * 0.3) % 1.0
        col = (0.5 + 0.5 * math.cos(6.28 * hue), 0.5 + 0.5 * math.cos(6.28 * (hue - 0.33)), 0.5 + 0.5 * math.cos(6.28 * (hue - 0.66)))
        c.arc(0, fy, 30, 0, 2 * math.pi); c.set_source_rgb(*col); c.set_line_width(7); c.stroke()
        c.arc(0, fy, 8, 0, 2 * math.pi); c.fill()
    c.restore()


def sneaker(c, x, y, s=1.0, col=(0.92, 0.30, 0.25)):
    c.save(); c.translate(x, y); c.scale(s, s)
    def upper():
        c.move_to(-80, -10); c.curve_to(-82, -50, -60, -62, -40, -60); c.line_to(-10, -62)
        c.curve_to(10, -40, 40, -34, 70, -28); c.curve_to(88, -24, 90, -12, 86, -10); c.close_path()
    outline_fill(c, upper, col, 3)
    outline_fill(c, lambda: rrect(c, -86, -14, 176, 16, 7), (0.96, 0.96, 0.94), 3)
    c.move_to(-50, -40); c.curve_to(-20, -30, 20, -22, 50, -22); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    c.restore()


def shirt(c, x, y, s=1.0, col=(0.30, 0.30, 0.55)):
    c.save(); c.translate(x, y); c.scale(s, s)
    def p():
        c.move_to(-35, -150); c.line_to(-95, -125); c.line_to(-115, -80); c.line_to(-75, -68); c.line_to(-70, 0)
        c.line_to(70, 0); c.line_to(75, -68); c.line_to(115, -80); c.line_to(95, -125); c.line_to(35, -150)
        c.curve_to(20, -128, -20, -128, -35, -150); c.close_path()
    outline_fill(c, p, col, 3)
    c.rectangle(-12, -60, 24, 14); c.set_source_rgb(0.95, 0.85, 0.40); c.fill()
    c.restore()


def mattress(c, x, y, w=520):
    outline_fill(c, lambda: rrect(c, x - w / 2, y - 70, w, 70, 18), (0.86, 0.87, 0.90), 3)
    c.set_source_rgba(0, 0, 0, 0.10)
    for k in range(1, 6): c.arc(x - w / 2 + k * w / 6, y - 35, 4, 0, 2 * math.pi); c.fill()
    outline_fill(c, lambda: rrect(c, x - w / 2 + 20, y - 105, 150, 50, 22), (0.95, 0.95, 0.97), 3)


def small_table(c, x, y, mug=True):
    for sx in (-1, 1):
        c.rectangle(x + sx * 70 - 6, y - 150, 12, 150); c.set_source_rgb(0.30, 0.20, 0.14); c.fill()
    outline_fill(c, lambda: c.rectangle(x - 95, y - 165, 190, 22), (0.45, 0.31, 0.20), 3)
    if mug:
        outline_fill(c, lambda: rrect(c, x - 20, y - 215, 40, 50, 6), (0.85, 0.85, 0.82), 3)


def ghost(c, alpha, fn):
    """Draw fn() as one translucent layer (reflections, apparitions)."""
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(alpha)


def shadow_clone(spec, name=None):
    """Dark doppelganger of a character: same silhouette, near-black fills, red irises."""
    d = dict(spec)
    d.update(name=name or spec["name"] + "_shadow", skin=(0.14, 0.11, 0.19), hair=(0.05, 0.04, 0.07),
             top=(0.10, 0.08, 0.14), shirt=(0.12, 0.10, 0.16), pants=(0.07, 0.06, 0.10), shoes=(0.04, 0.03, 0.05),
             brow=(0.02, 0.01, 0.03), stubble=False, face_shade=0.0, iris=(0.85, 0.10, 0.15))
    return d


# ======================================================================= phone close-ups & notifications
PHONE_RECT = (W / 2 - 240, 95, 480, 930)   # screen-space phone body in phone_closeup


def phone_closeup(c, t, screen_fn, skin=SKIN["light"], sleeve=COL["teal"], bg=(0.07, 0.08, 0.12), buzz=0.0, scale=0.86):
    """Full-frame close-up of a hand holding a phone. screen_fn(c, x, y, w, h) draws the screen (clipped).
    buzz: 0..1 shake amount for incoming calls/notifications. scale<1 leaves room for captions below."""
    g = cairo.RadialGradient(W / 2, H / 2, 100, W / 2, H / 2, 1100)
    g.add_color_stop_rgb(0, *shade(bg, 2.2)); g.add_color_stop_rgb(1, *bg); c.set_source(g); c.paint()
    px, py, pw, ph = PHONE_RECT
    c.save(); c.translate(W / 2, 40); c.scale(scale, scale); c.translate(-W / 2, -40)
    c.save(); c.translate(W / 2, H / 2)
    c.rotate(-0.03 + math.sin(t * 60) * 0.02 * buzz); c.translate(-W / 2 + math.sin(t * 75) * 6 * buzz, -H / 2)
    # sleeve + hand behind
    # sleeve runs well past the bottom edge so the arm never ends on screen (scale and buzz shrink the frame)
    c.move_to(W / 2 - 330, H + 420); c.line_to(W / 2 - 40, 760); c.set_source_rgb(*LINE); c.set_line_width(250); c.stroke()
    c.move_to(W / 2 - 330, H + 420); c.line_to(W / 2 - 40, 760); c.set_source_rgb(*shade(sleeve, 0.92)); c.set_line_width(238); c.stroke()
    outline_fill(c, lambda: ellipse(c, W / 2 - 10, 840, 210, 170), skin)
    outline_fill(c, lambda: rrect(c, px, py, pw, ph, 56), (0.10, 0.10, 0.12))
    sx, sy, sw, sh = px + 18, py + 18, pw - 36, ph - 36
    c.save(); rrect(c, sx, sy, sw, sh, 42); c.clip()
    c.set_source_rgb(0.97, 0.97, 0.98); c.paint()
    screen_fn(c, sx, sy, sw, sh)
    c.restore()
    rrect(c, W / 2 - 60, py + 30, 120, 30, 15); c.set_source_rgb(0.05, 0.05, 0.06); c.fill()
    # fingers wrapping the edges
    for fy in (560, 650, 740):
        outline_fill(c, lambda fy=fy: rrect(c, px + pw - 30, fy, 85, 62, 30), skin)
    outline_fill(c, lambda: rrect(c, px - 60, 720, 110, 70, 34), skin)
    c.restore()
    c.restore()


def screen_text(c, text, x, y, size=36, col=(0.1, 0.1, 0.12), bold=True, font=None, center_in=None):
    """Text on a phone screen; center_in=(x0, width) centres it horizontally."""
    c.select_font_face(font or TEXT_FONT, 0, 1 if bold else 0); c.set_font_size(size)
    if center_in: x = center_in[0] + (center_in[1] - c.text_extents(text).x_advance) / 2
    c.move_to(x, y); c.set_source_rgb(*col); c.show_text(text)


def ui_button(c, x, y, w, h, text, col=(0.45, 0.25, 0.95), pressed=0.0, size=40):
    s = 1 - 0.06 * pressed
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(s, s); c.translate(-x - w / 2, -y - h / 2)
    rrect(c, x, y, w, h, h / 2); c.set_source_rgb(*shade(col, 1 - 0.25 * pressed)); c.fill()
    screen_text(c, text, x, y + h / 2 + size * 0.36, size, (1, 1, 1), center_in=(x, w))
    c.restore()


def toast(c, t, t0, t1, title_txt, body, accent=None, y=40, out="up", icon="$"):
    """Notification banner sliding in from the top. out='up' or 'swipe' (slides left) at t1."""
    accent = accent or (0.91, 0.15, 0.16)
    if t < t0 or t > t1 + 0.4: return
    k_in = ease((t - t0) / 0.3); k_out = ease((t - t1) / 0.35)
    w, h = 760, 128
    x = W / 2 - w / 2 - (k_out * (W) if out == "swipe" else 0)
    yy = lerp(-h - 20, y, k_in) - (k_out * (h + 80) if out == "up" else 0)
    c.save(); c.push_group()
    rrect(c, x + 6, yy + 8, w, h, 30); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    rrect(c, x, yy, w, h, 30); c.set_source_rgb(0.97, 0.97, 0.98); c.fill_preserve()
    c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
    rrect(c, x + 22, yy + 24, 80, 80, 20); c.set_source_rgb(*accent); c.fill()
    screen_text(c, icon, 0, yy + 82, 50, (1, 1, 1), center_in=(x + 22, 80))
    screen_text(c, title_txt, x + 125, yy + 58, 36, (0.08, 0.08, 0.1))
    screen_text(c, body, x + 125, yy + 100, 28, (0.35, 0.35, 0.38), bold=False)
    c.pop_group_to_source(); c.paint(); c.restore()


# ======================================================================= overlays & post
def vignette(c, strength=0.68):
    g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, strength)
    c.set_source(g); c.paint()


_rng = np.random.default_rng(3)
_arr = np.zeros((256, 256, 4), np.uint8)
_arr[..., 0] = _arr[..., 1] = _arr[..., 2] = _rng.integers(0, 256, (256, 256), dtype=np.uint8); _arr[..., 3] = 255
_GRAIN = cairo.ImageSurface.create_for_data(_arr, cairo.FORMAT_ARGB32, 256, 256)


def grain(c, i, amount=0.07):
    pat = cairo.SurfacePattern(_GRAIN); pat.set_extend(cairo.EXTEND_REPEAT)
    m = cairo.Matrix(); m.translate((i * 37) % 256, (i * 91) % 256); pat.set_matrix(m)
    c.save(); c.set_operator(cairo.OPERATOR_OVERLAY); c.set_source(pat); c.paint_with_alpha(amount); c.restore()


RED, WHITE = (0.91, 0.15, 0.16), (1, 1, 1)


def title(c, t, words, x=70, y=225, size=170, t0=0.3, stagger=0.18, rot=-0.03):
    """Thumbnail-style title. words = [("NOT", WHITE), ("MY", WHITE), ("HOUSE.", RED)]. y is the baseline."""
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size)
    for k, (word, col) in enumerate(words):
        e = c.text_extents(word)
        s = back_out((t - t0 - k * stagger) / 0.3)
        if s > 0.001:
            c.save(); c.translate(x + e.width / 2, y - e.height / 2); c.rotate(rot); c.scale(s, s)
            c.translate(-e.width / 2 - e.x_bearing, e.height / 2)
            c.move_to(size * 0.053, size * 0.053); c.text_path(word); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
            c.move_to(0, 0); c.text_path(word); c.set_source_rgb(0.03, 0.03, 0.04)
            c.set_line_width(size * 0.094); c.set_line_join(1); c.stroke()
            c.move_to(0, 0); c.text_path(word); c.set_source_rgb(*col); c.fill()
            c.restore()
        x += e.x_advance + size * 0.18


def bubble(c, t, t0, t1, text, x, y, tail, size=38, type_speed=None, max_w=640):
    """Speech bubble at top-left (x, y), auto-sized, wrapped past max_w px and kept on screen;
    tail points to (tx, ty). Text types on, use \\n for lines."""
    if t < t0 or t > t1 + 0.25: return
    s = back_out((t - t0) / 0.28) if t < t1 else 1 - ease((t - t1) / 0.25)
    if s <= 0.001: return
    c.select_font_face(TEXT_FONT, 0, 1); c.set_font_size(size)
    if "\n" not in text and c.text_extents(text).x_advance > max_w:  # auto-wrap long lines
        rows, cur = [], ""
        for word in text.split():
            trial = (cur + " " + word).strip()
            if c.text_extents(trial).x_advance > max_w and cur: rows.append(cur); cur = word
            else: cur = trial
        text = "\n".join(rows + [cur])
    lines = text.split("\n")
    w = max(c.text_extents(l).x_advance for l in lines) + 60
    lh = size * 1.27; h = len(lines) * lh + size * 0.9
    x = clamp(x, 30, W - 30 - w); y = clamp(y, 30, H - 30 - h)    # keep the whole bubble on screen
    cx, cy = x + w / 2, y + h / 2
    # tail base: on the bubble side nearest the target
    tx, ty = tail
    bx = clamp(tx, x + 50, x + w - 50)
    by = y + h - 10 if ty > cy else y + 10
    c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
    def body(): rrect(c, x, y, w, h, 28)
    def tri(): c.move_to(bx - 22, by); c.line_to(tx, ty); c.line_to(bx + 22, by); c.close_path()
    for f in (body, tri): f(); c.set_source_rgb(*LINE); c.set_line_width(8); c.set_line_join(1); c.stroke()
    for f in (body, tri): f(); c.set_source_rgb(1, 1, 1); c.fill()
    n = len(text) if type_speed == 0 else int(len(text) * clamp((t - t0) / (type_speed or max(0.6, len(text) / 28))))
    c.set_source_rgb(*LINE); shown = text[:n].split("\n")
    for li, line in enumerate(shown):
        c.move_to(x + 30, y + size * 0.45 + size + li * lh); c.show_text(line)
    c.restore()


def caption(c, t, t0, t1, text, size=50, y=None):
    """Bottom subtitle (narration), white with heavy black outline."""
    a = window(t, t0, t1, 0.12, 0.12)
    if a <= 0: return
    c.select_font_face(TEXT_FONT, 0, 1); c.set_font_size(size)
    lines, cur = [], ""
    for word in text.split():  # wrap to 2+ lines when wider than the frame
        trial = (cur + " " + word).strip()
        if c.text_extents(trial).x_advance > W - 260 and cur: lines.append(cur); cur = word
        else: cur = trial
    lines.append(cur)
    y = y or H - 70
    c.save(); c.push_group()
    for k, line in enumerate(lines):
        ly = y - (len(lines) - 1 - k) * size * 1.25
        x = (W - c.text_extents(line).x_advance) / 2
        c.move_to(x, ly); c.text_path(line); c.set_source_rgb(0, 0, 0); c.set_line_width(10); c.set_line_join(1); c.stroke()
        c.move_to(x, ly); c.text_path(line); c.set_source_rgb(1, 1, 1); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def impact(c, t, t0, text, x, y, size=150, col=RED, dur=1.4, rot=-0.08):
    """Big pop-in reaction word ('WHAT?!', 'NO.') centred at (x, y) with a short shake."""
    if not (t0 <= t <= t0 + dur): return
    s = back_out((t - t0) / 0.22) * (1 - ease((t - t0 - dur + 0.2) / 0.2))
    if s <= 0.001: return
    sh = math.sin((t - t0) * 70) * 6 * (1 - ease((t - t0) / 0.4))
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size); e = c.text_extents(text)
    c.save(); c.translate(x + sh, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-e.width / 2 - e.x_bearing + 8, e.height / 2 + 8); c.text_path(text); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
    c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.text_path(text)
    c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(size * 0.1); c.set_line_join(1); c.stroke()
    c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.text_path(text); c.set_source_rgb(*col); c.fill()
    c.restore()


def flash(c, t, t0, dur=0.18, col=(1, 1, 1)):
    a = 1 - ease((t - t0) / dur) if t >= t0 else 0
    if a > 0: c.set_source_rgba(*col, a * 0.8); c.paint()


# ======================================================================= shots & rendering
class Shot:
    """dur: seconds. scene(c, t): draws set + characters inside the camera move.
    overlay(c, t): drawn after the vignette, outside the camera (bubbles, captions, titles).
    zoom=(start, end) slow push-in; focus=(x, y) zoom centre; shake=(t0, t1, px) camera shake."""
    def __init__(self, dur, scene, overlay=None, zoom=(1.0, 1.06), focus=None, shake=None, drift=6):
        self.dur, self.scene, self.overlay = dur, scene, overlay
        self.zoom, self.focus, self.shake, self.drift = zoom, focus or (W / 2, H / 2), shake, drift


def _locate(shots, t):
    acc = 0.0
    for s in shots:
        if t < acc + s.dur: return s, t - acc
        acc += s.dur
    return shots[-1], shots[-1].dur - 1e-6


def make_frame(shots, i, fps=FPS, fade_in=0.4, fade_out=0.5, post=True):
    t = i / fps
    total = sum(s.dur for s in shots)
    shot, lt = _locate(shots, t)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    z = lerp(shot.zoom[0], shot.zoom[1], ease(lt / shot.dur))
    fx, fy = shot.focus
    dx = math.sin(lt * 0.4) * shot.drift; dy = 0
    if shot.shake and shot.shake[0] <= lt <= shot.shake[1]:
        amp = shot.shake[2] * (1 - (lt - shot.shake[0]) / (shot.shake[1] - shot.shake[0]))
        dx += math.sin(lt * 63) * amp; dy += math.cos(lt * 51) * amp
    c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx + dx, -fy + dy)
    shot.scene(c, lt)
    c.restore()
    if post: vignette(c)
    if shot.overlay: shot.overlay(c, lt)
    if post: grain(c, i)
    if fade_in and t < fade_in: c.set_source_rgba(0, 0, 0, 1 - ease(t / fade_in)); c.paint()
    if fade_out and t > total - fade_out: c.set_source_rgba(0, 0, 0, ease((t - total + fade_out) / fade_out)); c.paint()
    return surf


def render(shots, out, fps=FPS, audio=None):
    """Render shots to an H.264 MP4. audio: optional path muxed in (-shortest)."""
    check_fonts()
    n = int(round(sum(s.dur for s in shots) * fps))
    tmp = out if not audio else out + ".noaudio.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(bytes(make_frame(shots, i, fps).get_data()))
    p.stdin.close(); p.wait()
    if audio:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", audio, "-c:v", "copy", "-c:a", "aac",
                        "-b:a", "192k", "-shortest", out], check=True)
        os.remove(tmp)
    return out


def contact_sheet(shots, out="qc.png", times=None):
    """Grid of stills (default: middle of every shot) for QC before a full render."""
    check_fonts()
    if times is None:
        acc, times = 0.0, []
        for s in shots: times.append(acc + s.dur * 0.6); acc += s.dur
    cols = math.ceil(math.sqrt(len(times))); rows = math.ceil(len(times) / cols)
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, W, int(H * rows / cols)); c = cairo.Context(sheet)
    for k, tt in enumerate(times):
        f = make_frame(shots, int(tt * FPS), fade_in=0, fade_out=0)
        c.save(); c.translate((k % cols) * W / cols, (k // cols) * H / cols); c.scale(1 / cols, 1 / cols)
        c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.select_font_face(TEXT_FONT, 0, 1); c.set_font_size(26)
        c.move_to((k % cols) * W / cols + 12, (k // cols) * H / cols + 34)
        c.set_source_rgb(1, 1, 0.3); c.show_text(f"{tt:.1f}s")
    sheet.write_to_png(out); return out


def still(fn, out="thumbnail.png", i=0):
    """Render a single custom frame: fn(c) draws everything. Vignette + grain are added."""
    check_fonts()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    fn(c); grain(c, i); surf.write_to_png(out); return out


def main(shots, out="episode.mp4", thumb=None, audio=None):
    """CLI: python3 ep.py [full|qc|thumb|stills t1 t2 ...]"""
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    if mode == "qc": print(contact_sheet(shots))
    elif mode == "thumb" and thumb: print(still(thumb))
    elif mode == "stills":
        for ts in map(float, sys.argv[2:]):
            make_frame(shots, int(ts * FPS), fade_in=0, fade_out=0).write_to_png(f"still_{ts}.png")
    else:
        print(render(shots, out, audio=audio))
