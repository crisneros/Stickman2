"""THE MAN WHO BOUGHT HAPPINESS: flat-drama-cartoons episode, timed to the voiceover.

python3 vo_build.py                       # cut recorded chunks into line clips (vo/lines.json)
python3 episode.py qc | thumb | stills t.. | (full)
Full render writes the picture, builds vo/vo_track.wav from the line clips and muxes both.
"""
import os, sys, random, json, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", ".claude", "skills", "flat-drama-cartoons", "scripts"))
from engine import *
from engine import _glow, _floor
import numpy as np
from vo_script import CHUNKS

# ------------------------------------------------------------------ cast
JAY = make_char("Jay", skin=SKIN["brown"], hair=HAIR["black"], hairstyle="short", top=COL["teal"],
                outfit="hoodie", pants=COL["charcoal"])
JAY_ROUGH = dict(JAY, stubble=True)          # after things fall apart
SHADOW = shadow_clone(JAY)
MARCUS = make_char("Marcus", skin=SKIN["dark"], hair=HAIR["black"], hairstyle="bald", top=COL["red"],
                   outfit="tshirt", stubble=True, build=1.12)
PRIYA = make_char("Priya", skin=SKIN["tan"], hair=HAIR["black"], hairstyle="bun", top=COL["purple"], outfit="cardigan")
THEO = make_char("Theo", skin=SKIN["pale"], hair=HAIR["blonde"], hairstyle="spiky", top=COL["green"], outfit="hoodie")
GRIN = dict(lid=0.30, brow=(-4, 12), mouth="grin")
STERN = dict(lid=0.25, brow=(-14, 6), mouth="line")
CALM = dict(lid=0.32, brow=(2, 0), mouth="line")
LAUGH = dict(lid=0.55, brow=(10, 6), mouth="grin")
GREEN, PURPLE, YELLOW, BLUE = (0.13, 0.62, 0.32), (0.45, 0.25, 0.95), (1.0, 0.86, 0.25), (0.15, 0.48, 0.98)

ITEMS = [("tv", "65\" 4K Smart TV", "$1,299.00", "$324.75"),
         ("sneakers", "Limited Run Sneakers", "$389.00", "$97.25"),
         ("pc", "RGB Gaming PC", "$2,199.00", "$549.75"),
         ("clothes", "Designer Jacket", "$899.00", "$224.75")]

# ------------------------------------------------------------------ voiceover timeline
LINES_META = json.load(open(os.path.join(HERE, "vo", "lines.json")))
BY_KEY = {}          # shot key -> [(chunk, idx, speaker, text, dur)]
for cid, spk, lines in CHUNKS:
    for i, (key, text) in enumerate(lines):
        clean = " ".join(re.sub(r"\[[^\]]*\]", " ", text).split())
        BY_KEY.setdefault(key, []).append((cid, i, spk, clean, LINES_META[cid][i]["dur"]))

TL = {}              # key -> [(start, end, speaker, text, chunk, idx)] in shot-local seconds (clip in/out)
D = {}               # key -> shot duration
TIMINGS = json.load(open(os.path.join(HERE, "vo", "timings.json")))   # raw speech spans inside each take
GAP_MIN, GAP_MAX, GAP_SPEAKER = 0.15, 0.6, 0.35


def speech_gap(prev, cur):
    """Silence before a line: the pause the voice actually took in the take (clamped), else a speaker-change gap."""
    if prev is None: return 0.0
    (pc, pi), (cc, ci) = prev, cur
    if pc == cc and ci == pi + 1 and cc in TIMINGS:
        return clamp(TIMINGS[cc][ci][0] - TIMINGS[cc][pi][1], GAP_MIN, GAP_MAX)
    return GAP_SPEAKER


def L(key, n):        # (start, end) of the n-th line of a shot
    s = TL[key][n]; return s[0], s[1]


def talk(key, spk, t):
    return any(a <= t <= b and s == spk for a, b, s, *_ in TL[key])


# ------------------------------------------------------------------ helpers
def center_words(c, t, words, y, size, t0):
    c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(size)
    tw = sum(c.text_extents(w).x_advance for w, _ in words) + size * 0.18 * (len(words) - 1)
    title(c, t, words, x=(W - tw) / 2, y=y, size=size, t0=t0, rot=0)


def product(c, kind, cx, by, s=1.0, t=0):
    if kind == "tv": tv(c, cx, by, 300 * s, True, t)
    elif kind == "sneakers": sneaker(c, cx, by - 40 * s, 1.7 * s)
    elif kind == "pc": gaming_pc(c, cx, by, 1.15 * s, t)
    else: shirt(c, cx, by - 10 * s, 1.5 * s, (0.15, 0.15, 0.18))


def make_pile(seed=2, n=150):
    rnd = random.Random(seed); cols = []; x = 70
    while x < 1880:
        w = rnd.uniform(130, 200); cols.append([x + w / 2, w, FLOOR + rnd.uniform(-5, 45), 0.0]); x += w + rnd.uniform(-10, 12)
    out = []
    for k in range(n):
        ci = min(range(len(cols)), key=lambda i: cols[i][3] + rnd.random() * 150)
        cx, w, base, hgt = cols[ci]; h = rnd.uniform(80, 130)
        out.append((cx + rnd.uniform(-8, 8), base - hgt, w * rnd.uniform(0.82, 1.0), h, base)); cols[ci][3] += h
    return out


PILE = make_pile()


def pile(c, n, avoid=None):
    """First n boxes of the pile; avoid=(x0, x1) leaves that stretch clear (e.g. the couch)."""
    boxes = [b for b in PILE[:int(n)] if not (avoid and avoid[0] < b[0] < avoid[1])]
    for bx, by, bw, bh, base in sorted(boxes, key=lambda b: (b[4], -b[1])):
        box(c, bx, by, bw, bh)


def apartment(c, t, stuff=True, tv_on=True, pc=True, boxes=0, avoid=None):
    living_room(c, t)
    if stuff:
        outline_fill(c, lambda: c.rectangle(1200, 770, 460, 110), (0.25, 0.17, 0.12), 3)
        if tv_on is not None: tv(c, 1430, 770, 400, tv_on, t)
        sneaker(c, 330, FLOOR + 30, 0.9); sneaker(c, 470, FLOOR + 40, 0.9, (0.2, 0.6, 0.9))
        shirt(c, 560, 735, 0.9, (0.15, 0.15, 0.18))
        if pc: gaming_pc(c, 1760, FLOOR + 10, 1.0, t)
    if boxes: pile(c, boxes, avoid)


SMOKE = (0.12, 0.08, 0.15)
SMOKE_LITE = (0.26, 0.15, 0.30)


def _cloud(c, puffs, col, lw=7):
    """Flat cartoon cloud: union of circles, one outline under one fill."""
    for px, py, r in puffs: c.new_sub_path(); c.arc(px, py, r, 0, 2 * math.pi)
    c.set_source_rgb(*LINE); c.set_line_width(lw * 2); c.stroke()
    for px, py, r in puffs: c.new_sub_path(); c.arc(px, py, r, 0, 2 * math.pi)
    c.set_source_rgb(*col); c.fill()


def _demon_back(c, t):
    """Billowing smoke mane behind the head and shoulders (local units: feet at 0, s=1)."""
    puffs = []
    for k in range(22):
        a = -math.pi * (-0.12 + 1.24 * k / 21)
        wob = 1 + 0.05 * math.sin(t * 1.3 + k * 1.7)
        rx, ry = (175, 215) if k % 2 else (150, 190)
        puffs.append((math.cos(a) * rx * wob, -585 + math.sin(a) * ry * wob, 34 + 8 * math.sin(t * 2.2 + k * 0.9)))
    _cloud(c, puffs, SMOKE_LITE, 4)


def _demon_tail(c, t):
    """Legs dissolve into a swirling smoke tail that tapers to a wisp."""
    puffs = []
    for k in range(14):
        d = k / 13                                           # 0 at the waist .. 1 at the tip
        sway = math.sin(t * 1.6 - d * 3.4) * 55 * d
        puffs.append((sway + (22 if k % 2 else -22) * (1 - d), -265 + d * 255, lerp(78, 14, d) + 5 * math.sin(t * 2.5 + k)))
    _cloud(c, puffs, SMOKE_LITE, 4)


def _horns(c, t, bob):
    for sx in (-1, 1):
        c.save(); c.translate(0, HEAD_Y + bob)
        def horn(sx=sx):
            c.move_to(sx * 40, -82); c.curve_to(sx * 70, -150, sx * 120, -180, sx * 150, -250)
            c.curve_to(sx * 135, -170, sx * 100, -120, sx * 82, -58); c.close_path()
        outline_fill(c, horn, (0.55, 0.08, 0.12), 5)
        c.move_to(sx * 132, -205); c.curve_to(sx * 140, -225, sx * 146, -238, sx * 150, -250)
        c.set_source_rgb(0.85, 0.25, 0.20); c.set_line_width(5); c.set_line_cap(1); c.stroke()
        c.restore()


def _wisps(c, t):
    for k in range(9):
        p = (t * 0.35 + k / 9) % 1
        x0 = math.sin(k * 2.3) * 220 + math.sin(t + k) * 20
        c.new_sub_path(); c.arc(x0, -780 - p * 260, 26 * (1 - p) + 6, 0, 2 * math.pi)
        c.set_source_rgba(*SMOKE_LITE, 0.75 * (1 - p)); c.fill()


def shadow(c, x, y, s, t, expr=GRIN, alpha=1.0, pose="idle", look=(0.4, 0.0), talking=False, prop=None):
    """Jay's smoke demon: his dark silhouette with horns and burning eyes, billowing at the edges,
    legs dissolved into a swirling tail."""
    if alpha <= 0: return
    g = cairo.RadialGradient(x, y - 450 * s, 0, x, y - 450 * s, 560 * s)
    g.add_color_stop_rgba(0, 0.35, 0.04, 0.10, 0.50 * alpha); g.add_color_stop_rgba(1, 0.20, 0.03, 0.12, 0)
    c.set_source(g); c.paint()
    def draw():
        local = lambda fn: (c.save(), c.translate(x, y), c.scale(s, s), fn(), c.restore())
        local(lambda: _wisps(c, t))
        local(lambda: _demon_back(c, t))
        local(lambda: _horns(c, t, 0))
        character(c, SHADOW, x, y, s, t, expr, pose, look=look, talking=talking, prop=prop)
        local(lambda: _demon_tail(c, t))
        ex = x + look[0] * 7 * s
        for sx in (-1, 1):                                   # ember glow over the red irises
            _glow(c, ex + sx * 38 * s, y + (HEAD_Y + 5) * s, 60 * s, (1.0, 0.15, 0.1), 0.55 + 0.15 * math.sin(t * 5))
    ghost(c, alpha, draw)


def peanuts(c, t, x, y):
    rnd = random.Random(int(t / 1.2)); k = (t % 1.2) / 1.2
    for _ in range(16):
        vx, vy = rnd.uniform(-260, 260), rnd.uniform(-520, -300)
        px, py = x + vx * k, y + vy * k + 700 * k * k
        c.save(); c.translate(px, py); c.rotate(k * 6 + vx)
        ellipse(c, 0, 0, 13, 7); c.set_source_rgba(0.97, 0.95, 0.88, 1 - k); c.fill(); c.restore()


def plant(c, x, y):
    for a in (-0.7, -0.3, 0.1, 0.5, 0.85):
        c.save(); c.translate(x, y - 60); c.rotate(a)
        outline_fill(c, lambda: ellipse(c, 0, -45, 16, 45), (0.30, 0.58, 0.32), 3); c.restore()
    outline_fill(c, lambda: (c.move_to(x - 38, y - 70), c.line_to(x + 38, y - 70), c.line_to(x + 28, y), c.line_to(x - 28, y), c.close_path()),
                 (0.78, 0.42, 0.28), 3)


def pan(c, x, y, t):
    outline_fill(c, lambda: (c.move_to(x - 90, y - 40), c.line_to(x + 90, y - 40), c.line_to(x + 75, y), c.line_to(x - 75, y), c.close_path()),
                 (0.20, 0.20, 0.22), 3)
    c.move_to(x + 85, y - 30); c.line_to(x + 200, y - 50); c.set_source_rgb(*LINE); c.set_line_width(14); c.set_line_cap(1); c.stroke()
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        c.move_to(x - 40 + k * 40, y - 50 - ph * 80)
        c.curve_to(x - 60 + k * 40, y - 70 - ph * 80, x - 20 + k * 40, y - 90 - ph * 80, x - 40 + k * 40, y - 110 - ph * 80)
        c.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); c.set_line_width(6); c.stroke()


# ------------------------------------------------------------------ phone screens
def header(c, x, y, w, text, col):
    c.rectangle(x, y, w, 110); c.set_source_rgb(*col); c.fill()
    screen_text(c, text, 0, y + 75, 36, (1, 1, 1), center_in=(x, w))


def shop_screen(i, pressed=0.0, t=0):
    kind, name, price, inst = ITEMS[i]
    def f(c, x, y, w, h):
        header(c, x, y, w, "CARTLY", (0.12, 0.12, 0.16))
        rrect(c, x + 30, y + 140, w - 60, 380, 24); c.set_source_rgb(0.91, 0.92, 0.95); c.fill()
        product(c, kind, x + w / 2, y + 470, 1.0, t)
        screen_text(c, name, 0, y + 585, 34, center_in=(x, w))
        screen_text(c, price, 0, y + 645, 46, center_in=(x, w))
        screen_text(c, f"or 4 payments of {inst}", 0, y + 690, 26, (0.4, 0.4, 0.44), False, center_in=(x, w))
        ui_button(c, x + 40, y + 725, w - 80, 100, "PAY IN 4", PURPLE, pressed)
        screen_text(c, "$0 due today", 0, y + 868, 28, GREEN, center_in=(x, w))
        if pressed > 0:
            c.arc(x + w / 2 + 60, y + 775, 30 + 80 * pressed, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.5 * (1 - pressed)); c.fill()
    return f


def checkout_screen(t, t_pop):
    def f(c, x, y, w, h):
        header(c, x, y, w, "Checkout", (0.12, 0.12, 0.16))
        screen_text(c, "Order total  $4,786.00", 0, y + 180, 30, (0.35, 0.35, 0.4), False, center_in=(x, w))
        s = back_out((t - t_pop) / 0.35)
        if s > 0.01:
            c.save(); c.translate(x + w / 2, y + 390); c.scale(s, s); c.translate(-x - w / 2, -y - 390)
            screen_text(c, "$0", 0, y + 450, 230, GREEN, font=TITLE_FONT, bold=False, center_in=(x, w))
            screen_text(c, "due today", 0, y + 520, 46, GREEN, center_in=(x, w))
            c.restore()
        for k, (when, amt) in enumerate([("In 2 weeks", "$1,196.50"), ("In 4 weeks", "$1,196.50"),
                                         ("In 6 weeks", "$1,196.50"), ("In 8 weeks", "$1,196.50")]):
            yy = y + 610 + k * 62
            c.arc(x + 60, yy - 10, 12, 0, 2 * math.pi); c.set_source_rgb(0.75, 0.75, 0.8); c.fill()
            screen_text(c, when, x + 90, yy, 26, (0.45, 0.45, 0.5), False)
            screen_text(c, amt, x + w - 175, yy, 26, (0.45, 0.45, 0.5), False)
    return f


def order_screen(i, t):
    kind = ITEMS[i][0]
    def f(c, x, y, w, h):
        c.set_source_rgb(0.96, 0.99, 0.97); c.paint()
        s = max(back_out(t / 0.25), 0.001)
        c.save(); c.translate(x + w / 2, y + 230); c.scale(s, s)
        c.arc(0, 0, 85, 0, 2 * math.pi); c.set_source_rgb(*GREEN); c.fill()
        c.move_to(-38, 2); c.line_to(-10, 30); c.line_to(42, -28); c.set_source_rgb(1, 1, 1); c.set_line_width(16)
        c.set_line_cap(1); c.set_line_join(1); c.stroke(); c.restore()
        screen_text(c, "ORDER PLACED", 0, y + 400, 44, GREEN, center_in=(x, w))
        product(c, kind, x + w / 2, y + 700, 0.9)
        screen_text(c, "$0 due today", 0, y + 800, 30, (0.35, 0.35, 0.4), center_in=(x, w))
    return f


def bank_screen(t):
    def f(c, x, y, w, h):
        header(c, x, y, w, "MyBank", (0.12, 0.28, 0.62))
        screen_text(c, "Available balance", 0, y + 190, 30, (0.4, 0.4, 0.45), False, center_in=(x, w))
        screen_text(c, "$0.00", 0, y + 330, 150, RED, font=TITLE_FONT, bold=False, center_in=(x, w))
        rrect(c, x + 30, y + 370, w - 60, 70, 16); c.set_source_rgb(1.0, 0.90, 0.90); c.fill()
        screen_text(c, "Insufficient funds", 0, y + 416, 28, RED, center_in=(x, w))
        rows = [("PAY IN 4 · TV", "-$324.75"), ("PAY IN 4 · PC", "-$549.75"), ("PAY IN 4 · Jacket", "-$224.75"),
                ("Late fee", "-$35.00"), ("PAY IN 4 · Sneakers", "-$97.25"), ("Late fee", "-$35.00")]
        for k, (a, b) in enumerate(rows):
            yy = y + 500 + k * 62
            screen_text(c, a, x + 36, yy, 25, (0.2, 0.2, 0.24), False)
            screen_text(c, b, x + w - 150, yy, 25, RED)
            c.rectangle(x + 30, yy + 18, w - 60, 1.5); c.set_source_rgb(0.88, 0.88, 0.9); c.fill()
    return f


def debt_screen(t, t_count, t_total):
    def f(c, x, y, w, h):
        header(c, x, y, w, "PAY IN 4 · My plans", PURPLE)
        k = ease((t - t_count) / 1.6)
        n_plans = int(round(23 * ease((t - t_count) / 1.2)))
        screen_text(c, "Active plans", 0, y + 185, 30, (0.4, 0.4, 0.45), False, center_in=(x, w))
        screen_text(c, f"{n_plans}", 0, y + 290, 100, (0.15, 0.15, 0.2), font=TITLE_FONT, bold=False, center_in=(x, w))
        screen_text(c, "Total owed", 0, y + 360, 30, (0.4, 0.4, 0.45), False, center_in=(x, w))
        amt = 11400 * ease((t - t_total) / 1.4)
        screen_text(c, f"${amt:,.2f}", 0, y + 455, 84, RED, font=TITLE_FONT, bold=False, center_in=(x, w))
        rows = [("Smart TV", "OVERDUE"), ("Gaming PC", "OVERDUE"), ("Jacket", "Due in 2 days"), ("Sneakers", "OVERDUE"),
                ("Headphones", "Due in 5 days"), ("Watch", "OVERDUE")]
        for r, (name, st) in enumerate(rows):
            yy = y + 540 + r * 58
            screen_text(c, name, x + 36, yy, 25, (0.2, 0.2, 0.24), False)
            screen_text(c, st, x + w - 190, yy, 23, RED if st == "OVERDUE" else (0.45, 0.45, 0.5), st == "OVERDUE")
            c.rectangle(x + 30, yy + 18, w - 60, 1.5); c.set_source_rgb(0.88, 0.88, 0.9); c.fill()
    return f


def plans_screen(t, steps):
    """steps = [(time, plans_left), ...]"""
    def f(c, x, y, w, h):
        header(c, x, y, w, "PAY IN 4 · My plans", PURPLE)
        n, tk = 23, -9
        for ts, v in steps:
            if t >= ts: n, tk = v, ts
        screen_text(c, "Active plans", 0, y + 200, 32, (0.4, 0.4, 0.45), False, center_in=(x, w))
        s = max(0.001, back_out((t - tk) / 0.25)) if tk > -9 else 1
        c.save(); c.translate(x + w / 2, y + 330); c.scale(s, s); c.translate(-x - w / 2, -y - 330)
        screen_text(c, f"{n}", 0, y + 400, 220, GREEN if n == 0 else (0.15, 0.15, 0.2), font=TITLE_FONT, bold=False, center_in=(x, w))
        c.restore()
        rrect(c, x + 40, y + 470, w - 80, 26, 13); c.set_source_rgb(0.9, 0.9, 0.93); c.fill()
        rrect(c, x + 40, y + 470, (w - 80) * (1 - n / 23), 26, 13); c.set_source_rgb(*GREEN); c.fill()
        screen_text(c, f"{23 - n} of 23 paid off", 0, y + 545, 30, (0.35, 0.35, 0.4), center_in=(x, w))
        if n == 0:
            s2 = max(0.001, back_out((t - tk - 0.3) / 0.3))
            c.save(); c.translate(x + w / 2, y + 700); c.rotate(-0.12); c.scale(s2, s2)
            rrect(c, -180, -60, 360, 120, 18); c.set_source_rgb(*GREEN); c.set_line_width(10); c.stroke()
            screen_text(c, "ALL PAID", 0, 32, 90, GREEN, font=TITLE_FONT, bold=False, center_in=(-180, 360))
            c.restore()
    return f


def sold_screen(i, t):
    kind, name = ITEMS[i][0], ITEMS[i][1]
    price = ["$650", "$140", "$1,100", "$300"][i]
    def f(c, x, y, w, h):
        header(c, x, y, w, "RESELL", (0.90, 0.45, 0.12))
        rrect(c, x + 30, y + 140, w - 60, 380, 24); c.set_source_rgb(0.91, 0.92, 0.95); c.fill()
        product(c, kind, x + w / 2, y + 470, 1.0, t)
        screen_text(c, name, 0, y + 585, 34, center_in=(x, w))
        screen_text(c, price, 0, y + 650, 50, center_in=(x, w))
        s = back_out((t - 0.3) / 0.25)
        if s > 0.01:
            c.save(); c.translate(x + w / 2, y + 330); c.rotate(-0.18); c.scale(s, s)
            rrect(c, -170, -70, 340, 140, 18); c.set_source_rgba(1, 1, 1, 0.85); c.fill_preserve()
            c.set_source_rgb(*RED); c.set_line_width(10); c.stroke()
            screen_text(c, "SOLD", 0, 48, 120, RED, font=TITLE_FONT, bold=False, center_in=(-170, 340))
            c.restore()
    return f


def chat_screen(t, t_new=None, typed="", t_sent=None, highlight=0.0):
    """Messages with Marcus. t_new: when his new message pops in. typed: Jay's reply being typed (sent at t_sent)."""
    hist = [("M", "Basketball Sunday?"), ("J", "can't, busy"), ("M", "Movie tonight?"), ("J", "next time")]
    def bubble_row(c, x, w, yy, who, text, s=1.0, hl=0.0):
        c.select_font_face(TEXT_FONT, 0, 0); c.set_font_size(28)
        tw = c.text_extents(text).x_advance; bw = tw + 44
        bx = x + 24 if who == "M" else x + w - 24 - bw
        c.save(); c.translate(bx + bw / 2, yy + 30); c.scale(s, s); c.translate(-bx - bw / 2, -yy - 30)
        rrect(c, bx, yy, bw, 60, 26); c.set_source_rgb(*((0.90, 0.90, 0.93) if who == "M" else BLUE)); c.fill()
        screen_text(c, text, bx + 22, yy + 40, 28, (0.1, 0.1, 0.12) if who == "M" else (1, 1, 1), False)
        if hl > 0:
            rrect(c, bx - 8, yy - 8, bw + 16, 76, 32); c.set_source_rgba(*RED, hl); c.set_line_width(6); c.stroke()
        c.restore()
    def f(c, x, y, w, h):
        c.rectangle(x, y, w, 120); c.set_source_rgb(0.96, 0.96, 0.98); c.fill()
        c.arc(x + w / 2, y + 52, 30, 0, 2 * math.pi); c.set_source_rgb(*MARCUS["top"]); c.fill()
        screen_text(c, "M", 0, y + 64, 32, (1, 1, 1), center_in=(x + w / 2 - 30, 60))
        screen_text(c, "Marcus", 0, y + 108, 22, (0.3, 0.3, 0.35), center_in=(x, w))
        c.rectangle(x, y + 120, w, 2); c.set_source_rgb(0.85, 0.85, 0.88); c.fill()
        yy = y + 150
        for who, text in hist:
            bubble_row(c, x, w, yy, who, text, hl=highlight if who == "J" else 0); yy += 80
        if t_new is not None and t >= t_new:
            bubble_row(c, x, w, yy, "M", "Yo! Game night Friday?", max(0.001, back_out((t - t_new) / 0.3))); yy += 80
        if t_sent is not None and t >= t_sent:
            bubble_row(c, x, w, yy, "J", typed, max(0.001, back_out((t - t_sent) / 0.3)))
        # input bar
        rrect(c, x + 20, y + h - 90, w - 40, 64, 32); c.set_source_rgb(0.93, 0.93, 0.95); c.fill()
        if typed and (t_sent is None or t < t_sent):
            n = int(len(typed) * clamp((t - (t_sent - 1.4)) / 1.2)) if t_sent else len(typed)
            screen_text(c, typed[:max(0, n)] + ("|" if int(t * 3) % 2 else ""), x + 44, y + h - 47, 26, (0.1, 0.1, 0.12), False)
    return f


def savings_screen(t, dur):
    def f(c, x, y, w, h):
        header(c, x, y, w, "Savings", GREEN)
        k = ease(t / max(dur - 0.4, 0.5))
        screen_text(c, "Saved so far", 0, y + 190, 30, (0.4, 0.4, 0.45), False, center_in=(x, w))
        screen_text(c, f"${int(40 + 320 * k):,}", 0, y + 320, 130, GREEN, font=TITLE_FONT, bold=False, center_in=(x, w))
        screen_text(c, "+$40 this week", 0, y + 380, 30, GREEN, center_in=(x, w))
        for b in range(9):
            bh = 30 + b * 32 * clamp(k * 9 - b)
            rrect(c, x + 40 + b * 44, y + 790 - bh, 32, bh, 6); c.set_source_rgb(*shade(GREEN, 0.8 + 0.03 * b)); c.fill()
    return f


def ad_screen(t, t_on):
    def f(c, x, y, w, h):
        on = ease((t - t_on) / 0.3)
        g = cairo.LinearGradient(0, y, 0, y + h)
        g.add_color_stop_rgb(0, 0.35, 0.12, 0.70); g.add_color_stop_rgb(1, 0.85, 0.20, 0.50)
        c.set_source(g); c.paint()
        screen_text(c, "$0 DUE", 0, y + 250, 130, (1, 1, 1), font=TITLE_FONT, bold=False, center_in=(x, w))
        screen_text(c, "TODAY.", 0, y + 390, 130, YELLOW, font=TITLE_FONT, bold=False, center_in=(x, w))
        screen_text(c, "GET WHAT", 0, y + 500, 48, (1, 1, 1), center_in=(x, w))
        screen_text(c, "YOU DESERVE.", 0, y + 560, 48, (1, 1, 1), center_in=(x, w))
        product(c, "sneakers", x + w / 2, y + 730, 1.0)
        ui_button(c, x + 60, y + 770, w - 120, 90, "SHOP NOW", (0.1, 0.1, 0.12), 0, 36)
        c.set_source_rgba(0, 0, 0, 1 - on); c.paint()
    return f


def phone(c, t, fn, buzz=0.0, bg=(0.07, 0.08, 0.12)):
    phone_closeup(c, t, fn, skin=JAY["skin"], sleeve=JAY["top"], bg=bg, buzz=buzz)


# ------------------------------------------------------------------ scenes (t = shot-local seconds)
def s_title(c, t):
    living_room(c, t)
    character(c, JAY, 1480, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")
def o_title(c, t):
    title(c, t, [("THE", WHITE), ("MAN", WHITE), ("WHO", WHITE)], x=80, y=230, size=170, t0=0.4)
    title(c, t, [("BOUGHT", WHITE), ("HAPPINESS", RED)], x=80, y=430, size=170, t0=0.9)


def s_intro_walk(c, t):
    street_night(c, t)
    x = lerp(240, 900, ease(t / (D["intro_walk"] - 0.6)))
    character(c, JAY, x, FLOOR, 0.95, t, "tired", "idle", look=(0.4, 0), walk=t * 7 if t < D["intro_walk"] - 0.6 else None)


def s_quiet_home(c, t):
    living_room(c, t)
    c.set_source_rgba(0.02, 0.03, 0.08, 0.45); c.paint()
    phone_up = t > L("quiet_home", 1)[0] + 1.2
    character(c, JAY, 980, FLOOR, 1.0, t, "tired", "phone" if phone_up else "idle", look=(0, 0.6) if phone_up else (-0.4, 0),
              prop="phone" if phone_up else None)
    if phone_up: _glow(c, 1010, 470, 260, (0.55, 0.75, 1.0), 0.35)


def s_discover(c, t):
    living_room(c, t)
    c.set_source_rgba(0.02, 0.03, 0.08, 0.35); c.paint()
    _glow(c, 1010, 470, 260, (0.55, 0.75, 1.0), 0.35)
    character(c, JAY, 980, FLOOR, 1.0, t, expr_track(t, [(0, "tired"), (L("discover", 0)[1] - 1.0, "smile")]), "phone",
              look=(0, 0.6), prop="phone")


def s_tapping(c, t):
    living_room(c, t)
    k = abs(math.sin(t * 9)) if 0.6 < t < D["tapping"] - 0.3 else 0
    arms = pose_blend("phone", [POSES["phone"][0], ((88, -470), (130, -345), (40, -425))], k)
    character(c, JAY, 980, FLOOR, 1.0, t, "happy", arms, look=(0, 0.6), prop="phone")


def shop_shot(i):
    return lambda c, t: phone(c, t, shop_screen(i, clamp((t - 0.6) / 0.25) if t < 1.15 else 0, t))


def s_checkout(c, t): phone(c, t, checkout_screen(t, L("checkout", 1)[0]))


def s_smiles(c, t):
    living_room(c, t)
    character(c, JAY, 760, 1460, 1.5, t, expr_track(t, [(0, "smile"), (L("smiles", 0)[1], "happy")]), "idle", look=(0.4, 0),
              talking=talk("smiles", "J", t))


def s_shadow_appears(c, t):
    living_room(c, t)
    shadow(c, 860, FLOOR + 30, 1.18, t, alpha=ease((t - 0.5) / 1.6))
    character(c, JAY, 1180, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")


def s_whisper(c, t):
    living_room(c, t)
    shadow(c, 820, 1520, 1.62, t, look=(0.6, 0.1), talking=talk("whisper", "S", t))
    character(c, JAY, 1200, 1460, 1.5, t, "neutral" if t < L("whisper", 1)[1] - 0.6 else "smile", "idle", look=(-0.3, 0))


def s_agrees(c, t):
    living_room(c, t)
    shadow(c, 820, 1520, 1.62, t, look=(0.6, 0.1))
    character(c, JAY, 1200, 1460 - abs(math.sin(t * 5)) * 10 * (t < 1.4), 1.5, t, "happy", "idle", look=(-0.3, 0.1))


def s_unbox(c, t):
    apartment(c, t, boxes=4)
    character(c, JAY, 1000, FLOOR, 1.0, t, "happy",
              pose_track(t, [(0, "beg"), (1.0, "shrug"), (4.0, "beg"), (5.0, "shrug"), (9.0, "beg"), (10.0, "shrug")]), look=(0, 0.5))
    box(c, 1000, FLOOR + 50, 260, 170, open_flaps=True)
    peanuts(c, t, 1000, FLOOR - 120)


def s_marcus_text(c, t): phone(c, t, chat_screen(t, t_new=L("marcus_text", 1)[0] - 0.2),
                               buzz=max(0, 1 - abs(t - L("marcus_text", 1)[0]) / 0.5))


def s_reply(c, t):
    ts = L("reply", 1)[1] + 0.1
    hl = ease((t - L("reply", 2)[0]) / 0.4)
    phone(c, t, chat_screen(t, t_new=-1, typed="Can't. Waiting on a delivery.", t_sent=ts, highlight=hl))


def s_stacking(c, t):
    apartment(c, t, boxes=lerp(6, 34, ease(t / D["stacking"])))
    character(c, JAY, 1000, FLOOR, 1.0, t, expr_track(t, [(0, "smile"), (D["stacking"] * 0.5, "confused")]), "idle",
              look=((t * 0.5) % 1.4 - 0.7, -0.2))


def s_buzz(c, t):
    a = L("buzz", 0)[0]
    phone(c, t, shop_screen(1, 0, t), buzz=max(0, 1 - (t - a) / 0.8) if t > a else 0)
def o_buzz(c, t):
    toast(c, t, L("buzz", 0)[0] + 0.2, L("buzz", 2)[0] + 0.3, "Payment due", "Pay in 4 · $324.75 due today", accent=PURPLE, out="swipe")


def s_ignore(c, t):
    apartment(c, t, boxes=34)
    away = t > L("ignore", 2)[0]
    character(c, JAY, 1000, FLOOR, 1.0, t, "unimpressed", "phone", look=(-0.7, 0) if away else (0, 0.6), prop="phone")
def o_ignore(c, t):
    toast(c, t, L("ignore", 0)[0] + 0.2, D["ignore"] - 0.5, "Payment failed", "Card declined · $649.50 overdue", accent=RED, icon="!")


def s_grows(c, t):
    apartment(c, t, boxes=38)
    s = lerp(1.2, 1.65, ease((t - 0.3) / 2.5))
    shadow(c, 820, FLOOR + (s - 1.2) * 700, s, t, look=(0.6, 0.2), talking=talk("grows", "S", t))
    character(c, JAY, 1200, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")


def s_buy_more(c, t):
    i = int(t / 0.7) % 4
    phone(c, t, order_screen(i, t % 0.7))


def s_surrounded(c, t):
    apartment(c, t, boxes=100)
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, "shocked", pose_track(t, [(0, "idle"), (0.4, "cheeks")]),
              look=((t * 0.6) % 1.6 - 0.8, 0), sweat=True)
    for k, bx in enumerate(range(60, 2000, 290)):
        box(c, bx + (k % 2) * 30, H + 30, 280, 200 + (k % 3) * 25)


def s_bank(c, t):
    a = L("bank", 0)[0]
    phone(c, t, bank_screen(t), buzz=max(0, 1 - (t - a) / 1.6) * (0.5 + 0.5 * math.sin(t * 20) > 0) if t > a else 0)


def s_total(c, t): phone(c, t, debt_screen(t, L("total", 1)[0], L("total", 2)[0] - 0.3), bg=(0.12, 0.05, 0.08))


def s_fridge(c, t):
    kitchen(c, t, fridge_open=True)
    character(c, JAY_ROUGH, 1330, FLOOR, 1.0, t, expr_track(t, [(0, "neutral"), (L("fridge", 1)[0], "sad")]), "idle", look=(0.8, 0))


def s_looks_around(c, t):
    apartment(c, t, boxes=70)
    character(c, JAY_ROUGH, 960, FLOOR, 1.0, t, "sad", "idle", look=(math.sin(t * 1.1) * 0.8, 0))


def s_over_him(c, t):
    apartment(c, t, boxes=70, tv_on=False)
    c.set_source_rgba(0.05, 0.02, 0.08, 0.35); c.paint()
    shadow(c, 760, 1360, 1.85, t, expr=STERN, look=(0.5, 0.7))
    character(c, JAY_ROUGH, 1180, FLOOR + 20, 1.0, t, "scared", "beg", look=(-0.6, -0.7), seated=True, sweat=True)


def s_angry(c, t):
    apartment(c, t, boxes=70, tv_on=False)
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, expr_track(t, [(0, "angry"), (L("angry", 1)[0], "furious")]),
              pose_track(t, [(0, "idle"), (L("angry", 1)[0], "fists")]), look=(0, 0), talking=talk("angry", "J", t))


def s_start_selling(c, t):
    apartment(c, t, boxes=70, tv_on=False)
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, "angry", "phone", look=(0, 0.6), prop="phone")


def sold_shot(i): return lambda c, t: phone(c, t, sold_screen(i, t))


def s_empties(c, t):
    k = ease(t / D["empties"])
    apartment(c, t, stuff=k < 0.75, tv_on=True if k < 0.35 else None, pc=k < 0.55, boxes=lerp(70, 0, k))
    character(c, JAY_ROUGH, 960, FLOOR, 1.0, t, "tired", "idle", look=(math.sin(t) * 0.5, 0))


def s_plans(c, t):
    a, b = L("plans", 1)
    q = (b - a) / 4
    phone(c, t, plans_screen(t, [(a, 23), (a + q, 15), (a + 2 * q, 8), (a + 3 * q, 0)]))


def bare(c, t, dawn=0.0, extras=False):
    empty_room(c, t, dawn)
    mattress(c, 400, FLOOR + 20)
    small_table(c, 1760, FLOOR + 10, mug=not extras)
    if extras: plant(c, 1760, FLOOR - 155)


def s_nothing_left(c, t):
    bare(c, t)
    character(c, JAY_ROUGH, 960, FLOOR, 1.0, t, "tired", "idle", look=(-0.3, 0))


def s_sits(c, t):
    bare(c, t)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, "tired", "idle", seated=True)


def s_silence(c, t):
    bare(c, t)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, CALM, "idle", seated=True, look=(0.3 * math.sin(t * 0.5), 0))


def s_reflection(c, t):
    bare(c, t)
    wx, wy, ww, wh = EMPTY_WIN
    def refl():
        character(c, JAY_ROUGH, wx + ww * 0.6, wy + wh + 235, 0.75, t, CALM, "idle", look=(-0.6, 0), flip=True)
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); ghost(c, 0.28, refl); c.restore()
    character(c, JAY_ROUGH, 760, FLOOR, 1.0, t, expr_track(t, [(0, CALM), (L("reflection", 1)[0], "confused")]), "idle",
              look=(0.8, -0.1))


def s_close1(c, t):
    bare(c, t)
    character(c, JAY_ROUGH, 960, 2050, 2.4, t, expr_track(t, [(0, CALM), (L("close1", 1)[0], "sad")]), "idle", look=(0.15, 0.1))


def s_close2(c, t):
    bare(c, t)
    character(c, JAY_ROUGH, 960, 2050, 2.4, t, expr_track(t, [(0, "sad"), (L("close2", 1)[0], "tired"), (L("close2", 2)[0], "sad")]),
              "idle", look=(0.15, 0.1))


def s_floor(c, t):
    bare(c, t, 0.15)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, CALM, "idle", seated=True)


def s_dawn(c, t):
    d = ease(t / D["dawn"])
    bare(c, t, 0.15 + 0.85 * d)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, CALM if t < D["dawn"] * 0.6 else "smile", "idle", seated=True, look=(0.5, -0.2))


def s_call(c, t):
    bare(c, t, 1.0)
    on = t > L("call", 0)[1] - 0.3
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, dict(EXPR["scared"], open=0.3) if on and not talk("call", "J", t) else "neutral",
              "phone_ear" if on else "phone", look=(0.3, 0) if on else (0, 0.6), prop="phone", seated=True,
              talking=talk("call", "J", t))


def s_marcus_answer(c, t):
    hallway(c, t)
    character(c, MARCUS, 960, 1460, 1.5, t, LAUGH if not talk("marcus_answer", "M", t) else "happy", "phone_ear", look=(-0.2, 0),
              talking=talk("marcus_answer", "M", t), prop="phone")


def s_game(c, t):
    living_room(c, t)
    _glow(c, 1430, 600, 700, (0.95, 0.75, 0.45), 0.25)
    outline_fill(c, lambda: c.rectangle(1200, 770, 460, 110), (0.25, 0.17, 0.12), 3)
    tv(c, 1430, 770, 380, True, t * 3)
    for k, (spec, x, look, ph) in enumerate([(PRIYA, 330, (0.4, 0), 0.0), (MARCUS, 640, (0.5, 0), 1.3),
                                              (JAY, 980, (-0.3, 0), 0.7), (THEO, 1300, (-0.5, 0), 2.1)]):
        bounce = abs(math.sin(t * 6 + ph)) * 10
        laughing = (t * 0.7 + ph) % 2.2 < 1.4
        character(c, spec, x, FLOOR - bounce * laughing, 0.95, t + ph, LAUGH if laughing else "happy",
                  "shrug" if (spec is JAY and laughing) else ("hips" if k % 2 else "idle"), look=look)


def s_cook(c, t):
    kitchen(c, t, fridge_open=False)
    character(c, JAY, 900, FLOOR, 1.0, t, "smile", "beg", look=(0.2, 0.5))
    pan(c, 900, 618, t)


def s_walk(c, t):
    street_night(c, t, dawn=1.0)
    x = lerp(300, 1250, t / D["walk"])
    character(c, JAY, x, FLOOR, 0.95, t, "smile", "idle", look=(0.5, -0.1), walk=t * 7)


def s_save(c, t): phone(c, t, savings_screen(t, D["save"]), bg=(0.10, 0.16, 0.12))


def s_nobox(c, t):
    bare(c, t, 1.0, extras=True)
    character(c, JAY, 960, FLOOR + 20, 1.0, t, "smile", "idle", seated=True, look=(0.3, -0.1))


def s_ad(c, t): phone(c, t, ad_screen(t, L("ad", 0)[0] + 0.8), bg=(0.18, 0.13, 0.12))


def s_final(c, t):
    bare(c, t, 1.0, extras=True)
    t_smile, t_off = L("final", 1)[0], L("final", 2)[1] - 0.4
    if t < t_off:
        expr, pose, prop, look = (CALM if t < t_smile else "smile"), "phone", "phone", (0, 0.6)
    else:
        expr, pose, prop, look = "smile", pose_track(t, [(t_off, "phone"), (t_off + 0.5, "idle")]), "phone_off", (0.2, -0.1)
    character(c, JAY, 960, FLOOR + 20, 1.0, t, expr, pose, look=look, prop=prop, seated=True)


def s_moral(c, t):
    c.set_source_rgb(0.06, 0.06, 0.09); c.paint()
    _glow(c, W / 2, H / 2, 900, (0.25, 0.20, 0.35), 0.5)
def o_moral(c, t):
    a = ease((t - L("moral", 0)[0]) / 0.5)
    if a > 0:
        c.select_font_face(TEXT_FONT, 0, 1); c.set_font_size(54)
        txt = "You can buy almost anything in four payments."
        c.move_to((W - c.text_extents(txt).x_advance) / 2, 420); c.set_source_rgba(1, 1, 1, a); c.show_text(txt)
    center_words(c, t, [("BUT", WHITE), ("HAPPINESS", WHITE), ("ISN'T", RED), ("ONE", RED), ("OF", RED), ("THEM.", RED)],
                 640, 120, L("moral", 1)[0])


# ------------------------------------------------------------------ edit decision list
# (key, scene, extra overlay, layout kwargs, camera kwargs, bubbles {speaker: (x, y, tail)}, captions on?)
# ------------------------------------------------------------------ middle act: the shadow takes over
SLEEP = dict(lid=0.92, brow=(2, -2), mouth="line")
NIGHT = (0.02, 0.02, 0.07)


def night(c, a=0.55):
    c.set_source_rgba(*NIGHT, a); c.paint()


def zzz(c, t, x, y):
    c.select_font_face(TITLE_FONT, 0, 0)
    for k in range(3):
        p = (t * 0.45 + k / 3) % 1
        c.set_font_size(34 + 26 * p); c.move_to(x + 40 * p + k * 6, y - 150 * p)
        c.set_source_rgba(0.85, 0.88, 1.0, 0.8 * (1 - p) * min(1, p * 5)); c.show_text("Z")


BED_X0, BED_X1, BED_TOP = 250, 1110, 700


def bedroom(c, t, boxes=True):
    """Jay's bedroom at night: dark wall, curtained window with moon, bed on the left, boxes creeping in."""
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
    for side in (-1, 1):  # curtains
        cx0 = wx - 40 if side < 0 else wx + ww - 60
        outline_fill(c, lambda cx0=cx0: rrect(c, cx0, wy - 40, 100, wh + 110, 18), (0.36, 0.20, 0.30), 4)
    outline_fill(c, lambda: c.rectangle(wx - 70, wy - 50, ww + 140, 16), (0.25, 0.20, 0.18), 3)
    _floor(c, HORIZON, (0.17, 0.13, 0.13), (0.11, 0.08, 0.08))
    c.rectangle(0, HORIZON - 16, W, 16); c.set_source_rgb(*shade(wall, 0.6)); c.fill()
    # bed: headboard, frame, mattress, pillow
    outline_fill(c, lambda: rrect(c, BED_X0 - 40, 470, 70, FLOOR - 470, 14), (0.33, 0.22, 0.15), 5)
    outline_fill(c, lambda: rrect(c, BED_X1 - 30, 620, 50, FLOOR - 620, 10), (0.33, 0.22, 0.15), 5)
    outline_fill(c, lambda: c.rectangle(BED_X0, BED_TOP + 70, BED_X1 - BED_X0, 90), (0.30, 0.20, 0.14), 5)
    outline_fill(c, lambda: rrect(c, BED_X0, BED_TOP, BED_X1 - BED_X0, 80, 18), (0.86, 0.86, 0.90), 5)
    outline_fill(c, lambda: ellipse(c, BED_X0 + 150, BED_TOP - 22, 120, 42), (0.95, 0.95, 0.97), 4)
    if boxes:
        for bx, by, bw, bh in [(1780, FLOOR + 20, 200, 150), (1800, FLOOR - 130, 170, 130), (1600, FLOOR + 40, 170, 130)]:
            box(c, bx, by, bw, bh)


def blanket(c, x0, h=140):
    col = (0.24, 0.36, 0.62)
    def path():
        c.move_to(x0, BED_TOP + 60)
        c.curve_to(x0 - 30, BED_TOP - 40 * h / 140, x0 + 40, BED_TOP - h - 10, x0 + 180, BED_TOP - h)
        c.curve_to(x0 + 330, BED_TOP - h + 10, x0 + 420, BED_TOP - 70, BED_X1 + 30, BED_TOP - 40)
        c.line_to(BED_X1 + 30, BED_TOP + 110); c.line_to(x0, BED_TOP + 110); c.close_path()
    outline_fill(c, path, col, 5)
    c.move_to(x0 + 40, BED_TOP + 20); c.curve_to(x0 + 200, BED_TOP - 40, x0 + 400, BED_TOP + 10, BED_X1, BED_TOP - 10)
    c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(6); c.stroke()


def sleeper(c, t, expr=SLEEP, look=(0.2, 0.3), sweat=False, sit=0.0):
    """Jay in bed (rough look: this is weeks in). sit: 0 lying on the pillow .. 1 bolt upright."""
    k = ease(sit)
    ang = lerp(-(math.pi / 2 - 0.22), -0.05, k)
    hx, hy = lerp(BED_X0 + 470, BED_X0 + 330, k), lerp(BED_TOP + 40, BED_TOP + 60, k)
    c.save(); c.rectangle(0, 0, W, BED_TOP + 70); c.clip(); c.translate(hx, hy); c.rotate(ang)
    character(c, JAY_ROUGH, 0, 0, 0.8, t, expr, "crossed" if k < 0.5 else "beg", look=look, seated=True, sweat=sweat, blinks=[])
    c.restore()
    if k < 0.5: blanket(c, BED_X0 + 300)
    else: blanket(c, BED_X0 + 160, h=60)


def cabinet(c, x, t, drawer=0.0, glow=0.0, clock=True):
    """Bedside cabinet with a drawer (0 shut .. 1 open) that can glow from inside; red 3:00 clock on top."""
    if glow > 0:
        _glow(c, x, FLOOR - 150, 380, (0.55, 0.75, 1.0), 0.45 * glow)
    outline_fill(c, lambda: c.rectangle(x - 110, FLOOR - 250, 220, 250), (0.30, 0.21, 0.15), 4)
    dx = 70 * drawer
    if glow > 0:
        c.rectangle(x - 95, FLOOR - 200, 190, 70); c.set_source_rgba(0.75, 0.88, 1.0, glow); c.fill()
    outline_fill(c, lambda: c.rectangle(x - 95 + dx * 0.3, FLOOR - 205 + dx * 0.4, 190 + dx * 0.4, 80), (0.38, 0.27, 0.19), 4)
    c.arc(x + dx * 0.5, FLOOR - 165 + dx * 0.4, 9, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.70, 0.35); c.fill()
    if clock:
        outline_fill(c, lambda: rrect(c, x - 70, FLOOR - 320, 140, 70, 12), (0.08, 0.08, 0.10), 4)
        screen_text(c, "3:00", 0, FLOOR - 270, 40, (1.0, 0.2, 0.2), center_in=(x - 70, 140))


NS_X = 1250   # nightstand beside the bed


def s_night_tall(c, t):
    bedroom(c, t)
    cabinet(c, NS_X, t, clock=False)
    outline_fill(c, lambda: rrect(c, NS_X - 35, FLOOR - 282, 70, 32, 8), (0.1, 0.1, 0.12), 3)
    night(c)
    sleeper(c, t); zzz(c, t, 440, 560)
    s = lerp(1.15, 1.72, ease(t / D["night_tall"]))
    shadow(c, 1580, FLOOR + (s - 1.15) * 640, s, t, look=(-0.6, 0.4))


def s_takes_phone(c, t):
    bedroom(c, t)
    cabinet(c, NS_X, t, clock=False)
    night(c, 0.62)
    sleeper(c, t); zzz(c, t, 440, 560)
    up = t > 1.0
    shadow(c, 1560, FLOOR + 230, 1.6, t, look=(0, 0.6) if up else (-0.7, 0.5), pose="phone" if up else "idle",
           prop="phone" if up else None)
    if up:
        _glow(c, 1630, 330, 300, (0.55, 0.75, 1.0), 0.4 * ease((t - 1.0) / 0.4))
    else:
        outline_fill(c, lambda: rrect(c, NS_X - 35, FLOOR - 282, 70, 32, 8), (0.1, 0.1, 0.12), 3)


def s_shadow_taps(c, t):
    a = L("shadow_taps", 1)[0]; b = L("shadow_taps", 1)[1]
    taps = [a + (b - a) * k / 3 for k in range(3)]
    i = sum(t > x + 0.25 for x in taps) % 4
    pressed = max([max(0, 1 - abs(t - x) / 0.22) for x in taps] + [0])
    phone_closeup(c, t, shop_screen((i + 1) % 4, pressed, t), skin=SHADOW["skin"], sleeve=SHADOW["top"], bg=(0.10, 0.03, 0.06))


def s_morning_box(c, t):
    hallway(c, t, door_x=1150, door_w=360, open_door=False)
    _glow(c, 960, 200, 900, (1.0, 0.85, 0.6), 0.10)                     # soft morning light
    outline_fill(c, lambda: rrect(c, 1120, FLOOR - 30, 420, 50, 10), (0.40, 0.30, 0.20), 4)   # doormat
    bx, by = 1330, FLOOR + 10
    box(c, bx, by, 240, 160)
    c.save(); c.translate(bx, by - 95); c.rotate(-0.05)
    c.rectangle(-70, -22, 140, 44); c.set_source_rgb(0.97, 0.97, 0.95); c.fill()
    screen_text(c, "CARTLY", -55, 12, 30, PURPLE); c.restore()
    character(c, JAY_ROUGH, 760, FLOOR, 1.0, t, expr_track(t, [(0, "neutral"), (L("morning_box", 1)[0], "confused")]),
              "idle", look=(0.8, 0.7))


ORDERS = [("2:47 AM", "Karaoke Machine", "$389.00"), ("3:12 AM", "Massage Chair", "$1,150.00"),
          ("3:58 AM", "Socks, 40-pack", "$96.00")]


def history_screen(t, t_rows, t_flag):
    def f(c, x, y, w, h):
        header(c, x, y, w, "Your orders", (0.12, 0.12, 0.16))
        for k, (tm, name, price) in enumerate(ORDERS):
            a = ease((t - t_rows[k]) / 0.3)
            if a <= 0: continue
            ry = y + 160 + k * 220 + (1 - a) * 40
            rrect(c, x + 26, ry, w - 52, 190, 20); c.set_source_rgba(0.92, 0.93, 0.96, a); c.fill()
            screen_text(c, name, x + 50, ry + 62, 32)
            screen_text(c, price, x + 50, ry + 108, 30, (0.35, 0.35, 0.4), False)
            flag = ease((t - t_flag) / 0.3)
            col = (0.85 * flag + 0.4 * (1 - flag), 0.12 * flag + 0.4 * (1 - flag), 0.15 * flag + 0.44 * (1 - flag))
            screen_text(c, "Ordered " + tm, x + 50, ry + 158, 28, col)
        if t > t_flag:
            a = ease((t - t_flag) / 0.35)
            rrect(c, x + 40, y + 830, w - 80, 70, 35); c.set_source_rgba(0.85, 0.12, 0.15, a); c.fill()
            screen_text(c, "You were asleep", 0, y + 876, 30, (1, 1, 1), center_in=(x, w))
    return f


def s_history(c, t):
    a, b = L("history", 1)
    rows = [a + (b - a) * k / 3 for k in range(3)]
    phone(c, t, history_screen(t, rows, L("history", 2)[0]), bg=(0.10, 0.08, 0.14))


def s_excuse(c, t):
    apartment(c, t, boxes=45)
    character(c, JAY_ROUGH, 1180, 1460, 1.5, t, dict(EXPR["smile"], brow=(14, -4)), "shrug", look=(-0.2, 0),
              talking=talk("excuse", "J", t), sweat=True)


def s_excuse_grin(c, t):
    apartment(c, t, boxes=45)
    shadow(c, 760, 1520, 1.62, t, alpha=ease(t / 0.8), look=(0.6, 0.1))
    character(c, JAY_ROUGH, 1200, 1460, 1.5, t, dict(EXPR["smile"], brow=(14, -4)), "idle", look=(0.3, 0), sweat=True)


APPS = [((0.20, 0.55, 0.95), "Mail"), ((0.25, 0.75, 0.40), "Maps"), ((0.95, 0.55, 0.15), "Photos"),
        ((0.90, 0.25, 0.30), "Music"), (PURPLE, "Pay in 4"), ((0.30, 0.30, 0.35), "Settings"),
        ((0.15, 0.65, 0.70), "Notes"), ((0.95, 0.80, 0.20), "Weather"), ((0.55, 0.35, 0.85), "Games")]


def home_screen(t, gone=None, back=None):
    """Phone home screen. gone: time the Pay-in-4 icon wiggles away; back: time it pops back (with a glow)."""
    def f(c, x, y, w, h):
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.18, 0.20, 0.38); g.add_color_stop_rgb(1, 0.38, 0.22, 0.40)
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        screen_text(c, "7:02", 0, y + 150, 90, (1, 1, 1), center_in=(x, w))
        for k, (col, name) in enumerate(APPS):
            cx = x + 80 + (k % 3) * ((w - 160) / 2); cy = y + 300 + (k // 3) * 190
            s = 1.0
            if name == "Pay in 4":
                if gone is not None and t > gone - 0.8:
                    s = 0 if t > gone else 1.0
                    if t <= gone: c.save(); c.translate(cx, cy); c.rotate(math.sin(t * 30) * 0.12); c.translate(-cx, -cy)
                if back is not None:
                    s = max(back_out((t - back) / 0.4), 0) if t > back else 0
                    if s > 0: _glow(c, cx, cy, 160, (0.75, 0.55, 1.0), 0.5 * (0.6 + 0.4 * math.sin(t * 6)))
            if s > 0.001:
                c.save(); c.translate(cx, cy); c.scale(s, s)
                rrect(c, -55, -55, 110, 110, 28); c.set_source_rgb(*col); c.fill()
                if name == "Pay in 4":
                    screen_text(c, "4", -16, 22, 62, (1, 1, 1))
                c.restore()
                screen_text(c, name, 0, cy + 92, 22, (1, 1, 1), False, center_in=(cx - 80, 160))
            if name == "Pay in 4" and gone is not None and gone - 0.8 < t <= gone: c.restore()
            if name == "Pay in 4" and gone is not None and gone - 0.8 < t <= gone + 0.05:
                c.arc(cx - 50, cy - 50, 20, 0, 2 * math.pi); c.set_source_rgb(0.2, 0.2, 0.22); c.fill()
                c.set_source_rgb(1, 1, 1); c.set_line_width(5)
                c.move_to(cx - 58, cy - 58); c.line_to(cx - 42, cy - 42); c.move_to(cx - 42, cy - 58); c.line_to(cx - 58, cy - 42); c.stroke()
    return f


def s_delete(c, t): phone(c, t, home_screen(t, gone=L("delete", 0)[1] - 0.1))
def o_delete(c, t):
    toast(c, t, L("delete", 0)[1], D["delete"] - 0.3, "App removed", "Pay in 4 was deleted", accent=(0.3, 0.3, 0.35), icon="x")


def s_back(c, t): phone(c, t, home_screen(t, back=L("back", 0)[0] + 1.0), bg=(0.10, 0.06, 0.14))


def s_back_s(c, t):
    apartment(c, t, boxes=48)
    shadow(c, 820, 1520, 1.62, t, look=(0.6, 0.1), talking=talk("back_s", "S", t))
    character(c, JAY_ROUGH, 1200, 1460, 1.5, t, "unimpressed", "phone", look=(0, 0.6), prop="phone")
    _glow(c, 1240, 820, 260, (0.55, 0.75, 1.0), 0.3)


def s_drawer(c, t):
    bedroom(c, t)
    night(c, 0.45)
    k = ease((t - 1.0) / 0.8)
    cabinet(c, NS_X, t, drawer=1 - k, clock=False)
    character(c, JAY_ROUGH, 1500, FLOOR, 1.0, t, "angry", "beg" if t < 2.2 else "crossed", look=(-0.8, 0.5))
    if t < 1.4:
        outline_fill(c, lambda: rrect(c, NS_X - 30, FLOOR - 205 - 40 * (1 - k), 60, 30, 6), (0.1, 0.1, 0.12), 3)


def s_buzz3am(c, t):
    bedroom(c, t)
    a = L("buzz3am", 0)[0] + 1.2
    on = t > a
    bz = math.sin(t * 70) * 5 if on else 0
    c.save(); c.translate(bz, 0); cabinet(c, NS_X, t, glow=(0.5 + 0.5 * math.sin(t * 9)) if on else 0); c.restore()
    night(c, 0.72)
    if on: _glow(c, NS_X, FLOOR - 165, 260, (0.55, 0.75, 1.0), 0.35 * (0.5 + 0.5 * math.sin(t * 9)))
    awake = t > a + 0.6
    sleeper(c, t, expr="scared" if awake else SLEEP, look=(0.8, 0.3), sweat=awake, sit=(t - a - 0.6) / 0.5 if awake else 0)
    if not awake: zzz(c, t, 440, 560)
    if on:
        c.select_font_face(TITLE_FONT, 0, 0); c.set_font_size(54)
        for k in range(2):
            p = ((t - a) * 1.4 + k * 0.5) % 1
            c.move_to(NS_X + 120 + 60 * p, FLOOR - 230 - 90 * p); c.set_source_rgba(0.75, 0.88, 1.0, 1 - p); c.show_text("BZZT")


def s_glow(c, t):
    bedroom(c, t)
    cabinet(c, NS_X, t, drawer=1.0, glow=0.5)
    night(c, 0.78)
    sleeper(c, t, expr="scared", look=(0.8, 0.0), sweat=True, sit=1)
    k = ease((t - L("glow", 1)[0]) / 1.2)
    shadow(c, 1580, FLOOR + 200, 1.5, t, look=(0, 0.6), pose="phone", alpha=k, prop="phone")
    if k > 0:
        _glow(c, 1640, 400, 280, (0.55, 0.75, 1.0), 0.45 * k)


def s_charge(c, t):
    bedroom(c, t)
    night(c, 0.7)
    sleeper(c, t, expr="scared", look=(0.8, -0.4), sweat=True, sit=1)
    shadow(c, 1420, 1500, 1.85, t, expr=GRIN, look=(-0.5, 0.6), talking=talk("charge", "S", t), pose="phone", prop="phone")
    _glow(c, 1520, 560, 340, (0.55, 0.75, 1.0), 0.35)


def s_gives_up(c, t):
    apartment(c, t, boxes=55)
    night(c, 0.3)
    shadow(c, 760, 1520, 1.7, t, look=(0.6, 0.3))
    character(c, JAY_ROUGH, 1200, 1460, 1.5, t, "tired", "phone", look=(0, 0.6), prop="phone")
    _glow(c, 1240, 820, 260, (0.55, 0.75, 1.0), 0.35)


BUB_SMILES = {"J": (1020, 260, (860, 590))}
BUB_SHADOW_CLOSE = {"S": (50, 70, (760, 560))}
BUB_SHADOW_GROW = {"S": (50, 70, (790, 300))}
BUB_ANGRY = {"J": (1180, 230, (1000, 600))}
BUB_CALL = {"J": (1130, 230, (1000, 420))}
BUB_MARCUS = {"M": (1180, 230, (1010, 600))}
BUB_EXCUSE = {"J": (380, 160, (1080, 600))}
BUB_BACK_S = {"S": (50, 70, (760, 560))}
BUB_CHARGE = {"S": (1100, 90, (900, 450))}

EDL = [
    ("title", s_title, o_title, dict(min_dur=4.5), dict(zoom=(1.0, 1.04)), None),
    ("intro_walk", s_intro_walk, None, {}, dict(zoom=(1.0, 1.05)), None),
    ("quiet_home", s_quiet_home, None, {}, dict(focus=(980, 450)), None),
    ("discover", s_discover, None, {}, dict(focus=(980, 450)), None),
    ("tapping", s_tapping, None, {}, dict(focus=(980, 450)), None),
    ("shop0", shop_shot(0), None, dict(min_dur=1.2), dict(zoom=(1.0, 1.04)), None),
    ("shop1", shop_shot(1), None, dict(min_dur=1.2), dict(zoom=(1.0, 1.04)), None),
    ("shop2", shop_shot(2), None, dict(min_dur=1.2), dict(zoom=(1.0, 1.04)), None),
    ("shop3", shop_shot(3), None, dict(min_dur=1.2), dict(zoom=(1.0, 1.04)), None),
    ("checkout", s_checkout, None, {}, dict(zoom=(1.0, 1.05)), None),
    ("smiles", s_smiles, None, {}, {}, BUB_SMILES),
    ("shadow_appears", s_shadow_appears, None, dict(lead=0.8), dict(focus=(1000, 400)), None),
    ("whisper", s_whisper, None, {}, {}, BUB_SHADOW_CLOSE),
    ("agrees", s_agrees, None, {}, {}, None),
    ("unbox", s_unbox, None, {}, dict(focus=(1000, 500)), None),
    ("marcus_text", s_marcus_text, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("reply", s_reply, None, {}, dict(zoom=(1.0, 1.04)), None),
    ("stacking", s_stacking, None, {}, {}, None),
    ("buzz", s_buzz, o_buzz, {}, dict(zoom=(1.0, 1.04)), None),
    ("ignore", s_ignore, o_ignore, {}, dict(focus=(1000, 450)), None),
    ("grows", s_grows, None, {}, {}, BUB_SHADOW_GROW),
    ("night_tall", s_night_tall, None, dict(lead=0.6), dict(zoom=(1.0, 1.05)), None),
    ("takes_phone", s_takes_phone, None, dict(tail=0.8), dict(focus=(1000, 450)), None),
    ("shadow_taps", s_shadow_taps, None, {}, dict(zoom=(1.0, 1.06)), None),
    ("morning_box", s_morning_box, None, {}, dict(zoom=(1.0, 1.05)), None),
    ("history", s_history, None, dict(tail=0.9), dict(zoom=(1.0, 1.05)), None),
    ("excuse", s_excuse, None, {}, {}, BUB_EXCUSE),
    ("excuse_grin", s_excuse_grin, None, dict(lead=0.6, tail=0.9), {}, None),
    ("delete", s_delete, o_delete, dict(tail=1.0), dict(zoom=(1.0, 1.04)), None),
    ("back", s_back, None, dict(tail=0.8), dict(zoom=(1.0, 1.05)), None),
    ("back_s", s_back_s, None, {}, {}, BUB_BACK_S),
    ("drawer", s_drawer, None, dict(min_dur=3.2), dict(focus=(1150, 500)), None),
    ("buzz3am", s_buzz3am, None, dict(tail=1.0), dict(zoom=(1.0, 1.06)), None),
    ("glow", s_glow, None, dict(tail=0.8), dict(zoom=(1.0, 1.08), focus=(1000, 500)), None),
    ("charge", s_charge, None, dict(tail=0.8), dict(zoom=(1.0, 1.06)), BUB_CHARGE),
    ("gives_up", s_gives_up, None, dict(tail=0.8), dict(zoom=(1.0, 1.05)), None),
    ("buy_more", s_buy_more, None, dict(min_dur=3.0), dict(zoom=(1.0, 1.04)), None),
    ("surrounded", s_surrounded, None, {}, dict(zoom=(1.0, 1.08)), None),
    ("bank", s_bank, None, {}, dict(zoom=(1.0, 1.05)), None),
    ("total", s_total, None, dict(tail=1.0), dict(zoom=(1.0, 1.06)), None),
    ("fridge", s_fridge, None, {}, dict(focus=(1500, 500)), None),
    ("looks", s_looks_around, None, {}, {}, None),
    ("over", s_over_him, None, {}, dict(zoom=(1.0, 1.08), focus=(900, 500)), None),
    ("angry", s_angry, None, {}, dict(zoom=(1.0, 1.1)), BUB_ANGRY),
    ("start_sell", s_start_selling, None, {}, {}, None),
    ("sold0", sold_shot(0), None, dict(min_dur=1.1), dict(zoom=(1.0, 1.04)), None),
    ("sold1", sold_shot(1), None, dict(min_dur=1.1), dict(zoom=(1.0, 1.04)), None),
    ("sold2", sold_shot(2), None, dict(min_dur=1.1), dict(zoom=(1.0, 1.04)), None),
    ("sold3", sold_shot(3), None, dict(min_dur=1.1), dict(zoom=(1.0, 1.04)), None),
    ("empties", s_empties, None, dict(min_dur=3.0), dict(zoom=(1.06, 1.0)), None),
    ("plans", s_plans, None, dict(tail=0.9), dict(zoom=(1.0, 1.04)), None),
    ("nothing", s_nothing_left, None, {}, {}, None),
    ("sits", s_sits, None, {}, {}, None),
    ("silence", s_silence, None, dict(tail=1.0), dict(zoom=(1.0, 1.12), focus=(960, 600)), None),
    ("reflection", s_reflection, None, {}, dict(focus=(1100, 450)), None),
    ("close1", s_close1, None, {}, dict(zoom=(1.0, 1.06)), None),
    ("close2", s_close2, None, {}, dict(zoom=(1.03, 1.09)), None),
    ("floor", s_floor, None, {}, dict(zoom=(1.0, 1.06), focus=(960, 650)), None),
    ("dawn", s_dawn, None, dict(tail=1.2, min_dur=6.0), dict(zoom=(1.0, 1.07)), None),
    ("call", s_call, None, {}, dict(zoom=(1.0, 1.06), focus=(960, 600)), BUB_CALL),
    ("marcus_answer", s_marcus_answer, None, {}, {}, BUB_MARCUS),
    ("game", s_game, None, dict(tail=1.0), dict(zoom=(1.0, 1.05)), None),
    ("cook", s_cook, None, dict(min_dur=1.8), dict(focus=(900, 450)), None),
    ("walk", s_walk, None, dict(min_dur=1.8), {}, None),
    ("save", s_save, None, dict(min_dur=1.8), dict(zoom=(1.0, 1.04)), None),
    ("nobox", s_nobox, None, dict(tail=1.0), dict(zoom=(1.0, 1.06), focus=(960, 650)), None),
    ("ad", s_ad, None, dict(tail=1.2), dict(zoom=(1.0, 1.06)), None),
    ("final", s_final, None, dict(tail=1.2), dict(zoom=(1.0, 1.1), focus=(960, 650)), None),
    ("moral", s_moral, o_moral, dict(lead=0.6, tail=2.5), dict(zoom=(1.0, 1.0), drift=0), None),
]


def make_overlay(key, extra):
    """Every spoken line (narrator and characters) is a bottom caption; no speech bubbles."""
    def f(c, t):
        if extra: extra(c, t)
        if key == "moral": return                 # moral card shows its own text
        for a, b, spk, text, *_ in TL[key]:
            caption(c, t, a - 0.05, b + 0.1, text)
    return f


# Shots whose lines are all still unrecorded are left out of the cut (set ALL_SHOTS=1 to keep them, e.g. for QC)
_real = {(cid, i) for cid, v in LINES_META.items() for i, l in enumerate(v) if l["real"]}
_skip = [k for k, *_ in EDL if BY_KEY.get(k) and not any((cid, i) in _real for cid, i, *_ in BY_KEY[k])]
if _skip and not os.environ.get("ALL_SHOTS"):
    print(f"leaving out {len(_skip)} unrecorded shots: {', '.join(_skip)}")
    EDL = [e for e in EDL if e[0] not in _skip]
# One continuous voice timeline: lines keep their natural pauses, shots cut just before a line starts.
# Extra silence only where a shot needs min_dur for its visuals, or a deliberate beat (tail > 0.55) after it.
from vo_build import PAD_IN, PAD_OUT
STARTS = {}
speech_end, prev_line, prev = None, None, None      # prev = (key, min_dur)
for key, scene, extra, lay, cam, bub in EDL:
    lines = BY_KEY.get(key, [])
    md = lay.get("min_dur", 1.6)
    if lines:
        gap = speech_gap(prev_line, lines[0][:2]) if speech_end is not None else 0.0
        s0 = speech_end + gap if speech_end is not None else 0.4
        cut = s0 - (min(0.25, gap * 0.5) if speech_end is not None else 0.4)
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
D[keys[-1]] = max(EDL[-1][3].get("min_dur", 1.6), speech_end + 1.8 - STARTS[keys[-1]])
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
            # level each line: RMS of its voiced 10ms frames -> -20 dBFS (voices/takes differ by >10 dB)
            fr = len(x) // 441
            if fr:
                rms = np.sqrt((x[:fr * 441].reshape(fr, 441) ** 2).mean(1))
                v = rms[rms > max(0.005, rms.max() * 0.1)]
                if len(v): x *= np.clip(0.1 / np.sqrt((v ** 2).mean()), 0.3, 6.0)
            s0 = int((STARTS[key] + a) * sr); track[s0:s0 + len(x)] += x[:len(track) - s0]
    track = (np.tanh(track * 1.2) / np.tanh(1.2)).astype(np.float32)   # gentle soft limiter; keep f32 for the pipe
    peak = np.abs(track).max() or 1
    track = (track * min(1.0, 0.89 / peak)).astype(np.float32)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-i", "-", path],
                   input=track.tobytes(), check=True)
    return missing


def thumbnail(c):
    apartment(c, 0.5, boxes=95)
    c.set_source_rgba(0.05, 0.02, 0.08, 0.30); c.paint()
    shadow(c, 1380, 1560, 1.7, 0.5, look=(-0.6, 0.2))
    character(c, JAY_ROUGH, 620, 1460, 1.55, 0.5, "shocked", "cheeks", look=(0.5, 0), sweat=True, blinks=[])
    for k, bx in enumerate(range(-40, 2000, 300)):
        box(c, bx + (k % 2) * 30, H + 40, 290, 190 + (k % 3) * 25)
    vignette(c)
    title(c, 9, [("$0", WHITE), ("DUE", WHITE), ("TODAY.", RED)], x=70, y=225, size=180)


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
                        os.path.join(HERE, "the_man_who_bought_happiness.mp4")], check=True)
        os.remove(os.path.join(HERE, "picture.mp4"))
        print("done")
    else:
        main(SHOTS, "unused.mp4", thumb=thumbnail)
