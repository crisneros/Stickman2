import sys, os, math, json, random, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/../../engine')
os.environ.setdefault('LP_FONT', H+'/fonts/ArchivoBlack.ttf')
from lowpoly import *
import lowpoly as L
import numpy as np, soundfile as sf
FPS = 24
x, sr = sf.read(H+'/audio/v.wav')
W = sr//FPS; ENV = np.array([np.sqrt((x[i:i+W]**2).mean()) for i in range(0, len(x), W)]); ENV = np.clip(ENV/np.percentile(ENV, 92), 0, 1)
def env(T): i = int(T*FPS); return float(ENV[i]) if 0 <= i < len(ENV) else 0
def tk(T, *iv): return env(T) if any(a <= T <= b for a, b in iv) else 0

def you(**k): 
    a = dict(shirt='#3f9a5c', hair='#c2562a', style='spiky', hood=True, sleeve='long', pants='#4a5575'); a.update(k); return Char(**a)
def you_old(**k):
    c = you(skin='#e2b596', hair='#dcdce0', style='bald', shirt='#7c6a58', hood=False, pants='#57524d', shoes='#3a3230', **k)
    c.beard('#dcdce0', True); return c
def homie(**k):
    a = dict(skin='#8a5a3c', shirt='#7b3fb5', pants='#7b3fb5', hair='#20140f', style='short', sleeve='long', shoes='#ffffff'); a.update(k)
    c = Char(**a); c.hat('#f2c230', '#20140f'); c.chain()
    for d in (-1,1): c.finger(d)
    return c
def butler(**k):
    c = Char(skin='#f0c8a8', shirt='#23232b', pants='#23232b', hair='#8b8b92', style='short', sleeve='long', shoes='#111116', **k)
    box((.17,.02,.44), '#f5f5f5', c.tor, (0,-.137,.38), top=1.3); box((.12,.03,.05), '#c22f35', c.tor, (0,-.155,.55)); c.stache('#8b8b92'); return c
def judge(**k):
    c = Char(skin='#eab896', shirt='#1d1d26', hair='#e9e6dc', style='judge', sleeve='long', robe=True, **k)
    box((.16,.03,.2), '#f5f5f5', c.tor, (0,-.15,.50), top=.7)
    return c
def lawyer(**k):
    c = Char(skin='#c98d63', shirt='#3b4257', pants='#3b4257', hair='#2b1b14', style='bangs', sleeve='long', shoes='#1a1a1f', **k)
    for d in (-1,1): 
        g = cyl(.082, .02, '#22222a', c.head, (.098*d,-.235,.045), (90,0,13*d), n=8)
        b = g.modifiers.new('w','WIREFRAME'); b.thickness=.02
    box((.14,.02,.4), '#f5f5f5', c.tor, (0,-.138,.40), top=1.4); box((.05,.03,.3), '#2f7fd8', c.tor, (0,-.15,.40), top=.7); return c

def room(wall, floor, w=5, d=5, h=3.2, ceil='#b9b4ab', base='#efe9dc', back=2):
    box((w*2,.1,h), wall, None, (0,back,h/2)); box((w*2,d*2,.1), floor, None, (0,0,-.05)); box((w*2,.14,.16), base, None, (0,back-.03,.08))
    for s in (-1,1): box((.1,d*2,h), wall, None, (w*s*.55,0,h/2))
def house_front():
    box((9,.2,5), '#d9c7a0', None, (0,1.0,2.5))
    for i in range(12): box((9,.03,.02), '#c0ad86', None, (0,.89,.35+i*.34))
    box((1.25,.1,2.5), '#f4efe2', None, (.0,.9,1.2)); box((1.0,.1,2.3), '#b8452f', None, (0,.86,1.15))
    for z in (.65,1.6): 
        for x in (-.22,.22): box((.32,.04,.7), '#a13a26', None, (x,.80,z))
    ico(.05, '#f3b62b', None, (.38,.76,1.1), **GOLD)
    for s in (-1,1):
        box((1.3,.12,1.3), '#f4efe2', None, (1.75*s,.9,1.55)); box((1.1,.1,1.1), '#8fc4dd', None, (1.75*s,.86,1.55)); box((.05,.12,1.1), '#f4efe2', None, (1.75*s,.84,1.55))
        ico((.45,.35,.4), '#4f8a45', None, (1.8*s,.5,.3), sub=2, jit=.1, seed=3)
    box((3.4,2.4,.16), '#a9a29a', None, (0,-.3,-.08)); box((30,30,.1), '#6fa552', None, (0,-4,-.2)); box((1.5,9,.1), '#bdb6ab', None, (0,-5.5,-.17))
def outdoor_light(p=3.2): sun((48,8,28), p); 

SH = {}
def shot(a, b):
    def d(f): SH[f.__name__] = (a, b, f); return f
    return d

@shot(0, 1.90)
def s01():
    reset('#a9cfe8', .75); house_front(); outdoor_light(3)
    y = you(loc=(-.47,-.55,0), rz=62); h = homie(loc=(.47,-.55,0), rz=-58); b = bill('$20', y.hand[1], (0,-.02,-.14), (0,0,90), .8)
    b2 = bill('$20', h.hand[-1], (0,-.02,-.14), (0,0,90), .8); c = Cam(40)
    def u(t, T):
        y.idle(t); h.idle(t+1); got = t > 1.12
        y.a(1, snap(t, [(0,20),(.35,62),(1.25,15)]), 4, 22); y.a(-1, 0, 8, 12)
        h.a(-1, snap(t, [(0,58),(1.25,82),(1.55,100)]), 2, snap(t, [(0,18),(1.3,50)])); h.a(1, 0, 10, 20)
        b.scale = (0,)*3 if got else (.8,)*3; b2.scale = (.8,)*3 if got else (0,)*3
        y.face(t, 0, -12, .0, (.3,0), yaw=18); h.face(t, 0, snap(t, [(0,-16),(1.2,4)]), .02, (-.3, 0), yaw=-18)
        c.at((0, lerp(t,-5.0,-3.9,0,1.9), 1.45), (0,0,lerp(t,1.02,1.2,0,1.9)))
    return u
@shot(1.90, 3.62)
def s02():
    reset('#a9cfe8', .75); house_front(); outdoor_light(3); h = homie(loc=(0,-.7,0)); g = h.shades(); c = Cam(52, 2.5); b = bill('$20', h.hand[-1], (0,-.02,-.12), (0,0,20), .8)
    def u(t, T):
        h.idle(t, 2); m = tk(T, (2.4,3.55))
        h.face(t, m, 0, .03, blink=False, tilt=snap(t,[(0,0),(.5,-7),(.95,6)])); g.location.z = .045-snap(t, [(0,0),(1.15,.07)])*1
        h.a(1, snap(t, [(0,20),(.5,70),(.9,88)]), 18, snap(t, [(0,60),(.5,45)]), hand=-20); h.a(-1, 40, 22, 95, inn=-15)
        c.at((lerp(t,.15,-.1,0,1.7), -3.0+lerp(t,0,.45,0,1.7), 1.62), (0,-.7,1.52), roll=3)
    return u
@shot(3.62, 5.70)
def s03():
    reset('#cfc6b4', .6); room('#7fb0a6', '#8b6a4a', back=1); area((1.5,-3,3.4), (0,1,1.5), 130, 1.2)
    box((1.5,.06,1.9), '#f6f3ea', None, (0,.9,1.5)); box((1.5,.09,.42), '#d8402f', None, (0,.88,2.27)); text('JANUARY', .2, '#ffffff', None, (0,.82,2.26))
    for s in (-.4,.4): cyl(.03,.2,'#555',None,(s,.84,2.5))
    pg = []
    for i in range(9):
        e = empty(None, (0,.8,2.02)); box((1.44,.003,1.42), '#fbf9f2', e, (0,0,-.72)); text('FRIDAY', .29, '#d8402f', e, (0,-.005,-.42))
        text('?' if i == 8 else str(1+7*(8-i) % 30), .62, '#2a2a30', e, (0,-.005,-.95)); pg.append(e)
    c = Cam(42)
    for i, e in enumerate(pg): e.location.y = .85-.014*(8-i)
    def u(t, T):
        for i, e in enumerate(pg):
            k = .55+.125*i; q = max(0, t-k)
            if i == 8: continue
            e.rotation_euler = (R(-min(150, 620*q)), R(90*q*(-1)**i), 0); e.location = ((-1)**i*2.2*q, .85-.014*(8-i)-3.2*q, 2.02+1.0*q-5*q*q)
        c.at((.25, lerp(t,-2.6,-1.95,.3,2), 1.32), (0,.9,1.24), roll=-3+random.Random(int(T*24)).uniform(-.5,.5)*(.55<t<1.6))
    return u
def bedroom(night=False):
    reset('#4b5f9a' if night else '#d8c6ac', .5); room('#8fa7c9', '#9c7550', back=1.6)
    box((2.0,1.9,.34), '#6e4a30', None, (0,.45,.2)); box((1.94,1.9,.2), '#f0ece2', None, (0,.42,.46)); box((1.98,1.0,.1), '#c9503f', None, (0,-.02,.53)); box((2.1,.12,1.1), '#6e4a30', None, (0,1.42,.55))
    for s in (-.48,.48): box((.7,.4,.18), '#ffffff', None, (s,1.1,.62), (-20,0,0), top=.85)
    box((.8,.05,.6), '#f4efe2', None, (-1.2,1.53,1.95)); box((.7,.07,.5), '#e9b84a', None, (-1.2,1.52,1.95)); text('BROKE', .15, '#222', None, (-1.2,1.47,1.95))
    box((.5,.5,.5), '#6e4a30', None, (1.4,1.1,.25)); cyl(.05,.3,'#eee',None,(1.4,1.1,.65)); cyl(.22,.26,'#ffe6a8',None,(1.4,1.1,.92),r2=.12,emit=1.2)
    area((1.8,-2.6,3.1), (0,.3,1), 120, 1.4); point((1.4,.8,1.1), 14)
def phone(par, loc, rot=(0,0,0), sc=1):
    e = empty(par, loc, rot); e.scale = (sc,)*3; box((.11,.016,.2), '#1b1b22', e); box((.098,.004,.18), '#cfe6ff', e, (0,-.01,0), emit=1.4); return e
def sit(c):
    for d in (-1,1): c.l(d, 88, 86, 5)
@shot(5.70, 6.80)
def s04():
    bedroom(); y = you(loc=(0,-.1,-.27)); phone(y.hand[1], (0,-.03,-.08), (90,0,0)); c = Cam(38)
    def u(t, T):
        y.idle(t); sit(y); up = snap(t, [(0,0),(.24,1)])
        y.a(1, 45+120*up, 10-38*up, 80-68*up); y.a(-1, 20+145*up, 10-38*up, 70-58*up)
        y.face(t, .9*(up > .5), -10, .03*up, eye=1+.12*up); y.root.location.z = -.27+.16*max(0, math.sin((t-.24)*9))*(t > .24)
        c.at((.3, lerp(t,-3.7,-3.1,0,1.1), 1.35), (0,0,1.2))
    return u
def phoneui(bg='#eef1f6'):
    reset('#5d6f94', .9); e = empty(); box((1.36,.12,2.6), '#17171d', e, top=1); box((1.26,.02,2.5), bg, e, (0,-.06,0), emit=.25)
    area((1,-3,2), (0,0,0), 60, 2); box((6,.1,8), '#3d5078', None, (0,.8,0)); return e
@shot(6.80, 9.87)
def s05():
    e = phoneui(); box((1.26,.02,.42), '#4a5a80', e, (0,-.065,1.04)); cyl(.14,.03,'#f2c230',e,(-.44,-.08,1.04),(90,0,0),n=10); ico((.085,.02,.09),'#8a5a3c',e,(-.44,-.10,1.02),sub=1)
    text('HOMEBOY', .14, '#ffffff', e, (.1,-.08,1.07)); st = text('ONLINE', .07, '#8ff0a0', e, (.1,-.08,.94))
    def bub(w, h, col, x, z): g = empty(e, (x,-.08,z)); box((w,.03,h), col, g); return g
    b0 = bub(.86,.24,'#d3d8e3',-.15,.55); text('GOT U FRIDAY BRO', .083, '#222', b0, (0,-.02,0))
    b1 = bub(.98,.42,'#2f8cff',.1,.08); text('YO U GOT', .13, '#fff', b1, (0,-.02,.09)); text('THAT $20?', .13, '#fff', b1, (0,-.02,-.08))
    b2 = bub(.4,.2,'#d3d8e3',-.38,-.32); dots = [ico(.034,'#777',b2,(-.1+.1*i,-.02,0)) for i in range(3)]
    b3 = empty(e, (.2,-.085,-.24)); text('READ 6:02 PM', .095, '#d8402f', b3)
    th = empty(e, (.55,-.3,-1.25)); box((.2,.16,.75), '#e8b48f', th, (0,0,0), (0,-16,0), top=.8); box((.13,.02,.16), '#f6d0b4', th, (-.1,-.08,.27), (0,-16,0))
    c = Cam(40)
    pop = lambda t, k: snap(t, [(0,.001),(k,1)], .14)
    def u(t, T):
        b1.scale = (pop(t,.76),)*3; b2.scale = (pop(t,1.35)*(t < 2.15)+.001,)*3; b3.scale = (pop(t,2.38)*(1+.25*max(0,math.sin((t-2.38)*9))*(t<2.75)),)*3
        for i, d in enumerate(dots): d.location.z = .03*max(0, math.sin(t*11-i*1.1))
        th.location.z = -1.25+.1*(abs(t-.72) < .09); c.at((lerp(t,-.2,.12,0,3), lerp(t,-4.2,-3.4,0,3), .05), (0,0,lerp(t,.0,.02,0,3)), roll=-4)
    return u
@shot(9.87, 10.95)
def s06():
    bedroom(True); y = you(loc=(0,-.1,-.27)); p = phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); pl = point((0,-.75,1.15), 9, '#9fd0ff', .1); c = Cam(50, 2)
    def u(t, T):
        y.idle(t); sit(y); y.a(1, 42, -8, 88, inn=-10); y.a(-1, 20, 10, 60); k = snap(t, [(0,0),(.62,1)])
        y.face(t, .75*k, 8-28*k, .045*k, (.1,-.7), eye=1+.22*k, blink=False); c.at((.1, lerp(t,-2.5,-1.75,.5,1.0), 1.5), (0,0,1.42), roll=3)
    return u
def sea():
    reset('#8fd0f5', .85); sun((40,10,35), 3.4)
    n = 34; rn = random.Random(2); V = [((i-n/2)*.9, (j-6)*.9, rn.uniform(-.09,.09)) for j in range(n) for i in range(n)]
    F = [q for j in range(n-1) for i in range(n-1) for q in ((j*n+i, j*n+i+1, (j+1)*n+i), (j*n+i+1, (j+1)*n+i+1, (j+1)*n+i))]
    w = mesh(V, F, '#2c8fd0', rough=.5)
    for i, (X, z) in enumerate(((-4,3),(3.5,3.6),(7,2.9))):
        for k in range(4): ico((.9,.5,.45), '#ffffff', None, (X+k*.7, 20, 3.6+z+.25*(k%2)), sub=1, jit=.1, seed=k+i)
    cyl(3.6,1.2,'#e9d193',None,(5.5,17,.2),n=9,r2=2); cyl(.2,2.6,'#8a5a35',None,(5,17,1.9),(0,8,0))
    for a in range(6): box((1.5,.35,.07), '#3f9a5c', None, (5.2+.6*math.cos(a*1.05),17+.5*math.sin(a*1.05),3.2), (0,25*math.cos(a*1.05)*1,a*60), top=.3)
    return w
def jetski():
    j = empty(); box((.62,1.9,.34), '#f4f4f4', j, (0,0,.15), top=.8, topy=.9); mesh([(-.31,-.95,-.02),(.31,-.95,-.02),(-.25,-.85,.32),(.25,-.85,.32),(0,-1.55,.34)], [(0,1,4),(0,4,2),(1,3,4),(2,4,3),(0,2,3,1)], '#e8345a', j)
    box((.64,1.5,.09), '#e8345a', j, (0,.1,.22)); box((.34,.95,.24), '#26262e', j, (0,.35,.42), top=.8); box((.4,.5,.4), '#e8345a', j, (0,-.5,.45), (-18,0,0), top=.6); cyl(.025,.66,'#26262e',j,(0,-.42,.74),(0,90,0))
    text('NOT UR $20', .13, '#26262e', j, (.325,.1,.12), (90,0,90)); return j
def ride(h, j):
    for d in (-1,1): h.l(d, 62, 70, 14); h.a(d, 48, 8, 22)
    h.root.parent = j; h.root.location = (0,.28,-.30); h.root.rotation_euler = (0,0,0)
@shot(10.95, 12.02)
def s07():
    w = sea(); j = jetski(); h = homie(); h.shades(); ride(h, j); c = Cam(36); rn = random.Random(4)
    dr = [(ico(rn.uniform(.03,.09), '#e8f7ff'), rn.uniform(-1,1), rn.uniform(1,3), rn.random()) for _ in range(34)]
    def u(t, T):
        y = 2.2-3.2*t; z = .15+.75*abs(math.sin(t*3.0+.5)); j.location = (1.2-1.6*t, y, z); j.rotation_euler = (R(-18*math.cos(t*3+.5)*1), R(7*math.sin(t*5)), R(-28)); w.location.y = 1.6*t
        h.a(1, 165, -24+10*math.sin(t*20), 10); h.a(-1, 48, 8, 22); h.face(t, 1, 0, .03, blink=False, nod=-8)
        for o, vx, vz, p in dr: q = (t*1.6+p) % 1; o.location = (j.location.x+.5+vx*q*1.6, j.location.y+.8+.5*q, .05+vz*q-3*q*q)
        c.at((.2,-4.3,1.0), (j.location.x*.7, y, z*.6+.85), roll=-5)
    return u
@shot(12.02, 13.42)
def s08():
    bedroom(True); y = you(loc=(0,-.1,-.27)); phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); point((0,-.75,1.15), 9, '#9fd0ff', .1); c = Cam(62, 2)
    def u(t, T):
        y.idle(t, .5); sit(y); y.a(1, 42, -8, 88, inn=-10); y.a(-1, 20, 10, 60)
        y.face(t, .7*tk(T,(12.6,13.4)), 20, -.02, (0,0), eye=.95); c.at((-.05, lerp(t,-2.3,-1.95,0,1.4), 1.47), (0,0,1.43))
    return u
@shot(13.42, 15.22)
def s09():
    w = sea(); j = jetski(); h = homie(); g = h.shades(); ride(h, j); c = Cam(48)
    f = empty(h.hand[1], (0,-.02,-.12)); [bill('$20', f, (.05*(i-2),-.012*i,-.03), (0,14*(i-2),0), .75) for i in range(5)]
    cyl(.055,.2,'#2f7a4a',h.hand[-1],(0,-.04,-.1),(90,0,0),r2=.05); cyl(.022,.14,'#f3b62b',h.hand[-1],(0,-.2,-.1),(90,0,0))
    def u(t, T):
        z = .2+.1*math.sin(t*7); j.location = (0,0,z); j.rotation_euler = (R(4*math.sin(t*7+1)), R(3*math.sin(t*4)), R(-12)); w.location.y = 5*t-3
        h.a(1, 28, 24, 112, inn=16+7*math.sin(t*16)); h.a(-1, 30, 22, 100, inn=12); h.face(t, tk(T,(13.9,15.2)), -24, .02, blink=False, tilt=snap(t,[(0,0),(.55,7),(1.05,-8)])); g.location.z = .045+snap(t,[(0,0),(.4,.0)])
        c.at((.25,-2.9+lerp(t,0,.45,0,1.8),1.75+z*.4), (0,.15,1.42+z*.6), roll=4)
    return u
def mansion(door=True, opn=False):
    reset('#9fd0ee', .6); sun((45,-8,-30), 2.7); wl = '#eadfc8'
    box((30,40,.1), '#6fb052', None, (0,-8,-.05)); box((2.6,20,.1), '#e6dcc8', None, (0,-9,-.02)); box((7,2.2,.3), '#e6dcc8', None, (0,-.2,.0))
    for s in (-1,1):
        box((4.5,.3,5), wl, None, (3.05*s,1,2.5))
        for X in (1.5,3.2): cyl(.22,4.2,'#ffffff',None,(X*s,-.5,2.1),n=8); box((.6,.6,.18),'#ffffff',None,(X*s,-.5,.12)); box((.6,.6,.18),'#ffffff',None,(X*s,-.5,4.2))
        for z in (1.5,3.6): box((.9,.1,1.2), '#7fb6d6', None, (2.35*s,.84,z)); box((1.05,.08,1.35), '#f3b62b', None, (2.35*s,.86,z), **GOLD)
        ico((.5,.5,.5), '#3f8a45', None, (2.2*s,-2.2,.95), sub=2, jit=.05); cyl(.3,.5,'#d9a441',None,(2.2*s,-2.2,.25),n=6,r2=.4)
    box((1.6,.28,2.3), wl, None, (0,1,3.85)); box((7.6,1.9,.35), '#ffffff', None, (0,.1,4.45)); mesh([(-3.9,-.85,4.6),(3.9,-.85,4.6),(0,-.85,6.2),(-3.9,1.2,4.6),(3.9,1.2,4.6),(0,1.2,6.2)], [(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)], '#efe3cb')
    cyl(.5,.1,'#f3b62b',None,(0,-.92,5.2),(90,0,0),n=10,**GOLD); text('$',.7,'#7a4b00',None,(0,-1.0,5.2))
    for s in (-1,1): box((.14,.35,2.75), '#ffffff', None, (.78*s,.95,1.37))
    box((1.74,.4,.18), '#ffffff', None, (0,.95,2.8))
    dr = empty(None, (-.70,.9,.14))
    if door:
        box((1.4,.1,2.55), '#f6b92e', dr, (.7,0,1.27), **GOLD)
        for X in (.38,1.02):
            for z in (.65,1.75): box((.46,.05,.85), '#e09a16', dr, (X,-.06,z), **GOLD); box((.34,.07,.7), '#ffcb4a', dr, (X,-.06,z), **GOLD)
        ico(.06,'#fff0b0',dr,(1.22,-.12,1.2),**GOLD); ico((.13,.06,.15),'#ffd65a',dr,(.7,-.1,2.1),sub=1,**GOLD)
    return dr
def golddog(loc, rz=0):
    g = empty(None, loc, (0,0,rz)); K = dict(GOLD); c = '#f6b92e'
    box((.26,.55,.28), c, g, (0,.05,.48), top=.9, **K)
    for a in (-.09,.09):
        for b in (-.15,.25): box((.085,.1,.36), c, g, (a,b,.18), **K)
    tl = empty(g, (0,.32,.58)); box((.06,.06,.3), c, tl, (0,.05,.13), (-25,0,0), top=.5, **K)
    hd = empty(g, (0,-.28,.72)); ico((.17,.17,.17), c, hd, sub=2, jit=.03, **K); box((.14,.2,.11), c, hd, (0,-.19,-.04), top=.8, **K); ico((.035,.03,.03),'#22160a',hd,(0,-.30,.0))
    for s in (-1,1): box((.07,.05,.18), '#e09a16', hd, (.15*s,.0,.02), (0,-14*s,0), top=.7, **K); cyl(.04,.03,'#f4f4f2',hd,(.07*s,-.15,.06),(90,0,0)); cyl(.018,.04,'#111',hd,(.07*s,-.155,.06),(90,0,0))
    jaw = empty(hd, (0,-.1,-.09)); box((.11,.17,.035), '#c9840c', jaw, (0,-.08,-.01), **K); box((.3,.05,.05), '#c22f35', g, (0,-.25,.56)); return g, hd, jaw, tl
@shot(15.22, 16.55)
def s10():
    mansion(); y = you(loc=(0,-6.5,0), rz=180); c = Cam(33)
    def u(t, T):
        y.root.location.y = -6.9+1.7*t; y.walk(t, 9, 34); y.face(t); c.at((.5,-10.3+1.5*t,1.25), (0,0,lerp(t,1.9,2.6,0,1.3)), roll=3)
    return u
def sparkles(pts):
    out = []
    for p in pts:
        e = empty(None, p); 
        for r in (0,90): box((.03,.01,.3), '#fffbe0', e, rot=(0,r,0), emit=3)
        out.append(e)
    return out
@shot(16.55, 17.76)
def s11():
    mansion(); sp = sparkles([(-.45,.62,2.3),(.5,.62,1.6),(-.3,.6,.9),(.42,.6,2.5)]); area((-1,-2.5,2.4),(0,1,1.4),16,1); c = Cam(40)
    def u(t, T):
        for i, e in enumerate(sp): q = max(0, math.sin(t*8-i*1.5)); e.scale = (q+.001,)*3; e.rotation_euler = (0, t*2, 0)
        c.at((lerp(t,-.5,.3,0,1.2), lerp(t,-3.9,-3.0,0,1.2), 1.1), (0,.9,1.5), roll=lerp(t,-5,2,0,1.2))
    return u
@shot(17.76, 18.66)
def s12():
    mansion(); g, hd, jaw, tl = golddog((0,-1.2,.0), 18); g.scale = (1.5,)*3; sp = sparkles([(-.35,-1.7,1.5),(.5,-1.5,.9)]); area((-1,-4,2.4),(0,-1,.8),14,1); c = Cam(42)
    def u(t, T):
        b = max(0, math.sin((t-.3)*17))*(t > .3); jaw.rotation_euler = (R(32*b), 0, 0); hd.rotation_euler = (R(-9*b), 0, R(snap(t,[(0,-20),(.25,-12)]))); tl.rotation_euler = (0, R(35*math.sin(t*26)), 0)
        for i, e in enumerate(sp): e.scale = (max(.001, math.sin(t*8-i*1.5)),)*3
        c.at((.2, lerp(t,-4.9,-4.3,0,.9), .75), (0,-1.2,.85), roll=-4)
    return u
def hall():
    box((6,.1,3.4), '#a8404a', None, (0,5.2,1.7)); box((6,4.4,.1), '#c9a071', None, (0,3.1,.05))
    for s in (-1,1): box((.1,4.2,3.4), '#b64a54', None, (2.2*s,3.2,1.7))
    box((6,4.2,.1), '#e9ddc4', None, (0,3.2,3.3)); point((0,3.2,2.7), 90, '#ffe2b0', .3)
    box((1.2,.06,.9), '#f3b62b', None, (-1.0,5.1,2.1), **GOLD); box((1.05,.08,.75), '#7b3fb5', None, (-1.0,5.09,2.1)); ico((.17,.03,.2), '#8a5a3c', None, (-1.0,5.04,2.05), sub=1); box((.42,.03,.12), '#f2c230', None, (-1.0,5.0,2.24))
@shot(18.66, 20.42)
def s13():
    d = mansion(); d.rotation_euler = (0,0,R(95)); hall(); b = butler(loc=(0,.7,.12)); c = Cam(42); area((-1,-3,2.6),(0,.7,1.3),22,1)
    box((.5,.35,.02), '#dfe3ea', b.hand[1], (0,-.1,-.12), (0,0,0)) 
    def u(t, T):
        b.idle(t, .4); b.a(1, 60, 8, 32, hand=-85); b.a(-1, -20, 14, 75, inn=-30); b.face(t, 0, snap(t,[(0,0),(1.0,-14)]), snap(t,[(0,0),(1.0,.03)]), nod=-6)
        b.tor.rotation_euler = (R(snap(t,[(0,0),(.35,24),(.9,0)], .2)), 0, 0); c.at((lerp(t,-.3,.15,0,1.7), lerp(t,-3.9,-3.1,0,1.7), 1.45), (0,.7,1.35), roll=2)
    return u
@shot(20.42, 21.25)
def s14():
    d = mansion(); d.rotation_euler = (0,0,R(95)); hall(); b = butler(loc=(0,.7,.12)); c = Cam(60, 2.5); area((-1,-3,2.6),(0,.7,1.3),22,1)
    def u(t, T):
        b.idle(t, .4); b.a(1, 0, 6, 12); b.a(-1, 0, 6, 12); b.face(t, tk(T,(20.4,21.3)), -10, .03, (snap(t,[(0,0),(.5,.9)]),0), nod=-5); c.at((.1,-2.0,1.78), (0,.7,1.68), roll=-3)
    return u
def lampman(loc, rz=0):
    h = homie(loc=loc, rz=rz); s = empty(h.head, (0,0,.17)); o = cyl(.42,.42,'#ffe9b0',s,(0,0,.14),n=10,r2=.24,emit=.5); cyl(.43,.04,'#d8402f',s,(0,0,-.06),n=10); cyl(.25,.04,'#d8402f',s,(0,0,.34),n=10)
    cyl(.34,.07,'#6e4a30',h.root,(0,0,.03),n=10); return h, s, o
@shot(21.25, 23.38)
def s15():
    d = mansion(); d.rotation_euler = (0,0,R(95)); hall(); b = butler(loc=(-.56,.75,.12), rz=12); h, s, o = lampman((.10,2.5,.1)); y = you(loc=(.72,-1.2,.1), rz=170); y.finger(1); c = Cam(36)
    def u(t, T):
        b.idle(t,.4); b.a(1,0,6,12); b.a(-1,0,6,12); b.face(t,0,0,.02,(.6,0),yaw=12)
        y.idle(t,1.5); k = snap(t,[(0,0),(.3,1),(1.1,.8),(1.3,1.08),(1.5,.85),(1.68,1.1)]); y.a(1, 42*k, 74*k, 4); y.a(-1, 20, 30, 70); y.face(t, tk(T,(21.3,23.3)), 20, yaw=-22)
        h.a(1, 10, 70, 90, inn=0); h.a(-1, 10, 70, 90); h.face(t,0,-15,.03,(snap(t,[(0,-.8),(1.0,.8)]),0),blink=False); c.at((lerp(t,.0,.1,0,2), lerp(t,-4.9,-3.7,0,2.1), 1.65), (.08,1.5,1.4), roll=-2)
    return u
@shot(23.38, 24.74)
def s16():
    reset('#6b3038', .5); hall(); box((.9,.8,.5),'#4a6ea8',None,(-1.35,4.2,.35)); box((.9,.2,.9),'#4a6ea8',None,(-1.35,4.6,.6)); box((.5,.5,.6),'#6e4a30',None,(1.15,4.3,.35)); cyl(.1,.3,'#8fd0f5',None,(1.15,4.3,.8)); ico(.2,'#3f9a5c',None,(1.15,4.3,1.05),jit=.15)
    h, s, o = lampman((0,3.5,.1)); pl = point((0,3.1,2.05), 0, '#ffe08a', .2); m = o.data.materials[0].node_tree.nodes['Principled BSDF']; area((-1.5,.4,2.9),(0,3.5,1.2),60,1); c = Cam(42)
    def u(t, T):
        on = (.83 < t) and not (.9 < t < .96); m.inputs['Emission Strength'].default_value = 2.2 if on else .15; pl.data.energy = 60 if on else 0
        h.a(1, 10, 72, 92); h.a(-1, 10, 72, 92); h.face(t, 0, -18, .03, (snap(t,[(0,0),(.25,-.9),(.6,.9),(.95,0)]), 0), blink=False, eye=1.12); s.rotation_euler = (0, R(snap(t,[(0,0),(.83,9)])), 0)
        c.at((.1, lerp(t,-.35,.6,0,1.3), 1.45), (0,3.5,lerp(t,1.32,1.5,0,1.3)), roll=4)
    return u
def court():
    reset('#c9b394', .5); wd = '#8a5634'; dk = '#6e4227'
    box((9,.2,5), '#d8c9a8', None, (0,3.2,2.5)); box((12,14,.1), '#9c6b42', None, (0,0,-.05))
    for i in range(7): box((.9,.1,1.6), dk, None, (-3.1+i*1.03,3.05,.8)); 
    for s in (-1,1): box((.2,14,5), '#cdbd9b', None, (3.3*s,0,2.5)); cyl(.2,4.5,'#f4efe2',None,(2.1*s,2.9,2.2)); 
    box((2.5,.9,1.45), wd, None, (0,1.9,.72)); box((2.7,1.05,.12), dk, None, (0,1.9,1.48))
    for X in (-.8,0,.8): box((.65,.05,.9), dk, None, (X,1.43,.72))
    cyl(.55,.1,'#f3b62b',None,(0,3.05,3.55),(90,0,0),n=12,**GOLD); text('$20', .36, '#7a4b00', None, (0,2.98,3.55)); area((1.5,-3,4.4),(0,1.5,1.3),230,1.5); area((-.6,-2.6,2.6),(0,2.2,2.1),45,1)
    j = judge(loc=(0,2.45,.72)); return j
def desk(x): box((1.15,.5,.9), '#8a5634', None, (x,-.9,.45)); box((1.25,.6,.07), '#6e4227', None, (x,-.9,.93))
@shot(24.74, 26.25)
def s17():
    j = court(); desk(-.85); desk(.85); y = you(loc=(-.82,-1.5,0), rz=165); y.finger(-1); h = homie(loc=(.82,-1.5,0), rz=195); c = Cam(34)
    def u(t, T):
        j.idle(t,.4); j.a(1,50,10,50); j.a(-1,50,10,50); j.face(t,0,14); y.idle(t,1.5); h.idle(t+1)
        y.a(-1, 12, snap(t,[(0,8),(.35,92),(.7,82),(.9,96)]), 4); y.a(1,0,20,40); y.face(t,.0,20,yaw=-45); h.a(1,-15,20,40); h.a(-1,snap(t,[(0,0),(.7,150)]),-20,20); h.face(t,yaw=25)
        c.at((lerp(t,-.9,.1,0,1.5), -6.0+.5*t, 2.2), (0,.6,1.35), roll=2)
    return u
def gavel(j):
    g = empty(j.hand[1], (0,-.03,-.06)); cyl(.025,.42,'#6e4227',g,(0,-.14,0),(90,0,0)); cyl(.075,.2,'#8a5634',g,(0,-.34,0),n=8); return g
@shot(26.25, 27.72)
def s18():
    j = court(); gavel(j); c = Cam(50, 3)
    def u(t, T):
        j.idle(t,.4); j.a(1,34,30,52); j.a(-1,50,10,55); j.face(t,tk(T,(27.1,27.8)),12,.0,(0,-.3),nod=6); c.at((-.3,-1.0+.25*t,1.75), (0,2.45,2.15), roll=-3)
    return u
@shot(27.72, 29.14)
def s19():
    j = court(); desk(0); y = you(loc=(0,-1.6,0), rz=0); j.root.location.z = -9; c = Cam(48, 2.5)
    for X, col in ((-1.3,'#d85a8a'),(-.6,'#e9b84a'),(.7,'#4a6ea8'),(1.4,'#5fae8a')):
        q = Char(shirt=col, skin=random.Random(X).choice(['#e8b48f','#8a5a3c','#c98d63']), hair='#2b1b14', style='short', loc=(X,.8,-.25)); q.face(0,0,-5)
    area((-1,-5,3),(0,-1.5,1.4),120,1.2)
    def u(t, T):
        y.idle(t); y.a(1,snap(t,[(0,10),(.45,78)]),12,snap(t,[(0,30),(.45,70)]),hand=-10); y.a(-1,30,14,85); y.face(t,tk(T,(28.2,29.1)),-8,.02,nod=-3); c.at((.2,-4.2+.3*t,1.68), (0,-1.6,1.52), roll=3)
    return u
@shot(29.14, 31.98)
def s20():
    j = court(); gavel(j); blk = cyl(.14,.06,'#6e4227',None,(.5,1.55,1.57)); c = Cam(50, 3)
    def u(t, T):
        k = snap(t,[(0,0),(.5,1)],.3); j.tor.rotation_euler = (R(26*k),0,0); j.root.location.y = 2.45-.42*k; sl = (t%.01)
        up = snap(t,[(0,40),(2.15,72),(2.42,22)],.09); j.a(1,up,46,34); j.a(-1,62,14,60); m = tk(T,(30.55,32))
        j.face(t,m,snap(t,[(0,12),(1.45,26)]),0,(0,-.2),eye=1+.1*snap(t,[(0,0),(1.85,1)]),nod=-14*k); p = lerp(t,0,1,1.3,2.2); sh = .03*math.sin(t*90)*max(0,1-(t-2.42)*5) if t > 2.42 else 0
        c.at((.1,-.9+.75*p,1.85+sh), (0,1.75,2.13-.08*k), roll=-4*p)
    return u
@shot(31.98, 34.74)
def s21():
    reset('#a9cfe8', .7); house_front(); s = sun((48,8,28), 3); a = you(loc=(0,-.9,0)); b = you_old(loc=(0,-.9,0)); c = Cam(46); mid = []
    cn = empty(b.hand[-1], (0,-.02,-.04)); cyl(.022,.86,'#6e4227',cn,(0,0,-.32)); box((.05,.2,.05),'#6e4227',cn,(0,-.05,.1)); wg = s.data
    web = text('DAY 1', .22, '#ffffff', None, (0,-.95,2.28))
    vals = [(0,'DAY 1'),(.3,'YEAR 3'),(.5,'YEAR 11'),(.7,'YEAR 24'),(.9,'YEAR 38'),(1.1,'YEAR 52'),(1.3,'YEAR 60')]
    bgw = bpy.context.scene.world.node_tree.nodes['Background']
    def u(t, T):
        old = t > 1.0; web.data.body = [v for k, v in vals if t >= k][-1]
        for ch, on in ((a, not old), (b, old)): ch.root.scale = (1,1,1) if on else (.001,)*3; ch.root.location.z = 0 if on else -8
        ph = t*16 if t < 1.35 else 0; n = .5+.5*math.cos(ph); wg.energy = .3+2.7*n; bgw.inputs[1].default_value = .15+.55*n; s.rotation_euler = (R(48), R(8+60*math.sin(ph)), R(28))
        a.idle(t); a.a(1,0,8,14); a.a(-1,0,8,14); a.face(t,0,-8)
        tr = math.sin(t*38)*1.2; b.tor.rotation_euler = (R(20),R(tr),0); b.a(-1,38,6,34); b.a(1,10,10,30+tr*3); b.face(t,0,-14,.01,eye=.9,nod=-12,tilt=tr); cn.rotation_euler = (R(52),0,0)
        c.at((.0,lerp(t,-3.6,-4.6,1.0,1.6),1.5), (0,-.9,lerp(t,1.5,1.22,1.0,1.6)), roll=-2)
    return u
def funeral(portrait=True):
    reset('#93a4c9', .8); sun((50,10,-25), 2.7, '#dfe6ff'); box((40,40,.1),'#5d8a50',None,(0,0,-.05)); rn = random.Random(8)
    for i in range(14):
        X = rn.uniform(-6,6); Y = rn.uniform(4.5,11); box((.6,.18,.85), rn.choice(['#a9a9b2','#8f8f9a','#b9b6ae']), None, (X,Y,.4), (0,rn.uniform(-5,5),0), top=.8)
    for X, Y in ((-4,8),(3.6,9),(5.4,6),(-1,13)): cyl(.25,2.4,'#5b4030',None,(X,Y,1.2)); ico((1.3,1.3,1.6),'#3e6b46',None,(X,Y,3.2),sub=2,jit=.1)
    cf = empty(None,(0,1.2,0)); w = '#7a3f22'
    box((2.3,1.0,.3),'#d9d2c4',cf,(0,0,.15)); box((2.2,.06,.55),w,cf,(0,-.42,.6)); box((2.2,.06,.55),w,cf,(0,.42,.6))
    for s in (-1,1): box((.06,.9,.55),w,cf,(1.08*s,0,.6))
    box((2.1,.8,.06),'#f0e6f5',cf,(0,0,.38)); box((2.22,.05,.07),'#f3b62b',cf,(0,-.44,.84),**GOLD)
    lid = empty(cf,(0,.44,.88)); box((2.26,.94,.14),'#8a4a2a',lid,(0,-.44,.07),top=.9); box((1.5,.5,.04),'#a05a34',lid,(0,-.44,.15)); box((.5,.1,.02),'#f3b62b',lid,(0,-.44,.18),**GOLD); box((.1,.34,.02),'#f3b62b',lid,(0,-.44,.18),**GOLD)
    p = empty(None,(0,2.15,.62 if portrait else -9)); 
    for s in (-1,1): cyl(.03,1.4,'#6e4a30',p,(.25*s,.1,.7),(0,5*-s,0))
    box((.8,.06,.95),'#f3b62b',p,(0,0,1.3),**GOLD); box((.68,.08,.83),'#bfa8dd',p,(0,0,1.3)); ico((.19,.03,.22),'#8a5a3c',p,(0,-.06,1.28),sub=2); box((.5,.04,.12),'#f2c230',p,(0,-.08,1.48)); box((.34,.03,.24),'#f2c230',p,(0,-.06,1.58)); box((.34,.02,.08),'#15151b',p,(0,-.1,1.32)); text('GOT U FRIDAY',.075,'#3a2260',p,(0,-.08,.94))
    for i in range(16): ico(rn.uniform(.07,.11), rn.choice(['#f2f2f2','#e86a8a','#f2c230','#c98fe0']), None, (rn.uniform(-1.3,1.3),.55+rn.uniform(-.15,.1),.1+rn.random()*.16), jit=.1, seed=i)
    return cf, lid
@shot(34.74, 36.0)
def s22():
    funeral(); y = you_old(loc=(-1.1,-.3,0), rz=160); c = Cam(33)
    for X, col in ((-1.75,'#22222a'),(1.05,'#22222a'),(1.6,'#2c2c38')): q = Char(shirt=col,pants=col,sleeve='long',hair='#aaaab0',style='short',loc=(X,-.7,0),rz=180-X*8); q.face(0,nod=14)
    def u(t, T):
        y.tor.rotation_euler = (R(14),0,0); y.a(1,60,-20,70); y.a(-1,60,-20,70); y.face(t,nod=10); c.at((lerp(t,.5,-.2,0,1.2),-5.6+.6*t,2.5), (0,1,1.15), roll=-2)
    return u
@shot(36.0, 38.44)
def s23():
    funeral(); q = lawyer(loc=(.1,-.3,0)); c = Cam(46, 3.5); pp = empty(q.tor,(0,-.42,.42),(-25,0,0)); box((.34,.01,.44),'#fbf7ea',pp); text('THE WILL',.06,'#333',pp,(0,.01,.14),(90,0,180)); text('THE WILL',.055,'#333',pp,(0,-.012,.15))
    def u(t, T):
        q.idle(t,.6); q.a(1,42,0,70,inn=-14); q.a(-1,42,0,70,inn=-14); q.face(t,tk(T,(37.3,38.5)),-4,.0,(0,-.8 if t<1.2 else 0),nod=snap(t,[(0,10),(1.3,0)])); c.at((-.15,-3.5+.25*t,1.62), (.05,-.3,1.42), roll=2)
    return u
@shot(38.44, 40.24)
def s24():
    funeral(); y = you_old(loc=(0,-.5,0)); c = Cam(54, 2.5); ts = [ico((.022,.02,.035),'#6fc3ff',y.head,(.1*s,-.25,-.02),emit=.3) for s in (-1,1)]
    def u(t, T):
        y.tor.rotation_euler = (R(10),0,0); k = snap(t,[(0,0),(.75,1)],.25); y.a(1,40*k+10,-16*k,110*k,inn=-25*k); y.a(-1,40*k+10,-16*k,110*k,inn=-25*k)
        y.face(t,.25*k,-26,.03*k,(0,.3),eye=1+.25*k,blink=t<.5,nod=-8); [setattr(o,'scale',(snap(t,[(0,.001),(.9,1)]),)*3) for o in ts]; c.at((.1,lerp(t,-2.95,-2.35,0,1.8),1.66), (0,-.55,1.55), roll=-3)
    return u
@shot(40.24, 41.3)
def s25():
    funeral(); y = you_old(loc=(0,-.5,0)); c = Cam(60); ts = [(ico((.035,.03,.055),'#6fc3ff',None,emit=.35),s,i/7) for s in (-1,1) for i in range(7)]
    def u(t, T):
        y.tor.rotation_euler = (R(8),R(3*math.sin(t*30)),0); y.a(1,10,10,20); y.a(-1,10,10,20); y.face(t,.75+.2*math.sin(t*30),-30,.03,blink=False,eye=.9,nod=-10)
        bpy.context.view_layer.update(); hm = y.head.matrix_world
        for o, s, p in ts: q = (t*1.7+p)%1; o.location = hm @ Vector((s*(.1+.10*q),-.25-.12*q,.0+.16*q-.9*q*q)); o.scale = (1.3-.4*q,)*3
        c.at((.0,-2.6,1.6), (0,-.55,1.55), roll=4)
    return u
def envelope():
    e = empty(None,(0,-.8,1.1)); box((.92,.03,.56),'#f3e7cb',e); mesh([(-.46,-.02,.28),(.46,-.02,.28),(0,-.025,-.06)],[(0,1,2)],'#e0d0aa',e); fl = empty(e,(0,-.02,.28)); mesh([(-.46,0,0),(.46,0,0),(0,0,-.36)],[(0,1,2)],'#d9c79d',fl); cyl(.055,.02,'#c22f35',fl,(0,-.01,-.31),(90,0,0)); return e, fl
@shot(41.3, 43.0)
def s26():
    funeral(); e, fl = envelope(); text('$20',.13,'#8a7a52',e,(0,-.035,-.16)); c = Cam(46, 5)
    hs = []
    for s in (-1,1): g = empty(e,(.50*s,-.04,-.16),(0,-18*s,0)); box((.17,.11,.2),'#e2b596',g,top=.9); [box((.14,.045,.042),'#e2b596',g,(-.09*s,-.05,-.07+.048*i)) for i in range(4)]; box((.2,.2,.6),'#7c6a58',g,(.16*s,.1,-.32),(0,-24*s,0))
    b1 = bill('$10',e,(-.2,.01,0),(0,-9,0),1.25); b2 = bill('$5',e,(.2,.02,0),(0,9,0),1.25); nt = empty(e,(0,-.06,.06),(0,-5,0))
    def u(t, T):
        fl.rotation_euler = (R(snap(t,[(0,0),(.55,-165)],.25)),0,0); k = snap(t,[(0,0),(1.12,1)],.16); b1.location = (-.23,.07-.2*k,.6*k); b2.location = (.23,.08-.23*k,.6*k); [setattr(b,'scale',(1.25 if t > .7 else .001,)*3) for b in (b1,b2)]
        c.at((.05,lerp(t,-3.3,-3.0,0,1.6),1.45), (0,-.8,lerp(t,1.12,1.36,.9,1.3)), roll=-3)
    return u
@shot(43.0, 43.46)
def s27():
    funeral(); y = you_old(loc=(0,-.5,0)); c = Cam(74)
    def u(t, T):
        y.tor.rotation_euler = (R(8),0,0); y.face(t,0,22,-.015,eye=.95,blink=False,nod=-8); c.at((.0,-2.4+.5*t,1.62), (0,-.55,1.58))
    return u
def homie_old(**k):
    h = homie(skin='#8a6048', **k); h.beard('#dcdce0', True); return h
@shot(43.46, 45.80)
def s28():
    cf, lid = funeral(); h = homie_old(loc=(.55,1.2,.43), rz=0); y = you_old(loc=(-.95,-.35,0), rz=150); c = Cam(38); h.shades(); rig = h.root
    pf = [(ico(.1,'#d8d2c8',None,jit=.1,seed=i),i) for i in range(14)]; rn = random.Random(3); dv = [(rn.uniform(-1.1,1.1),rn.uniform(.3,1)) for _ in pf]
    def u(t, T):
        k = snap(t,[(0,0),(.28,18),(.42,8),(.6,112)],.2); lid.rotation_euler = (R(-k),0,0); up = snap(t,[(0,0),(1.3,1)],.22)
        rig.location = (.0,1.2,-.42); rig.rotation_euler = (0,0,0); h.hip.location = (0,.0,.86-.55*(1-up)); h.tor.rotation_euler = (R(-88*(1-up)),0,0)
        for d in (-1,1): h.l(d,88,0); h.a(d,20+40*up,20,20+30*up)
        for d in (-1,1): h.leg[d].scale = (.001,)*3
        h.face(t,0,0,.03,blink=False); y.tor.rotation_euler = (R(10-22*snap(t,[(0,0),(.6,1)])),0,0); j = snap(t,[(0,0),(.6,1)]); y.a(1,150*j,-24,20); y.a(-1,150*j,-24,20); y.face(t,j,-25,.03,yaw=-25)
        for (o,i),(vx,vz) in zip(pf,dv): q = max(0,t-.6); o.location = (vx*(1+1.2*q),.55-.6*q,.9+vz*q*1.2); o.scale = (max(.001,(1-q*1.4))*(q>0)*1.5+.001,)*3
        sh = .03*math.sin(t*80)*max(0,1-(t-.6)*4) if t>.6 else 0; c.at((.15,-4.3+lerp(t,0,1.5,.9,2.1),1.9+sh), (.1,1,lerp(t,.95,1.25,.9,1.8)), roll=3)
    return u
@shot(45.80, 47.75)
def s29():
    cf, lid = funeral(False); lid.rotation_euler = (R(-112),0,0); h = homie_old(loc=(0,1.2,-.42)); g = h.shades(); c = Cam(52, 3)
    def u(t, T):
        for d in (-1,1): h.leg[d].scale = (.001,)*3
        h.idle(t,2); h.face(t,tk(T,(45.8,47.1)),0,.03,blink=False,tilt=snap(t,[(0,0),(.5,-7),(.95,6)])); g.location.z = .045-snap(t,[(0,0),(1.25,.075)])
        h.a(1,snap(t,[(0,55),(.45,72),(.85,92)]),18,snap(t,[(0,60),(.45,40)]),hand=-20); h.a(-1,snap(t,[(0,55),(.45,72),(.85,92)]),18,snap(t,[(0,60),(.45,40)]),hand=-20)
        c.at((lerp(t,.15,-.05,0,1.9),-1.35+lerp(t,0,.5,0,1.9),1.5), (0,1.2,1.1), roll=-3)
    return u

def setup(w, spp):
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; r.resolution_x = w; r.resolution_y = w*16//9; r.use_persistent_data = True
    cy = s.cycles; cy.samples = spp; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = os.environ.get('DQ','FAST'); cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 1; cy.use_adaptive_sampling = False; cy.seed = 3
    s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = float(os.environ.get('EXP', 0)); r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 4))
if __name__ == '__main__':
    mode, out, w, spp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); names = sys.argv[5:] or sorted(SH)
    os.makedirs(out, exist_ok=True)
    for n in names:
        a, b, f = SH[n]; fs = [i for i in range(math.ceil(a*FPS-1e-6), math.ceil(b*FPS-1e-6))]
        if mode == 'still': fs = [fs[int(len(fs)*k)] for k in (.15, .8)]
        t0 = time.time(); u = f(); setup(w, spp)
        for i in fs:
            p = f'{out}/{i:05d}.jpg' if mode != 'still' else f'{out}/{n}_{i:05d}.jpg'
            if mode != 'still' and os.path.exists(p): continue
            u(i/FPS-a, i/FPS); bpy.context.scene.render.filepath = p; bpy.ops.render.render(write_still=True)
        print('##', n, len(fs), round(time.time()-t0, 1), flush=True)
