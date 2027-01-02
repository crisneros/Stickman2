import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#e2483d'

# ---------- sets and props
def lounge(months=0, day=None):
    reset('#b9c2d8', .5); room('#5f7fb5', '#9c6b45', back=2.4, base='#e9e2d2')
    for x, s, cc in ((-.92,'LIVE\nLAUGH\nOWE','#f2c230'),): box((.8,.05,.9), '#3a2f2a', None, (x,2.33,2.2)); box((.7,.06,.8), cc, None, (x,2.32,2.2)); text(s, .17, '#3a2f2a', None, (x,2.27,2.39-.01), (90,0,0)) if False else [text(w, .17, '#3a2f2a', None, (x,2.27,2.42-.21*i)) for i,w in enumerate(s.split())]
    box((2.3,.25,1.05), '#c9503f', None, (0,.62,.72), top=.97); box((2.2,.8,.42), '#d8604d', None, (0,.2,.30)); [box((.28,.95,.72), '#b8432f', None, (1.2*s,.2,.40), top=.95) for s in (-1,1)]
    cal = empty(None, (.92,2.32,2.2)); box((.72,.03,.8), '#ffffff', cal); box((.72,.04,.2), RED, cal, (0,0,.33)); text('DAY', .13, '#fff', cal, (0,-.03,.33))
    nums = {d: text(str(d), .38, '#22262e', cal, (0,-.03,-.06)) for d in range(1,9)} if day is None else None
    if day: text(day, .2 if len(day)>3 else .38, '#22262e', cal, (0,-.03,-.06))
    area((1.5,-3.0,3.0), (0,0,1.1), 130, 1.4); area((-1.6,-1,3.0), (0,.5,1), 50, 1, '#ffe0b8'); return nums
def seat(y): sit(y); y.root.location = (0,-.02,-.33)
def holdphone(y): y.a(1, 42, -8, 88, inn=-10); y.a(-1, 24, 10, 62)
def app(title='FREE STUFF+', col='#7b3fb5'): e = phoneui('#f6f4fa'); box((1.26,.02,.38), col, e, (0,-.065,1.06)); text(title, .125, '#ffffff', e, (0,-.08,1.06)); return e
def thumb(e): th = empty(e, (.5,-.34,-1.3)); box((.21,.16,.85), '#e8b48f', th, (0,0,0), (0,-16,0), top=.8); box((.13,.02,.16), '#f6d0b4', th, (-.115,-.085,.31), (0,-16,0)); return th
def cbtn(par, loc, sc=1): q = empty(par, loc); q.scale = (sc,)*3; box((.72,.12,.26), '#a82a22', q, (0,.02,-.02)); box((.72,.12,.26), RED, q); text('CANCEL', .13, '#ffffff', q, (0,-.07,0)); return q
class Button:
    """a cancel button with eyes and legs, feet at z=0, faces -Y"""
    def __init__(s, loc=(0,0,0), rz=0, sc=1):
        s.root = empty(None, loc, (0,0,rz)); s.root.scale = (sc,)*3; s.b = empty(s.root, (0,0,.62)); cbtn(s.b, (0,0,0), 1.15); s.leg, s.arm, s.eye = {}, {}, {}
        for d in (-1,1):
            s.leg[d] = empty(s.b, (.18*d,0,-.12)); box((.05,.05,.4), '#22262e', s.leg[d], pivot=(0,0,-1)); box((.12,.22,.07), '#ffffff', s.leg[d], (0,-.05,-.42))
            s.arm[d] = empty(s.b, (.42*d,0,0)); box((.045,.045,.34), '#22262e', s.arm[d], pivot=(0,0,-1)); ico(.06, '#ffffff', s.arm[d], (0,0,-.36))
            e = s.eye[d] = empty(s.b, (.12*d,-.05,.21)); cyl(.085,.07,'#f4f4f2',e,rot=(90,0,0))
            cyl(.04,.08,'#101014',e,(0,-.005,0),rot=(90,0,0))
    def run(s, t, sp=26):
        p = math.sin(t*sp)
        for d in (-1,1): s.leg[d].rotation_euler = (R(-55*p*d),0,0); s.arm[d].rotation_euler = (R(60*p*d),R(-30*d),0)
        s.b.location.z = .62+.07*abs(p); s.b.rotation_euler = (R(8),R(6*p),0)
def confetti(n, seed=1, w=1.4): rn = random.Random(seed); return [(box((.05,.012,.07), rn.choice(['#f2c230','#e2483d','#2f7fd8','#6cbf4b','#e86ab0']), None, emit=.2), rn.uniform(-w,w), rn.uniform(-.9,.9), rn.random(), rn.uniform(4,11)) for _ in range(n)]
def fall(P, t, top=3.1, sp=.55):
    for o, x, y, p, w in P: q = (t*sp+p)%1; o.location = (x+.12*math.sin(q*w), y, top*(1-q)); o.rotation_euler = (q*w*2, q*w, p*6)
def goat(loc, rz):
    e = empty(None, loc, (0,0,rz)); W = '#efeae0'; b = empty(e, (0,0,.62)); box((.36,.85,.42), W, b, top=.9); h = empty(b, (0,-.50,.34)); box((.14,.2,.4), W, b, (0,-.40,.22), (28,0,0)); ico((.15,.17,.17), W, h, sub=2, jit=.03); box((.16,.26,.16), '#e0d6c6', h, (0,-.18,-.05), (12,0,0), top=.9); box((.06,.05,.2), '#cfc4b2', h, (0,-.20,-.20), top=1.5); j = box((.12,.03,.05), '#6e1420', h, (0,-.315,-.09))
    for d in (-1,1):
        cyl(.045,.26,'#7a6a58',h,(.08*d,.05,.24),(-28,14*d,0),n=6,r2=.012); box((.16,.05,.06),W,h,(.20*d,.02,.06),(0,24*d,0)); k = empty(h,(.095*d,-.13,.06),(0,0,20*d)); cyl(.055,.05,'#f4f4f2',k,rot=(90,0,0)); box((.07,.012,.02),'#101014',k,(0,-.028,0)); box((.11,.03,.025),'#7a6a58',k,(0,-.03,.07),(0,-16*d,0))
    L = []
    for x in (-.12,.12):
        for y in (-.32,.32): l = empty(b,(x,y,-.18)); box((.09,.1,.42),W,l,pivot=(0,0,-1)); box((.1,.11,.07),'#3a322c',l,(0,0,-.41)); L.append(l)
    return e, b, h, j, L
def mic(y): box((.06,.06,.2), '#22222a', y.hand[1], (0,-.06,-.06)) 
def suit(c): box((.15,.02,.42), '#ffffff', c.tor, (0,-.137,.38), top=1.4); box((.06,.03,.34), RED, c.tor, (0,-.15,.36), top=.7)
def office():
    reset('#5b4a78', .5); room('#4a3568', '#3a2c4c', back=3.0, base='#d9a441'); box((3.0,.05,1.9), '#a9dcf5', None, (0,2.93,1.9), emit=.7)
    for i, (x, h) in enumerate(((-1.0,.7),(-.45,1.05),(.3,.55),(.95,.9))): mesh([(-.55,0,0),(.55,0,0),(0,0,h)], [(0,1,2)], '#8fb0c4', None, (x,2.89-.012*i,.96), emit=.25); mesh([(-.165,0,h*.7),(.165,0,h*.7),(0,0,h)], [(0,1,2)], '#ffffff', None, (x,2.884-.012*i,.96), emit=.3)
    for s in (-1,1): box((.1,.12,2.1), '#d9a441', None, (1.52*s,2.9,1.9), **GOLD)
    box((3.1,.12,.1), '#d9a441', None, (0,2.9,2.88), **GOLD); box((3.1,.12,.1), '#d9a441', None, (0,2.9,.94), **GOLD)
    area((1.4,-3.0,3.0), (0,0,1.2), 120, 1.3); area((-1.8,-1,3.0), (0,.6,1.2), 55, 1, '#d9b8ff')
def desk(): box((1.9,.75,.82), '#6e3f26', None, (0,-.55,.41)); box((2.05,.88,.07), '#8a5232', None, (0,-.55,.85)); box((.62,.1,.16), '#d9a441', None, (-.18,-.90,.97), (-14,0,0), **GOLD); text('BIG BOSS', .1, '#3a2410', None, (-.18,-.96,.97), (76,0,0))
def throne(par=None, loc=(0,.45,0)): e = empty(par, loc); box((1.05,.16,1.75), '#22222a', e, (0,.22,1.05), top=.86); box((.95,.1,1.6), '#a33a45', e, (0,.12,1.05), top=.86); box((.9,.7,.16), '#a33a45', e, (0,-.1,.52)); cyl(.08,.45,'#888',e,(0,0,.24)); return e
def boss(**k): h = homie(shirt='#23232b', pants='#23232b', shoes='#111116', **k); suit(h); return h

# ---------- shots
@shot(0, 1.50)
def s01():
    lounge(day='1'); y = you(); seat(y); ph = phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); point((0,-.7,1.1), 5, '#d9b8ff', .1); c = Cam(40); g = empty(None,(.0,-.1,1.98),(0,-5,0)); box((.66,.03,.34),'#7b3fb5',g); text('FREE!',.19,'#ffe14a',g,(0,-.025,0)); cf = confetti(26, 2)
    def u(t, T):
        y.idle(t); holdphone(y); y.face(t, .55*snap(t,[(0,.4),(.7,1)]), 0, .05, (.1,-.6), eye=1.1); k = 1+.10*math.sin(t*12); g.scale = (k,)*3; fall(cf, t+.3); c.at((lerp(t,.25,.0,0,1.5), lerp(t,-3.5,-2.9,0,1.5), 1.5), (-.06,0,1.22), roll=2)
    return u
@shot(1.50, 3.16)
def s02():
    e = app(); text('FREE TRIAL', .17, '#22262e', e, (0,-.08,.68)); d = empty(e,(0,-.1,.36)); text('7 DAYS', .29, '#7b3fb5', d); m = empty(e,(0,-.14,-.04),(0,-6,0)); box((1.0,.03,.44),'#ffe14a',m); text('FREE*', .32, RED, m, (0,-.03,0)); text('*lol', .075, '#9a94a6', e, (0,-.08,-.88)); th = thumb(e); c = Cam(40)
    def u(t, T):
        d.scale = (pop(t,.18),)*3; m.scale = (snap(t,[(0,2.8),(1.16,1)],.1) if t>1.10 else .001,)*3; th.location.y = -.34+.1*(abs(t-1.3)<.08); sh = .04*math.sin(t*90)*max(0,1-(t-1.2)*6)*(t>1.2); c.at((lerp(t,-.25,.05,0,1.6)+sh, lerp(t,-4.3,-3.5,0,1.6), .1), (0,0,.05), roll=lerp(t,-5,-1,0,1.6))
    return u
@shot(3.16, 4.78)
def s03():
    lounge(day='1'); y = you(); seat(y); c = Cam(60, 3)
    def u(t, T):
        y.idle(t,2); w = math.sin(t*9); y.a(1, 66, 14, 74, hand=18*w); y.a(-1, 24, 10, 62); y.face(t, tk(T,(3.7,4.78)), 0, .05, (0,0), tilt=5*math.sin(t*4)); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.6)) for d in (-1,1)]; c.at((.06,-2.5+.15*t,1.45), (0,0,1.34), roll=-3)
    return u
@shot(4.78, 6.70)
def s04():
    N = lounge(); y = you(); seat(y); c = Cam(36); rn = random.Random(5); J = []
    for i in range(16): J.append((box((.26,.26,.06),'#e9d3a8',None,(rn.uniform(-1.0,1.0),rn.uniform(-.75,-.35),.03),(0,0,rn.uniform(0,90))) if i%2 else cyl(.055,.16,rn.choice([RED,'#2f7fd8','#6cbf4b']),None,(rn.uniform(-1.1,1.1),rn.uniform(-.8,-.35),.08),n=8), .12+.09*i))
    Z = [text('Z',.2,'#ffffff',None,emit=.5) for _ in range(3)]
    def u(t, T):
        n = min(7, 2+int(t/.27)); [setattr(o,'hide_render',k!=n) for k,o in N.items()]; [setattr(o,'scale',(pop(t,k),)*3) for o,k in J]; y.tor.rotation_euler = (R(-14),0,0); y.a(1,18,34,20); y.a(-1,18,34,20); y.face(t,.35+.35*math.sin(t*7),0,.0,blink=False,tilt=14,nod=-12); [setattr(y.eye[d],'scale',(1,1,.1)) for d in (-1,1)]
        for i,o in enumerate(Z): q = (t*.8+i/3)%1; o.location = (.28+.25*q,-.2,1.55+.7*q); o.scale = (.4+q,)*3; o.rotation_euler = (R(90),R(15*math.sin(q*9)),0)
        c.at((.3,-3.9+.25*t,1.7), (.15,.4,1.25), roll=3)
    return u
@shot(6.70, 9.0)
def s05():
    e = app(); d = empty(e,(0,-.1,.58)); text('DAY 8', .30, '#22262e', d); m = empty(e,(0,-.14,.08)); text('-$90', .46, RED, m); text('REASON:', .11, '#8a8496', e, (0,-.08,-.24)); b = empty(e,(0,-.1,-.80),(0,-5,0)); box((1.04,.03,.26),'#22262e',b); text('BECAUSE', .15, '#ffffff', b, (0,-.03,0)); th = thumb(e); th.location.z = -1.7; c = Cam(40)
    def u(t, T):
        d.scale = (snap(t,[(0,2.6),(.06,1)],.1),)*3; m.scale = (snap(t,[(0,3),(1.34,1)],.1) if t>1.28 else .001,)*3; b.scale = (pop(t,1.85),)*3; sh = .05*math.sin(t*95)*max(0,1-(t-1.38)*5)*(t>1.38); c.at((.2+sh,lerp(t,-4.1,-3.4,0,2.3),.15), (0,0,.1+sh), roll=lerp(t,4,-3,0,2.3))
    return u
@shot(9.0, 10.32)
def s06():
    lounge(day='8'); y = you(); seat(y); c = Cam(50, 4); Q = [text('?', .3, '#ffe14a', None, (x,-.1,z), (90,r,0), emit=.4) for x,z,r in ((-.50,1.62,-18),(.50,1.74,16),(-.38,2.02,8),(.33,2.05,-12))]
    def u(t, T): y.idle(t,2); k = snap(t,[(0,0),(.25,1)]); y.a(1,30+14*k,12+20*k,60+20*k); y.a(-1,30+14*k,12+20*k,60+20*k); y.face(t,0,-24,.05,(.5*math.sin(t*7),.3),eye=1.15,tilt=8*k); [setattr(q,'scale',(pop(t,.2+.2*i),)*3) for i,q in enumerate(Q)]; c.at((.0,-2.9+.2*t,1.5), (0,0,1.42), roll=-4)
    return u
def cancelui(): e = app('SETTINGS','#22262e'); text('ARE YOU LEAVING US?', .088, '#22262e', e, (0,-.08,.70)); th = thumb(e); q = cbtn(e,(0,-.14,.1)); return e, th, q
@shot(10.32, 12.42)
def s07():
    e, th, q = cancelui(); c = Cam(42)
    def u(t, T):
        x, z = snap(t,[(0,(0,.1)),(.95,(-.18,-.52)),(1.45,(.22,.38))],.12); q.location = (x,-.14,z); k = snap(t,[(0,0),(.55,1),(1.0,.4),(1.35,.9)],.12); th.location = (.5-.24*k,-.40+.12*(abs(t-.85)<.06),-1.3+.72*k); q.rotation_euler = (0,R(14*math.sin(t*30)*(t>.95)),0); c.at((lerp(t,.25,0,0,2), lerp(t,-4.1,-3.4,0,2),.1), (0,0,.05), roll=-3)
    return u
@shot(12.42, 13.24)
def s08():
    e, th, q = cancelui(); c = Cam(50)
    def u(t, T):
        K = [(0,(.22,.38)),(.08,(-.2,.45)),(.24,(.2,-.1)),(.40,(-.2,-.45)),(.56,(.2,.3)),(.70,(0,0))]; x, z = snap(t,K,.08); q.location = (x,-.14,z); a, b = snap(t-.07,K,.08); th.location = (a+.28,-.42+.10*(math.sin(t*38)>0),b-.60); c.at((.05*math.sin(t*50),-3.9,.1), (0,0,.03), roll=6*math.sin(t*14))
    return u
@shot(13.24, 14.44)
def s09():
    reset('#8fa3c8',.6); box((8,8,.1),'#c98a52',None,(0,0,-.05)); box((12,.1,6),'#5f7fb5',None,(0,3,2)); box((1.3,2.3,.08),'#17171d',None,(0,.2,.04),(0,0,6)); box((1.18,2.1,.03),'#f6f4fa',None,(0,.2,.085),(0,0,6),emit=.3); area((1.4,-2.6,3),(0,0,.7),90,1.2); b = Button((0,.1,.1)); c = Cam(44, 5)
    def u(t, T):
        k = snap(t,[(0,0),(.52,1)],.2); [setattr(b.leg[d],'scale',(1,1,max(.02,k))) for d in (-1,1)]; [setattr(b.arm[d],'scale',(1,1,max(.02,k))) for d in (-1,1)]; b.b.location.z = .16+.46*k+.03*abs(math.sin(t*14))*k; [setattr(b.arm[d],'rotation_euler',(0,R(-d*(40+20*math.sin(t*16))),0)) for d in (-1,1)]; b.b.rotation_euler = (0,R(7*math.sin(t*14)*k),0)
        [setattr(b.eye[d],'scale',(1,1,max(.05,snap(t,[(0,0),(.25,1)])))) for d in (-1,1)]; c.at((.15,-3.0+.3*t,1.0), (0,0,.42), roll=-4)
    return u
def street():
    reset('#a9dcf5',.75); sun((48,12,30),2.6); box((60,5,.1),'#5a5f6b',None,(0,0,-.05)); box((60,1.6,.16),'#cfc8ba',None,(0,3.0,-.02)); [box((1.1,.14,.02),'#f4e9b0',None,(-24+2.4*i,-.9,.01)) for i in range(20)]; C = ['#e88f6a','#7fb7a4','#c98ad0','#f0c76a','#7fa0d8']
    for i in range(14): h = 3.6+(i*7%5)*.5; x = -17+2.7*i; box((2.5,2,h),C[i%5],None,(x,5,h/2)); [box((.5,.06,.6),'#e6f6ff',None,(x+u,3.97,1.5+1.1*v)) for u in (-.6,.6) for v in range(2)]; box((.6,.06,1.1),'#6b4a36',None,(x,3.97,.6))
@shot(14.44, 16.28)
def s10():
    street(); b = Button((0,0,0),-90,1.35); y = you(rz=-90); c = Cam(32)
    def u(t, T):
        X = -6+4.6*t; b.root.location = (X-.95-.15*math.sin(t*5),-.2,0) if False else (X+.74+.15*math.sin(t*5),-.25,.12*abs(math.sin(t*13))); b.root.rotation_euler = (0,0,R(62)); b.run(t); y.root.location = (X-.75,.1,0); y.root.rotation_euler = (0,0,R(66)); y.walk(t,17,52); y.a(1,80+12*math.sin(t*15),0,20); y.a(-1,80-12*math.sin(t*15),0,20); y.tor.rotation_euler = (R(14),0,0); y.face(t,.8*abs(math.sin(t*9))+.1,24,0,(.3,-.3),yaw=-10); c.at((X+.35,-4.6,1.15), (X+.08,0,1.0), roll=-4+2*math.sin(t*9))
    return u
@shot(16.28, 18.24)
def s11():
    lounge(day='9'); y = you(); seat(y); ph = phone(y.hand[1],(-.03,-.06,-.06),(0,0,90),1.3); c = Cam(44, 5); sg = empty(None,(-.02,-.1,1.98),(0,-4,0)); box((.58,.03,.34),'#22262e',sg); text('ON HOLD',.105,'#7cf0a0',sg,(0,-.025,.07),emit=.6); text('YOU ARE #4,912',.055,'#ffffff',sg,(0,-.025,-.07)); nt = [text('J',.15,'#ffe14a',None,emit=.4) for _ in range(3)]
    def u(t, T):
        y.idle(t); y.a(1,38,16,148,inn=-26); y.a(-1,26,8,60,hand=10*math.sin(t*12)); y.face(t,0,-4,.0,(-.3,.4),tilt=-5,eye=1); sg.scale = (pop(t,1.05),)*3
        for i,o in enumerate(nt): q = (t*.7+i/3)%1; o.location = (.33+.06*math.sin(q*9)+.03*i,-.3,1.35+.5*q); o.scale = (min(1,4*q*(1-q)*1.3),)*3 if t>1.05 else (.001,)*3
        c.at((.1,-3.1+.2*t,1.5), (-.04,0,1.36), roll=3)
    return u
@shot(18.24, 19.52)
def s12():
    lounge(day='190'); y = you(); seat(y); phone(y.hand[1],(-.03,-.06,-.06),(0,0,90),1.3); c = Cam(40, 6); rn = random.Random(8)
    def web(o, d, r):
        for a in range(5): q = R(a*22.5); box((r,.006,.008),'#eef2f6',None,(o[0]+d*r/2*math.cos(q),o[1],o[2]-r/2*math.sin(q)),(0,math.degrees(q)*(1 if d>0 else -1)+(180 if d<0 else 0),0))
        for k in (.35,.62,.88):
            for a in range(4): q = R(a*22.5+11); box((r*k*.4,.006,.007),'#eef2f6',None,(o[0]+d*r*k*math.cos(q),o[1],o[2]-r*k*math.sin(q)),(0,(math.degrees(q)+90)*(1 if d>0 else -1),0))
    web((-1.28,-.25,2.05),1,.72); web((1.28,-.25,2.05),-1,.62); cyl(.16,.28,'#c96a3c',None,(-.78,-.45,.62),n=8,r2=.2); box((.5,.4,.48),'#7d4a2a',None,(-.78,-.45,.24)); V = []
    for i in range(46):
        q = i/45; x, yy, z = (-.78+.10*math.sin(i), -.45, .80+2.0*q) if q<.55 else (-.78+2.6*(q-.55)*1.3, .40, 1.34+.10*math.sin(i*1.3))
        V.append((box((.15,.02,.09),rn.choice(['#3f9a5c','#57b36a','#2f7d48']),None,(x+rn.uniform(-.09,.09),yy+rn.uniform(-.06,.06),z),(rn.uniform(-30,30),rn.uniform(-70,70),rn.uniform(-40,40)),top=.4), .02+.016*i))
    sp = empty(y.head,(.10,-.28,.30)); ico(.05,'#22222a',sp); [box((.14,.008,.008),'#22222a',sp,(.05*d,0,.02*j),(0,25*d+20*j,0)) for d in (-1,1) for j in (-1,0,1)]; dust = [ico((.06,.05,.02),'#cfc9bf',y.tor,(.27*d,-.02,.63)) for d in (-1,1)]; ico((.22,.2,.05),'#cfc9bf',y.head,(0,.02,.30))
    def u(t, T): y.a(1,38,16,148,inn=-26); y.a(-1,26,8,60); y.face(t,0,0,0,(0,0)); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.55)) for d in (-1,1)]; [setattr(o,'scale',(pop(t,k),)*3) for o,k in V]; sp.location.z = lerp(t,.55,.30,0,1.0); c.at((-.1,-3.3+.25*t,1.45), (-.05,0,1.25), roll=-3)
    return u
def agent():
    reset('#2f3a46',.5); room('#4c6470','#39424a',back=2.2,base='#26323a'); box((1.7,.05,.5),'#f3ead2',None,(0,2.12,2.45)); text('CANCEL DEPT.',.17,'#a33a45',None,(0,2.08,2.53)); text('(GOOD LUCK)',.09,'#4c6470',None,(0,2.08,2.33)); box((2.2,.8,.08),'#8d979c',None,(0,-.5,.80)); box((2.1,.7,.76),'#6a757b',None,(0,-.5,.38)); area((1.2,-2.8,2.8),(0,0,1.2),100,1.2); area((-1.2,0,3),(0,.5,1.2),40,.8,'#a8ffd0')
    for s in (-1,1): box((.62,.5,.9),'#cbbfae',None,(1.35*s,1.2,.45)); [box((.5,.02,.24),'#e9e0d2',None,(1.35*s,.94,.2+.28*j)) for j in range(3)]
    a = Char(skin='#f0c8a8',shirt='#e8ecf2',pants='#39424a',hair='#6e5136',style='short',sleeve='long'); box((.06,.03,.36),'#2f7fd8',a.tor,(0,-.15,.36),top=.7); a.stache('#6e5136'); sit(a); a.root.location.z = -.28
    for d in (-1,1): cyl(.085,.05,'#22222a',a.head,(.265*d,.0,.0),(0,90,0),n=8)
    box((.56,.04,.035),'#22222a',a.head,(0,.02,.33)); [box((.03,.04,.34),'#22222a',a.head,(.275*d,.02,.17)) for d in (-1,1)]; box((.02,.26,.02),'#22222a',a.head,(.22,-.16,-.11),(0,0,-22)); ico(.03,'#22222a',a.head,(.15,-.27,-.13)); return a
@shot(19.52, 20.56)
def s13():
    a = agent(); hs = empty(None,(.45,-.62,.90)); box((.34,.24,.1),'#a33a45',hs); box((.4,.1,.07),'#a33a45',hs,(0,0,.10)); c = Cam(42, 5)
    def u(t, T): a.idle(t); k = snap(t,[(0,0),(.55,1)]); hs.rotation_euler = (0,R(9*math.sin(t*60)*(1-k)),0); hs.location.z = .9+.05*abs(math.sin(t*40))*(1-k); a.a(1,40+20*k,2,50-10*k); a.a(-1,34,6,110,inn=-30); a.face(t,0,0,0,(.5*(1-k),-.5*(1-k))); [setattr(a.eye[d],'scale',(1,1,a.eye[d].scale.z*.5)) for d in (-1,1)]; c.at((-.2,-3.2+.2*t,1.55), (.05,0,1.28), roll=4)
    return u
@shot(20.56, 22.86)
def s14():
    a = agent(); c = Cam(60, 4); cup = empty(None,(-.34,-.60,.84)); cyl(.07,.15,'#ffffff',cup,(0,0,.075),n=8)
    def u(t, T): a.idle(t,1.5); k = snap(t,[(0,0),(1.15,1)]); a.a(-1,50+16*k,2+10*k,70,hand=-10); a.a(1,36,2,60); a.face(t,tk(T,(21.0,22.86)),0,.02,(0,0),tilt=5*k,nod=-3); [setattr(a.eye[d],'scale',(1,1,a.eye[d].scale.z*.5)) for d in (-1,1)]; c.at((.1,lerp(t,-2.9,-2.5,0,2.3)+.35*(1-k),1.5), (0,0,1.38), roll=-3)
    return u
@shot(22.86, 24.34)
def s15():
    reset('#86cbf0',.9); sun((40,15,20),2.6); P = empty(None,(0,0,0)); W = '#f2f4f6'; cyl(.42,2.4,W,P,rot=(0,90,0),n=8); cyl(.42,.6,W,P,(-1.5,0,0),(0,-90,0),n=8,r2=.14); cyl(.42,.45,'#e2483d',P,(1.42,0,0),(0,90,0),n=8,r2=.24); box((.75,3.6,.07),'#e2483d',P,(.15,0,.05)); box((.5,.07,.7),'#e2483d',P,(-1.55,0,.5),(0,-16,0),top=.6); box((.4,1.3,.05),'#e2483d',P,(-1.6,0,.12)); [box((.18,.02,.18),'#3b5a78',P,(-.7+.34*i,-.40,.14)) for i in range(5)]; pr = empty(P,(1.72,0,0)); box((.04,.12,1.2),'#3a2f2a',pr)
    y = you(loc=(.1,.0,0)); y.root.parent = P; y.root.location = (.08,-.95,-.50); y.root.rotation_euler = (0,0,R(40)); sit(y); rn = random.Random(3); K = [(rn.uniform(-6,6),rn.uniform(2,6),rn.uniform(-2.0,2.4)) for _ in range(9)]; G = []
    for x,yy,z in K: g = empty(None,(x,yy,z)); [ico(.4,'#ffffff',g,(.4*j,0,.12*(j==1)),jit=.12,seed=j,emit=.25) for j in range(3)]; G.append((g,x))
    c = Cam(33)
    def u(t, T):
        P.rotation_euler = (R(4*math.sin(t*6)),R(-7+3*math.sin(t*5)),0); P.location.z = .12*math.sin(t*6); pr.rotation_euler = (t*50,0,0); y.a(1,66+10*math.sin(t*30),24,30); y.a(-1,66-10*math.sin(t*30),24,30); y.face(t,.9,-20,.05,eye=1.25,blink=False,tilt=5*math.sin(t*26)); [setattr(g.location,'x',(x-6*t+6)%12-6) for g,x in G]; c.at((.45,-5.2+.4*t,.5), (.18,0,.25), roll=-5)
    return u
def peak(par, r, h, col='#8b93a5', snow=True, seed=1, loc=(0,0,0)):
    e = empty(par, loc); cyl(r,h,col,e,(0,0,h/2),n=7,r2=r*.12)
    if snow: cyl(r*.42,h*.37,'#ffffff',e,(0,0,h*.835),(0,0,9),n=7,r2=r*.13)
    return e
@shot(24.34, 25.96)
def s16():
    reset('#9fc6ea',.85); sun((50,10,35),2.4); box((80,80,.1),'#7fa06a',None,(0,10,-.05)); peak(None,3.4,7.2,loc=(0,6,0)); peak(None,3.2,4.6,'#7a8398',loc=(-4.4,9,0)); peak(None,3.4,5.2,'#7a8398',loc=(4.6,10,0)); hq = empty(None,(0,6,7.1)); box((1.5,1.1,1.3),'#4a3568',hq,(0,0,.65)); box((1.7,1.3,.14),'#d9a441',hq,(0,0,1.36),**GOLD); [box((.22,.04,.26),'#ffe9a8',hq,(-.5+.33*i,-.57,.85),emit=1.2) for i in range(4)]; box((.34,.04,.5),'#22222a',hq,(0,-.57,.27)); sg = empty(hq,(0,-.3,1.85)); box((1.9,.1,.6),'#7b3fb5',sg); text('FREE STUFF+',.24,'#ffe14a',sg,(0,-.07,0),emit=.4)
    y = you(loc=(-.1,-1.9,0),rz=180); cl = [empty(None,(-3+2.4*i,4.0-.4*(i%2),4.1+.5*(i%3))) for i in range(4)]; [ico((.5,.35,.3),'#ffffff',g,(.45*j,0,.1*(j==1)),jit=.12,seed=j,emit=.2) for g in cl for j in range(3)]; c = Cam(28)
    def u(t, T):
        y.idle(t); y.a(1,8,8,10); y.a(-1,8,8,10); y.face(t,0,0,0,nod=-26*snap(t,[(0,0),(.3,1)])); [setattr(g.location,'x',-3+2.4*i+.3*t) for i,g in enumerate(cl)]; z = lerp(t,1.5,5.1,.1,1.2); c.at((.5,-6.2,1.5), (0,4,z*.86), roll=-4)
    return u
@shot(25.96, 27.0)
def s17():
    reset('#9fc6ea',.8); sun((50,-20,20),2.5); w = empty(None,(0,.6,0),(-10,0,0)); rn = random.Random(4); box((9,.6,12),'#8b93a5',w,(0,.1,3)); [box((rn.uniform(.5,1.3),.3,rn.uniform(.3,.8)),rn.choice(['#9aa2b4','#7a8398','#aab2c2']),w,(rn.uniform(-2.4,2.4),-.28,-1+.42*i),(rn.uniform(-12,12),rn.uniform(-15,15),0),top=.8) for i in range(20)]; y = you(rz=180); c = Cam(36); sn = confetti(0); S = [(ico(.03,'#ffffff',None,emit=.5),rn.uniform(-2,2),rn.random()) for _ in range(30)]; sg = empty(None,(.85,.12,2.35),(0,8,0)); box((.66,.04,.36),'#f3ead2',sg); text('TURN BACK',.095,'#a33a45',sg,(0,-.03,.05)); text('(NO REFUNDS)',.06,'#22262e',sg,(0,-.03,-.09))
    def u(t, T):
        p = math.sin(t*13); y.root.location = (-.15,-.12,.35+.55*t); [y.a(d,150+22*p*d,-4,20+16*p*d) for d in (-1,1)]; [y.l(d,48+30*p*d,62+20*p*d,16) for d in (-1,1)]; y.tor.rotation_euler = (R(6),R(5*p),0); y.face(t,0,0,yaw=24*p); 
        for o,x,q0 in S: q = (t*1.1+q0)%1; o.location = (x-1.2*q,-.8,3.6-3.6*q)
        c.at((.5,-4.3,1.2+.4*t), (.05,0,1.5+.4*t), roll=-9)
    return u
@shot(27.0, 27.92)
def s18():
    reset('#9fc6ea',.85); sun((45,15,20),2.5); box((20,20,.1),'#eef4fa',None,(0,0,-.05)); peak(None,3,4,'#8b93a5',loc=(-3,8,-1)); peak(None,3,5,'#7a8398',loc=(2.6,9,-1)); g, gb, gh, gj, gl = goat((.72,0,0),-62); y = you(loc=(-.62,.05,0),rz=52); c = Cam(36); st = empty(None,(.06,-.45,1.15)); [box((.10,.03,.75),'#ffe14a',st,(0,.01*i,0),(0,45*i,0),emit=.8) for i in range(4)]
    def u(t, T):
        k = math.sin(t*19); hit = max(0,k); y.a(1,86*hit+40,-12,100-95*hit); y.a(-1,86*(1-hit)+30,-12,95); y.l(1,18,14); y.l(-1,-18,10); y.root.location.x = -.66+.12*hit; y.face(t,.5+.4*hit,26,0,(.3,-.4),nod=10); g.location.x = .78-.16*max(0,-k); gb.rotation_euler = (R(-16*max(0,-k)),0,0); gh.rotation_euler = (R(26*max(0,-k)),R(8*k),0); gj.scale = (1,1,1+1.5*abs(k)); [setattr(l,'rotation_euler',(R(18*k*(-1)**i),0,0)) for i,l in enumerate(gl)]; s = .55*abs(k)**4; st.scale = (max(.001,s),)*3; st.rotation_euler = (0,t*6,0); sh = .02*math.sin(t*80); c.at((.0+sh,-3.7+.3*t,1.25+sh), (.02,0,.95), roll=5*math.sin(t*9))
    return u
@shot(27.92, 29.04)
def s19():
    reset('#5b4a78',.5); W = '#4a3568'; box((12,12,.1),'#3a2c4c',None,(0,0,-.05)); [box((4,.25,4),W,None,(2.85*s,1,2)) for s in (-1,1)]; box((1.69,.24,1.5),W,None,(0,1,3.15)); box((12,.1,8),'#cfe6fa',None,(0,5,3),emit=1.0); text('NO CANCELLING',.2,'#f3c75a',None,(0,.85,2.85),emit=.3); area((1,-3,3),(0,0,1.2),110,1.5); D = [empty(None,(.85*s,1,0)) for s in (-1,1)]; [box((.84,.1,2.35),'#6e3f26',d,(-.42*s,0,1.18)) for d,s in zip(D,(-1,1))]; y = you(loc=(0,1.5,0)); rn = random.Random(2); dust = [(ico(.10,'#cfc4d8',None,jit=.2,seed=i),rn.uniform(-1.2,1.2),rn.uniform(0,1.4)) for i in range(14)]; ho = empty(y.root)
    c = Cam(34)
    def u(t, T):
        q = max(0,t-.36); [setattr(d,'rotation_euler',(0,0,R(s*snap(q,[(0,0),(.001,118)],.16)))) if q>0 else setattr(d,'rotation_euler',(0,0,0)) for d,s in zip(D,(1,-1))]; k = snap(t,[(0,1),(.62,0)],.18); y.root.location.y = 1.5-1.1*lerp(t,0,1,.5,1.1); y.l(1,82*k,12*k); y.l(-1,-6*k,6*k); y.a(1,30,30,70); y.a(-1,30,30,70); y.face(t,.7*k,28,0); y.tor.rotation_euler = (R(-12*k),0,0)
        for o,x,z in dust: a = min(1,q*1.5); o.location = (x*(.4+a),.6-1.2*a,.2+z*a); o.scale = (1.5*math.sin(math.pi*a)+.001,)*3
        sh = .05*math.sin(t*90)*max(0,1-q*5)*(q>0); c.at((.2+sh,-3.9,1.1), (0,.5,1.35+sh), roll=-5)
    return u
@shot(29.04, 30.44)
def s20():
    office(); th = throne(); desk(); top = homie(shirt='#23232b',pants='#23232b'); sit(top); top.root.parent = th; top.root.location = (0,-.05,-.22); c = Cam(40, 5); sm = [ico(.05,'#d8d0e4',None,jit=.2,seed=i) for i in range(6)]
    def u(t, T):
        r = lerp(t,180,62,.55,1.4); th.rotation_euler = (0,0,R(r)); top.a(1,30,6,60); top.a(-1,30,6,60); top.face(t,0)
        for i,o in enumerate(sm): q = (t*.5+i/6)%1; o.location = (.25+.1*math.sin(q*8),.3,1.95+.7*q); o.scale = (.4+1.2*q,)*3 if q<.9 else (.001,)*3
        c.at((lerp(t,-.3,.1,0,1.4),-3.5+.35*t,1.6), (0,.2,1.47), roll=3)
    return u
@shot(30.44, 31.62)
def s21():
    office(); th = throne(); desk(); h = boss(loc=(0,.25,0)); sit(h); h.root.location.z = -.20; g = h.shades(); c = Cam(54, 4); sp = sparkles([(-.45,-.3,1.85),(.5,-.3,1.55)])
    def u(t, T):
        h.idle(t); k = snap(t,[(0,0),(.35,1)]); h.a(1,40+18*k,12+16*k,70-30*k,hand=-20*k); h.a(-1,40+18*k,12+16*k,70-30*k,hand=-20*k); g.location.z = .045-.08*snap(t,[(0,0),(.55,1)]); h.face(t,.35*(t>.3),-6,.04*k,(0,0),tilt=6*k); [setattr(o,'scale',(max(.001,abs(math.sin(t*6+i*1.5))),)*3) for i,o in enumerate(sp)]; c.at((.05,lerp(t,-3.4,-2.5,0,.3),1.5), (0,0,1.34), roll=-3)
    return u
@shot(31.62, 33.28)
def s22():
    office(); y = you(loc=(0,0,0)); c = Cam(56, 4); sl = confetti(0)
    def u(t, T):
        k = snap(t,[(0,0),(.35,.6),(.9,1)]); s = math.sin(t*24)*k; y.idle(t,2); y.a(1,62+14*s,18,64); y.a(-1,62-14*s,18,64); y.face(t,tk(T,(31.9,33.28))*1.05,28,0,(0,0),eye=1+.2*k,tilt=3*s,blink=False); c.at((.05*math.sin(t*33)*k*.5,lerp(t,-3.0,-2.3,0,1.3),1.62), (0,0,1.56), roll=4)
    return u
@shot(33.28, 34.70)
def s23():
    office(); throne(); h = boss(loc=(0,.25,0)); sit(h); h.root.location.z = -.20; h.shades(); desk(); c = Cam(66, 4)
    def u(t, T): h.idle(t); h.a(1,48,16,62); h.a(-1,48,16,62); h.face(t,tk(T,(33.8,34.7)),0,.03*snap(t,[(0,0),(.5,1)]),(0,0),tilt=snap(t,[(0,-4),(.55,6)]),nod=-3); c.at((-.06,-2.6+.12*t,1.5), (0,0,1.38), roll=-2)
    return u
@shot(34.70, 35.94)
def s24():
    reset('#5b4a78',.6); box((8,6,.2),'#8a5232',None,(0,0,-.1)); box((10,.1,6),'#4a3568',None,(0,2.5,1)); area((1,-2.5,2.8),(0,0,.2),75,1.1); box((1.0,1.0,.16),'#d8d2c4',None,(0,0,.08)); cyl(.38,.1,'#3a3a42',None,(0,0,.19),n=14); b = cyl(.32,.18,'#e2483d',None,(0,0,.30),n=14,r2=.28,emit=.15); tg = empty(None,(0,-.53,.09)); box((.82,.02,.13),'#22262e',tg); text('CANCEL (THIS WHOLE TIME)',.05,'#ffffff',tg,(0,-.015,0)); c = Cam(38, 6)
    h = empty(None,(0,.1,1),(-24,8,0)); sk = '#8a5a3c'; box((.26,.24,1.3),'#23232b',h,(0,0,.98)); box((.22,.2,.08),'#f5f5f5',h,(0,0,.33)); box((.20,.13,.26),sk,h,(0,0,.18),top=.85)
    for i in range(4): box((.045,.06,(.15,.18,.17,.13)[i]),sk,h,(-.078+.052*i,-.01,.03-.01*(i in(1,2))))
    box((.06,.09,.17),sk,h,(.125,-.03,.17),(0,-20,0))
    def u(t, T):
        k = snap(t,[(0,0),(.56,1),(.95,.3)],.12); b.location.z = .30-.08*(.60<t<1.0); h.location = (.02,-.02,1.25-.83*k); sh = .03*math.sin(t*90)*max(0,1-(t-.64)*5)*(t>.64); c.at((.25+sh,-2.5+.2*t,1.25), (0,0,.47+sh), roll=-4)
    return u
@shot(35.94, 37.34)
def s25():
    office(); y = you(); cf = confetti(70, 5); c = Cam(38); sg = empty(None,(0,.9,2.62),(0,-4,0)); box((1.3,.04,.46),'#ffe14a',sg); text('FREE!',.34,'#1f8a5b',sg,(0,-.03,0))
    def u(t, T): k = snap(t,[(0,0),(.55,1)]); y.a(1,60+95*k,-16*k,40-20*k+10*math.sin(t*18)); y.a(-1,60+95*k,-16*k,40-20*k-10*math.sin(t*18)); y.hip.location.z = .86+.10*abs(math.sin(t*11))*k; y.face(t,.3+.6*k,-6,.05,eye=1.1); fall(cf, t, 3.2, .6); sg.scale = (pop(t,.72),)*3; c.at((.1,-3.9+.35*t,1.35), (0,0,1.5), roll=3)
    return u
@shot(37.34, 38.42)
def s26():
    office(); y = you(); c = Cam(74, 4); D = [(ico((.030,.022,.045),'#7cc8ff',None,emit=.3),d,i/5) for d in (-1,1) for i in range(5)]
    def u(t, T):
        y.a(1,40,-8,110,inn=-30); y.a(-1,40,-8,110,inn=-30); y.face(t,.55+.3*math.sin(t*20),-32,.03,(0,.2),blink=False,tilt=4*math.sin(t*16)); [setattr(y.eye[d],'scale',(1,1,.62+.08*math.sin(t*30))) for d in (-1,1)]
        for o,d,p in D: q = (t*1.7+p)%1; o.location = (d*(.12+.10*q),-.26-.03*q,1.70-.62*q*q); o.scale = (.7+.6*q,)*3
        c.at((0,-2.5+.2*t,1.68), (0,0,1.62), roll=-3)
    return u
@shot(38.42, 40.06)
def s27():
    office(); y = you(); ph = phone(y.hand[1],(.02,-.05,-.08),(70,0,0),1.35); pl = point((.15,-.75,1.4),0,'#d9b8ff',.1); c = Cam(50, 4); R1 = [box((.035,.02,.16),'#ffe14a',None,emit=1) for _ in range(5)]
    def u(t, T):
        k = snap(t,[(0,0),(.90,1)]); y.a(1,42,-8,88,inn=-10); y.a(-1,14,8,20); y.hand[1].rotation_euler.y = R(10*math.sin(t*70)*(.88<t<1.25)); y.face(t,0,-10*k,.05*k,(.35,-.8*k),nod=12*k,eye=1+.15*k); pl.data.energy = 9*k
        for i,o in enumerate(R1): a = R(-60+30*i); r = .24+.07*math.sin(t*20); o.location = (.26+r*math.sin(a),-.62,1.36+r*math.cos(a)) if .9<t<1.45 else (0,0,-3); o.rotation_euler = (0,a,0)
        c.at((.1,-2.9+.2*t,1.62), (.04,0,1.5), roll=3)
    return u
def final(): 
    e = app(); k = empty(e,(0,-.1,.63)); text('THANKS FOR', .155, '#22262e', k, (0,0,.10)); text('CANCELLING!', .155, '#1f8a5b', k, (0,0,-.10)); return e, k
@shot(40.06, 41.66)
def s28():
    e, k = final(); s = empty(e,(0,-.1,.06)); cyl(.27,.03,'#ffe14a',s,rot=(90,0,0),n=12); [cyl(.035,.04,'#22262e',s,(.09*d,-.01,.06),rot=(90,0,0)) for d in (-1,1)]; [box((.05,.04,.035),'#22262e',s,(.055*i,-.01,-.13+.018*i*i),(0,-18*i,0)) for i in (-2,-1,0,1,2)]; c = Cam(40)
    def u(t, T): k.scale = (snap(t,[(0,.001),(.5,1)],.12),)*3; s.scale = (pop(t,.95),)*3; s.rotation_euler = (0,R(8*math.sin(t*9)),0); c.at((lerp(t,-.2,.05,0,1.6),lerp(t,-4.1,-3.5,0,1.6),.2), (0,0,.15), roll=3)
    return u
@shot(41.66, 43.30)
def s29():
    e, k = final(); L = []
    for i,(w,z,sz,cc) in enumerate((('YOUR FREE TRIAL',.24,.115,'#22262e'),('OF CANCELLING',.07,.115,'#22262e'))): q = empty(e,(0,-.1,z)); text(w,sz,cc,q); L.append(q)
    m = empty(e,(0,-.16,-.80),(0,-5,0)); box((1.12,.03,.40),RED,m); text('ENDS IN 7 DAYS',.125,'#ffffff',m,(0,-.03,0)); c = Cam(42)
    def u(t, T): [setattr(q,'scale',(pop(t,(.05,.75)[i]),)*3) for i,q in enumerate(L)]; m.scale = (snap(t,[(0,2.6),(1.38,1)],.1) if t>1.32 else .001,)*3; sh = .05*math.sin(t*95)*max(0,1-(t-1.4)*6)*(t>1.4); c.at((.15+sh,lerp(t,-3.9,-3.2,0,1.6),.1), (0,0,.02+sh), roll=lerp(t,-3,3,0,1.6))
    return u
@shot(43.30, 45.0)
def s30():
    office(); y = you(loc=(0,-.1,0)); ph = phone(y.hand[1],(.02,-.05,-.08),(70,0,0),1.3); h = boss(loc=(-.70,.65,0),rz=14); h.shades(); g, gb, gh, gj, gl = goat((.78,.55,.55),-14); box((.7,1.2,.55),'#6e3f26',None,(.78,.6,.27)); point((.1,-.8,1.4),6,'#d9b8ff',.1); c = Cam(42, 5)
    def u(t, T):
        y.idle(t,.4); y.a(1,42,-8,88,inn=-10); y.a(-1,8,6,10); k = snap(t,[(0,0),(.55,1)]); y.face(t,0,0,0,(.3*(1-k),-.8*(1-k)),nod=10*(1-k)); y.eye[1].scale = (1,1,(1-.4*abs(math.sin(t*28))*(t>.9))); h.idle(t); q = snap(t,[(0,0),(.62,1)],.2); h.root.location.x = -1.5+.84*q; h.a(1,62,20,30,hand=-20); h.a(-1,30,20,60); h.face(t,.5*max(0,math.sin(t*16))*(t<1.2),0,.04,tilt=8); gj.scale = (1,1,1+1.4*max(0,math.sin(t*15))*(t>.8)); gh.rotation_euler = (0,R(8*math.sin(t*5)),0); c.at((lerp(t,.1,0,0,1.7),lerp(t,-3.4,-2.9,0,1.7),1.55), (0,0,1.40), roll=2)
    return u
main()
