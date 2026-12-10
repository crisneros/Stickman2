"""Synthesizes the whole soundtrack (music bed + SFX) for TOMORROW. Output: public/soundtrack.wav"""
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DUR = 62.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N)
R = np.zeros(N)


def db(x):
    return 10 ** (x / 20)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)


def bp(x, f1, f2, order=2):
    return sosfilt(butter(order, [f1, f2], 'band', fs=SR, output='sos'), x)


def add(sig, t0, gain_db=0.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N:
        return
    s = sig[: N - i] * db(gain_db)
    L[i : i + len(s)] += s * np.sqrt(0.5 * (1 - pan))
    R[i : i + len(s)] += s * np.sqrt(0.5 * (1 + pan))


def env(n, a, r):
    e = np.ones(n)
    na = max(1, int(a * SR))
    nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def tt(d):
    return np.arange(int(d * SR)) / SR


def nf(f):
    return 440 * 2 ** ((f - 69) / 12)


# ---------------- music ----------------
def pad(notes, d, bright=900, detune=0.25):
    t = tt(d)
    x = np.zeros_like(t)
    for m in notes:
        f = nf(m)
        for dt in (-detune, 0, detune):
            ph = rng.uniform(0, 1)
            x += (2 * ((f * (1 + dt / 100) * t + ph) % 1) - 1) * 0.3  # saw
    x = lp(x, bright, 2)
    return x / (len(notes) * 1.2)


def piano(m, d=2.5):
    t = tt(d)
    f = nf(m)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return x * np.exp(-t * 2.2) * env(len(t), 0.004, 0.2)


def bell(m, d=3.0):
    t = tt(d)
    f = nf(m)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3) + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 6)
    return x * np.exp(-t * 1.4) * env(len(t), 0.002, 0.3)


def section_pad(t0, t1, notes, g, bright=900):
    d = t1 - t0
    x = pad(notes, d, bright) * env(int(d * SR), 1.2, 1.0)
    lfo = 0.8 + 0.2 * np.sin(2 * np.pi * 0.25 * tt(d))
    add(x * lfo, t0, g, -0.3)
    add(x * lfo[::-1], t0, g, 0.3)


# A minor world: Am -> F -> Dm -> E
section_pad(0.0, 8.4, [45, 52, 57, 60], -14)
section_pad(8.0, 14.8, [41, 48, 53, 57, 60], -13, 700)  # temptation (F)
section_pad(14.4, 24.6, [38, 45, 50, 53], -15)  # montage (Dm)
section_pad(24.2, 33.2, [40, 47, 52, 56], -13, 600)  # wall (E)
section_pad(33.0, 40.0, [33, 45, 48], -14, 400)  # grab (low)
section_pad(40.6, 51.6, [45, 52, 57, 60, 64], -17, 1200)  # reveal (sad Am)
section_pad(52.3, 57.4, [45, 52, 57, 60], -20, 700)
section_pad(57.2, 62.0, [48, 55, 60, 64, 67, 72], -12, 2200)  # hopeful C major

# opening piano motif (sparse, lonely)
for i, (m, tm) in enumerate([(69, 0.6), (72, 1.4), (76, 2.2), (74, 3.4), (72, 4.6), (69, 5.8), (64, 7.0)]):
    add(piano(m), tm, -15, 0.2 * (-1) ** i)
# temptation: detuned eerie music-box
for i, tm in enumerate(np.arange(9.0, 14.2, 0.55)):
    m = [77, 76, 72, 76, 77, 81, 80, 76, 72, 69][i % 10]
    add(bell(m, 1.5) * 0.6, tm, -22, 0.4 * np.sin(i))
# montage: clock tick-tock
for i, tm in enumerate(np.arange(14.6, 24.4, 0.5)):
    t = tt(0.05)
    click = np.sin(2 * np.pi * (2400 if i % 2 else 1800) * t) * np.exp(-t * 120)
    add(click, tm, -18, 0.5 if i % 2 else -0.5)
# reveal: slow sad piano
for i, (m, tm) in enumerate([(64, 41.2), (62, 42.4), (60, 43.6), (59, 44.8), (57, 46.0), (60, 47.6), (59, 48.8), (57, 50.0)]):
    add(piano(m, 3.0), tm, -12, 0.15 * (-1) ** i)
    add(piano(m - 12, 3.0), tm, -17)
# ending: hopeful bells
for i, (m, tm) in enumerate([(72, 57.5), (76, 58.0), (79, 58.5), (84, 59.0), (83, 59.9), (79, 60.4), (76, 60.9), (72, 61.4)]):
    add(bell(m, 2.5), tm, -16, 0.3 * (-1) ** i)

# ---------------- sfx ----------------
def noise(d):
    return rng.standard_normal(int(d * SR))


def whoosh(d=0.5, f0=300, f1=3000):
    n = noise(d)
    t = tt(d)
    out = np.zeros_like(n)
    steps = 24
    for k in range(steps):
        a = int(k * len(n) / steps)
        b = int((k + 1) * len(n) / steps)
        f = f0 * (f1 / f0) ** (k / steps)
        out[a:b] = bp(n, max(40, f * 0.7), min(20000, f * 1.3))[a:b]
    return out * np.sin(np.pi * t / d) ** 2


def thud(d=0.35, f=70):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t * (1 - 0.4 * t)) * np.exp(-t * 14) + lp(noise(d), 800) * np.exp(-t * 40) * 0.5)


def pop_s(d=0.12):
    t = tt(d)
    return np.sin(2 * np.pi * (500 + 900 * t / d) * t) * np.exp(-t * 35)


def click(d=0.04):
    t = tt(d)
    return hp(noise(d), 2000) * np.exp(-t * 150)


def flip(d=0.3):
    return bp(noise(d), 1500, 6000) * np.exp(-tt(d) * 10) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * tt(d)))


def boom(d=3.0):
    t = tt(d)
    return np.sin(2 * np.pi * 45 * t * (1 - 0.15 * t)) * np.exp(-t * 1.6) + lp(noise(d), 300) * np.exp(-t * 2.5) * 0.6


def shimmer(d):
    t = tt(d)
    x = bp(noise(d), 3000, 9000) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    x += 0.3 * sum(np.sin(2 * np.pi * f * t) for f in (1320, 1661, 1976)) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * t))
    return x * env(len(t), 0.3, 0.4)


def rumble(d):
    t = tt(d)
    return lp(noise(d), 120, 4) * 3 * env(len(t), 0.1, 0.8)


def heartbeat():
    t = tt(0.25)
    b = np.sin(2 * np.pi * 55 * t) * np.exp(-t * 22)
    return b


def riser(d):
    t = tt(d)
    return whoosh(d, 200, 8000) * (t / d) ** 2


# title hits
add(boom(2.0), 0.3, -10)
add(pop_s(), 0.3, -16)
# reach / determination
add(whoosh(0.5, 400, 2500), 4.0, -22, 0.3)
add(pop_s(), 5.2, -14, 0.4)
add(whoosh(0.4), 6.0, -24, 0.4)
# demon appears
add(boom(2.5), 8.0, -12)
add(riser(1.0) * 0.5, 7.6, -20, -0.3)
add(rumble(1.6), 8.6, -12)
for a, b in [(10.2, 12.2), (12.2, 13.9), (16.7, 18.0), (20.2, 21.4), (23.0, 24.6), (48.6, 50.6), (54.6, 56.0)]:
    add(shimmer(b - a), a, -24, -0.3)
add(click(), 13.6, -12, 0.5)
# montage
for tm in (14.8, 18.4, 21.6, 24.4):
    add(flip(), tm, -14, 0.6)
for tm in (15.5, 19.0, 19.15, 19.3, 22.0, 22.15, 22.3, 22.45):
    add(thud(0.3, 90), tm + 0.26, -13, 0.5)
for tm in (15.8, 19.6):
    add(pop_s(), tm, -15, 0.4)
add(whoosh(0.35, 300, 5000), 24.25, -16, 0.6)
# wall
add(rumble(2.2), T := 25.4, -6)
add(boom(2.5), 25.45, -10)
add(pop_s(), 25.7, -15)
add(whoosh(1.2, 150, 2000), 26.8, -22)
add(whoosh(0.8, 2000, 200), 29.3, -22)
add(boom(1.5), 30.6, -14)
add(hp(noise(1.6), 3000) * env(int(1.6 * SR), 0.05, 0.5) * 0.4, 31.0, -20)  # steam
# grab
for tm in np.arange(33.0, 34.0, 0.25):
    add(thud(0.15, 120), tm, -20)
add(thud(0.4, 60), 34.8, -9, -0.2)
add(rng.standard_normal(1) * 0 + lp(noise(2.0), 400) * env(int(2.0 * SR), 0.1, 0.3) * 0.5, 35.4, -18)  # drag scrape
add(click(), 37.4, -10, 0.6)
for k, tm in enumerate(np.arange(37.5, 38.6, 0.13)):
    add(click(0.02), tm, -22, 0.6)
# heartbeat tension
beats = []
tb = 33.4
gap = 0.85
while tb < 39.9:
    beats.append(tb)
    tb += gap
    gap = max(0.42, gap * 0.95)
for tb in beats:
    add(heartbeat(), tb, -8)
    add(heartbeat(), tb + 0.18, -12)
add(riser(1.4), 38.5, -16)
# reveal
add(boom(4.0), 39.95, -4)
add(hp(noise(1.5), 4000) * np.exp(-tt(1.5) * 3), 39.95, -16)
add(pop_s(), 45.0, -18)
add(whoosh(0.6, 400, 3000), 42.8, -24)
add(whoosh(0.5, 3000, 400), 50.0, -18, 0.4)
add(heartbeat(), 50.6, -6)
add(heartbeat(), 50.85, -9)
add(heartbeat(), 51.2, -6)
# wake up
add(boom(1.4), T_END := 52.2, -10)
add(whoosh(0.4, 2000, 300), 52.25, -16)
add(whoosh(0.3), 56.6, -20, 0.4)
add(riser(0.6) * 0.7, 56.8, -20)
add(shimmer(2.0) * 0.6, 57.3, -18)
add(boom(1.8) * 0.5, 59.0, -14)
add(bell(84, 3.0), 59.0, -12)

# ---------- room reverb + master ----------
ir_t = tt(1.6)
ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2)
ir = lp(ir, 5000)
ir /= np.sqrt(np.sum(ir**2))
wetL = fftconvolve(L, ir)[:N] * 0.22
wetR = fftconvolve(R, ir[::-1].copy())[:N] * 0.22
mix = np.stack([L + wetL, R + wetR], axis=1)
# fade out
fo = int(0.8 * SR)
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
fi = int(0.05 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
# silence the smash to black (51.6 .. 52.2) except tails
a, b = int(51.6 * SR), int(52.18 * SR)
mix[a:b] *= np.linspace(1, 0, b - a)[:, None] ** 4
mix /= np.max(np.abs(mix)) * 1.05
sf.write('/home/user/Stickman2/audio/soundtrack_raw.wav', mix.astype(np.float32), SR)
print('ok', mix.shape)
