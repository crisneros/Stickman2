"""Small shared props for the Shorts: from kit import * (after studio)"""
from studio import *
RED='#e2483d'; INK='#22262e'; PAPER='#fbf8ef'; YEL='#ffe14a'; GRN='#1f9a55'; PUR='#7b3fb5'; BLU='#2f7fd8'; MET='#aab3bf'; WOOD='#8a5634'
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
def sign(par, loc, w, h, bg, *lines, rot=(0,0,0), emit=0):
    """board with text lines (txt, size, colour, dz)"""
    q = empty(par, loc, rot); box((w,.03,h), bg, q, emit=emit); [text(s, z, c, q, (0,-.024,dz)) for s, z, c, dz in lines]; return q
def paw(par, skin='#e8b48f', sleeve='#2f9a55', loc=(0,0,0), rot=(0,0,0), flip=1):
    """hand for inserts: palm at origin, arm going down towards the camera"""
    h = empty(par, loc, rot); box((.13,.07,.15), skin, h); [box((.028,.05,.12), skin, h, (-.048+.032*i,-.01,.12), top=.9) for i in range(4)]; box((.045,.05,.11), skin, h, (.085*flip,-.03,.01), (0,28*flip,0)); box((.17,.14,.7), sleeve, h, (0,.0,-.42)); return h
def hit(par, n=7, c=YEL, r=.30): e = empty(par); return e, [box((.20,.02,.05), c, e, (r*math.cos(2*math.pi*i/n),0,r*math.sin(2*math.pi*i/n)), (0,-360*i/n,0), emit=.7) for i in range(n)]
def rain(n, v='$100', seed=1, w=1.5, y=(-.8,1.2), sc=.8): rn = random.Random(seed); return [(bill(v,None,sc=sc), rn.uniform(-w,w), rn.uniform(*y), rn.random(), rn.uniform(3,7)) for _ in range(n)]
def drift(P, t, top=3.3, sp=.5):
    for o, x, y, p, w in P: q = (t*sp+p)%1; o.location = (x+.15*math.sin(q*w*2), y, top*(1-q)); o.rotation_euler = (q*w, .6*math.sin(q*w*2), p*6+q*2)
def drops(c, n=6): return [ico((.027,.027,.043), '#6fc0f0', c.head, emit=.15) for _ in range(n)]
def sweat(P, t):
    for i, o in enumerate(P): q = (t*1.6+i/len(P))%1; d = 1 if i%2 else -1; o.location = (d*(.20+.22*q),-.20,.14+.20*q-.55*q*q); o.scale = (min(1,5*q),)*3
def tears(P, t):
    for i, o in enumerate(P): d = 1 if i%2 else -1; q = (t*1.3+i/len(P))%1; o.location = (d*(.12+.07*q),-.25-.03*q,.0-.34*q); o.scale = (min(1,5*q),)*3
def note(c=INK): e = empty(None); ico((.055,.02,.042), c, e); box((.016,.016,.20), c, e, (.045,0,.10)); box((.075,.016,.03), c, e, (.078,0,.185), (0,24,0)); return e
def road(c='#5a5f6b'): box((40,12,.1), c, None, (0,-7.6,-.055))
def both(c, *a, **k): [c.a(d, *a, **k) for d in (-1,1)]
def squint(c, k=.65): [setattr(c.eye[d], 'scale', (1,1,c.eye[d].scale.z*k)) for d in (-1,1)]
def run(c, t, sp=15): c.walk(t, sp, 48); [c.a(d, -50*math.sin(t*sp)*d, 8, 80) for d in (-1,1)]; c.tor.rotation_euler = (R(12),0,0)
def puff(n=8, c='#ffffff'): return [ico(.13, c, None, jit=.12, seed=i) for i in range(n)]
def poof(P, t, at, t0=0, r=.7, d=.6):
    k = clamp((t-t0)/d)
    for i, o in enumerate(P): a = i*2.4; o.location = (at[0]+r*k**.5*math.cos(a), at[1]-.2, at[2]+r*k**.5*math.sin(a)); o.scale = ((1.8*(1-k)+.001) if t >= t0 else .001,)*3
def shopper(i, **k): S = [('#8a5a3c','#e9773a','#20140f','afro'),('#f0c8a8','#8fd0ff','#3a2f2a','bangs'),('#c98d63','#f2c230','#2b1b14','short'),('#eab896','#e86ab0','#e8d070','bangs'),('#6a4630','#6cbf4b','#16100c','short')][i%5]; return Char(skin=S[0], shirt=S[1], hair=S[2], style=S[3], pants=['#4a5068','#6b4a36','#3b4257'][i%3], sleeve='long' if i%2 else 'short', **k)
