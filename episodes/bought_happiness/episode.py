"""THE MAN WHO BOUGHT HAPPINESS: flat-drama-cartoons episode.

python3 episode.py qc | thumb | stills t.. | (full)
"""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".claude", "skills",
                                "flat-drama-cartoons", "scripts"))
from engine import *
from engine import _glow

# ------------------------------------------------------------------ cast
JAY = make_char("Jay", skin=SKIN["brown"], hair=HAIR["black"], hairstyle="short", top=COL["teal"],
                outfit="hoodie", pants=COL["charcoal"])
JAY_ROUGH = dict(JAY, stubble=True)          # after things fall apart
SHADOW = shadow_clone(JAY)
GRIN = dict(lid=0.30, brow=(-4, 12), mouth="grin")
STERN = dict(lid=0.25, brow=(-14, 6), mouth="line")
CALM = dict(lid=0.32, brow=(2, 0), mouth="line")
GREEN, PURPLE, YELLOW = (0.13, 0.62, 0.32), (0.45, 0.25, 0.95), (1.0, 0.86, 0.25)

ITEMS = [("tv", "65\" 4K Smart TV", "$1,299.00", "$324.75"),
         ("sneakers", "Limited Run Sneakers", "$389.00", "$97.25"),
         ("pc", "RGB Gaming PC", "$2,199.00", "$549.75"),
         ("clothes", "Designer Jacket", "$899.00", "$224.75")]


# ------------------------------------------------------------------ helpers
def caps(*lines):
    return lambda c, t: [caption(c, t, a, b, txt) for a, b, txt in lines]


def both(*fns):
    return lambda c, t: [f(c, t) for f in fns]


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


def pile(c, n):
    for bx, by, bw, bh, base in sorted(PILE[:int(n)], key=lambda b: (b[4], -b[1])):
        box(c, bx, by, bw, bh)


def apartment(c, t, stuff=True, tv_on=True, pc=True, boxes=0):
    living_room(c, t)
    if stuff:
        outline_fill(c, lambda: c.rectangle(1200, 770, 460, 110), (0.25, 0.17, 0.12), 3)
        if tv_on is not None: tv(c, 1430, 770, 400, tv_on, t)
        sneaker(c, 330, FLOOR + 30, 0.9); sneaker(c, 470, FLOOR + 40, 0.9, (0.2, 0.6, 0.9))
        shirt(c, 560, 735, 0.9, (0.15, 0.15, 0.18))
        if pc: gaming_pc(c, 1760, FLOOR + 10, 1.0, t)
    if boxes: pile(c, boxes)


def shadow(c, x, y, s, t, expr=GRIN, alpha=1.0, pose="idle", look=(0.4, 0.0), talking=False):
    if alpha <= 0: return
    g = cairo.RadialGradient(x, y - 450 * s, 0, x, y - 450 * s, 520 * s)
    g.add_color_stop_rgba(0, 0.20, 0.05, 0.25, 0.55 * alpha); g.add_color_stop_rgba(1, 0.20, 0.05, 0.25, 0)
    c.set_source(g); c.paint()
    ghost(c, alpha, lambda: character(c, SHADOW, x, y, s, t, expr, pose, look=look, talking=talking))


def peanuts(c, t, x, y):
    rnd = random.Random(int(t / 1.2))
    k = (t % 1.2) / 1.2
    for _ in range(16):
        vx, vy = rnd.uniform(-260, 260), rnd.uniform(-520, -300)
        px, py = x + vx * k, y + vy * k + 700 * k * k
        c.save(); c.translate(px, py); c.rotate(k * 6 + vx)
        ellipse(c, 0, 0, 13, 7); c.set_source_rgba(0.97, 0.95, 0.88, 1 - k); c.fill(); c.restore()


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


def checkout_screen(t):
    def f(c, x, y, w, h):
        header(c, x, y, w, "Checkout", (0.12, 0.12, 0.16))
        screen_text(c, "Order total  $4,786.00", 0, y + 180, 30, (0.35, 0.35, 0.4), False, center_in=(x, w))
        s = back_out((t - 1.6) / 0.35)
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


def sold_screen(i, t):
    kind, name = ITEMS[i][0], ITEMS[i][1]
    price = ["$650", "$140", "$1,100", "$300"][i]
    def f(c, x, y, w, h):
        header(c, x, y, w, "RESELL", (0.90, 0.45, 0.12))
        rrect(c, x + 30, y + 140, w - 60, 380, 24); c.set_source_rgb(0.91, 0.92, 0.95); c.fill()
        product(c, kind, x + w / 2, y + 470, 1.0, t)
        screen_text(c, name, 0, y + 585, 34, center_in=(x, w))
        screen_text(c, price, 0, y + 650, 50, center_in=(x, w))
        s = back_out((t - 0.45) / 0.25)
        if s > 0.01:
            c.save(); c.translate(x + w / 2, y + 330); c.rotate(-0.18); c.scale(s * 1.0, s * 1.0)
            rrect(c, -170, -70, 340, 140, 18); c.set_source_rgba(1, 1, 1, 0.85); c.fill_preserve()
            c.set_source_rgb(*RED); c.set_line_width(10); c.stroke()
            screen_text(c, "SOLD", 0, 48, 120, RED, font=TITLE_FONT, bold=False, center_in=(-170, 340))
            c.restore()
    return f


def ad_screen(t):
    def f(c, x, y, w, h):
        on = ease((t - 0.25) / 0.3)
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


# ------------------------------------------------------------------ shots
def s_title(c, t):
    living_room(c, t)
    character(c, JAY, 1480, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")
def o_title(c, t):
    title(c, t, [("THE", WHITE), ("MAN", WHITE), ("WHO", WHITE)], x=80, y=230, size=170, t0=0.4)
    title(c, t, [("BOUGHT", WHITE), ("HAPPINESS", RED)], x=80, y=430, size=170, t0=0.9)


def s_discover(c, t):
    living_room(c, t)
    character(c, JAY, 980, FLOOR, 1.0, t, expr_track(t, [(0, "neutral"), (1.8, "smile")]), "phone",
              look=(0, 0.6), prop="phone")


def s_tapping(c, t):
    living_room(c, t)
    k = abs(math.sin(t * 9)) if 0.6 < t < 4.0 else 0
    arms = pose_blend("phone", [POSES["phone"][0], ((88, -470), (130, -345), (40, -425))], k)
    character(c, JAY, 980, FLOOR, 1.0, t, "happy", arms, look=(0, 0.6), prop="phone")


def shop_shot(i):
    return lambda c, t: phone(c, t, shop_screen(i, clamp((t - 0.75) / 0.25) if t < 1.3 else 0, t))


def s_checkout(c, t): phone(c, t, checkout_screen(t))


def s_smiles(c, t):
    living_room(c, t)
    character(c, JAY, 760, 1460, 1.5, t, expr_track(t, [(0, "smile"), (1.4, "happy")]), "idle", look=(0.4, 0),
              talking=1.5 < t < 3.0)


def s_shadow_appears(c, t):
    living_room(c, t)
    shadow(c, 860, FLOOR + 30, 1.18, t, alpha=ease((t - 0.6) / 1.6))
    character(c, JAY, 1180, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")


def s_whisper(c, t):
    living_room(c, t)
    shadow(c, 820, 1520, 1.62, t, look=(0.6, 0.1), talking=1.5 < t < 4.6)
    character(c, JAY, 1200, 1460, 1.5, t, "neutral" if t < 3.2 else "smile", "idle", look=(-0.3, 0))


def s_agrees(c, t):
    living_room(c, t)
    shadow(c, 820, 1520, 1.62, t, look=(0.6, 0.1))
    character(c, JAY, 1200, 1460 - abs(math.sin(t * 5)) * 10 * (t < 1.5), 1.5, t, "happy", "idle", look=(-0.3, 0.1))


def s_unbox(c, t):
    apartment(c, t, boxes=4)
    character(c, JAY, 1000, FLOOR, 1.0, t, "happy", pose_track(t, [(0, "beg"), (1.0, "shrug"), (4.0, "beg"), (5.0, "shrug")]),
              look=(0, 0.5))
    box(c, 1000, FLOOR + 50, 260, 170, open_flaps=True)
    peanuts(c, t, 1000, FLOOR - 120)


def s_stacking(c, t):
    apartment(c, t, boxes=lerp(6, 34, ease(t / 3.6)))
    character(c, JAY, 1000, FLOOR, 1.0, t, expr_track(t, [(0, "smile"), (2.0, "confused")]), "idle",
              look=((t * 0.5) % 1.4 - 0.7, -0.2))


def s_buzz(c, t): phone(c, t, shop_screen(1, 0, t), buzz=1 - ease((t - 0.6) / 0.6) if t > 0.6 else 0)
def o_buzz(c, t):
    toast(c, t, 0.6, 2.7, "Payment due", "Pay in 4 · $324.75 due today", accent=PURPLE, out="swipe")
    caption(c, t, 0.2, 2.5, "His phone buzzes. Payment due."); caption(c, t, 2.7, 4.8, "He swipes it away.")


def s_ignore(c, t):
    apartment(c, t, boxes=34)
    character(c, JAY, 1000, FLOOR, 1.0, t, "unimpressed", "phone", look=(0, 0.6) if t < 2.4 else (-0.7, 0), prop="phone")
def o_ignore(c, t):
    toast(c, t, 0.4, 3.8, "Payment failed", "Card declined · $649.50 overdue", accent=RED, icon="!")
    caption(c, t, 0.2, 2.4, "Another notification. Payment failed."); caption(c, t, 2.5, 4.8, "He ignores that too.")


def s_grows(c, t):
    apartment(c, t, boxes=38)
    s = lerp(1.2, 1.65, ease((t - 0.3) / 2.5))
    shadow(c, 820, FLOOR + (s - 1.2) * 700, s, t, look=(0.6, 0.2), talking=1.7 < t < 4.8)
    character(c, JAY, 1200, FLOOR, 1.0, t, "smile", "phone", look=(0, 0.6), prop="phone")


def s_buy_more(c, t):
    i = int(t / 0.6) % 4
    phone(c, t, order_screen(i, t % 0.6))


def s_surrounded(c, t):
    apartment(c, t, boxes=100)
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, "shocked", pose_track(t, [(0, "idle"), (0.4, "cheeks")]),
              look=((t * 0.6) % 1.6 - 0.8, 0), sweat=True)
    for k, bx in enumerate(range(60, 2000, 290)):
        box(c, bx + (k % 2) * 30, H + 30, 280, 200 + (k % 3) * 25)


def s_bank(c, t): phone(c, t, bank_screen(t), buzz=max(0, 1 - t / 1.6) * (0.5 + 0.5 * math.sin(t * 20) > 0))


def s_fridge(c, t):
    kitchen(c, t, fridge_open=True)
    character(c, JAY_ROUGH, 1330, FLOOR, 1.0, t, expr_track(t, [(0, "neutral"), (2.4, "sad")]), "idle", look=(0.8, 0))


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
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, expr_track(t, [(0, "angry"), (0.5, "furious")]),
              pose_track(t, [(0, "idle"), (0.3, "fists")]), look=(0, 0))


def s_start_selling(c, t):
    apartment(c, t, boxes=70, tv_on=False)
    character(c, JAY_ROUGH, 960, 1460, 1.5, t, "angry", "phone", look=(0, 0.6), prop="phone")


def sold_shot(i): return lambda c, t: phone(c, t, sold_screen(i, t))


def s_empties(c, t):
    k = ease(t / 4.4)
    apartment(c, t, stuff=k < 0.75, tv_on=True if k < 0.35 else None, pc=k < 0.55, boxes=lerp(70, 0, k))
    character(c, JAY_ROUGH, 960, FLOOR, 1.0, t, "tired", "idle", look=(math.sin(t) * 0.5, 0))


def bare(c, t, dawn=0.0):
    empty_room(c, t, dawn)
    mattress(c, 400, FLOOR + 20)
    small_table(c, 1760, FLOOR + 10)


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
    character(c, JAY_ROUGH, 760, FLOOR, 1.0, t, expr_track(t, [(0, CALM), (3.2, "confused")]), "idle", look=(0.8, -0.1))


def s_closeup(expr_keys):
    def f(c, t):
        bare(c, t)
        character(c, JAY_ROUGH, 960, 2050, 2.4, t, expr_track(t, expr_keys), "idle", look=(0.15, 0.1))
    return f


def s_floor(c, t):
    bare(c, t, 0.15)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, CALM, "idle", seated=True)


def s_dawn(c, t):
    d = ease(t / 6.0)
    bare(c, t, 0.15 + 0.85 * d)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, CALM if t < 3.5 else "smile", "idle", seated=True, look=(0.5, -0.2))


def s_ad(c, t): phone(c, t, ad_screen(t), bg=(0.18, 0.13, 0.12))


def s_final(c, t):
    bare(c, t, 1.0)
    if t < 3.4:
        expr, pose, prop, look = (CALM if t < 1.8 else "smile"), "phone", "phone", (0, 0.6)
    else:
        expr, pose, prop, look = "smile", pose_track(t, [(3.4, "phone"), (3.9, "idle")]), "phone_off", (0.2, -0.1)
    character(c, JAY_ROUGH, 960, FLOOR + 20, 1.0, t, expr, pose, look=look, prop=prop, seated=True)


def s_moral(c, t):
    c.set_source_rgb(0.06, 0.06, 0.09); c.paint()
    _glow(c, W / 2, H / 2, 900, (0.25, 0.20, 0.35), 0.5)
def o_moral(c, t):
    a = ease((t - 0.4) / 0.6)
    if a > 0:
        c.select_font_face(TEXT_FONT, 0, 1); c.set_font_size(54)
        txt = "You can buy almost anything in four payments."
        c.move_to((W - c.text_extents(txt).x_advance) / 2, 420); c.set_source_rgba(1, 1, 1, a); c.show_text(txt)
    center_words(c, t, [("BUT", WHITE), ("HAPPINESS", WHITE), ("ISN'T", RED), ("ONE", RED), ("OF", RED), ("THEM.", RED)],
                 640, 120, 3.2)


SHOTS = [
    Shot(5.0, s_title, o_title, zoom=(1.0, 1.04)),
    Shot(4.0, s_discover, caps((0.3, 3.8, "Jay discovers Buy Now, Pay in 4.")), focus=(980, 450)),
    Shot(4.4, s_tapping, caps((0.2, 4.2, "Every time he sees something he wants, he clicks the button.")), focus=(980, 450)),
    Shot(1.8, shop_shot(0), caps((0.1, 1.75, "A new TV.")), zoom=(1.0, 1.04)),
    Shot(1.8, shop_shot(1), caps((0.1, 1.75, "Expensive sneakers.")), zoom=(1.0, 1.04)),
    Shot(1.8, shop_shot(2), caps((0.1, 1.75, "A gaming PC.")), zoom=(1.0, 1.04)),
    Shot(1.8, shop_shot(3), caps((0.1, 1.75, "Designer clothes.")), zoom=(1.0, 1.04)),
    Shot(4.0, s_checkout, caps((0.2, 1.7, "Every checkout says the same thing."), (2.0, 3.9, "“$0 due today.”")), zoom=(1.0, 1.05)),
    Shot(4.5, s_smiles, both(caps((0.2, 1.4, "Jay smiles.")),
                             lambda c, t: bubble(c, t, 1.5, 4.3, "Why not? I deserve it.", 1020, 260, (860, 590)))),
    Shot(6.0, s_shadow_appears, caps((0.2, 2.6, "Behind him, a dark shadow appears."),
                                     (2.7, 5.9, "It looks exactly like him, except it has a permanent grin.")), focus=(1000, 400)),
    Shot(5.5, s_whisper, both(caps((0.2, 1.5, "The shadow whispers:")),
                              lambda c, t: bubble(c, t, 1.5, 5.2, "You've been working hard.\nYou deserve something nice.", 50, 70, (760, 560)))),
    Shot(2.6, s_agrees, caps((0.2, 2.5, "Jay agrees."))),
    Shot(8.0, s_unbox, caps((0.2, 2.6, "At first, his apartment feels amazing."), (2.7, 4.9, "New boxes arrive every day."),
                            (5.0, 7.9, "He tears them open like a kid on Christmas morning.")), focus=(1000, 500)),
    Shot(4.0, s_stacking, caps((0.2, 3.9, "But soon, the boxes start stacking up."))),
    Shot(5.0, s_buzz, o_buzz, zoom=(1.0, 1.04)),
    Shot(5.0, s_ignore, o_ignore, focus=(1000, 450)),
    Shot(5.5, s_grows, both(caps((0.2, 1.7, "The shadow grows bigger.")),
                            lambda c, t: bubble(c, t, 1.7, 5.3, "Don't worry about it.\nYou can pay later.", 50, 70, (790, 300)))),
    Shot(3.0, s_buy_more, caps((0.2, 2.9, "Jay buys more.")), zoom=(1.0, 1.04)),
    Shot(7.0, s_surrounded, caps((0.2, 3.2, "Until one morning, he wakes up surrounded by boxes."),
                                 (3.3, 6.9, "His apartment is so full of stuff that he can barely walk.")), zoom=(1.0, 1.08)),
    Shot(5.0, s_bank, caps((0.2, 1.8, "His phone rings."), (1.9, 4.9, "His bank account is empty.")), zoom=(1.0, 1.05)),
    Shot(5.0, s_fridge, caps((0.2, 2.2, "He opens his fridge."), (2.6, 4.9, "Nothing.")), focus=(1500, 500)),
    Shot(5.5, s_looks_around, caps((0.2, 5.3, "He looks around at thousands of dollars worth of things he barely uses."))),
    Shot(6.0, s_over_him, caps((0.2, 2.8, "For the first time, the shadow isn't smiling."), (2.9, 5.9, "It's standing over him.")),
         zoom=(1.0, 1.08), focus=(900, 500)),
    Shot(3.0, s_angry, caps((0.2, 2.9, "Jay gets angry.")), zoom=(1.0, 1.1), shake=(0.4, 1.0, 12)),
    Shot(3.0, s_start_selling, caps((0.2, 2.9, "He starts selling everything."))),
    Shot(1.7, sold_shot(0), caps((0.1, 1.65, "The TV.")), zoom=(1.0, 1.04)),
    Shot(1.7, sold_shot(1), caps((0.1, 1.65, "The shoes.")), zoom=(1.0, 1.04)),
    Shot(1.7, sold_shot(2), caps((0.1, 1.65, "The gaming PC.")), zoom=(1.0, 1.04)),
    Shot(1.7, sold_shot(3), caps((0.1, 1.65, "The clothes.")), zoom=(1.0, 1.04)),
    Shot(5.0, s_empties, caps((0.2, 4.9, "One by one, the apartment empties.")), zoom=(1.06, 1.0)),
    Shot(5.5, s_nothing_left, caps((0.2, 5.3, "Until there's nothing left but a mattress, a small table, and Jay."))),
    Shot(3.5, s_sits, caps((0.2, 3.4, "He sits in the empty room."))),
    Shot(8.0, s_silence, caps((0.2, 2.6, "And for the first time, there's no shadow."), (2.7, 4.2, "No notifications."),
                              (4.3, 5.8, "No boxes."), (5.9, 7.9, "Just silence.")), zoom=(1.0, 1.12), focus=(960, 600)),
    Shot(6.0, s_reflection, caps((0.2, 3.0, "Jay looks at his reflection in the window."), (3.1, 5.9, "He realizes something.")),
         focus=(1100, 450)),
    Shot(9.5, s_closeup([(0, CALM), (3.1, "sad")]),
         caps((0.2, 3.0, "He wasn't buying things because he needed them."),
              (3.1, 6.6, "He was buying them because every time he felt lonely, bored, or unhappy,"),
              (6.7, 9.4, "buying something made him feel better.")), zoom=(1.0, 1.06)),
    Shot(7.0, s_closeup([(0, "sad"), (2.3, "tired"), (4.6, "sad")]),
         caps((0.2, 2.2, "For a few minutes."), (2.3, 4.5, "Then the feeling came back."), (4.6, 6.9, "And he needed something else.")),
         zoom=(1.03, 1.09)),
    Shot(7.5, s_floor, caps((0.2, 2.4, "Jay sits down on the floor."), (2.5, 4.6, "He doesn't buy anything."),
                            (4.7, 7.4, "He just sits there.")), zoom=(1.0, 1.06), focus=(960, 650)),
    Shot(6.5, s_dawn, caps((0.3, 6.3, "And slowly, he starts figuring out how to live without needing something new every day.")),
         zoom=(1.0, 1.07)),
    Shot(4.0, s_ad, None, zoom=(1.0, 1.06)),
    Shot(5.5, s_final, None, zoom=(1.0, 1.1), focus=(960, 650)),
    Shot(7.5, s_moral, o_moral, zoom=(1.0, 1.0), drift=0),
]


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
    main(SHOTS, "the_man_who_bought_happiness.mp4", thumb=thumbnail)
