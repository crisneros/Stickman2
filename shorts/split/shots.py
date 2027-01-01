import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
TZ = .78

def resto(back=3.0, pics=True, name='LE BROKE'):
    reset('#7a5a52', .5); room('#8e3540', '#6b4630', back=back, ceil='#5a2a30', base='#d9a441'); Y = back-.06
    box((9,.03,.9), '#6e2530', None, (0,Y,.6)); box((9,.05,.05), '#d9a441', None, (0,Y-.02,1.07), **GOLD)
    if pics:
        for x, s, l in ((-1.35,'#3b6b8a','FORKS: $5'),(1.35,'#4b7a52','CHAIRS: $25')):
            box((.95,.05,.62), '#d9a441', None, (x,Y-.02,2.2), **GOLD); box((.82,.06,.5), s, None, (x,Y-.03,2.2)); text(l, .125, '#fff4dd', None, (x,Y-.07,2.2))
        text(name, .26, '#f3c75a', None, (0,Y-.05,2.75))
    for x in (-2.3,0,2.3): cyl(.08,.18,'#ffe9b0',None,(x,Y-.12,1.75),n=6,r2=.13,emit=2.5); point((x,Y-.45,1.8), 9, '#ffc27a', .1)
    area((1.4,-3.0,3.0), (0,0,1.0), 130, 1.4); area((-1.8,-1.2,3.0), (0,.5,1), 50, 1, '#ffd0a0')
def table(loc=(0,0,0), r=.85):
    e = empty(None, loc); cyl(r+.02,.62,'#efe8dc',e,(0,0,TZ-.34),n=14,r2=r-.02); cyl(r,.05,'#fbf6ec',e,(0,0,TZ-.02),n=14); return e
def chair(loc, rz=0, col='#d9a441'):
    e = empty(None, loc, (0,0,rz)); box((.5,.48,.08), '#a33a45', e, (0,0,.50)); box((.5,.08,.75), '#a33a45', e, (0,.26,.92), top=.85)
    for x in (-.2,.2):
        for y in (-.2,.22): box((.05,.05,.48), col, e, (x,y,.24))
    return e
def seat(c): sit(c); c.root.location.z = c.base.z-.28
def plate(par, loc, r=.2): e = empty(par, loc); cyl(r*.7,.03,'#ffffff',e,(0,0,.015),n=12,r2=r); return e
def glass(par, loc, sc=1):
    e = empty(par, loc); e.scale = (sc,)*3; cyl(.06,.2,'#dff3fb',e,(0,0,.10),n=8,r2=.075); cyl(.066,.015,'#7cc8ff',e,(0,0,.202),n=8); return e
def lobster(par, loc, rz=0, sc=1, col='#d8402f'):
    """faces -Y"""
    e = empty(par, loc, (0,0,rz)); e.scale = (sc,)*3; E, C = [], []
    box((.20,.28,.13), col, e, (0,-.06,.08), top=.7)
    for i in range(4): box((.18-.022*i,.085,.11-.012*i), col, e, (0,.13+.085*i,.07), top=.7)
    for x in (-1,0,1): box((.07,.12,.03), col, e, (.06*x,.49,.05), (0,0,-28*x))
    for d in (-1,1):
        for i in range(3): box((.16,.025,.025), '#b8301f', e, (.15*d,-.1+.08*i,.05), (0,28*d,0))
        c = empty(e, (.13*d,-.18,.09)); C.append(c); box((.05,.18,.05), col, c, (.05*d,-.08,0), (0,0,28*d)); q = empty(c, (.10*d,-.18,.01)); ico((.075,.12,.05), col, q, (0,-.07,0), sub=1); ico((.03,.09,.04), col, q, (-.065*d,-.09,.0), sub=1)
        cyl(.012,.09,col,e,(.05*d,-.18,.17),n=5); k = empty(e, (.05*d,-.20,.23)); ico(.042,'#f4f4f2',k,sub=2); ico(.02,'#101014',k,(0,-.034,0)); E.append(k)
        box((.008,.26,.008), '#b8301f', e, (.05*d,-.30,.20), (-25,0,14*d))
    return e, E, C
def bib(c): box((.36,.02,.36), '#ffffff', c.tor, (0,-.155,.40), top=.6); box((.10,.012,.14), '#d8402f', c.tor, (0,-.17,.36), top=.5); [ico((.035,.01,.045), '#d8402f', c.tor, (.085*d,-.17,.46)) for d in (-1,1)]
def horsebib(h): box((.34,.02,.34), '#ffffff', h.bod, (0,-.80,.16), (-8,0,0), top=.55)
def puffs(n, seed=1): rn = random.Random(seed); return [(ico(.09,'#e9e0d2',None,jit=.15,seed=i), rn.uniform(-1,1), rn.uniform(.1,1), rn.random()) for i in range(n)]
def old_you(rich=True, **k):
    c = you(hair='#d8d8dc', skin='#e2b596', **({'shirt':'#f3c04a','pants':'#3a2f2a','hood':False,**k} if rich else k)); c.beard('#d8d8dc', True)
    if rich: box((.15,.02,.42), '#ffffff', c.tor, (0,-.137,.38), top=1.4); box((.14,.03,.06), '#22222a', c.tor, (0,-.155,.55))
    return c
def old_homie(**k): c = homie(**k); c.beard('#d8d8dc'); return c
HS = [(-.155,0),(.155,0)]

def trio(hl=True):
    resto(); table((0,-.35,0)); chair((-.78,.15,0), 0); chair((.78,.15,0), 0)
    y = you(loc=(-.66,.05,0), rz=12); h = homie(loc=(.66,.05,0), rz=-12); seat(y); seat(h); H = Horse(loc=(.0,1.45,0)); horsebib(H); return y, h, H
@shot(0, 1.60)
def s01():
    y, h, H = trio(); glass(None, (-.42,-.75,TZ)); p = plate(None, (.35,-.75,TZ), .26); lobster(p, (0,.02,.03), 20, .7); sh = h.shades(); bib(h); p2 = plate(None,(0,-.45,TZ),.24); [ico(.07,'#6cbf4b',p2,(.07*math.cos(i*2.1),.07*math.sin(i*2.1),.07),jit=.2,seed=i) for i in range(4)]; c = Cam(40)
    def u(t, T):
        y.idle(t); h.idle(t,2); y.a(1,40,0,50); y.a(-1,40,0,50); h.a(1,62,-6,55+14*math.sin(t*16)); h.a(-1,62,-6,55-14*math.sin(t*16)); y.face(t,0,-16,.02,(snap(t,[(0,.8),(.9,0)]),-.1),yaw=snap(t,[(0,22),(.9,0)])); h.face(t,.5+.5*math.sin(t*16),0,.01); H.face(t,.8*max(0,math.sin(t*18)),0,(0,-.2),neck=6)
        c.at((lerp(t,.25,-.05,0,1.6), lerp(t,-4.1,-3.4,0,1.6), 1.65), (0,0,1.22), roll=2)
    return u
@shot(1.60, 3.50)
def s02():
    resto(); table((0,0,0), 1.1); g = glass(None,(0,0,TZ),1); y = you(loc=(0,.95,0)); seat(y); sg = empty(None,(.20,-.06,TZ+.10)); box((.24,.02,.15),'#ffffff',sg); text('TAP',.09,'#2f7fd8',sg,(0,-.015,.01)); c = Cam(44, 3); dr = ico((.014,.014,.02),'#7cc8ff',None,emit=.3)
    def u(t, T):
        y.idle(t); y.a(1,36,10,50); y.a(-1,36,10,50); y.face(t,0,-10,0,(0,-.8),nod=16); sg.scale = (pop(t,1.15),)*3; sg.rotation_euler = (0,R(8*math.sin(t*12)*(t<1.8)),0); q = (t*1.3)%1; dr.location = (.02,-.0,TZ+.9-.7*q*q)
        c.at((.12,lerp(t,-2.1,-1.45,0,1.7),1.18), (.08,0,TZ+.20), roll=-4)
    return u
@shot(3.50, 4.82)
def s03():
    resto(); table((0,-.5,0)); h = homie(loc=(0,.25,0)); seat(h); h.shades(); bib(h); p = plate(None,(0,-.62,TZ),.34); L, E, C = lobster(p,(0,.05,.03),15,1.15); c = Cam(44, 4); rn = random.Random(2); fl = [(box((.04,.02,.03),'#d8402f'),rn.uniform(-1,1),rn.uniform(.5,1.4),rn.random()) for _ in range(16)]
    cl = [empty(h.hand[d],(0,-.03,-.10)) for d in (-1,1)]; [ico((.06,.05,.11),'#d8402f',q) for q in cl]
    def u(t, T):
        h.idle(t,3); s = math.sin(t*17); h.a(1,70+14*s,4,92+14*s,inn=-18); h.a(-1,70-14*s,4,92-14*s,inn=-18); h.face(t,.5+.5*s,10,0,tilt=4*s)
        for o,vx,vz,p0 in fl: q = (t*1.8+p0)%1; o.location = (vx*q*.6,-.1-.3*q,1.25+vz*q*.5-1.1*q*q); o.rotation_euler = (q*9,q*7,0)
        for k in C: k.rotation_euler = (0,0,R(10*math.sin(t*14)))
        c.at((.2,-2.9+.3*t,1.55), (0,0,1.18), roll=4)
    return u
@shot(4.82, 6.20)
def s04():
    resto(); table((0,0,0), 1.1); h = homie(loc=(.0,1.15,0)); seat(h); h.shades(); bib(h); p = plate(None,(0,-.15,TZ),.42); L, E, C = lobster(p,(0,.05,.03),0,1.35); c = Cam(46, 5); sg = empty(None,(-.31,.15,TZ+.46),(0,-6,8)); box((.36,.02,.15),'#ffffff',sg); text('BROTHER',.07,'#c8413a',sg,(0,-.015,.0))
    tr = [ico((.016,.014,.024),'#7cc8ff',None,emit=.3) for _ in (0,1)]
    def u(t, T):
        h.a(1,66,2,70); h.a(-1,66,2,70); h.face(t,snap(t,[(0,0),(.5,.5)]),14,0,nod=10); sg.scale = (pop(t,.7),)*3; L.rotation_euler = (0,0,R(3*math.sin(t*40))); g = 1+.35*snap(t,[(0,0),(.7,1)]); [setattr(e,'scale',(g,)*3) for e in E]; [setattr(k,'rotation_euler',(R(-20-10*math.sin(t*22+i)),0,0)) for i,k in enumerate(C)]
        for i,o in enumerate(tr): q = (t*1.7+i*.5)%1; o.location = ((-.07,.07)[i],-.44,TZ+.33-.28*q)
        c.at((.18,lerp(t,-2.6,-2.2,0,1.3),1.42), (0,-.1,1.0), roll=-4)
    return u
def saladbar(par=None, loc=(0,0,0)):
    e = empty(par, loc); box((1.9,.62,.72), '#3f7a4a', e, (0,0,.36)); box((2.0,.72,.06), '#e9e2d2', e, (0,0,.75)); text('SALAD BAR', .2, '#fff4dd', e, (0,-.33,.40)); rn = random.Random(3)
    for i, cc in enumerate(('#6cbf4b','#d8402f','#f2c230','#e9773a')):
        x = -.69+.46*i; cyl(.17,.10,'#ffffff',e,(x,0,.83),n=10,r2=.21); [ico(.065,cc,e,(x+rn.uniform(-.11,.11),rn.uniform(-.1,.1),.9),jit=.2,seed=j) for j in range(7)]
    for x in (-.92,.92): box((.04,.04,.62), '#d9a441', e, (x,.25,1.08))
    box((1.95,.55,.03), '#cfeaf5', e, (0,.12,1.4), (-14,0,0)); return e
@shot(6.20, 7.95)
def s05():
    resto(); saladbar(None,(0,-.3,0)); H = Horse(loc=(.1,1.15,0)); horsebib(H); c = Cam(38); rn = random.Random(4); lf = [(ico((.05,.02,.04),rn.choice(['#6cbf4b','#8fd06a','#d8402f']),None,jit=.2,seed=i),rn.uniform(-1,1),rn.uniform(.6,1.6),rn.random()) for i in range(22)]
    def u(t, T):
        e = snap(t,[(0,0),(.75,1)]); H.face(t,.9*max(0,math.sin(t*20))*e,0,(0,-.5*(1-e)),neck=4+24*e,nod=12*e,tilt=6*math.sin(t*10)*e)
        for o,vx,vz,p in lf: q = (t*1.5+p)%1; o.location = (.1+vx*q*.8,-.35-.4*q,1.2+vz*q*.6-1.3*q*q) if t>.8 else (0,0,-3); o.rotation_euler = (q*9,q*7,0)
        c.at((lerp(t,-.5,.2,0,1.7),-3.7+.25*t,1.65), (0,0,1.15), roll=-3)
    return u
@shot(7.95, 9.92)
def s06():
    resto(); H = Horse(loc=(0,0,0),rz=-62); b = saladbar(H.bod,(0,.15,.28)); b.rotation_euler = (0,0,R(90)); w = butler(loc=(1.35,1.2,0),rz=-30); c = Cam(32)
    def u(t, T):
        k = snap(t,[(0,0),(.95,1)]); H.root.location.x = lerp(t,1.1,-.25,0,1.9); H.walk(t,9); H.face(t,.6*max(0,math.sin(t*15)),8*k,(.5,0),yaw=18); b.rotation_euler = (0,R(5*math.sin(t*9)),R(90)); w.idle(t); w.a(1,snap(t,[(0,10),(.6,150)]),-20,20); w.a(-1,snap(t,[(0,10),(.6,150)]),-20,20); w.face(t,.8*(t>.6),-20,.04,(-.6,0),yaw=-20,eye=1.15)
        c.at((-.2,-4.6+.25*t,1.5), (.05,.2,1.4), roll=4)
    return u
@shot(9.92, 11.32)
def s07():
    resto(); w = butler(loc=(0,0,0)); r = empty(w.hand[1],(0,-.10,-.10)); cyl(.15,.42,'#fffaf0',r,rot=(0,90,0),n=10); cyl(.152,.06,'#c22f35',r,rot=(0,90,0),n=10); c = Cam(44, 4)
    def u(t, T):
        w.root.location.y = lerp(t,1.3,-.1,0,1.1); w.walk(t,10,18 if t<1 else 0); w.a(1,70,-4,40+4*math.sin(t*20)); w.a(-1,20,8,80); w.face(t,0,10,0,(0,0),eye=.95); [setattr(w.eye[d],'scale',(1,1,.6)) for d in (-1,1)]; c.at((.2,-2.9,1.55), (.03,0,1.32), roll=-3)
    return u
LINES = ('LOBSTER  $300','BROTHER  $300','SALAD BAR  $1,900','AIR  $40','CHAIRS  $75','SMILE  $85','WATER  $0')
@shot(11.32, 13.45)
def s08():
    resto(6.5, False); box((1.3,.1,2.4),'#ffe9c0',None,(0,6.4,1.2),emit=1.3); d1 = [box((.12,.16,2.5),'#d9a441',None,(.7*s,6.38,1.25)) for s in (-1,1)]; text('FRONT DOOR',.24,'#f3c75a',None,(0,6.35,2.75)); w = butler(loc=(.95,-.1,0),rz=10)
    st = box((.72,1,.012),'#fffaf0',None,(0,-2,.02),pivot=(0,1,0)); rl = cyl(.24,.74,'#fffaf0',None,rot=(0,90,0),n=12); tx = [text(l,.10,'#22262e',None,(0,-1.4+.48*i,.035),(0,0,0)) for i,l in enumerate(LINES*2)]; [chair((-1.25,1+1.5*i,0),90) for i in range(3)]; [chair((1.35,1.6+1.5*i,0),-90) for i in range(3)]; c = Cam(30)
    def u(t, T):
        L = .5+lerp(t,0,9.5,.1,2.0); st.scale = (1,L,1); rl.location = (0,-2+L,.25-.02*t); rl.rotation_euler = (R(-L*220),R(90),0); [setattr(o,'hide_render',-2+L<o.location.y+.1) for o in tx]
        w.a(1,150,-14,10); w.a(-1,10,8,20); w.face(t,0,0,0,(-.6,-.5),yaw=-20); c.at((lerp(t,-.35,.15,0,2),-3.3+.9*t,1.9-.1*t), (0,lerp(t,-.6,2.4,0,2),.55), roll=lerp(t,-5,2,0,2))
    return u
@shot(13.45, 15.75)
def s09():
    resto(); table((0,-.5,0)); h = homie(loc=(0,.25,0)); seat(h); g = h.shades(); bib(h); tp = box((.02,.02,.14),'#f2e2b0',h.head,(.09,-.27,-.13),(50,0,0)); H = Horse(loc=(.75,1.5,0),rz=-8); p = plate(None,(0,-.7,TZ),.3); [box((.08,.03,.03),'#d8402f',p,(.1*math.cos(i*1.3),.1*math.sin(i*1.3),.05),(0,0,i*50)) for i in range(6)]; c = Cam(50, 4)
    def u(t, T):
        h.idle(t,2); k = snap(t,[(0,0),(.95,1)]); h.a(1,40+30*k,10+14*k,60-20*k,hand=-30*k); h.a(-1,40+30*k,10+14*k,60-20*k,hand=-30*k); g.location.z = .045-.085*k; h.face(t,tk(T,(14.4,15.75)),-6,.05*k,(0,0),tilt=7*k); H.face(t,.7*max(0,math.sin(t*16)),0,(-.3,0)); c.at((.05,-2.7+.2*t,1.5), (.08,0,1.3), roll=3)
    return u
@shot(15.75, 16.50)
def s10():
    resto(); y = you(loc=(0,0,0)); seat(y); c = Cam(66)
    def u(t, T):
        y.a(1,40,10,60); y.a(-1,40,10,60); y.face(t,tk(T,(15.8,16.5))*1.1,-26,.055,eye=1.3,blink=False,tilt=2*math.sin(t*60)); c.at((0,lerp(t,-2.5,-1.8,0,.3),1.45), (0,0,1.38), roll=lerp(t,0,-7,0,.3))
    return u
def billcard(title='LE BROKE'):
    reset('#5a2a30', .9); box((8,.1,8),'#7a2f3a',None,(0,.8,0)); e = empty(); box((1.35,.03,2.5),'#fffaf0',e,(0,0,0),emit=.15)
    for i in range(9): box((.11,.032,.11),'#fffaf0',e,(-.6+.15*i,0,1.25),(0,45,0),emit=.15)
    text(title,.16,'#a33a45',e,(0,-.03,1.02)); box((1.1,.01,.012),'#22262e',e,(0,-.03,.87)); area((1,-3,2),(0,0,0),60,2); return e
@shot(16.50, 19.20)
def s11():
    e = billcard(); text('YOUR SHARE',.13,'#7a5a52',e,(0,-.03,.68)); m = empty(e,(0,-.05,.32)); text('$900',.46,'#c8413a',m); text('YOU HAD:',.11,'#7a5a52',e,(0,-.03,-.02)); b = empty(e,(0,-.06,-.27),(0,-5,0)); box((1.1,.02,.3),'#2f7fd8',b); text('1 WATER',.18,'#ffffff',b,(0,-.02,0)); c = Cam(40)
    def u(t, T):
        m.scale = (snap(t,[(0,3.2),(.60,1)],.1) if t>.56 else .001,)*3; b.scale = (snap(t,[(0,3),(1.98,1)],.1) if t>1.93 else .001,)*3; sh = .05*math.sin(t*95)*(max(0,1-(t-.64)*6)*(t>.64)+max(0,1-(t-2.02)*6)*(t>2.02)); c.at((-.15+sh,lerp(t,-4.1,-3.2,0,2.6),.1),(0,0,lerp(t,.15,0,1.5,2)+sh),roll=lerp(t,5,-3,0,2.6))
    return u
@shot(19.20, 20.50)
def s12():
    resto(); y = you(loc=(0,0,0)); c = Cam(42, 4); pk = []
    for d in (-1,1): q = empty(y.hip,(.2*d,-.09,-.02)); box((.11,.05,.20),'#f4f1ea',q,(.05*d,-.02,-.08),(0,-38*d,0),top=.7); pk.append(q)
    f = empty(); ico((.03,.03,.022),'#8a7a6a',f); W = [box((.09,.005,.06),'#cbbfae',f,(.05*s,0,.02)) for s in (-1,1)]
    def u(t, T):
        y.idle(t); k = pop(t,.42); [setattr(q,'scale',(k,)*3) for q in pk]; y.a(1,8,26,26,inn=-14); y.a(-1,8,26,26,inn=-14); y.face(t,0,-22,.03,(snap(t,[(0,-.5),(.5,.6)]),-.7),nod=14); q = max(0,t-.45); f.location = (.35+.25*math.sin(q*6),-.3,.95+.9*q) if t>.45 else (0,0,-3); [setattr(w,'rotation_euler',(0,R(50*math.sin(t*60)*s),0)) for w,s in zip(W,(-1,1))]; c.at((.1,-3.1+.2*t,1.35),(0,0,1.18),roll=-3)
    return u
@shot(20.50, 22.20)
def s13():
    reset('#5a2a30',.7); cyl(2.2,.1,'#fbf6ec',None,(0,0,-.05),n=20); box((8,8,.1),'#6b4630',None,(0,0,-.5)); area((1,-1.4,2.4),(0,0,0),42,1); B = [bill('1',None,(-.45+.3*i,.18-.03*i,.03+.012*i),(-90,0,-16+11*i),1.9) for i in range(4)]; bt = empty(None,(.28,-.42,.04)); cyl(.17,.05,'#2f7fd8',bt,n=12); cyl(.12,.055,'#5aa0ea',bt,n=12); [cyl(.022,.06,'#173a66',bt,(x,y,0),n=6) for x in (-.04,.04) for y in (-.04,.04)]; c = Cam(33)
    def u(t, T):
        for i,b in enumerate(B): b.location.z = .03+.012*i+1.6*(1-snap(t,[(0,0),(.05+.1*i,1)],.14))
        k = snap(t,[(0,0),(1.12,1)],.18); bt.location.z = .04+2.2*(1-k); bt.rotation_euler = (0,0,R(200*(1-k)+20)); c.at((.1,-1.6,2.7+.0*t-.25*lerp(t,0,1,0,1.6)),(0,-.1,0),roll=-4)
    return u
@shot(22.20, 23.92)
def s14():
    resto(); table((0,-.35,0)); chair((-.78,.15,0)); cs = chair((.78,.15,0)); y = you(loc=(-.66,.05,0),rz=12); seat(y); p = plate(None,(.35,-.75,TZ),.26); glass(None,(-.42,-.75,TZ)); P = puffs(14); c = Cam(34); hb = empty(None,(.6,-.1,TZ+.05)); cyl(.14,.03,'#f2c230',hb,n=8)
    hb.scale = (.001,)*3; nt = empty(None,(.42,-.45,TZ+.14),(0,0,-8)); box((.42,.02,.24),'#fff6b0',nt); text('BRB',.13,'#22262e',nt,(0,-.015,0))
    def u(t, T):
        y.idle(t); y.a(1,40,0,50); y.a(-1,40,0,50); k = snap(t,[(0,0),(.35,1)]); y.face(t,.45*snap(t,[(0,0),(1.0,1)]),-22*k,.05*k,(snap(t,[(0,0),(.4,.9),(.85,.2)]),-.7*(1-k)),yaw=snap(t,[(0,0),(.4,38),(.95,6)]),nod=18*(1-k),eye=1+.2*k); cs.rotation_euler = (0,0,R(lerp(t,520,0,-.8,1.2)))
        for i,(o,vx,vz,p0) in enumerate(P): q = min(1,t*.9+.1*p0); o.location = ((.75 if i%2 else 0)+vx*.5*q,.2+(0 if i%2 else 1.0),.6+vz*q); o.scale = (1.6*math.sin(math.pi*q)+.01,)*3
        c.at((.15,-3.9+.3*t,1.65),(-.08,0,1.15),roll=3)
    return u
@shot(23.92, 25.38)
def s15():
    reset('#2a3566',.8); W = '#a04a3c'; box((20,20,.1),'#4a4f5c',None,(0,-4,-.05)); sun((40,10,20),1.6,'#cfd8ff')
    for x in (-3.1,3.1): box((4,.25,5),W,None,(x,1,2.5))
    box((2.2,.23,.7),W,None,(0,1,.35)); box((2.2,.23,2.2),W,None,(0,1,3.9)); [box((.12,.34,2.1),'#f3c75a',None,(1.14*s,1,1.75)) for s in (-1,1)]; box((2.4,.36,.12),'#f3c75a',None,(0,1,.72)); box((2.4,.36,.12),'#f3c75a',None,(0,1,2.78)); box((6,.1,5),'#ffc27a',None,(0,4,2),emit=1.1); text('LE BROKE',.42,'#f3c75a',None,(0,.84,3.35),emit=.5)
    area((0,-3,3),(0,0,1.3),110,1.5); H = Horse(); horsebib(H); gl = box((2.2,.02,1.95),'#cfeaf5',None,(0,.9,1.75)); rn = random.Random(7); sh = [(mesh([(0,0,0),(rn.uniform(.1,.3),0,.05),(.08,0,rn.uniform(.12,.34))],[(0,1,2)],'#dff5ff',emit=.4),rn.uniform(-1,1),rn.uniform(-.9,.9),rn.uniform(-4,-1),rn.uniform(-1,2.4)) for _ in range(44)]; c = Cam(30)
    def u(t, T):
        q = t-.28; gl.hide_render = q>0; k = max(-.5,q); H.root.location = (.05,2.1-3.3*lerp(t,0,1,0,1.3),.75+.45*math.sin(min(1,max(0,t/1.2))*math.pi)-.75*lerp(t,0,1,.7,1.25)); [setattr(H.leg[i],'rotation_euler',(R(-70 if i<2 else 55),0,0)) for i in range(4)]; [setattr(H.shin[i],'rotation_euler',(R(75 if i<2 else 10),0,0)) for i in range(4)]; H.bod.rotation_euler = (R(-12+20*t),0,0); H.face(t,.9,-14,(0,0),blink=False,neck=8)
        for o,x,z,vy,vz in sh: a = max(0,q); o.location = (x*(1+a*1.3),.85+vy*a,max(.02,1.75+z+vz*a-5*a*a)) if q>0 else (0,0,-5); o.rotation_euler = (a*9*x,a*7,a*11*z)
        c.at((.5,-4.6,1.25),(0,.3,1.6),roll=-4)
    return u

# --------------- kitchen years
def sink(day, n, stage, yy=None):
    reset('#b9c4c8',.5); room('#a9bcc0','#6f7a80',back=1.7,ceil='#9aa',base='#dfe6e8')
    for i in range(10):
        for j in range(5): box((.44,.02,.30),'#c9d8da' if (i+j)%2 else '#d9e5e6',None,(-2.1+i*.47,1.63,.95+j*.33))
    box((2.6,.7,.86),'#8d979c',None,(0,-.55,.43)); box((2.7,.78,.06),'#dfe3e6',None,(0,-.55,.89)); [ico(.10,'#ffffff',None,(-.28+.065*i,-.55+.09*math.sin(i*2.3),.95),sub=2,seed=i) for i in range(10)]
    rn = random.Random(day)
    for k in range(n):
        s = k%4; x = (-.62,.68,-1.05,1.05)[s]; z = .93+.035*(k//4); cyl(.15,.03,'#ffffff',None,(x+rn.uniform(-.02,.02),-.45+(.12 if s>1 else 0),z),n=10,r2=.2)
    cal = empty(None,(.40,1.58,2.42),(0,4,0)); box((.85,.03,.62),'#ffffff',cal); box((.85,.04,.16),'#c8413a',cal,(0,0,.27)); text('DAY',.12,'#ffffff',cal,(0,-.03,.27)); text(format(day,','),.27 if day<1000 else .23,'#22262e',cal,(0,-.03,-.06))
    y = old_you(False) if stage==2 else you()
    if stage==1: y.beard('#c2562a')
    box((.42,.02,.5),'#f4f1ea',y.tor,(0,-.15,.22),top=.8); area((1.3,-2.6,2.9),(0,0,1.2),110,1.3); area((-1.5,-1,3),(0,.5,1),40,1); return y, cal
def scrub(y, t, sp=18): s = math.sin(t*sp); y.a(1,52+8*s,-10,48-8*s); y.a(-1,50,-10,52)
def dish(y): p = empty(y.hand[-1],(.06,-.08,-.08),(70,0,0)); cyl(.13,.03,'#ffffff',p,n=10,r2=.18); q = box((.12,.06,.08),'#f2c230',y.hand[1],(0,-.05,-.10)); return p
@shot(25.38, 26.85)
def s16():
    y, cal = sink(1, 14, 0); dish(y); c = Cam(40, 5); bb = [(ico(.035,'#ffffff',None,seed=i),i*.37%1,(i*.61%1)-.5) for i in range(14)]
    def u(t, T):
        y.idle(t); scrub(y,t); y.face(t,0,-12,0,(0,0),nod=2); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.6)) for d in (-1,1)]
        for o,p,x in bb: q = (t*.5+p)%1; o.location = (x*.8+.05*math.sin(q*9),-.6,.95+.9*q); o.scale = (1-q*.6,)*3
        c.at((lerp(t,.35,.05,0,1.4),-3.2+.2*t,1.55),(.05,0,1.32),roll=3)
    return u
def yr(day, n, stage, roll, a):
    y, cal = sink(day, n, stage); dish(y); c = Cam(40, 5)
    def u(t, T): y.idle(t); scrub(y,t,24); y.face(t,0,(-14,-4,10)[stage],0,(0,0)); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*(.55,.5,.45)[stage])) for d in (-1,1)]; cal.scale = (snap(t,[(-1,1.35),(0,1)],.2),)*3; c.at((.05,-3.05+.3*t,1.55),(.1,0,1.38),roll=roll)
    return u
@shot(26.85, 27.58)
def s17(): return yr(7, 48, 0, -3, 0)
@shot(27.58, 28.45)
def s18(): return yr(365, 110, 1, 3, 0)
@shot(28.45, 29.38)
def s19(): return yr(3650, 176, 2, -3, 0)
@shot(29.38, 30.32)
def s20():
    y, cal = sink(3650, 0, 2); c = Cam(64, 4); b2 = box((.24,.10,.42),'#d8d8dc',y.head,(0,-.13,-.42),top=1.5); fk = box((.03,.02,.2),'#aab0b8',y.head,(.06,-.2,-.34),(0,20,0)); [box((.008,.02,.06),'#aab0b8',y.head,(.095+.014*i,-.2,-.24),(0,20,0)) for i in (-1,0,1)]
    def u(t, T): y.idle(t); scrub(y,t); y.face(t,0,snap(t,[(0,0),(.35,-16)]),.02,(0,snap(t,[(0,0),(.35,-1)])),nod=-2); c.at((.08,-2.5+.3*t,1.45),(0,0,1.45),roll=4)
    return u
@shot(30.32, 31.62)
def s21():
    y, cal = sink(3650, 24, 2); c = Cam(54, 4); b = empty(y.head,(0,-.16,-.36)); ico((.19,.11,.26),'#d8d8dc',b,sub=2,jit=.07,seed=9); E = []
    for d in (-1,1): e = empty(b,(.065*d,-.115,.06)); cyl(.042,.03,'#f4f4f2',e,rot=(90,0,0)); cyl(.019,.036,'#101014',e,rot=(90,0,0)); E.append(e)
    m = box((.07,.03,.03),'#6e1420',b,(0,-.115,-.03)); tg = empty(b,(.0,-.125,-.17)); box((.16,.015,.07),'#ffffff',tg); text('BEARD',.04,'#c8413a',tg,(0,-.012,0)); hh = empty(b,(0,-.02,.0)); A = []
    for d in (-1,1): q = empty(b,(.15*d,-.05,-.02)); box((.045,.045,.22),'#d8d8dc',q,pivot=(0,0,-1)); f = empty(q,(0,0,-.2)); box((.04,.04,.16),'#d8d8dc',f,pivot=(0,0,-1)); ico(.035,'#ffffff',f,(0,0,-.17)); A.append((q,f,d))
    p = empty(A[0][1],(.05,-.05,-.2),(70,0,0)); cyl(.09,.02,'#ffffff',p,n=10,r2=.13); box((.09,.05,.06),'#f2c230',A[1][1],(0,-.03,-.21))
    def u(t, T):
        y.idle(t); y.a(1,10,16,30); y.a(-1,10,16,30); s = math.sin(t*22)
        for q,f,d in A: q.rotation_euler = (R(-45-(12*s if d>0 else 0)),R(-14*d),0); f.rotation_euler = (R(-50),R(34*d),0)
        m.scale = (1,1,1+1.2*max(0,s)); [setattr(e,'scale',(1,1,.12 if .8<t<.88 else 1)) for e in E]; y.face(t,0,-16,.04,(0,-.9),eye=1.1); c.at((-.1,-2.3+.2*t,1.5),(0,0,1.21),roll=-4)
    return u
@shot(31.62, 33.28)
def s22():
    y, cal = sink(3650, 176, 2); dish(y); c = Cam(36); P = [(empty(),i/6) for i in range(6)]; [cyl(.14,.03,'#ffffff',e,n=10,r2=.2) for e,_ in P]
    def u(t, T):
        y.idle(t,3); s = math.sin(t*38); y.a(1,60+22*s,-6,50); y.a(-1,60-22*s,-6,50); y.face(t,.8,26,0,blink=False,tilt=3*s)
        for e,p in P: q = (t*1.9+p)%1; e.location = (-1.3+2.6*q,.45,1.15+2.6*q*(1-q)*1.5); e.rotation_euler = (R(q*900),R(20),0)
        c.at((.05+.01*s,-3.6+.5*t,1.5),(0,0,1.45),roll=5*math.sin(t*5))
    return u
@shot(33.28, 34.50)
def s23():
    reset('#a9dcf5',.75); sun((45,10,25),2.5); box((30,20,.1),'#b9b2a4',None,(0,-4,-.05)); box((5,.5,5),'#8e3540',None,(0,2,2.5)); [box((1.1,.1,1.5),'#ffe2a8',None,(1.5*s,1.72,1.35),emit=.4) for s in (-1,1)]; box((1.0,.1,2.1),'#5a3626',None,(0,1.72,1.05)); [box((5.4/8,.9,.08),'#ffffff' if i%2 else '#d8402f',None,(-2.36+.675*i,1.4,2.45),(24,0,0)) for i in range(8)]
    sg = empty(None,(0,1.65,3.25)); box((3.0,.14,.75),'#f3c75a',sg,**GOLD); text('LE BROKE',.44,'#5a2a30',sg,(0,-.09,0)); text('LE RICH',.48,'#1f7a3a',sg,(0,.09,0),(90,0,180)); y = old_you(loc=(-.55,-.2,0),rz=8); sd = empty(None,(.75,-.1,0)); box((.07,.07,1.2),'#6e4a30',sd,(0,0,.6)); box((.85,.06,.42),'#ffffff',sd,(0,-.03,1.2)); st = empty(sd,(0,-.08,1.2),(0,-9,0)); text('SOLD',.27,'#c8413a',st); c = Cam(34)
    def u(t, T):
        y.idle(t); k = snap(t,[(0,0),(.45,1)],.3); sg.rotation_euler = (R(180*k) if False else 0,0,R(180*k)); st.scale = (snap(t,[(0,2.6),(.28,1)],.1) if t>.22 else .001,)*3; y.a(1,snap(t,[(0,20),(.45,155)]),-16,8); y.a(-1,16,24,70); y.face(t,.7*k,0,.03); c.at((.3,-4.7+.3*t,1.25),(.05,0,1.75),roll=-3)
    return u
@shot(34.50, 35.32)
def s24():
    resto(name='LE RICH'); y = old_you(); g = y.shades(); y.chain(); c = Cam(44); rn = random.Random(3); B = [(bill('100',None,sc=.8),rn.uniform(-1.1,1.1),rn.uniform(-.7,1),rn.random()) for _ in range(22)]
    def u(t, T):
        y.a(1,150+8*math.sin(t*20),-22,14); y.a(-1,150-8*math.sin(t*20),-22,14); y.face(t,.9,0,.04,tilt=8*math.sin(t*12)); y.hip.location.z = .86+.05*abs(math.sin(t*12))
        for o,x,yy,p in B: q = (t*.7+p)%1; o.location = (x+.1*math.sin(q*12),yy,3-3*q); o.rotation_euler = (q*7+p*6,q*5,p*6)
        c.at((0,-3.1+.4*t,1.3),(0,0,1.5),roll=-4)
    return u
@shot(35.32, 37.18)
def s25():
    resto(3.0, False); box((1.3,.1,2.3),'#2a3566',None,(0,2.93,1.15),emit=.6); [box((.1,.16,2.4),'#d9a441',None,(.68*s,2.9,1.2)) for s in (-1,1)]; box((1.5,.16,.1),'#d9a441',None,(0,2.9,2.38)); dr = empty(None,(-.62,2.85,0)); box((1.24,.07,2.3),'#5a3626',dr,(.62,0,1.15)); bl = ico((.07,.07,.08),'#f3c75a',None,(.3,2.7,2.5),**GOLD); text('NOW UNDER RICH MANAGEMENT',.14,'#f3c75a',None,(0,2.88,2.72)); h = old_homie(loc=(0,2.6,0)); h.shades(); c = Cam(42, 5); cn = box((.03,.03,.85),'#6e4a30',h.hand[1],(0,-.02,-.40))
    def u(t, T):
        dr.rotation_euler = (0,0,R(-snap(t,[(0,0),(.15,104)],.3))); bl.rotation_euler = (0,R(30*math.sin(t*22)*(t<1)),0); m = lerp(t,0,1,.45,1.7); h.root.location.y = 3.0-2.2*m if t>.12 else 5; h.walk(t,8,20 if t<1.65 else 2); h.a(1,14+8*math.sin(t*8),4,10); h.face(t,0,6,.0); c.at((.25,-2.3,1.35),(0,1.2,1.4),roll=3)
    return u
def dinner(rz=0):
    resto(name='LE RICH'); table((0,-.5,0)); chair((0,.35,0)); h = old_homie(loc=(0,.25,0),rz=rz); seat(h); return h
@shot(37.18, 38.30)
def s26():
    h = dinner(); h.shades(); bib(h); p = plate(None,(0,-.65,TZ),.34); L,E,C = lobster(p,(0,.05,.03),-12,1.15); sg = empty(None,(.36,-.45,TZ+.42),(0,6,-8)); box((.34,.02,.14),'#ffffff',sg); text('COUSIN',.07,'#c8413a',sg,(0,-.015,0)); c = Cam(44, 5)
    def u(t, T):
        h.idle(t,2); s = math.sin(t*17); h.a(1,66+12*s,4,80+12*s,inn=-14); h.a(-1,66-12*s,4,80-12*s,inn=-14); h.face(t,.5+.5*s,8,0,tilt=3*s); [setattr(k,'rotation_euler',(R(-16-10*math.sin(t*20+i)),0,0)) for i,k in enumerate(C)]; sg.scale = (pop(t,.55),)*3; c.at((-.15,-2.9+.25*t,1.55),(0,-.1,1.12),roll=-3)
    return u
@shot(38.30, 39.42)
def s27():
    h = dinner(-10); h.shades(); bib(h); h.root.location.x = .38; y = old_you(loc=(-.62,-.05,0),rz=28); b = empty(None,(.1,-.72,TZ+.02)); box((.30,.5,.012),'#fffaf0',b); text('$900',.11,'#c8413a',b,(0,.02,.012),(0,0,0)); P = puffs(8,3); c = Cam(40, 5)
    def u(t, T):
        k = snap(t,[(0,0),(.62,1)],.1); y.a(1,snap(t,[(0,150),(.6,62)],.1),-14,8); y.a(-1,10,26,80); y.tor.rotation_euler = (R(14*k),0,0); y.face(t,0,22,0,(.5,-.1),yaw=18); b.location = (.1,-.72,TZ+.02+1.0*(1-k)); h.idle(t); h.a(1,50,4,60); h.a(-1,50,4,60); h.face(t,0,-14*k,.03*k,(-.5,-.3*k),yaw=-16,nod=8*k)
        for i,(o,vx,vz,p0) in enumerate(P): q = clamp((t-.64)*2.2); o.location = (.1+vx*.9*q,-.6,TZ+.03+.15*vz*q); o.scale = (.4*math.sin(math.pi*q)+.001,)*3
        sh = .03*math.sin(t*90)*max(0,1-(t-.64)*5)*(t>.64); c.at((.05+sh,-3.2+.2*t,1.6+sh),(-.05,-.1,1.25),roll=4)
    return u
@shot(39.42, 40.98)
def s28():
    e = billcard('LE RICH'); text('1 LOBSTER',.13,'#7a5a52',e,(0,-.03,.68)); m = empty(e,(0,-.05,.34)); text('$900',.46,'#c8413a',m); text('TIP: $4 AND A BUTTON',.088,'#7a5a52',e,(0,-.03,.06)); text('NO SPLITTING',.13,'#22262e',e,(0,-.03,-.12)); c = Cam(40)
    def u(t, T):
        m.scale = (snap(t,[(0,2.8),(.10,1)],.1)*(1+.05*math.sin(t*12)*(t>.4)),)*3; sh = .05*math.sin(t*95)*max(0,1-(t-.14)*6)*(t>.14); c.at((.12+sh,lerp(t,-3.9,-3.2,0,1.5),.1),(0,0,.1+sh),roll=-5)
    return u
@shot(40.98, 41.95)
def s29():
    h = dinner(); g = h.shades(); g.location.z = -.06; bib(h); b = empty(h.hand[1],(-.08,-.08,-.06),(100,0,0)); box((.26,.012,.38),'#fffaf0',b); c = Cam(52, 4)
    def u(t, T): h.idle(t,.5); h.a(1,58,0,62,inn=-14); h.a(-1,40,4,50); h.face(t,0,0,.03,(.2,-.9),nod=12,yaw=5); c.at((.1,-2.5+.15*t,1.45),(0,0,1.24),roll=2)
    return u
@shot(41.95, 42.88)
def s30():
    h = dinner(); g = h.shades(); g.location.z = -.06; bib(h); b = empty(h.hand[1],(-.08,-.08,-.06),(100,0,0)); box((.26,.012,.38),'#fffaf0',b); c = Cam(66, 4)
    def u(t, T): h.a(1,58,0,62,inn=-14); h.a(-1,40,4,50); k = snap(t,[(0,0),(.14,1)]); h.face(t,0,8*k,.03,(0,-.9+1.0*k),nod=12*(1-k),yaw=5*(1-k),blink=False); c.at((.03,-2.3+.15*t,1.5),(0,0,1.36),roll=-2)
    return u
@shot(42.88, 43.60)
def s31():
    resto(name='LE RICH'); y = old_you(); c = Cam(70, 3)
    def u(t, T): y.idle(t,.3); y.a(1,40,-8,100,inn=-40); y.a(-1,40,-8,100,inn=-40); y.face(t,0,20,0,(0,0),blink=False,eye=.95); y.eye[1].scale = (.95,1,.95*(1-.45*abs(math.sin(t*30))*(t>.3))); c.at((0,-2.5+.3*t,1.7),(0,0,1.66),roll=3)
    return u
@shot(43.60, 45.70)
def s32():
    h = dinner(); g = h.shades(); bib(h); H = Horse(loc=(.62,1.5,-1.3),rz=-6); horsebib(H); c = Cam(50, 5)
    def u(t, T):
        h.idle(t,2); k = snap(t,[(0,0),(.12,1)]); g.location.z = .045+.35*(1-snap(t,[(0,0),(.03,1)],.14)); h.a(1,40+30*k,10+14*k,60-20*k,hand=-30*k); h.a(-1,40+30*k,10+14*k,60-20*k,hand=-30*k); h.face(t,tk(T,(43.6,45.3)),-4,.05,(0,0),tilt=snap(t,[(0,0),(.1,7),(.9,-5)])); H.root.location.z = -1.3*(1-snap(t,[(0,0),(.95,1)],.2)); H.face(t,.8*max(0,math.sin(t*18))*(t>1.1),0,(-.3,0)); c.at((lerp(t,.0,.1,0,2),-2.7+.2*t,1.5),(.1,0,1.33),roll=3)
    return u
main()
