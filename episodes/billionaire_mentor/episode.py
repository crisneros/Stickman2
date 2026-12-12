"""WHAT IF ELON MUSK WAS YOUR MENTOR FOR 30 DAYS? (parody): flat-drama-cartoons episode, timed to the voiceover.

Parody. Not affiliated with or endorsed by Elon Musk. The mentor is a cartoon caricature voiced by a stock voice.

python3 vo_build.py                       # cut recorded chunks into line clips (vo/lines.json)
python3 episode.py qc | thumb | stills t.. | (full)
"""
import os, sys, random, json, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", ".claude", "skills", "flat-drama-cartoons", "scripts"))
from engine import *
from engine import _glow, _floor
import numpy as np
from vo_script import CHUNKS

OUT_NAME = "what_if_elon_was_your_mentor.mp4"

# ------------------------------------------------------------------ cast
YOU = make_char("You", skin=SKIN["tan"], hair=HAIR["black"], hairstyle="curly", top=COL["navy"],
                outfit="hoodie", pants=COL["denim"])
ELON = make_char("Elon", skin=SKIN["light"], hair=HAIR["brown"], hairstyle="short", top=COL["black"],
                 outfit="tshirt", shirt=COL["black"], pants=COL["charcoal"], build=1.12)
DRE = make_char("Dre", skin=SKIN["dark"], hair=HAIR["black"], hairstyle="short", top=(0.95, 0.45, 0.65),
                outfit="tshirt", build=1.05)
MOM = make_char("Mom", skin=SKIN["tan"], hair=HAIR["grey"], hairstyle="bun", top=COL["purple"], outfit="cardigan")
FANS = [make_char("P1", skin=SKIN["brown"], hair=HAIR["black"], hairstyle="bald", top=COL["red"], outfit="tshirt"),
        make_char("P2", skin=SKIN["pale"], hair=HAIR["red"], hairstyle="spiky", top=COL["green"], outfit="tshirt"),
        make_char("P3", skin=SKIN["dark"], hair=HAIR["black"], hairstyle="short", top=COL["mustard"], outfit="tshirt"),
        make_char("P4", skin=SKIN["light"], hair=HAIR["blonde"], hairstyle="long", top=COL["teal"], outfit="tshirt")]
GRIN = dict(lid=0.30, brow=(-4, 12), mouth="grin")
CALM = dict(lid=0.32, brow=(2, 0), mouth="line")
LAUGH = dict(lid=0.55, brow=(10, 6), mouth="grin")
SLEEP = dict(lid=0.92, brow=(2, -2), mouth="line")
GREEN, YELLOW, BLUE = (0.13, 0.62, 0.32), (1.0, 0.86, 0.25), (0.15, 0.48, 0.98)
MONEY = (0.47, 0.70, 0.44)

# ------------------------------------------------------------------ voiceover timeline
LINES_META = json.load(open(os.path.join(HERE, "vo", "lines.json")))
BY_KEY = {}
for cid, spk, lines in CHUNKS:
    for i, (key, text) in enumerate(lines):
        clean = " ".join(re.sub(r"\[[^\]]*\]", " ", text).split())
        BY_KEY.setdefault(key, []).append((cid, i, spk, clean, LINES_META[cid][i]["dur"]))
TL, D = {}, {}
TIMINGS = json.load(open(os.path.join(HERE, "vo", "timings.json")))
GAP_MIN, GAP_MAX, GAP_SPEAKER = 0.15, 0.6, 0.35


def speech_gap(prev, cur):
    if prev is None: return 0.0
    (pc, pi), (cc, ci) = prev, cur
    if pc == cc and ci == pi + 1 and cc in TIMINGS:
        return clamp(TIMINGS[cc][ci][0] - TIMINGS[cc][pi][1], GAP_MIN, GAP_MAX)
    return GAP_SPEAKER


def L(key, n):
    s = TL[key][n]; return s[0], s[1]


def talk(key, spk, t):
    return any(a <= t <= b and s == spk for a, b, s, *_ in TL[key])


def hand(x, y, s, pose, i=1):
    hx, hy = POSES[pose][i][2]; return x + hx * s, y + hy * s


# ------------------------------------------------------------------ props
def txt(c, text, x, y, size, col=(1, 1, 1), font=None, center=True, bold=True):
    c.select_font_face(font or TEXT_FONT, 0, 1 if bold else 0); c.set_font_size(size)
    e = c.text_extents(text)
    c.move_to(x - e.x_advance / 2 if center else x, y); c.set_source_rgb(*col); c.show_text(text)


def sign_text(c, text, x, y, size, col=(1, 1, 1), outline=8):
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size); e = c.text_extents(text)
    c.move_to(x - e.x_advance / 2, y); c.text_path(text); c.set_source_rgb(0.03, 0.03, 0.04)
    c.set_line_width(outline); c.set_line_join(1); c.stroke()
    c.move_to(x - e.x_advance / 2, y); c.text_path(text); c.set_source_rgb(*col); c.fill()


def cup_noodles(c, x, y, s=1.0, t=0, steam=True):
    def cup(): c.move_to(x - 45 * s, y - 120 * s); c.line_to(x + 45 * s, y - 120 * s); c.line_to(x + 34 * s, y); c.line_to(x - 34 * s, y); c.close_path()
    outline_fill(c, cup, (0.96, 0.94, 0.88), 4)
    c.rectangle(x - 42 * s, y - 85 * s, 84 * s, 30 * s); c.set_source_rgb(0.85, 0.18, 0.15); c.fill()
    outline_fill(c, lambda: ellipse(c, x, y - 120 * s, 47 * s, 10 * s), (0.85, 0.80, 0.70), 3)
    if steam:
        for k in range(3):
            p = (t * 0.5 + k / 3) % 1
            c.move_to(x + (k - 1) * 22 * s, y - 135 * s - p * 90 * s)
            c.rel_curve_to(14 * s, -15 * s, -14 * s, -30 * s, 0, -45 * s)
            c.set_source_rgba(1, 1, 1, 0.5 * math.sin(p * math.pi)); c.set_line_width(6 * s); c.stroke()


def bill(c, x, y, amount="$20", s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    outline_fill(c, lambda: rrect(c, -90, -42, 180, 84, 8), MONEY, 4)
    c.rectangle(-76, -30, 152, 60); c.set_source_rgba(0, 0.25, 0, 0.35); c.set_line_width(3); c.stroke()
    c.arc(0, 0, 22, 0, 2 * math.pi); c.set_source_rgb(0.62, 0.82, 0.58); c.fill()
    sign_text(c, amount, 0, 14, 40, (0.95, 1, 0.9), 6)
    c.restore()


def safe(c, x, y, door=0.0):
    """Small steel safe on a surface at y; door 0 open .. 1 shut."""
    outline_fill(c, lambda: rrect(c, x - 90, y - 170, 180, 170, 12), (0.42, 0.45, 0.50), 5)
    c.rectangle(x - 70, y - 150, 140, 130); c.set_source_rgb(0.12, 0.12, 0.14); c.fill()
    k = ease(door)
    dw = 140 * abs(math.cos(k * math.pi / 2 + (1 - k) * 0))  # swing: open door seen edge-on at the right
    if k < 1:
        w = lerp(40, 140, k)
        outline_fill(c, lambda: rrect(c, x + 70 - (w if k > 0.5 else 0), y - 152, w, 134, 8), (0.55, 0.58, 0.63), 4)
    else:
        outline_fill(c, lambda: rrect(c, x - 70, y - 150, 140, 130, 8), (0.55, 0.58, 0.63), 4)
        outline_fill(c, lambda: c.arc(x, y - 85, 28, 0, 2 * math.pi), (0.78, 0.78, 0.80), 4)
        c.move_to(x, y - 85); c.line_to(x + 18, y - 100); c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()


def small_phone(c, x, y, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    outline_fill(c, lambda: rrect(c, -22, -40, 44, 80, 8), (0.12, 0.12, 0.14), 3)
    c.rectangle(-16, -32, 32, 62); c.set_source_rgb(0.55, 0.75, 1.0); c.fill()
    c.restore()


def desk(c, x, y=FLOOR - 10, w=520):
    for sx in (-1, 1):
        c.rectangle(x + sx * (w / 2 - 30) - 10, y - 280, 20, 280); c.set_source_rgb(0.28, 0.20, 0.14); c.fill()
    outline_fill(c, lambda: c.rectangle(x - w / 2, y - 300, w, 30), (0.45, 0.32, 0.22), 4)
    outline_fill(c, lambda: rrect(c, x - 120, y - 480, 240, 160, 8), (0.15, 0.15, 0.18), 4)
    c.rectangle(x - 105, y - 465, 210, 130); c.set_source_rgb(0.25, 0.45, 0.70); c.fill()
    c.rectangle(x - 12, y - 322, 24, 22); c.set_source_rgb(0.15, 0.15, 0.18); c.fill()


def sleeping_bag(c, x, y, k=1.0):
    w = 420 * ease(k)
    if w < 5: return
    outline_fill(c, lambda: rrect(c, x - 60, y - 70, w, 70, 32), (0.30, 0.55, 0.35), 4)
    c.move_to(x - 40, y - 35); c.line_to(x - 60 + w - 20, y - 35); c.set_source_rgba(0, 0, 0, 0.25); c.set_line_width(4); c.stroke()
    outline_fill(c, lambda: ellipse(c, x - 60 + w - 10, y - 35, 34, 42), (0.25, 0.48, 0.30), 4)


def scroll(c, x, y, k, t=0):
    """Bank statement unrolling from a hand at (x, y) down to the floor and across it."""
    drop = (FLOOR + 40 - y) * ease(clamp(k * 1.6))
    run = 700 * ease(clamp(k * 1.6 - 0.6))
    c.move_to(x - 40, y); c.line_to(x + 40, y); c.line_to(x + 40, y + drop); c.line_to(x + 40 - run, y + drop + run * 0.06)
    c.line_to(x - 40 - run, y + drop + run * 0.06 - 80 if run > 5 else y + drop); c.line_to(x - 40, y + drop - 80 if run > 5 else y + drop)
    c.close_path()
    c.set_source_rgb(0.97, 0.97, 0.93); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
    for ly in range(int(y + 20), int(y + drop - 10), 26):
        c.rectangle(x - 28, ly, 40 + (ly * 7) % 18, 4); c.set_source_rgb(0.55, 0.55, 0.6); c.fill()
        c.rectangle(x + 18, ly, 14, 4); c.set_source_rgb(0.85, 0.2, 0.2); c.fill()


def model_rocket(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: (c.move_to(sx * 22, -20), c.line_to(sx * 52, 0), c.line_to(sx * 22, -70), c.close_path()), RED, 4)
    outline_fill(c, lambda: rrect(c, -24, -230, 48, 220, 10), (0.96, 0.96, 0.96), 4)
    outline_fill(c, lambda: (c.move_to(-24, -225), c.curve_to(-24, -270, 0, -300, 0, -300), c.curve_to(0, -300, 24, -270, 24, -225), c.close_path()), RED, 4)
    outline_fill(c, lambda: c.arc(0, -160, 12, 0, 2 * math.pi), (0.45, 0.70, 0.95), 3)
    c.restore()


def launch_pad(c, x, y):
    outline_fill(c, lambda: c.rectangle(x - 80, y - 14, 160, 14), (0.45, 0.45, 0.48), 4)
    c.rectangle(x + 40, y - 330, 6, 320); c.set_source_rgb(0.35, 0.35, 0.38); c.fill()


def puff(c, x, y, r, col, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def explosion(c, x, y, k, scale=1.0):
    """k: 0 (start) .. 1 (smoke gone)."""
    if k <= 0 or k >= 1: return
    rng = random.Random(7)
    grow = ease(clamp(k * 3)) * scale
    fade = 1 - ease(clamp((k - 0.45) / 0.55))
    hot = 1 - ease(clamp(k * 2.2))
    for i in range(16):
        a = rng.uniform(0, 2 * math.pi); d = rng.uniform(0, 150) * grow
        r = rng.uniform(60, 120) * grow
        px, py = x + math.cos(a) * d, y - 120 * grow + math.sin(a) * d * 0.8 - k * 120 * scale
        col = (lerp(0.35, 1.0, hot), lerp(0.33, 0.62, hot), lerp(0.33, 0.15, hot))
        c.arc(px, py, r + 6, 0, 2 * math.pi); c.set_source_rgba(*LINE, fade); c.fill()
        puff(c, px, py, r, col, fade)
    if hot > 0.3:
        for i in range(8):
            a = rng.uniform(0, 2 * math.pi); d = rng.uniform(0, 70) * grow
            puff(c, x + math.cos(a) * d, y - 120 * grow + math.sin(a) * d, 45 * grow, (1.0, 0.92, 0.45), hot)


def big_rocket(c, x, y, s=1.0, flame=0.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if flame > 0:
        fl = 1 + 0.15 * math.sin(t * 40)
        for r, col in ((1.0, (1.0, 0.55, 0.15)), (0.6, (1.0, 0.9, 0.4))):
            c.move_to(-50 * r, 0); c.curve_to(-40 * r, 180 * flame * fl * r, 0, 340 * flame * fl * r, 0, 360 * flame * fl * r)
            c.curve_to(0, 340 * flame * fl * r, 40 * r, 180 * flame * fl * r, 50 * r, 0); c.close_path()
            c.set_source_rgb(*col); c.fill()
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: (c.move_to(sx * 60, -40), c.line_to(sx * 130, 10), c.line_to(sx * 60, -200), c.close_path()), (0.25, 0.25, 0.30), 5)
    outline_fill(c, lambda: rrect(c, -62, -720, 124, 700, 20), (0.94, 0.94, 0.96), 5)
    outline_fill(c, lambda: (c.move_to(-62, -700), c.curve_to(-62, -820, 0, -880, 0, -880), c.curve_to(0, -880, 62, -820, 62, -700), c.close_path()), (0.25, 0.25, 0.30), 5)
    for wy in (-560, -440):
        outline_fill(c, lambda wy=wy: c.arc(0, wy, 26, 0, 2 * math.pi), (0.45, 0.70, 0.95), 4)
    c.rectangle(-62, -300, 124, 26); c.set_source_rgb(0.25, 0.25, 0.30); c.fill()
    c.restore()


def scorch(c, x, y, w=520, a=1.0):
    rng = random.Random(3)
    c.save(); c.translate(x, y); c.scale(1, 0.22)
    c.move_to(w / 2, 0)
    for k in range(1, 41):
        ang = k / 40 * 2 * math.pi; r = w / 2 * (0.75 + 0.35 * rng.random())
        c.line_to(math.cos(ang) * r, math.sin(ang) * r)
    c.close_path(); c.restore()
    c.set_source_rgba(0.05, 0.04, 0.04, 0.85 * a); c.fill()
    c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, w * 0.22, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, a); c.fill()


def lemonade_stand(c, x, y, wet=0.0):
    wood = (0.62, 0.42, 0.24)
    for sx in (-1, 1):
        c.rectangle(x + sx * 170 - 10, y - 430, 20, 430); c.set_source_rgb(*shade(wood, 0.7)); c.fill()
    outline_fill(c, lambda: c.rectangle(x - 200, y - 230, 400, 230), wood, 5)
    outline_fill(c, lambda: c.rectangle(x - 215, y - 250, 430, 26), shade(wood, 0.85), 4)
    outline_fill(c, lambda: c.rectangle(x - 190, y - 460, 380, 70), (0.98, 0.92, 0.45), 5)
    for k in range(6):
        c.rectangle(x - 190 + k * 64, y - 460, 32, 70); c.set_source_rgba(1, 1, 1, 0.5); c.fill()
    sign_text(c, "LEMONADE $1", x, y - 120, 64, YELLOW, 7)
    outline_fill(c, lambda: rrect(c, x - 80, y - 360, 70, 110, 10), (1.0, 0.95, 0.55), 4)
    for k in range(3):
        outline_fill(c, lambda k=k: c.rectangle(x + 20 + k * 50, y - 300, 36, 50), (0.95, 0.95, 0.92), 3)


RAIN = [(random.Random(k).uniform(0, W), random.Random(k + 99).uniform(0, H), random.Random(k + 7).uniform(0.7, 1.3)) for k in range(160)]


def rain(c, t, a=1.0):
    c.set_source_rgba(0.15, 0.18, 0.25, 0.35 * a); c.paint()
    c.set_line_width(3)
    for x, y, sp in RAIN:
        yy = (y + t * 1400 * sp) % (H + 100) - 50; xx = x - (t * 250 * sp) % 200
        c.move_to(xx, yy); c.rel_line_to(-10, 40); c.set_source_rgba(0.75, 0.85, 1.0, 0.55 * a); c.stroke()


def water_case(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(4):
        for r in range(2):
            outline_fill(c, lambda k=k, r=r: rrect(c, -110 + k * 55 + r * 12, -150 + r * 8, 46, 140, 12), (0.55, 0.80, 0.98), 3)
            c.rectangle(-110 + k * 55 + r * 12, -90 + r * 8, 46, 26); c.set_source_rgb(0.2, 0.45, 0.85); c.fill()
    c.rectangle(-120, -60, 240, 60); c.set_source_rgba(0.9, 0.95, 1.0, 0.45); c.fill()
    c.rectangle(-120, -160, 240, 160); c.set_source_rgb(*LINE); c.set_line_width(4); c.stroke()
    c.restore()


def bottle(c, x, y, s=1.0):
    outline_fill(c, lambda: rrect(c, x - 18 * s, y - 110 * s, 36 * s, 110 * s, 10 * s), (0.55, 0.80, 0.98), 3)
    c.rectangle(x - 18 * s, y - 70 * s, 36 * s, 22 * s); c.set_source_rgb(0.2, 0.45, 0.85); c.fill()
    outline_fill(c, lambda: c.rectangle(x - 9 * s, y - 128 * s, 18 * s, 18 * s), (0.2, 0.45, 0.85), 3)


def cooler(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    outline_fill(c, lambda: rrect(c, -130, -170, 260, 170, 18), (0.20, 0.45, 0.80), 5)
    outline_fill(c, lambda: rrect(c, -140, -200, 280, 50, 14), (0.95, 0.95, 0.95), 5)
    outline_fill(c, lambda: rrect(c, -50, -225, 100, 30, 10), (0.30, 0.30, 0.35), 4)
    c.restore()


def cart(c, x, y, t=0):
    """HYDRATION STATION pushcart with umbrella and bottles."""
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: c.arc(x + sx * 170, y - 45, 45, 0, 2 * math.pi), (0.2, 0.2, 0.22), 5)
        c.arc(x + sx * 170, y - 45, 14, 0, 2 * math.pi); c.set_source_rgb(0.7, 0.7, 0.72); c.fill()
    outline_fill(c, lambda: rrect(c, x - 260, y - 330, 520, 260, 16), (0.20, 0.55, 0.85), 5)
    outline_fill(c, lambda: c.rectangle(x - 245, y - 300, 490, 90), (0.95, 0.95, 0.95), 4)
    sign_text(c, "HYDRATION", x, y - 262, 48, BLUE, 0)
    sign_text(c, "STATION", x, y - 218, 38, (0.1, 0.25, 0.5), 0)
    for k in range(7):
        bottle(c, x - 210 + k * 70, y - 330, 0.8)
    c.rectangle(x - 6, y - 700, 12, 380); c.set_source_rgb(*LINE); c.fill()
    for k in range(8):
        def wedge(k=k):
            a0, a1 = math.pi + k * math.pi / 8, math.pi + (k + 1) * math.pi / 8
            c.move_to(x, y - 700); c.arc(x, y - 640, 330, a0, a1); c.close_path()
        c.save(); c.translate(0, 0); outline_fill(c, wedge, (0.95, 0.30, 0.25) if k % 2 else (0.98, 0.95, 0.92), 4); c.restore()


def money_stack(c, x, y, n=3):
    for k in range(n):
        outline_fill(c, lambda k=k: rrect(c, x - 90, y - 34 * (k + 1), 180, 34, 6), MONEY, 4)
        c.rectangle(x - 18, y - 34 * (k + 1), 36, 34); c.set_source_rgb(0.92, 0.88, 0.70); c.fill()


def alarm_clock(c, x, y, text, t, blink=False, glow=(1.0, 0.25, 0.2)):
    on = not blink or (t * 2.5) % 1 < 0.6
    if on: _glow(c, x, y - 60, 260, glow, 0.25)
    outline_fill(c, lambda: rrect(c, x - 110, y - 120, 220, 120, 18), (0.12, 0.12, 0.14), 5)
    c.rectangle(x - 90, y - 100, 180, 80); c.set_source_rgb(0.04, 0.04, 0.05); c.fill()
    if on: sign_text(c, text, x, y - 34, 62, glow, 0)


def laptop(c, x, y, t=0):
    _glow(c, x, y - 150, 360, (0.55, 0.75, 1.0), 0.35)
    outline_fill(c, lambda: (c.move_to(x - 150, y - 230), c.line_to(x + 150, y - 230), c.line_to(x + 135, y - 20), c.line_to(x - 135, y - 20), c.close_path()), (0.62, 0.64, 0.68), 5)
    c.rectangle(x - 132, y - 215, 264, 180); c.set_source_rgb(0.78, 0.88, 1.0); c.fill()
    for k in range(5):
        c.rectangle(x - 110, y - 195 + k * 30, 80 + ((k * 53 + int(t * 3) * 17) % 120), 9); c.set_source_rgb(0.3, 0.45, 0.7); c.fill()
    outline_fill(c, lambda: rrect(c, x - 180, y - 22, 360, 22, 6), (0.55, 0.57, 0.60), 4)


def kitchen_table(c, x, y=FLOOR + 40, w=900):
    """Table edge in the foreground: covers the characters' legs (they stand behind it)."""
    wood = (0.50, 0.34, 0.22)
    outline_fill(c, lambda: c.rectangle(x - w / 2, y - 250, w, 44), wood, 5)
    outline_fill(c, lambda: c.rectangle(x - w / 2 + 30, y - 206, w - 60, H), shade(wood, 0.75), 5)


def whiteboard(c, items, t):
    x, y, w, h = 470, 150, 980, 520
    for sx in (x + 80, x + w - 80):
        c.rectangle(sx - 8, y + h, 16, HORIZON - y - h); c.set_source_rgb(0.5, 0.5, 0.55); c.fill()
    outline_fill(c, lambda: rrect(c, x - 14, y - 14, w + 28, h + 28, 10), (0.70, 0.72, 0.76), 5)
    c.rectangle(x, y, w, h); c.set_source_rgb(0.97, 0.98, 0.99); c.fill()
    for k, (t0, text, col, size, iy) in enumerate(items):
        n = int(len(text) * clamp((t - t0) / 0.6))
        if n > 0: txt(c, text[:n], x + 60, y + iy, size, col, center=False)


def no_sign(c, x, y, t=0, drop=1.0):
    k = back_out(drop)
    c.save(); c.translate(x, y); c.rotate(0.03)
    c.rectangle(-10, -560 * k, 20, 560 * k); c.set_source_rgb(0.45, 0.45, 0.48); c.fill()
    c.translate(0, -560 * k)
    outline_fill(c, lambda: rrect(c, -240, -170, 480, 210, 18), (0.95, 0.95, 0.95), 6)
    c.rectangle(-225, -155, 450, 180); c.set_source_rgb(0.85, 0.12, 0.14); c.set_line_width(10); c.stroke()
    sign_text(c, "NO VENDORS", 0, -60, 78, RED, 0)
    txt(c, "BY ORDER OF THE CITY", 0, 0, 28, (0.2, 0.2, 0.22))
    c.restore()


def day_card(c, t, n, t0=0.15, t1=2.6):
    """Calendar page that slams in top-left on the first shot of each day."""
    if not (t0 <= t <= t1 + 0.35): return
    k = back_out((t - t0) / 0.3); out = ease((t - t1) / 0.35)
    x, y = 70 - out * 480, 60
    c.save(); c.translate(x + 150, y + 160); c.rotate(-0.05); c.scale(k, k); c.translate(-150, -160)
    rrect(c, 10, 14, 300, 320, 20); c.set_source_rgba(0, 0, 0, 0.4); c.fill()
    outline_fill(c, lambda: rrect(c, 0, 0, 300, 320, 20), (0.98, 0.97, 0.94), 6)
    outline_fill(c, lambda: (c.move_to(0, 90), c.line_to(0, 20), c.arc(20, 20, 20, math.pi, 1.5 * math.pi), c.line_to(280, 0),
                             c.arc(280, 20, 20, 1.5 * math.pi, 0), c.line_to(300, 90), c.close_path()), RED, 6)
    sign_text(c, "DAY", 150, 70, 58, WHITE, 0)
    sign_text(c, str(n), 150, 280, 180 if n < 10 else 160, (0.08, 0.08, 0.1), 0)
    for rx in (70, 230):
        outline_fill(c, lambda rx=rx: c.arc(rx, 0, 14, 0, 2 * math.pi), (0.6, 0.6, 0.62), 4)
    c.restore()


def tag(c, t, t0, text, x, y, tx, ty, col=YELLOW):
    """Pop-in label with a line pointing at (tx, ty)."""
    if t < t0: return
    k = back_out((t - t0) / 0.3)
    c.move_to(x, y); c.line_to(lerp(x, tx, k), lerp(y, ty, k)); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke()
    c.move_to(x, y); c.line_to(lerp(x, tx, k), lerp(y, ty, k)); c.set_source_rgb(*col); c.set_line_width(5); c.stroke()
    c.save(); c.translate(x, y); c.scale(k, k)
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(64); w = c.text_extents(text).x_advance + 50
    outline_fill(c, lambda: rrect(c, -w / 2, -50, w, 84, 16), col, 6)
    sign_text(c, text, 0, 14, 64, (0.08, 0.08, 0.1), 0)
    c.restore()


def counter(c, t, t0, t1, v0, v1, x, y, size=150, fmt="${:,}", col=GREEN):
    if t < t0: return
    v = int(round(lerp(v0, v1, ease((t - t0) / max(0.01, t1 - t0)))))
    s = back_out((t - t0) / 0.25)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size); text = fmt.format(v); e = c.text_extents(text)
    c.move_to(-e.x_advance / 2 + 8, 8); c.text_path(text); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
    c.move_to(-e.x_advance / 2, 0); c.text_path(text); c.set_source_rgb(0.03, 0.03, 0.04); c.set_line_width(size * 0.1); c.set_line_join(1); c.stroke()
    c.move_to(-e.x_advance / 2, 0); c.text_path(text); c.set_source_rgb(*col); c.fill()
    c.restore()


def stamp(c, t, t0, text, x, y, col=RED, size=90, rot=-0.15):
    if t < t0: return
    k = clamp((t - t0) / 0.18); s = lerp(2.2, 1.0, ease(k))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size); e = c.text_extents(text)
    c.push_group()
    rrect(c, -e.x_advance / 2 - 24, -size * 0.95, e.x_advance + 48, size * 1.2, 12); c.set_source_rgb(*col); c.set_line_width(10); c.stroke()
    c.move_to(-e.x_advance / 2, 0); c.text_path(text); c.set_source_rgb(*col); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(ease(k) * 0.92)
    c.restore()


# ------------------------------------------------------------------ sets
def apartment(c, t, dark=0.35):
    living_room(c, t)
    if dark: c.set_source_rgba(0.02, 0.03, 0.08, dark); c.paint()


def night_kitchen(c, t, a=0.5):
    kitchen(c, t)
    c.set_source_rgba(0.02, 0.02, 0.07, a); c.paint()


BED_X0, BED_X1, BED_TOP = 250, 1110, 700


def bedroom(c, t, lamp=0.0):
    wall = (0.12, 0.13, 0.22)
    c.set_source_rgb(*wall); c.paint()
    for x in range(0, W, 90):
        c.rectangle(x, 0, 3, HORIZON); c.set_source_rgba(0, 0, 0, 0.12); c.fill()
    wx, wy, ww, wh = 1240, 160, 380, 360
    _glow(c, wx + ww / 2, wy + wh / 2, 420, (0.55, 0.65, 1.0), 0.12)
    outline_fill(c, lambda: c.rectangle(wx - 16, wy - 16, ww + 32, wh + 32), (0.78, 0.76, 0.72), 5)
    g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgb(0, 0.04, 0.06, 0.18); g.add_color_stop_rgb(1, 0.12, 0.15, 0.32)
    c.rectangle(wx, wy, ww, wh); c.set_source(g); c.fill()
    c.arc(wx + 270, wy + 90, 40, 0, 2 * math.pi); c.set_source_rgb(0.96, 0.94, 0.82); c.fill()
    c.rectangle(wx + ww / 2 - 4, wy, 8, wh); c.rectangle(wx, wy + wh / 2 - 4, ww, 8); c.set_source_rgb(0.78, 0.76, 0.72); c.fill()
    for side in (-1, 1):
        cx0 = wx - 40 if side < 0 else wx + ww - 60
        outline_fill(c, lambda cx0=cx0: rrect(c, cx0, wy - 40, 100, wh + 110, 18), (0.22, 0.30, 0.45), 4)
    outline_fill(c, lambda: c.rectangle(wx - 70, wy - 50, ww + 140, 16), (0.25, 0.20, 0.18), 3)
    _floor(c, HORIZON, (0.17, 0.13, 0.13), (0.11, 0.08, 0.08))
    c.rectangle(0, HORIZON - 16, W, 16); c.set_source_rgb(*shade(wall, 0.6)); c.fill()
    outline_fill(c, lambda: rrect(c, BED_X0 - 40, 470, 70, FLOOR - 470, 14), (0.33, 0.22, 0.15), 5)
    outline_fill(c, lambda: rrect(c, BED_X1 - 30, 620, 50, FLOOR - 620, 10), (0.33, 0.22, 0.15), 5)
    outline_fill(c, lambda: c.rectangle(BED_X0, BED_TOP + 70, BED_X1 - BED_X0, 90), (0.30, 0.20, 0.14), 5)
    outline_fill(c, lambda: rrect(c, BED_X0, BED_TOP, BED_X1 - BED_X0, 80, 18), (0.86, 0.86, 0.90), 5)
    outline_fill(c, lambda: ellipse(c, BED_X0 + 150, BED_TOP - 22, 120, 42), (0.95, 0.95, 0.97), 4)
    # nightstand
    outline_fill(c, lambda: c.rectangle(1180, 690, 220, FLOOR - 690), (0.38, 0.26, 0.18), 5)
    c.rectangle(1200, 740, 180, 6); c.set_source_rgb(*LINE); c.fill()
    if lamp: c.set_source_rgba(1.0, 0.85, 0.55, 0.12 * lamp); c.paint()


def blanket(c, x0, h=140):
    col = (0.80, 0.42, 0.22)
    def path():
        c.move_to(x0, BED_TOP + 60)
        c.curve_to(x0 - 30, BED_TOP - 40 * h / 140, x0 + 40, BED_TOP - h - 10, x0 + 180, BED_TOP - h)
        c.curve_to(x0 + 330, BED_TOP - h + 10, x0 + 420, BED_TOP - 70, BED_X1 + 30, BED_TOP - 40)
        c.line_to(BED_X1 + 30, BED_TOP + 110); c.line_to(x0, BED_TOP + 110); c.close_path()
    outline_fill(c, path, col, 5)
    c.move_to(x0 + 40, BED_TOP + 20); c.curve_to(x0 + 200, BED_TOP - 40, x0 + 400, BED_TOP + 10, BED_X1, BED_TOP - 10)
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(6); c.stroke()


def sleeper(c, t, expr=SLEEP, look=(0.2, 0.3), sit=0.0, sweat=False):
    k = ease(sit)
    ang = lerp(-(math.pi / 2 - 0.22), -0.05, k)
    hx, hy = lerp(BED_X0 + 470, BED_X0 + 330, k), lerp(BED_TOP + 40, BED_TOP + 60, k)
    c.save(); c.rectangle(0, 0, W, BED_TOP + 70); c.clip(); c.translate(hx, hy); c.rotate(ang)
    character(c, YOU, 0, 0, 0.8, t, expr, "crossed" if k < 0.5 else "beg", look=look, seated=True, sweat=sweat, blinks=[] if expr is SLEEP else None)
    c.restore()
    if k < 0.5: blanket(c, BED_X0 + 300)
    else: blanket(c, BED_X0 + 160, h=60)


def zzz(c, t, x, y):
    c.select_font_face(TITLE_FONT, 0, 0)
    for k in range(3):
        p = (t * 0.45 + k / 3) % 1
        c.set_font_size(34 + 26 * p); c.move_to(x + 40 * p + k * 6, y - 150 * p)
        c.set_source_rgba(0.85, 0.88, 1.0, 0.8 * (1 - p) * min(1, p * 5)); c.show_text("Z")


def parking_lot(c, t, dusk=0.0):
    sky0 = [lerp(a, b, dusk) for a, b in zip((0.45, 0.70, 0.95), (0.22, 0.18, 0.40))]
    sky1 = [lerp(a, b, dusk) for a, b in zip((0.80, 0.90, 1.0), (0.98, 0.55, 0.35))]
    g = cairo.LinearGradient(0, 0, 0, HORIZON); g.add_color_stop_rgb(0, *sky0); g.add_color_stop_rgb(1, *sky1)
    c.rectangle(0, 0, W, HORIZON); c.set_source(g); c.fill()
    for cx, cy, r in ((300, 160, 60), (380, 150, 75), (460, 170, 55), (1500, 120, 50), (1570, 105, 65)):
        puff(c, cx, cy, r, (1, 1, 1), 0.75 - 0.4 * dusk)
    # apartment block
    bcol = [lerp(a, b, dusk) for a, b in zip((0.78, 0.62, 0.50), (0.40, 0.30, 0.32))]
    outline_fill(c, lambda: c.rectangle(-20, 260, 900, HORIZON - 260), bcol, 5)
    for r in range(4):
        for k in range(6):
            lit = dusk > 0.3 and (r * 7 + k * 3) % 4 == 0
            outline_fill(c, lambda r=r, k=k: c.rectangle(40 + k * 140, 300 + r * 120, 80, 80),
                         (1.0, 0.85, 0.45) if lit else (0.55, 0.70, 0.85), 3)
    outline_fill(c, lambda: c.rectangle(1300, 420, 700, HORIZON - 420), shade(bcol, 0.85), 5)
    for k in range(4):
        outline_fill(c, lambda k=k: c.rectangle(1340 + k * 150, 470, 90, 90), (0.55, 0.70, 0.85), 3)
    # asphalt
    c.rectangle(0, HORIZON, W, H - HORIZON); c.set_source_rgb(*[lerp(a, b, dusk) for a, b in zip((0.33, 0.34, 0.37), (0.20, 0.19, 0.24))]); c.fill()
    for x in range(-100, W + 200, 330):
        c.move_to(x, HORIZON + 10); c.line_to(x - 120, H); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(10); c.stroke()
    c.rectangle(0, HORIZON - 8, W, 16); c.set_source_rgb(0.62, 0.62, 0.62); c.fill()


def park(c, t, gloom=0.0, court=False, hot=0.0):
    sky0 = [lerp(a, b, gloom) for a, b in zip((0.40, 0.68, 0.98), (0.38, 0.42, 0.50))]
    sky1 = [lerp(a, b, gloom) for a, b in zip((0.82, 0.93, 1.0), (0.58, 0.62, 0.68))]
    if hot: sky1 = [lerp(a, b, hot) for a, b in zip(sky1, (1.0, 0.90, 0.65))]
    g = cairo.LinearGradient(0, 0, 0, HORIZON); g.add_color_stop_rgb(0, *sky0); g.add_color_stop_rgb(1, *sky1)
    c.rectangle(0, 0, W, HORIZON); c.set_source(g); c.fill()
    if gloom < 0.5:
        _glow(c, 1650, 150, 380 + 150 * hot, (1.0, 0.92, 0.5), 0.5 + 0.3 * hot)
        outline_fill(c, lambda: c.arc(1650, 150, 70, 0, 2 * math.pi), (1.0, 0.88, 0.35), 5)
    else:
        for cx, cy, r in ((200, 120, 110), (420, 100, 140), (700, 130, 120), (1000, 90, 150), (1350, 120, 130), (1700, 100, 150)):
            puff(c, cx, cy, r, (0.45, 0.48, 0.55))
    tg = [lerp(a, b, gloom) for a, b in zip((0.25, 0.55, 0.28), (0.20, 0.36, 0.25))]
    for tx in (120, 520, 1450, 1820):
        c.rectangle(tx - 18, HORIZON - 260, 36, 260); c.set_source_rgb(0.40, 0.27, 0.18); c.fill()
        for dx, dy, r in ((-70, -280, 110), (60, -300, 120), (0, -380, 130)):
            outline_fill(c, lambda tx=tx, dx=dx, dy=dy, r=r: c.arc(tx + dx, HORIZON + dy, r, 0, 2 * math.pi), tg, 5)
    if court:
        c.rectangle(0, HORIZON, W, H - HORIZON); c.set_source_rgb(0.80, 0.45, 0.30); c.fill()
        c.move_to(0, HORIZON + 60); c.line_to(W, HORIZON + 60); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
        c.save(); c.translate(W / 2, HORIZON + 60); c.scale(1, 0.18); c.arc(0, 0, 420, 0, math.pi); c.restore()
        c.set_line_width(8); c.stroke()
        # chain-link fence along the back
        for x in range(0, W, 40):
            c.move_to(x, HORIZON - 330); c.line_to(x + 120, HORIZON); c.move_to(x + 120, HORIZON - 330); c.line_to(x, HORIZON)
        c.set_source_rgba(0.75, 0.78, 0.80, 0.55); c.set_line_width(2); c.stroke()
        c.rectangle(0, HORIZON - 336, W, 8); c.set_source_rgb(0.6, 0.62, 0.65); c.fill()
        # hoop
        c.rectangle(1720, HORIZON - 520, 18, 520); c.set_source_rgb(0.3, 0.3, 0.32); c.fill()
        outline_fill(c, lambda: c.rectangle(1600, HORIZON - 620, 200, 130), (0.95, 0.95, 0.95), 5)
        c.save(); c.translate(1640, HORIZON - 480); c.scale(1, 0.3); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.95, 0.40, 0.15); c.set_line_width(7); c.stroke()
    else:
        c.rectangle(0, HORIZON, W, H - HORIZON); c.set_source_rgb(*shade(tg, 1.15)); c.fill()
        c.move_to(0, HORIZON + 140); c.curve_to(600, HORIZON + 100, 1300, HORIZON + 180, W, HORIZON + 130)
        c.line_to(W, HORIZON + 210); c.curve_to(1300, HORIZON + 260, 600, HORIZON + 180, 0, HORIZON + 220); c.close_path()
        c.set_source_rgb(0.80, 0.72, 0.58); c.fill()
    if hot:
        c.set_source_rgba(1.0, 0.7, 0.3, 0.12 * hot); c.paint()


def gym(c, t):
    wall = (0.22, 0.24, 0.28)
    c.set_source_rgb(*wall); c.paint()
    c.rectangle(0, 120, W, 40); c.set_source_rgb(0.95, 0.45, 0.15); c.fill()
    for k, mx in enumerate((300, 960, 1620)):
        outline_fill(c, lambda mx=mx: c.rectangle(mx - 260, 220, 520, 460), (0.70, 0.80, 0.88), 5)
        c.move_to(mx - 200, 240); c.line_to(mx - 60, 660); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(26); c.stroke()
    sign_text(c, "IRON TEMPLE GYM", W / 2, 105, 70, (0.95, 0.45, 0.15), 6)
    _floor(c, HORIZON, (0.14, 0.14, 0.16), (0.10, 0.10, 0.12))
    for k in range(5):  # dumbbell rack
        x = 1300 + k * 110
        outline_fill(c, lambda x=x: c.rectangle(x - 40, HORIZON - 50, 80, 36), (0.15, 0.15, 0.17), 4)
        outline_fill(c, lambda x=x: c.rectangle(x - 50, HORIZON - 70, 22, 60), (0.3, 0.3, 0.33), 3)
        outline_fill(c, lambda x=x: c.rectangle(x + 28, HORIZON - 70, 22, 60), (0.3, 0.3, 0.33), 3)


def split(c, t, left, right, divider=(1, 1, 1)):
    """Two scenes side by side (phone calls). Each fn(c, t) draws a full 1920 stage, centred on x=960."""
    for k, fn in enumerate((left, right)):
        c.save(); c.rectangle(k * W / 2, 0, W / 2, H); c.clip()
        c.translate(-W / 4 + k * W / 2, 0); fn(c, t); c.restore()
    c.rectangle(W / 2 - 6, 0, 12, H); c.set_source_rgb(*LINE); c.fill()
    c.rectangle(W / 2 - 3, 0, 6, H); c.set_source_rgb(*divider); c.fill()


def phone(c, t, fn, buzz=0.0, bg=(0.07, 0.08, 0.12)):
    phone_closeup(c, t, fn, skin=YOU["skin"], sleeve=YOU["top"], bg=bg, buzz=buzz)


# ------------------------------------------------------------------ phone screens
def bank_screen(t):
    def f(c, x, y, w, h):
        c.rectangle(x, y, w, 170); c.set_source_rgb(0.10, 0.35, 0.65); c.fill()
        screen_text(c, "MY BANK", 0, y + 110, 44, (1, 1, 1), center_in=(x, w))
        screen_text(c, "Checking balance", 0, y + 270, 30, (0.4, 0.4, 0.45), bold=False, center_in=(x, w))
        k = ease(clamp((t - 0.3) / 1.2))
        screen_text(c, f"${lerp(2400, 11.43, k):,.2f}" if k < 1 else "$11.43", 0, y + 380, 96, (0.85, 0.15, 0.15), center_in=(x, w))
        for i, (a, b) in enumerate((("Cup noodles", "-$0.89"), ("Taco Town", "-$12.50"), ("Game store", "-$19.00"), ("Taco Town", "-$9.75"))):
            yy = y + 500 + i * 80
            c.rectangle(x + 30, yy + 25, w - 60, 2); c.set_source_rgb(0.88, 0.88, 0.9); c.fill()
            screen_text(c, a, x + 40, yy, 30, (0.15, 0.15, 0.18), bold=False)
            screen_text(c, b, x + w - 170, yy, 30, (0.85, 0.15, 0.15))
    return f


def rent_screen(t):
    def f(c, x, y, w, h):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.15, 0.10, 0.30); g.add_color_stop_rgb(1, 0.05, 0.05, 0.12)
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        screen_text(c, "11:58", 0, y + 230, 130, (1, 1, 1), bold=False, center_in=(x, w))
        screen_text(c, "Tuesday", 0, y + 290, 32, (0.8, 0.8, 0.9), bold=False, center_in=(x, w))
        k = back_out((t - 0.4) / 0.35)
        if k > 0:
            c.save(); c.translate(x + w / 2, y + 420); c.scale(k, k)
            rrect(c, -w / 2 + 20, -60, w - 40, 170, 26); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
            rrect(c, -w / 2 + 40, -40, 64, 64, 14); c.set_source_rgb(0.91, 0.15, 0.16); c.fill()
            screen_text(c, "!", 0, -18 + 26, 44, (1, 1, 1), center_in=(-w / 2 + 40, 64))
            screen_text(c, "RENT DUE", -w / 2 + 125, -2, 34, (0.1, 0.1, 0.12))
            screen_text(c, "$950 due in 30 days", -w / 2 + 40, 70, 30, (0.35, 0.35, 0.38), bold=False)
            c.restore()
    return f


def hat_screen(t):
    def f(c, x, y, w, h):
        c.rectangle(x, y, w, h); c.set_source_rgb(0.12, 0.10, 0.22); c.fill()
        screen_text(c, "SKIN SHOP", 0, y + 110, 44, (1.0, 0.85, 0.3), center_in=(x, w))
        cx, cy = x + w / 2, y + 420
        _glow(c, cx, cy, 220, (0.6, 0.4, 1.0), 0.5)
        outline_fill(c, lambda: c.arc(cx, cy, 90, 0, 2 * math.pi), (0.95, 0.80, 0.65), 5)
        outline_fill(c, lambda: c.rectangle(cx - 120, cy - 100, 240, 22), (0.1, 0.1, 0.12), 4)
        outline_fill(c, lambda: c.rectangle(cx - 70, cy - 250, 140, 160), (0.1, 0.1, 0.12), 4)
        c.rectangle(cx - 70, cy - 135, 140, 24); c.set_source_rgb(0.8, 0.15, 0.2); c.fill()
        for k in range(4):
            a = t * 2 + k * 1.6; sx, sy = cx + math.cos(a) * 150, cy - 80 + math.sin(a) * 120
            c.move_to(sx, sy - 14); c.line_to(sx + 5, sy); c.line_to(sx, sy + 14); c.line_to(sx - 5, sy); c.close_path()
            c.set_source_rgb(1, 0.95, 0.5); c.fill()
        screen_text(c, "Digital Top Hat", 0, y + 620, 38, (1, 1, 1), center_in=(x, w))
        screen_text(c, "$6.00", 0, y + 680, 40, (1.0, 0.85, 0.3), center_in=(x, w))
        ui_button(c, x + 60, y + 730, w - 120, 90, "PURCHASED", col=(0.20, 0.65, 0.35))
    return f


# ------------------------------------------------------------------ scenes
def s_title(c, t):
    parking_lot(c, t, 0.15)
    model_rocket(c, 1490, FLOOR - 20, 0.8)
    launch_pad(c, 1490, FLOOR - 6)
    character(c, YOU, 1270, FLOOR, 0.95, t, "shocked", "cheeks", look=(0.5, -0.1))
    character(c, ELON, 1720, FLOOR, 0.95, t, "happy", "wave", look=(-0.5, 0))
def o_title(c, t):
    title(c, t, [("WHAT", WHITE), ("IF", WHITE), ("ELON", RED), ("MUSK", RED)], x=70, y=200, size=150, t0=0.3)
    title(c, t, [("WAS", WHITE), ("YOUR", WHITE), ("MENTOR", YELLOW)], x=70, y=370, size=150, t0=0.8)
    title(c, t, [("FOR", WHITE), ("30", YELLOW), ("DAYS?", WHITE)], x=70, y=540, size=150, t0=1.3)
    a = clamp((t - 1.8) / 0.4)
    if a > 0:
        c.push_group()
        rrect(c, W / 2 - 520, H - 98, 1040, 62, 31); c.set_source_rgba(0, 0, 0, 0.7); c.fill()
        txt(c, "PARODY. Not affiliated with or endorsed by Elon Musk.", W / 2, H - 56, 30, (1, 1, 1))
        c.pop_group_to_source(); c.paint_with_alpha(a)


def s_broke(c, t):
    apartment(c, t, 0.3)
    character(c, YOU, 960, FLOOR, 1.0, t, "tired", "idle", look=(0, 0.1))
def o_broke(c, t):
    tag(c, t, L("broke", 0)[0] + 0.2, "YOU", 1400, 260, 1080, 300)


def s_bank(c, t): phone(c, t, bank_screen(t))
def s_rent(c, t): phone(c, t, rent_screen(t), bg=(0.12, 0.05, 0.08))


def s_noodles(c, t):
    night_kitchen(c, t, 0.35)
    character(c, YOU, 760, 1460, 1.5, t, "sad", "beg", look=(0.2, 0.5))
    hx, hy = hand(760, 1460, 1.5, "beg", 1)
    cup_noodles(c, hx - 20, hy + 40, 1.3, t)


def s_knock(c, t):
    bedroom(c, t)
    c.set_source_rgba(0.02, 0.02, 0.07, 0.4); c.paint()
    tk = L("knock", 0)[0] + 2.0
    sit = clamp((t - tk - 0.3) / 0.5)
    sleeper(c, t, SLEEP if sit == 0 else "shocked", look=(0.6, -0.2), sit=sit)
    if sit == 0: zzz(c, t, BED_X0 + 560, BED_TOP - 140)
    alarm_clock(c, 1290, 690, "3:00", t, glow=(0.3, 0.9, 0.4))
def o_knock(c, t):
    tk = L("knock", 0)[0] + 2.0
    impact(c, t, tk, "KNOCK", 1500, 200, size=130, col=WHITE, dur=0.8, rot=0.08)
    impact(c, t, tk + 0.45, "KNOCK", 1560, 360, size=130, col=WHITE, dur=1.0, rot=-0.06)


def s_reveal(c, t):
    hallway(c, t, door_x=1080, door_w=420)
    t_open = L("reveal", 0)[0] + 0.6
    if t >= t_open:
        character(c, ELON, 1290, FLOOR - 10, 1.0, t, expr_track(t, [(0, "smile"), (L("reveal", 1)[0], "happy")]),
                  "wave" if t > L("reveal", 1)[0] and t < L("reveal", 1)[0] + 1.6 else "idle", look=(-0.5, 0),
                  talking=talk("reveal", "E", t), light=(1.0, 0.72, 0.35, 0.18))
        flash(c, t, t_open, 0.25, (1.0, 0.85, 0.55))
    character(c, YOU, 520, FLOOR, 1.0, t, "tired" if t < t_open else "shocked", "idle" if t < t_open else "cheeks", look=(0.6, 0))
def o_reveal(c, t):
    tag(c, t, L("reveal", 0)[0] + 2.0, "ELON MUSK*", 1700, 200, 1420, 280, col=(0.95, 0.95, 0.95))
    if t > L("reveal", 0)[0] + 2.0:
        sign_text(c, "*parody", 1700, 290, 34, (1, 1, 1), 5)


def s_prank(c, t):
    hallway(c, t, door_x=1080, door_w=420)
    character(c, YOU, 640, 1460, 1.5, t, "confused", "shrug" if talk("prank", "Y", t) else "idle", look=(0.6, 0), talking=talk("prank", "Y", t))
    character(c, ELON, 1360, 1460, 1.5, t, CALM, "crossed", look=(-0.6, 0), talking=talk("prank", "E", t),
              light=(1.0, 0.72, 0.35, 0.15))


def contract_card(c, t, k, sign=0.0, t_lines=(0, 0)):
    if k <= 0: return
    s = back_out(k)
    c.save(); c.translate(W / 2, 470); c.rotate(0.02); c.scale(s, s)
    rrect(c, -380 + 14, -380 + 16, 760, 760, 10); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
    outline_fill(c, lambda: c.rectangle(-380, -380, 760, 760), (0.98, 0.97, 0.92), 7)
    sign_text(c, "MENTORSHIP CONTRACT", 0, -290, 56, (0.1, 0.1, 0.12), 0)
    c.rectangle(-300, -260, 600, 4); c.set_source_rgb(0.2, 0.2, 0.22); c.fill()
    if t >= t_lines[0]:
        txt(c, "RULE 1:", 0, -150, 44, RED)
        txt(c, "Do everything I say.", 0, -90, 44, (0.1, 0.1, 0.12))
    if t >= t_lines[1]:
        txt(c, "If you quit, you owe me:", 0, 10, 38, (0.25, 0.25, 0.28), bold=False)
        txt(c, "$1.00", 0, 90, 70, (0.1, 0.1, 0.12))
    c.rectangle(-280, 280, 560, 4); c.set_source_rgb(0.2, 0.2, 0.22); c.fill()
    txt(c, "signature", 0, 320, 26, (0.5, 0.5, 0.55), bold=False)
    if sign > 0:
        n = 60; m = int(n * ease(sign))
        for i in range(m):
            u = i / n; v = (i + 1) / n
            p = (-240 + u * 480, 250 + math.sin(u * 22) * 26 - u * 20)
            q = (-240 + v * 480, 250 + math.sin(v * 22) * 26 - v * 20)
            c.move_to(*p); c.line_to(*q)
        c.set_source_rgb(0.12, 0.2, 0.6); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    c.restore()


def s_contract(c, t):
    apartment(c, t, 0.25)
    character(c, YOU, 520, FLOOR, 1.0, t, "confused", "idle", look=(0.6, 0))
    character(c, ELON, 1400, FLOOR, 1.0, t, "smile", "point_l", look=(-0.6, 0), talking=talk("contract", "E", t))
    hx, hy = hand(1400, FLOOR, 1.0, "point_l")
    c.save(); c.translate(hx, hy); c.rotate(-0.1)
    outline_fill(c, lambda: c.rectangle(-60, -80, 120, 160), (0.98, 0.97, 0.92), 4)
    for k in range(5): c.rectangle(-40, -55 + k * 24, 80, 4); c.set_source_rgb(0.5, 0.5, 0.55); c.fill()
    c.restore()
def o_contract(c, t):
    k = clamp((t - L("contract", 1)[0] + 0.3) / 0.35)
    contract_card(c, t, k, 0, (L("contract", 1)[0], L("contract", 1)[0] + 1.7))


def s_sign(c, t):
    apartment(c, t, 0.4)
def o_sign(c, t):
    contract_card(c, t, 1.0, clamp((t - 0.3) / 1.6), (0, 0))
    impact(c, t, L("sign", 0)[0] + 1.6, "$0.00", 1560, 820, size=110, col=RED, dur=1.6, rot=0.08)


def s_d1_alarm(c, t):
    bedroom(c, t)
    c.set_source_rgba(0.02, 0.02, 0.07, 0.45); c.paint()
    tb = 0.5
    sit = clamp((t - tb - 0.6) / 0.6)
    sleeper(c, t, SLEEP if t < tb + 0.4 else "tired", look=(0.5, 0.1), sit=sit * 0.9)
    alarm_clock(c, 1290, 690, "4:00", t, blink=t > tb)
def o_d1_alarm(c, t):
    day_card(c, t, 1)
    impact(c, t, 0.5, "BEEP BEEP", 1480, 330, size=110, col=RED, dur=1.4, rot=0.06)


def s_d1_kitchen(c, t):
    kitchen(c, t)
    c.set_source_rgba(0.05, 0.05, 0.15, 0.25); c.paint()
    tY = L("d1_kitchen", 0)[1] - 0.6
    xY = lerp(-200, 460, ease((t - 0.2) / 1.6))
    character(c, YOU, xY, FLOOR, 1.0, t, "tired" if t < L("d1_kitchen", 1)[0] else "unimpressed", "idle", look=(0.6, 0),
              walk=t * 7 if t < 1.8 else None)
    character(c, ELON, 1250, FLOOR, 1.0, t, "happy" if talk("d1_kitchen", "E", t) else "smile", "phone", look=(-0.5, 0.2) if t > 2 else (0, 0.4),
              talking=talk("d1_kitchen", "E", t))
    hx, hy = hand(1250, FLOOR, 1.0, "phone")
    cup_noodles(c, hx, hy + 60, 0.9, t)
    c.move_to(hx - 10, hy + 20); c.line_to(hx + 40, hy - 70); c.move_to(hx + 4, hy + 20); c.line_to(hx + 56, hy - 66)
    c.set_source_rgb(0.75, 0.55, 0.30); c.set_line_width(6); c.stroke()


def s_d1_safe(c, t):
    kitchen(c, t)
    close = clamp((t - L("d1_safe", 0)[1] + 0.6) / 0.4)
    character(c, YOU, 430, FLOOR, 1.0, t, "shocked" if close > 0 else "confused", "beg" if close > 0 else "idle", look=(0.6, 0.1))
    character(c, ELON, 1420, FLOOR, 1.0, t, "smug", "point_l", look=(-0.5, 0.3))
    safe(c, 950, 632, close)
    if close <= 0:
        small_phone(c, 950, 540 + 60 * ease(t / 1.2), 0.2)


def s_d1_bag(c, t):
    apartment(c, t, 0.45)
    desk(c, 1000)
    sleeping_bag(c, 920, FLOOR - 20, clamp((t - 0.6) / 0.8))
    character(c, YOU, 430, FLOOR, 1.0, t, "confused", "shrug" if talk("d1_bag", "Y", t) else "idle", look=(0.6, 0.1),
              talking=talk("d1_bag", "Y", t))
    character(c, ELON, 1520, FLOOR, 1.0, t, "smile" if not talk("d1_bag", "E", t) else GRIN, "point_l" if t < 2.0 else "idle",
              look=(-0.6, 0.2), talking=talk("d1_bag", "E", t))


def s_d2_statement(c, t):
    apartment(c, t, 0.1)
    character(c, YOU, 480, FLOOR, 1.0, t, expr_track(t, [(0, "confused"), (L("d2_statement", 1)[0], "sad")]),
              "facepalm" if t > L("d2_statement", 1)[0] + 0.8 else "idle", look=(0.5, 0))
    character(c, ELON, 1250, FLOOR, 1.0, t, "unimpressed", "phone", look=(0.1, 0.5), talking=talk("d2_statement", "E", t))
    hx, hy = hand(1250, FLOOR, 1.0, "phone")
    scroll(c, hx + 10, hy - 30, clamp((t - 0.4) / 3.0), t)
def o_d2_statement(c, t):
    day_card(c, t, 2)
    a0 = L("d2_statement", 1)[0]
    stamp(c, t, a0 + 0.3, "TACOS -$47", 1660, 300, RED, 62, -0.08)
    stamp(c, t, a0 + 2.3, "GAME SKIN -$19", 1640, 430, RED, 62, 0.05)


def s_d2_hat(c, t): phone(c, t, hat_screen(t), bg=(0.10, 0.06, 0.16))


def s_d2_list(c, t):
    kitchen(c, t)
    character(c, YOU, 520, FLOOR, 1.0, t, "confused", "phone", look=(0.2, 0.5))
    character(c, ELON, 1380, FLOOR, 1.0, t, "neutral", "point_out", look=(-0.6, 0), talking=talk("d2_list", "E", t))
    hx, hy = hand(520, FLOOR, 1.0, "phone")
    outline_fill(c, lambda: rrect(c, hx - 40, hy - 90, 90, 120, 6), (0.98, 0.95, 0.60), 4)
def o_d2_list(c, t):
    t0 = L("d2_list", 1)[0]
    k = clamp((t - t0 + 0.2) / 0.35)
    if k <= 0: return
    s = back_out(k)
    c.save(); c.translate(W / 2, 470); c.rotate(-0.03); c.scale(s, s)
    outline_fill(c, lambda: c.rectangle(-300, -360, 600, 720), (0.98, 0.95, 0.60), 7)
    for y in range(-260, 360, 60): c.rectangle(-280, y, 560, 3); c.set_source_rgba(0.3, 0.5, 0.8, 0.4); c.fill()
    sign_text(c, "THINGS I NEED", 0, -290, 56, (0.1, 0.1, 0.12), 0)
    if t > t0 + 0.4: txt(c, "1. Rent", -240, -200, 46, (0.12, 0.2, 0.6), center=False)
    if t > t0 + 0.9: txt(c, "2. Food", -240, -140, 46, (0.12, 0.2, 0.6), center=False)
    if t > t0 + 1.4: txt(c, "3. Water", -240, -80, 46, (0.12, 0.2, 0.6), center=False)
    c.restore()


def s_d5_rocket(c, t):
    parking_lot(c, t)
    launch_pad(c, 960, FLOOR - 6)
    model_rocket(c, 960, FLOOR - 20, 1.0)
    character(c, YOU, 560, FLOOR, 1.0, t, "happy", "point_r" if t > 2.5 else "fists", look=(0.6, 0.1))
    character(c, ELON, 1380, FLOOR, 1.0, t, "smile", "crossed", look=(-0.5, 0.1))
def o_d5_rocket(c, t): day_card(c, t, 5)


def s_d5_boom(c, t):
    parking_lot(c, t)
    tb = 0.35
    launch_pad(c, 960, FLOOR - 6)
    if t < tb: model_rocket(c, 960, FLOOR - 20, 1.0)
    else: scorch(c, 960, FLOOR, 360, clamp((t - tb) / 0.3))
    character(c, YOU, 560, FLOOR, 1.0, t, "shocked" if t > tb else "happy", "cheeks" if t > tb + 0.2 else "fists", look=(0.6, 0.1),
              talking=talk("d5_boom", "Y", t), sweat=t > tb)
    character(c, ELON, 1380, FLOOR, 1.0, t, "shocked" if t < tb + 1.2 else "smile", "crossed", look=(-0.5, 0.1))
    explosion(c, 960, FLOOR - 40, (t - tb) / 2.4, 1.3)
    flash(c, t, tb, 0.25, (1, 0.9, 0.6))
def o_d5_boom(c, t):
    impact(c, t, 0.4, "BOOM!", W / 2, 260, size=200, col=(1.0, 0.6, 0.15), dur=1.3)


def s_d5_sorry(c, t):
    parking_lot(c, t)
    scorch(c, 960, FLOOR, 360)
    explosion(c, 960, FLOOR - 40, 0.75 + t * 0.05, 1.3)
    character(c, YOU, 640, 1460, 1.5, t, "scared", "beg", look=(0.6, 0), sweat=True)
    character(c, ELON, 1360, 1460, 1.5, t, "happy", "shrug", look=(-0.6, 0), talking=talk("d5_sorry", "E", t))


def s_d5_again(c, t):
    parking_lot(c, t)
    scorch(c, 960, FLOOR, 360)
    tl = 0.6
    k = clamp((t - tl) / 2.6)
    rx, ry = lerp(960, 2200, ease(k) ** 1.3), lerp(FLOOR - 20, 380, ease(clamp(k * 2.0))) + 120 * ease(clamp((k - 0.5) * 2))
    rot = lerp(0, 1.35, ease(clamp(k * 2.2)))
    look = clamp((rx - 960) / 900) * 0.8
    character(c, YOU, 520, FLOOR, 1.0, t, "shocked" if k < 0.4 else "happy", "fists" if k < 0.4 else "head", look=(look, -0.3))
    character(c, ELON, 1420, FLOOR, 1.0, t, "happy", "fists", look=(look, -0.3))
    launch_pad(c, 960, FLOOR - 6)
    if t > tl:
        for j in range(24):  # smoke trail
            kj = clamp(k - j * 0.025)
            if kj <= 0: break
            px = lerp(960, 2200, ease(kj) ** 1.3); py = lerp(FLOOR - 20, 380, ease(clamp(kj * 2.0))) + 120 * ease(clamp((kj - 0.5) * 2))
            puff(c, px, py, 22 + j * 2.4, (0.92, 0.92, 0.92), 0.85 - j * 0.03)
    model_rocket(c, rx, ry, 1.0, rot)


def s_d7_twenty(c, t):
    park(c, t)
    give = ease(clamp((t - 1.0) / 0.6))
    character(c, YOU, 560, FLOOR, 1.0, t, "confused" if give < 1 else "shocked", "idle", look=(0.6, 0.1))
    character(c, ELON, 1250, FLOOR, 1.0, t, "smile", "point_l", look=(-0.6, 0.1), talking=talk("d7_twenty", "E", t))
    hx, hy = hand(1250, FLOOR, 1.0, "point_l")
    bill(c, hx - 30, hy, "$20", 1.0, -0.15)
def o_d7_twenty(c, t): day_card(c, t, 7)


def s_d7_lemon(c, t):
    park(c, t)
    lemonade_stand(c, 960, FLOOR + 40)
    character(c, YOU, 960, FLOOR - 80, 1.0, t, "happy", "wave" if t > 2.5 else "idle", look=(0, 0.1))
    lemonade_stand_front(c, 960, FLOOR + 40)


def lemonade_stand_front(c, x, y):
    wood = (0.62, 0.42, 0.24)
    outline_fill(c, lambda: c.rectangle(x - 200, y - 230, 400, 230), wood, 5)
    outline_fill(c, lambda: c.rectangle(x - 215, y - 250, 430, 26), shade(wood, 0.85), 4)
    sign_text(c, "LEMONADE $1", x, y - 120, 64, YELLOW, 7)
    outline_fill(c, lambda: rrect(c, x - 140, y - 360, 70, 110, 10), (1.0, 0.95, 0.55), 4)
    for k in range(3):
        outline_fill(c, lambda k=k: c.rectangle(x + 30 + k * 50, y - 300, 36, 50), (0.95, 0.95, 0.92), 3)


def s_d7_rain(c, t):
    park(c, t, gloom=1.0)
    lemonade_stand(c, 960, FLOOR + 40)
    character(c, YOU, 960, FLOOR - 80, 1.0, t, "sad", "idle", look=(0, -0.3))
    lemonade_stand_front(c, 960, FLOOR + 40)
    rain(c, t)


def s_d7_lesson(c, t):
    park(c, t, gloom=1.0)
    character(c, YOU, 640, 1460, 1.5, t, "sad", "crossed", look=(0.6, 0))
    character(c, ELON, 1360, 1460, 1.5, t, "smile", "point_out" if t > L("d7_lesson", 1)[0] else "shrug", look=(-0.6, 0),
              talking=talk("d7_lesson", "E", t))
    # umbrella over Elon
    ux, uy = 1360, 230
    c.rectangle(ux + 120, uy, 10, 520); c.set_source_rgb(*LINE); c.fill()
    for k in range(6):
        def w(k=k):
            c.move_to(ux + 125, uy - 40); c.arc(ux + 125, uy + 60, 380, math.pi + k * math.pi / 6, math.pi + (k + 1) * math.pi / 6); c.close_path()
        outline_fill(c, w, (0.15, 0.15, 0.18) if k % 2 else (0.25, 0.25, 0.3), 5)
    rain(c, t, 0.8)


PLAYER_X = (240, 520, 1380, 1650)


def s_d9_court(c, t):
    park(c, t, court=True, hot=1.0)
    for k, (sp, x) in enumerate(zip(FANS, PLAYER_X)):
        character(c, sp, x, FLOOR, 0.9, t, "tired", "idle" if k % 2 else "hips", look=(0.5 if x < 960 else -0.5, 0.1), sweat=True)
    character(c, YOU, 960, FLOOR + 40, 1.05, t, "confused" if t < L("d9_court", 1)[0] + 3 else "smug", "idle", look=(0, 0.1))
def o_d9_court(c, t):
    day_card(c, t, 9)
    t0 = L("d9_court", 1)[0]
    stamp(c, t, t0 + 2.2, "90°F", 1560, 220, (1.0, 0.45, 0.1), 110, 0.08)
    stamp(c, t, t0 + 3.8, "NO WATER", 1500, 380, RED, 80, -0.06)


def s_d9_bottles(c, t):
    park(c, t)
    x = lerp(-150, 980, ease(t / (D["d9_bottles"] * 0.9)))
    character(c, YOU, x, FLOOR, 1.0, t, "smile", "beg", look=(0.5, 0), walk=t * 6)
    hx, hy = hand(x, FLOOR, 1.0, "beg", 1)
    water_case(c, hx - 20, hy + 90, 1.0)


def s_d9_sell(c, t):
    park(c, t, court=True, hot=0.8)
    character(c, YOU, 1300, FLOOR, 1.0, t, "happy", "point_l", look=(-0.6, 0))
    cooler(c, 1560, FLOOR + 20)
    for k, sp in enumerate(FANS):
        x = 900 - k * 250
        character(c, sp, x, FLOOR, 0.9, t, "happy" if k == 0 else "tired", "phone", look=(0.6, 0), sweat=k > 0)
        hx, hy = hand(x, FLOOR, 0.9, "phone")
        bottle(c, hx + 10, hy + 40, 0.9)
def o_d9_sell(c, t):
    counter(c, t, 0.3, L("d9_sell", 1)[0] + 0.6, 0, 48, W / 2, 280, 170)


def s_d9_proud(c, t):
    park(c, t, court=True, hot=0.6)
    character(c, YOU, 960, 1460, 1.5, t, "happy" if t > 1 else "smile", "beg", look=(0, 0.4))
    hx, hy = hand(960, 1460, 1.5, "beg", 1)
    for k in range(4): bill(c, hx - 60 + k * 18, hy - 10 - k * 8, "$" if k < 3 else "$10", 0.9, -0.3 + k * 0.18)


def s_d12_tired(c, t):
    apartment(c, t, 0.5)
    character(c, YOU, 960, FLOOR, 1.0, t, "tired", "idle", look=(0, 0.3), seated=True, sweat=True)
def o_d12_tired(c, t): day_card(c, t, 12)


def s_d12_quit(c, t):
    hallway(c, t, door_x=1180, door_w=380, open_door=False, wall=(0.07, 0.09, 0.16))
    character(c, YOU, lerp(500, 820, ease(t / 2.0)), FLOOR, 1.0, t, "angry", "fists", look=(0.6, 0), walk=t * 7 if t < 2.0 else None)
def o_d12_quit(c, t):
    stamp(c, t, 0.3, "2:00 AM", 1500, 220, (0.85, 0.85, 1.0), 90, 0.06)


def s_d12_elon(c, t):
    night_kitchen(c, t, 0.6)
    character(c, YOU, 380, FLOOR, 1.0, t, "angry" if t < L("d12_elon", 0)[1] else "confused", "fists", look=(0.6, 0))
    character(c, ELON, 1240, FLOOR, 1.0, t, CALM, "phone", look=(-0.5 if t > L("d12_elon", 1)[0] - 0.5 else 0.1, 0.3),
              talking=talk("d12_elon", "E", t), light=(0.55, 0.75, 1.0, 0.15))
    kitchen_table(c, 1240, FLOOR + 40, 800)
    laptop(c, 1240, FLOOR - 250, t)


def s_d12_choice(c, t):
    night_kitchen(c, t, 0.6)
    character(c, ELON, 960, 1460, 1.5, t, CALM, "idle", look=(-0.2, 0.1), talking=talk("d12_choice", "E", t),
              light=(0.55, 0.75, 1.0, 0.18))
    kitchen_table(c, 960, 1300, 1400)
    laptop(c, 960, 1050, t)


def s_d12_sleep(c, t):
    bedroom(c, t)
    c.set_source_rgba(0.02, 0.02, 0.07, 0.4); c.paint()
    sleeper(c, t)
    zzz(c, t, BED_X0 + 560, BED_TOP - 140)
    alarm_clock(c, 1290, 690, "2:14", t, glow=(0.3, 0.9, 0.4))


def s_d15_wake(c, t):
    bedroom(c, t)
    c.set_source_rgba(0.02, 0.02, 0.07, 0.4); c.paint()
    sit = clamp((t - 1.4) / 0.6)
    sleeper(c, t, SLEEP if sit == 0 else "smile", look=(0.6, 0.1), sit=sit)
    alarm_clock(c, 1290, 690, "3:59", t, glow=(0.3, 0.9, 0.4))
def o_d15_wake(c, t): day_card(c, t, 15)


def s_d15_cart(c, t):
    park(c, t, court=True, hot=0.5)
    cart(c, 1250, FLOOR + 30, t)
    character(c, YOU, 1250, FLOOR - 100, 0.9, t, "happy", "point_l", look=(-0.6, 0))
    cart_front(c, 1250, FLOOR + 30)
    for k, sp in enumerate(FANS + FANS[:2]):
        x = 820 - k * 150
        character(c, sp, x, FLOOR + (k % 2) * 30, 0.8, t, "smile", "idle", look=(0.6, 0))
def o_d15_cart(c, t):
    counter(c, t, L("d15_cart", 0)[0] + 0.3, L("d15_cart", 0)[1], 0, 100, 560, 200, 120, fmt="{} BOTTLES/DAY", col=(0.5, 0.85, 1.0))


def cart_front(c, x, y):
    for sx in (-1, 1):
        outline_fill(c, lambda sx=sx: c.arc(x + sx * 170, y - 45, 45, 0, 2 * math.pi), (0.2, 0.2, 0.22), 5)
        c.arc(x + sx * 170, y - 45, 14, 0, 2 * math.pi); c.set_source_rgb(0.7, 0.7, 0.72); c.fill()
    outline_fill(c, lambda: rrect(c, x - 260, y - 330, 520, 260, 16), (0.20, 0.55, 0.85), 5)
    outline_fill(c, lambda: c.rectangle(x - 245, y - 300, 490, 90), (0.95, 0.95, 0.95), 4)
    sign_text(c, "HYDRATION", x, y - 262, 48, BLUE, 0)
    sign_text(c, "STATION", x, y - 218, 38, (0.1, 0.25, 0.5), 0)
    for k in range(7):
        bottle(c, x - 210 + k * 70, y - 330, 0.8)


def party_room(c, t):
    c.set_source_rgb(0.10, 0.05, 0.16); c.paint()
    for k, col in enumerate(((1.0, 0.2, 0.6), (0.2, 0.8, 1.0), (1.0, 0.85, 0.2))):
        _glow(c, 400 + k * 560 + math.sin(t * 2 + k) * 120, 200, 420, col, 0.35)
    _floor(c, HORIZON, (0.14, 0.08, 0.18), (0.08, 0.04, 0.10))


def you_side(c, t, expr="neutral", talking=False, pose="phone_ear", room=None):
    (room or apartment)(c, t)
    character(c, YOU, 960, 1460, 1.5, t, expr, pose, look=(-0.4, 0), talking=talking, prop="phone")


def s_d18_call(c, t):
    def left(c, t):
        party_room(c, t)
        character(c, DRE, 960, 1460, 1.5, t, "happy", "phone_ear", look=(0.4, 0), talking=talk("d18_call", "D", t), prop="phone")
    def right(c, t):
        apartment(c, t, 0.2); character(c, YOU, 960, 1460, 1.5, t, "neutral", "phone_ear", look=(-0.4, 0), prop="phone")
    split(c, t, left, right)
def o_d18_call(c, t): day_card(c, t, 18)


def s_d18_no(c, t):
    apartment(c, t, 0.2)
    character(c, YOU, 960, 1460, 1.5, t, "smile", "phone_ear", look=(-0.2, 0), talking=talk("d18_no", "Y", t), prop="phone")


def s_d18_who(c, t):
    party_room(c, t)
    character(c, DRE, 960, 1460, 1.5, t, "shocked", "phone_ear", look=(0.2, 0), talking=talk("d18_who", "D", t), prop="phone")


def s_d21_ban(c, t):
    park(c, t, court=True, gloom=0.5)
    t1 = L("d21_ban", 1)[0]
    cart(c, 1250, FLOOR + 30, t)
    cart_front(c, 1250, FLOOR + 30)
    no_sign(c, 560, FLOOR + 20, t, clamp((t - t1 - 0.2) / 0.4))
    character(c, YOU, 1600, FLOOR, 1.0, t, "shocked" if t > t1 + 0.6 else "smile", "cheeks" if t > t1 + 0.6 else "idle",
              look=(-0.6, 0), sweat=t > L("d21_ban", 2)[0])
def o_d21_ban(c, t):
    day_card(c, t, 21)
    impact(c, t, L("d21_ban", 0)[0] + 1.3, "DISASTER", W / 2, 230, size=150, col=RED, dur=1.4)


def s_d21_tell(c, t):
    kitchen(c, t)
    character(c, YOU, 520, FLOOR, 1.0, t, "sad", "shrug", look=(0.6, 0))
    character(c, ELON, 1400, FLOOR, 1.0, t, "smile" if t < L("d21_tell", 1)[0] - 0.4 else GRIN, "crossed", look=(-0.6, 0),
              talking=talk("d21_tell", "E", t))


def s_d21_good(c, t):
    kitchen(c, t)
    character(c, YOU, 640, 1460, 1.5, t, "furious" if talk("d21_good", "Y", t) else "angry", "fists", look=(0.6, 0),
              talking=talk("d21_good", "Y", t))
    character(c, ELON, 1360, 1460, 1.5, t, "smile", "point_out", look=(-0.6, 0), talking=talk("d21_good", "E", t))


def s_d21_cooler(c, t):
    kitchen(c, t)
    character(c, ELON, 960, 1460, 1.5, t, "smug", "point_out", look=(0.3, 0.1), talking=talk("d21_cooler", "E", t))
    cooler(c, 1560, H + 20, 1.6)


def s_d23_think(c, t):
    apartment(c, t, 0.15)
    t0 = L("d23_think", 0)[0]
    whiteboard(c, [(t0 + 1.6, "WHERE ELSE ARE PEOPLE", (0.1, 0.1, 0.12), 54, 100),
                   (t0 + 2.5, "THIRSTY?", RED, 80, 200)], t)
    character(c, YOU, 1600, FLOOR, 1.0, t, "confused", "point_l" if t > t0 + 1.4 else "crossed", look=(-0.6, -0.1))
def o_d23_think(c, t): day_card(c, t, 23)


def s_d23_list(c, t):
    apartment(c, t, 0.15)
    t0 = L("d23_list", 0)[0]
    whiteboard(c, [(-9, "WHERE ELSE ARE PEOPLE", (0.1, 0.1, 0.12), 54, 100), (-9, "THIRSTY?", RED, 80, 200),
                   (t0 + 0.1, "- GYMS", (0.12, 0.3, 0.7), 60, 300), (t0 + 1.0, "- CONSTRUCTION SITES", (0.12, 0.3, 0.7), 60, 380),
                   (t0 + 2.2, "- CAR WASHES", (0.12, 0.3, 0.7), 60, 460)], t)
    character(c, YOU, 1600, FLOOR, 1.0, t, "happy", "point_l", look=(-0.6, -0.1))


def s_d23_gym(c, t):
    gym(c, t)
    x = lerp(-200, 760, ease(t / 2.2))
    character(c, YOU, x, FLOOR, 1.0, t, "happy", "fists", look=(0.6, 0), walk=t * 7 if t < 2.2 else None)
    cooler(c, x + 180, FLOOR + 10, 0.8)


DOORS = [(300 + (k % 5) * 330, 290 + (k // 5) * 370) for k in range(10)]


def door_grid(c, t, t_no, t_yes=None):
    gym(c, t)
    c.set_source_rgba(0, 0, 0, 0.45); c.paint()
    for k, (x, y) in enumerate(DOORS):
        outline_fill(c, lambda x=x, y=y: rrect(c, x - 120, y - 150, 240, 300, 14), (0.85, 0.85, 0.88), 6)
        outline_fill(c, lambda x=x, y=y: c.rectangle(x - 80, y - 110, 160, 240), (0.45, 0.32, 0.22), 4)
        txt(c, f"GYM {k + 1}", x, y - 122, 28, (0.15, 0.15, 0.18))
    for k, (x, y) in enumerate(DOORS[:9]):
        stamp(c, t, t_no + k * 0.15, "NO", x, y + 20, RED, 100, -0.2 + (k % 3) * 0.12)
    if t_yes is not None:
        x, y = DOORS[9]
        stamp(c, t, t_yes, "YES!", x, y + 20, (0.15, 0.75, 0.30), 100, -0.1)


def s_d23_no(c, t): door_grid(c, t, L("d23_no", 0)[0] + 0.1)
def s_d23_yes(c, t): door_grid(c, t, -9, L("d23_yes", 0)[0] + 0.3)
def o_d23_yes(c, t):
    counter(c, t, L("d23_yes", 0)[0] + 1.7, L("d23_yes", 0)[1], 0, 300, W / 2, 1000 - 110, 110, fmt="{} BOTTLES / WEEK", col=(0.5, 0.85, 1.0))


def s_d29_count(c, t):
    kitchen(c, t)
    character(c, YOU, 960, FLOOR, 1.0, t, "happy" if t > L("d29_count", 1)[0] else "smile", "beg", look=(0, 0.5))
    kitchen_table(c, 960, FLOOR + 40, 1300)
    for k, x in enumerate((560, 760, 1160, 1360)):
        money_stack(c, x, FLOOR - 220, 3 + k % 2)
def o_d29_count(c, t):
    day_card(c, t, 29)
    t1 = L("d29_count", 1)[0]
    counter(c, t, 0.9, t1 + 0.8, 0, 1200, W / 2, 230, 170)
    stamp(c, t, t1 + 1.6, "RENT PAID", 1520, 420, (0.15, 0.7, 0.3), 80, -0.1)


def s_d29_test(c, t):
    night_kitchen(c, t, 0.3)
    character(c, ELON, 960, 1460, 1.5, t, CALM, "crossed", look=(0, 0.1), talking=talk("d29_test", "E", t))


def table_scene(c, t, key, you_expr="neutral", elon_expr="smile", dollar=0.0, close=None):
    kitchen(c, t)
    c.set_source_rgba(0.05, 0.03, 0.10, 0.2); c.paint()
    if close == "you":
        character(c, YOU, 960, 1460, 1.5, t, you_expr, "idle", look=(0.4, 0), talking=talk(key, "Y", t))
        return
    if close == "elon":
        character(c, ELON, 960, 1460, 1.5, t, elon_expr, "idle", look=(-0.4, 0), talking=talk(key, "E", t))
        return
    character(c, YOU, 520, FLOOR, 1.0, t, you_expr, "idle", look=(0.6, 0.2), talking=talk(key, "Y", t))
    character(c, ELON, 1400, FLOOR, 1.0, t, elon_expr, "idle", look=(-0.6, 0.2), talking=talk(key, "E", t))
    kitchen_table(c, 960, FLOOR + 40, 1500)
    bill(c, lerp(1150, 760, dollar), FLOOR - 225, "$1", 1.1, 0.04)


def s_d30_dollar(c, t):
    slide = ease(clamp((t - 0.9) / 0.8))
    table_scene(c, t, "d30_dollar", "confused", "smile" if t < L("d30_dollar", 1)[0] else CALM, slide)
def o_d30_dollar(c, t):
    day_card(c, t, 30)
    stamp(c, t, L("d30_dollar", 1)[0] + 1.6, "$10,000", 1500, 300, GREEN, 100, -0.06)


def s_d30_slide(c, t):
    back = ease(clamp((t - L("d30_slide", 1)[0] - 0.4) / 1.0))
    table_scene(c, t, "d30_slide", "smile" if back > 0 else "neutral", CALM, 1 - back)


def s_d30_keep(c, t): table_scene(c, t, "d30_keep", "smile", close="you")
def s_d30_grin(c, t): table_scene(c, t, "d30_grin", elon_expr=GRIN if t < L("d30_grin", 0)[1] or not talk("d30_grin", "E", t) else "happy", close="elon")
def s_d30_job(c, t): table_scene(c, t, "d30_job", elon_expr="happy", close="elon")


def s_d30_no(c, t):
    laugh = t > L("d30_no", 1)[0]
    table_scene(c, t, "d30_no", "smile", LAUGH if laugh else "shocked", 0.0)


def s_d30_rocket(c, t):
    parking_lot(c, t, dusk=0.8)
    tl = L("d30_rocket", 0)[0] + 2.2
    k = clamp((t - tl) / 2.0)
    ry = FLOOR - 10 - 1600 * k ** 2
    if t > tl - 0.3:
        for j in range(18):
            puff(c, 1350 + (j - 9) * 70 + math.sin(j) * 20, FLOOR - 40 - (j % 3) * 40, 70 + (j % 4) * 20, (0.9, 0.88, 0.86), 0.9 * clamp((t - tl + 0.3) / 0.4))
    big_rocket(c, 1350, ry, 0.9, flame=clamp((t - tl + 0.3) / 0.3), t=t)
    character(c, YOU, 520, FLOOR, 1.0, t, "shocked" if k < 0.3 else "happy", "wave" if k > 0.2 else "cheeks", look=(0.6, -0.4 if k > 0 else 0))
    if t < tl - 0.6:
        x = lerp(900, 1300, ease(t / (tl - 0.6)))
        character(c, ELON, x, FLOOR, 0.95, t, "happy", "wave", look=(0.6, 0), walk=t * 7)
def o_d30_rocket(c, t):
    tl = L("d30_rocket", 0)[0] + 2.2
    impact(c, t, tl, "WHOOSH", 1450, 260, size=150, col=(1.0, 0.7, 0.2), dur=1.3, rot=0.1)


def s_mom_call(c, t):
    def left(c, t):
        kitchen(c, t)
        character(c, MOM, 960, 1460, 1.5, t, "confused", "phone_ear", look=(0.4, 0), talking=talk("mom_call", "M", t), prop="phone")
    def right(c, t):
        parking_lot(c, t, dusk=0.9); scorch(c, 960, FLOOR + 80, 700)
        character(c, YOU, 960, 1460, 1.5, t, "smile", "phone_ear", look=(-0.4, 0), prop="phone")
    if t < L("mom_call", 1)[0] - 0.4:
        phone(c, t, call_screen("MOM", t), buzz=1.0, bg=(0.14, 0.10, 0.16))
    else:
        split(c, t, left, right)


def call_screen(name, t):
    def f(c, x, y, w, h):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.20, 0.30, 0.45); g.add_color_stop_rgb(1, 0.08, 0.10, 0.18)
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        screen_text(c, "incoming call", 0, y + 170, 30, (0.85, 0.88, 0.95), bold=False, center_in=(x, w))
        screen_text(c, name, 0, y + 260, 80, (1, 1, 1), center_in=(x, w))
        r = 120 + 12 * math.sin(t * 8)
        c.arc(x + w / 2, y + 470, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
        outline_fill(c, lambda: c.arc(x + w / 2, y + 470, 100, 0, 2 * math.pi), (0.62, 0.42, 0.52), 4)
        screen_text(c, "M", 0, y + 500, 90, (1, 1, 1), center_in=(x, w))
        for k, col in ((0, (0.9, 0.2, 0.2)), (1, (0.2, 0.75, 0.3))):
            c.arc(x + w * (0.27 + 0.46 * k), y + h - 140, 56, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    return f


def s_mom_answer(c, t):
    parking_lot(c, t, dusk=0.9)
    scorch(c, 1300, FLOOR + 30, 700)
    character(c, YOU, 760, 1460, 1.5, t, "happy", "phone_ear", look=(0.3, 0), talking=talk("mom_answer", "Y", t), prop="phone")


def s_ending(c, t):
    park(c, t)
    cart(c, 1300, FLOOR + 30, t)
    character(c, YOU, 1300, FLOOR - 100, 0.9, t, "happy", "wave", look=(-0.3, 0))
    cart_front(c, 1300, FLOOR + 30)
    water_case(c, 700, FLOOR + 20, 1.0); water_case(c, 760, FLOOR - 120, 1.0); water_case(c, 480, FLOOR + 40, 1.0)
def o_ending(c, t):
    t1 = L("ending", 1)[0]
    stamp(c, t, t1 + 0.3, "BUSINESS", 520, 220, (0.15, 0.7, 0.3), 80, -0.08)
    stamp(c, t, t1 + 1.6, "SAVINGS", 520, 360, (0.15, 0.55, 0.9), 80, 0.06)


def s_ending_scorch(c, t):
    parking_lot(c, t, dusk=0.2)
    scorch(c, 1150, FLOOR + 40, 900)
    character(c, YOU, 520, FLOOR, 1.0, t, expr_track(t, [(0, "neutral"), (1.6, "smile")]), "shrug" if t > 1.6 else "idle", look=(0.6, 0.3))
def o_ending_scorch(c, t):
    a = clamp((t - (D["ending_scorch"] - 2.2)) / 0.5)
    if a > 0:
        c.push_group()
        title(c, 9, [("30", YELLOW), ("DAYS.", WHITE)], x=1180, y=280, size=150, t0=0)
        txt(c, "Parody. Not affiliated with or endorsed by Elon Musk.", W / 2, H - 150, 28, (1, 1, 1))
        c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ edit decision list
CU = dict(zoom=(1.0, 1.05), focus=(960, 520))
EDL = [
    ("title", s_title, o_title, dict(min_dur=4.6), dict(zoom=(1.0, 1.04)), None),
    ("broke", s_broke, o_broke, dict(min_dur=2.2), dict(zoom=(1.0, 1.08), focus=(960, 450)), None),
    ("bank", s_bank, None, dict(min_dur=2.0), dict(zoom=(1.0, 1.04)), None),
    ("rent", s_rent, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("noodles", s_noodles, None, {}, CU, None),
    ("knock", s_knock, o_knock, dict(tail=1.0), dict(zoom=(1.0, 1.06), focus=(700, 650), shake=(2.6, 3.4, 6)), None),
    ("reveal", s_reveal, o_reveal, {}, dict(zoom=(1.0, 1.05)), None),
    ("prank", s_prank, None, {}, CU, None),
    ("contract", s_contract, o_contract, {}, dict(zoom=(1.0, 1.03)), None),
    ("sign", s_sign, o_sign, dict(min_dur=3.4, tail=1.0), dict(zoom=(1.0, 1.03)), None),
    ("d1_alarm", s_d1_alarm, o_d1_alarm, dict(min_dur=3.0), dict(zoom=(1.0, 1.05), focus=(900, 650)), None),
    ("d1_kitchen", s_d1_kitchen, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("d1_safe", s_d1_safe, None, {}, dict(zoom=(1.0, 1.06), focus=(960, 560)), None),
    ("d1_bag", s_d1_bag, None, dict(tail=0.9), dict(zoom=(1.0, 1.04)), None),
    ("d2_statement", s_d2_statement, o_d2_statement, {}, dict(zoom=(1.0, 1.04)), None),
    ("d2_hat", s_d2_hat, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("d2_list", s_d2_list, o_d2_list, dict(tail=0.9), dict(zoom=(1.0, 1.03)), None),
    ("d5_rocket", s_d5_rocket, o_d5_rocket, {}, dict(zoom=(1.0, 1.05), focus=(960, 650)), None),
    ("d5_boom", s_d5_boom, o_d5_boom, dict(lead=0.5), dict(zoom=(1.0, 1.04), shake=(0.35, 1.2, 14)), None),
    ("d5_sorry", s_d5_sorry, None, {}, CU, None),
    ("d5_again", s_d5_again, None, dict(min_dur=3.6, tail=0.8), dict(zoom=(1.0, 1.02)), None),
    ("d7_twenty", s_d7_twenty, o_d7_twenty, {}, dict(zoom=(1.0, 1.05), focus=(900, 520)), None),
    ("d7_lemon", s_d7_lemon, None, {}, dict(zoom=(1.0, 1.05)), None),
    ("d7_rain", s_d7_rain, None, dict(tail=0.9), dict(zoom=(1.0, 1.06)), None),
    ("d7_lesson", s_d7_lesson, None, {}, CU, None),
    ("d9_court", s_d9_court, o_d9_court, {}, dict(zoom=(1.0, 1.05)), None),
    ("d9_bottles", s_d9_bottles, None, {}, dict(zoom=(1.0, 1.03)), None),
    ("d9_sell", s_d9_sell, o_d9_sell, {}, dict(zoom=(1.0, 1.04)), None),
    ("d9_proud", s_d9_proud, None, dict(tail=1.0), CU, None),
    ("d12_tired", s_d12_tired, o_d12_tired, {}, dict(zoom=(1.0, 1.08), focus=(960, 600)), None),
    ("d12_quit", s_d12_quit, o_d12_quit, dict(min_dur=2.4), dict(zoom=(1.0, 1.04)), None),
    ("d12_elon", s_d12_elon, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("d12_choice", s_d12_choice, None, dict(tail=1.0), CU, None),
    ("d12_sleep", s_d12_sleep, None, dict(min_dur=2.4, tail=1.0), dict(zoom=(1.0, 1.05), focus=(700, 650)), None),
    ("d15_wake", s_d15_wake, o_d15_wake, {}, dict(zoom=(1.0, 1.05), focus=(800, 650)), None),
    ("d15_cart", s_d15_cart, o_d15_cart, dict(tail=0.9), dict(zoom=(1.0, 1.04)), None),
    ("d18_call", s_d18_call, o_d18_call, {}, dict(zoom=(1.0, 1.02), drift=0), None),
    ("d18_no", s_d18_no, None, {}, CU, None),
    ("d18_who", s_d18_who, None, dict(tail=0.9), CU, None),
    ("d21_ban", s_d21_ban, o_d21_ban, {}, dict(zoom=(1.0, 1.05)), None),
    ("d21_tell", s_d21_tell, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("d21_good", s_d21_good, None, {}, CU, None),
    ("d21_cooler", s_d21_cooler, None, dict(tail=0.9), CU, None),
    ("d23_think", s_d23_think, o_d23_think, {}, dict(zoom=(1.0, 1.03)), None),
    ("d23_list", s_d23_list, None, {}, dict(zoom=(1.0, 1.03)), None),
    ("d23_gym", s_d23_gym, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("d23_no", s_d23_no, None, dict(min_dur=2.4), dict(zoom=(1.0, 1.02), drift=0), None),
    ("d23_yes", s_d23_yes, o_d23_yes, dict(tail=0.9), dict(zoom=(1.0, 1.02), drift=0), None),
    ("d29_count", s_d29_count, o_d29_count, {}, dict(zoom=(1.0, 1.04)), None),
    ("d29_test", s_d29_test, None, dict(tail=1.0), CU, None),
    ("d30_dollar", s_d30_dollar, o_d30_dollar, {}, dict(zoom=(1.0, 1.04)), None),
    ("d30_slide", s_d30_slide, None, {}, dict(zoom=(1.0, 1.05), focus=(960, 650)), None),
    ("d30_keep", s_d30_keep, None, {}, CU, None),
    ("d30_grin", s_d30_grin, None, {}, CU, None),
    ("d30_job", s_d30_job, None, {}, CU, None),
    ("d30_no", s_d30_no, None, dict(tail=0.9), dict(zoom=(1.0, 1.03)), None),
    ("d30_rocket", s_d30_rocket, o_d30_rocket, dict(min_dur=5.0), dict(zoom=(1.0, 1.0), drift=0, shake=(4.6, 6.0, 8)), None),
    ("mom_call", s_mom_call, None, {}, dict(zoom=(1.0, 1.02), drift=0), None),
    ("mom_answer", s_mom_answer, None, dict(tail=1.0), CU, None),
    ("ending", s_ending, o_ending, {}, dict(zoom=(1.0, 1.05)), None),
    ("ending_scorch", s_ending_scorch, o_ending_scorch, dict(tail=2.4), dict(zoom=(1.0, 1.06), focus=(900, 700)), None),
]


def make_overlay(key, extra):
    def f(c, t):
        if extra: extra(c, t)
        for a, b, spk, text, *_ in TL[key]:
            caption(c, t, a - 0.05, b + 0.1, text)
    return f


from vo_build import PAD_IN, PAD_OUT
STARTS = {}
speech_end, prev_line, prev = None, None, None
for key, scene, extra, lay, cam, bub in EDL:
    lines = BY_KEY.get(key, [])
    md = lay.get("min_dur", 1.6)
    if lines:
        gap = speech_gap(prev_line, lines[0][:2]) if speech_end is not None else 0.0
        s0 = speech_end + gap if speech_end is not None else 0.4
        cut = s0 - (min(0.25, gap * 0.5) if speech_end is not None else 0.4)
        s0 += lay.get("lead", 0.0)
    else:
        cut = speech_end + 0.4 if speech_end is not None else 0.0
        s0 = None
    if prev is None:
        cut = 0.0
    else:
        floor_ = STARTS[prev[0]] + prev[1]
        if cut < floor_:
            if s0 is not None: s0 += floor_ - cut
            cut = floor_
    STARTS[key] = cut
    out, t = [], s0
    for j, (cid, i, spk, text, dur) in enumerate(lines):
        if j: t = speech_end + speech_gap(prev_line, (cid, i))
        w = t - PAD_IN
        out.append((w - cut, w - cut + dur, spk, text, cid, i))
        speech_end, prev_line = w + dur - PAD_OUT, (cid, i)
    if lines: speech_end += max(0.0, lay.get("tail", 0.55) - 0.55)
    TL[key] = out
    prev = (key, md)
keys = [e[0] for e in EDL]
for k, nk in zip(keys, keys[1:]): D[k] = STARTS[nk] - STARTS[k]
D[keys[-1]] = max(EDL[-1][3].get("min_dur", 1.6), speech_end + 2.4 - STARTS[keys[-1]])
TOTAL = STARTS[keys[-1]] + D[keys[-1]]
SHOTS = [Shot(D[key], scene, make_overlay(key, extra), **cam) for key, scene, extra, lay, cam, bub in EDL]


def build_audio(path):
    sr = 44100
    track = np.zeros(int((TOTAL + 1) * sr), np.float32)
    missing = 0
    for key, *_ in EDL:
        for a, b, spk, text, cid, i in TL[key]:
            wav = os.path.join(HERE, "vo", "lines", f"{cid}_{i}.wav")
            if not os.path.exists(wav): missing += 1; continue
            pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                                 capture_output=True, check=True).stdout
            x = np.frombuffer(pcm, np.float32).copy()
            fr = len(x) // 441
            if fr:
                rms = np.sqrt((x[:fr * 441].reshape(fr, 441) ** 2).mean(1))
                v = rms[rms > max(0.005, rms.max() * 0.1)]
                if len(v): x *= np.clip(0.1 / np.sqrt((v ** 2).mean()), 0.3, 6.0)
            s0 = int((STARTS[key] + a) * sr); track[s0:s0 + len(x)] += x[:len(track) - s0]
    track = (np.tanh(track * 1.2) / np.tanh(1.2)).astype(np.float32)
    peak = np.abs(track).max() or 1
    track = (track * min(1.0, 0.89 / peak)).astype(np.float32)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-i", "-", path],
                   input=track.tobytes(), check=True)
    return missing


def thumbnail(c):
    parking_lot(c, 0.5, 0.3)
    scorch(c, 960, FLOOR + 20, 500)
    explosion(c, 960, FLOOR - 40, 0.22, 1.6)
    character(c, YOU, 430, 1420, 1.45, 0.5, "shocked", "cheeks", look=(0.5, 0), sweat=True, blinks=[])
    character(c, ELON, 1500, 1420, 1.45, 0.5, "happy", "shrug", look=(-0.5, 0), blinks=[])
    vignette(c)
    title(c, 9, [("DAY", WHITE), ("5", YELLOW)], x=70, y=200, size=170)
    txt(c, "PARODY", 1780, 60, 28, (1, 1, 1))


if __name__ == "__main__":
    print(f"total {TOTAL:.1f}s, {len(SHOTS)} shots")
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    if mode == "full":
        miss = build_audio(os.path.join(HERE, "vo", "vo_track.wav"))
        if miss: print(f"warning: {miss} voice lines not recorded yet (silent in the mix)")
        render(SHOTS, os.path.join(HERE, "picture.mp4"))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(HERE, "picture.mp4"), "-i", os.path.join(HERE, "vo", "vo_track.wav"),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                        "-af", "loudnorm=I=-16:TP=-1.5", "-movflags", "+faststart", "-shortest",
                        os.path.join(HERE, OUT_NAME)], check=True)
        os.remove(os.path.join(HERE, "picture.mp4"))
        print("done")
    else:
        main(SHOTS, "unused.mp4", thumb=thumbnail)
