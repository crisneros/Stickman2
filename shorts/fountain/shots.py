import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
STN = '#c9c2b4'; WAT = '#4fb4e6'; SIL = '#e3e8ee'; FR = '#6cbf4b'
start(__file__)
CAR = '#6fa3a0'; RUST = '#b5673a'
borrow('trial','confetti','fall','street','suit'); borrow('goat','yard'); borrow('car','Car','drive','Smoke'); borrow('lend20','mansion')
def coin(par, loc=(0,0,0), sc=1, rot=(0,0,0), c=SIL): e = empty(par,loc,rot); e.scale = (sc,)*3; cyl(.06,.014,c,e,(0,0,0),n=12,rough=.3,metal=.0) if False else cyl(.06,.014,c,e,(0,0,0),n=12); cyl(.047,.018,'#c4ccd6' if c==SIL else '#e0a21a',e,(0,0,0),n=12); text('25',.042,INK,e,(0,0,.0105),(0,0,0)); return e
def plaza(amb=.75, n=120, f=True, y0=.9):
    reset('#a9dcf5',amb); sun((46,10,30),2.9); box((40,40,.1),'#d8cdb6',None,(0,4,-.05)); [box((.03,24,.02),'#c4b89e',None,(-6+1.0*i,4,.001)) for i in range(13)]; [box((24,.03,.02),'#c4b89e',None,(0,-5+1.0*i,.001)) for i in range(12)]
    for x in (-3.0,-1.7,1.8,3.1): cyl(.13,1.3,'#7a5636',None,(x,5.2,.6)); ico((.85,.8,.95),'#4f8a45',None,(x,5.2,2.0),sub=2,jit=.09,seed=int(x*3)+9)
    for x,h,c_ in ((-3.6,5,'#e88f6a'),(-.9,4.2,'#f2d08a'),(1.4,5.4,'#7fa0d8'),(3.9,4.4,'#a86fb8')): box((2.2,1.6,h),c_,None,(x,8,h/2)); [box((.4,.05,.5),'#cfe8f5',None,(x-.55+.55*(i%3),7.18,1.2+.95*(i//3))) for i in range(9)]
    if not f: return None
    F = empty(None,(0,y0,0)); cyl(1.12,.10,'#b5ad9c',F,(0,0,.05),n=16); cyl(1.0,.52,STN,F,(0,0,.30),n=16); cyl(1.06,.08,'#ded7c8',F,(0,0,.58),n=16); cyl(.92,.02,WAT,F,(0,0,.615),n=16); cyl(.14,1.0,STN,F,(0,0,1.0),n=8,r2=.10); cyl(.20,.12,STN,F,(0,0,1.42),n=12,r2=.46); cyl(.40,.02,WAT,F,(0,0,1.485),n=12); cyl(.06,.35,STN,F,(0,0,1.62),n=8); ico(.13,STN,F,(0,0,1.86),sub=2); rn = random.Random(5)
    for i in range(n): a,r = rn.uniform(0,6.28),rn.uniform(.22,.86); cyl(.045,.012,SIL if i%3 else '#ffd24a',F,(r*math.cos(a),r*math.sin(a),.63+.012*rn.random()),(rn.uniform(-12,12),rn.uniform(-12,12),0),n=8)
    return F
def jets(F, n=36): return [ico((.022,.022,.04),'#bfe8fb',F,emit=.3) for _ in range(n)]
def spray(W, t):
    for i,o in enumerate(W): a = (i%9)*.698; q = (t*1.3+(i//9)/4+(i%9)*.03)%1; o.location = ((.42+.28*q)*math.cos(a),(.42+.28*q)*math.sin(a),1.50+.25*q-1.12*q*q)
def froghead(par, sc=1, loc=(0,0,0)):
    """wide green head, faces -Y; returns dict of movable parts"""
    e = empty(par,loc); e.scale = (sc,)*3; ico((.34,.27,.22),FR,e,(0,0,.0),sub=2,jit=.03); ico((.30,.25,.12),'#a8e07a',e,(0,-.02,-.12),sub=2); m = empty(e,(0,-.235,-.075)); box((.34,.05,.05),'#7a1f2a',m); d_ = {'e':e,'m':m,'p':{},'l':{}}
    for d in (-1,1): ico((.115,.10,.115),FR,e,(.17*d,-.06,.20),sub=2); q = empty(e,(.17*d,-.15,.21)); cyl(.085,.04,'#ffffff',q,rot=(90,0,0)); p = d_['p'][d] = empty(q,(0,-.025,0)); box((.10,.012,.04),'#101014',p); d_['l'][d] = q; ico(.014,INK,e,(.04*d,-.275,.03))
    return d_
def fface(h, t, talk=0, look=(0,0)):
    h['m'].scale = (1,1,.5+2.2*talk); b = .12 if (t+.3)%2.2<.1 else 1
    for d in (-1,1): h['l'][d].scale = (1,1,b); h['p'][d].location = (look[0]*.03,-.025,look[1]*.03)
def frog(loc=(0,0,0), rz=0, sc=1, hat=True):
    r = empty(None,loc,(0,0,rz)); r.scale = (sc,)*3; ico((.26,.24,.24),FR,r,(0,0,.24),sub=2); ico((.19,.12,.20),'#a8e07a',r,(0,-.14,.22),sub=2); [ico((.13,.20,.12),FR,r,(.25*d,.04,.13),sub=2) for d in (-1,1)]; [box((.16,.20,.04),FR,r,(.27*d,-.16,.02),top=.7) for d in (-1,1)]; [box((.06,.07,.24),FR,r,(.15*d,-.20,.13)) for d in (-1,1)]; h = froghead(r,.95,(0,-.06,.56)); h['r'] = r
    if hat: cyl(.17,.02,INK,h['e'],(0,.02,.24),n=12); cyl(.11,.22,INK,h['e'],(0,.02,.35),n=12); cyl(.113,.04,'#f3b62b',h['e'],(0,.02,.27),n=12,**GOLD)
    box((.10,.03,.07),RED,r,(0,-.30,.38)); return h
def kid(**k): c = Char(skin='#f0c8a8',shirt='#ffd24a',pants='#2f7fd8',hair='#c98d63',style='short',**k); c.root.scale = (.62,)*3; c.head.scale = (1.28,)*3; cyl(.235,.10,RED,c.head,(0,0,.20),n=10,r2=.12); c.pr = empty(c.head,(0,0,.29)); box((.30,.04,.015),YEL,c.pr); return c
def pony(**k): h = Horse(col='#ffffff',mane='#ff8ac0',sock='#ffd0e6',**k); h.root.scale = (.66,)*3; return h
def baldy(hair=True, **k): c = Char(skin='#eab896',shirt='#6fa3a0',pants='#3b4257',hair='#8a5a2c',style=None,sleeve='long',**k); c.stache('#8a5a2c'); return c
def mane(par): 
    e = empty(par); [ico((.17,.16,.15),'#c9822c',e,(.22*math.cos(a),.05+.12*math.sin(a),.16+.05*math.sin(a*2)),sub=2,jit=.1,seed=i) for i,a in enumerate([x*.62 for x in range(11)])]; ico((.24,.20,.18),'#d9923a',e,(0,.04,.28),sub=2,jit=.08); [ico((.09,.12,.22),'#c9822c',e,(.27*d,.08,-.06),sub=2,jit=.1) for d in (-1,1)]; return e
def rich(**k): c = Char(skin='#eab896',shirt='#2a2f3c',pants='#2a2f3c',hair='#d8d8dd',style='short',sleeve='long',shoes='#111116',**k); suit(c); h = c.head; cyl(.30,.03,INK,h,(0,0,.22),n=12); cyl(.20,.30,INK,h,(0,0,.38),n=12); cyl(.204,.06,'#f3b62b',h,(0,0,.27),n=12,**GOLD); c.stache('#d8d8dd'); return c
def case(par, loc, sc=1): e = empty(par,loc); e.scale = (sc,)*3; box((.50,.14,.36),'#7a4b2a',e); box((.52,.15,.03),'#5a3520',e); box((.16,.05,.03),INK,e,(0,0,.22)); [box((.04,.02,.06),'#f3b62b',e,(.15*d,-.08,.04),**GOLD) for d in (-1,1)]; return e
def froglaw(**k): c = Char(skin=FR,shirt='#2a2f3c',pants='#2a2f3c',hair=FR,style=None,sleeve='long',shoes='#111116',**k); [o.__setattr__('hide_render',True) for o in all_(c.head)]; suit(c); c.f = froghead(c.head,1.05,(0,.02,.02)); return c
def all_(e): return [o for ch in e.children for o in [ch]+all_(ch)]
def meter(loc, txt='FEED ME', c=RED): e = empty(None,loc); cyl(.035,1.15,MET,e,(0,0,.57)); box((.26,.18,.34),'#5a6a7a',e,(0,0,1.30)); cyl(.13,.18,'#5a6a7a',e,(0,0,1.47),(90,0,0),n=12); box((.20,.02,.12),INK,e,(0,-.10,1.40)); text(txt,.036,'#ff7a6a',e,(0,-.115,1.40),emit=1); box((.04,.02,.06),INK,e,(0,-.10,1.24)); text('25c',.05,'#ffffff',e,(0,-.10,1.17)); return e
def grab(k, sp):
    """insert: hand takes coin number k out of the water"""
    plaza(.75,150,True,.9); q = [coin(None,(0,0,0),1.5) for _ in range(k)]; h = paw(None); h.scale = (1.0,)*3; W = [ico((.022,.022,.04),'#bfe8fb',None,emit=.3) for _ in range(12)]; c = Cam(50)
    def u(t, T):
        j = lerp(t,0,1,sp*.15,sp*.38); z = lerp(t,0,1,sp*.50,sp*.9); h.location = (.05,.10-.25*(1-j)-.20*z,.62+.25*(1-j)+.42*z); h.rotation_euler = (R(-42),0,0)
        for i,o in enumerate(q): o.location = ((.02+.13*(i-(k-1)/2)),.16-.22*z,.68+.50*z+.02*i); o.rotation_euler = (R(52*min(1,z*2+.2)),R(8*i-6),R(4*math.sin(t*6)))
        v = max(0,t-sp*.5); [setattr(o,'location',(.05+.9*v*math.cos(i*.52),.12+.5*v*math.sin(i*.52),.62+(1.5+.4*(i%3))*v-4.2*v*v) if v>0 else (0,0,-5)) for i,o in enumerate(W)]; c.go(t,sp,(.05,-1.5,2.0),(.03,-1.2,1.85),(.02,.18,.82),4-4*k)
    return u

@shot(0, 2.49)
def s01():
    F = plaza(); W = jets(F); y = you(loc=(-.52,-.45,0),rz=150); E = {}
    for d in (-1,1): e = E[d] = empty(F,(.055*d,-.13,1.88)); cyl(.045,.03,'#ffffff',e,rot=(90,0,0)); p = empty(e,(0,-.02,0)); cyl(.02,.01,INK,p,rot=(90,0,0)); E[d,'p'] = p
    q = sign(F,(.42,-1.06,.32),.95,.24,YEL,('WISHES ONLY',.12,INK,0)); k_ = coin(y.hand[1],(0,-.06,-.14),1.6); c = Cam(36)
    def u(t, T): spray(W,t); k = snap(t,[(0,0),(.7,1)],.3); y.tor.rotation_euler = (R(20*k),0,0); y.a(1,40+30*k,6,10); y.a(-1,10,10,20); y.face(t,yaw=14); [setattr(E[d,'p'],'location',(-.016*k,-.02,-.018*k)) for d in (-1,1)]; c.go(t,2.49,(.45,-5.0,2.0),(.2,-4.2,1.85),(.02,.1,1.12),3)
    return u
@shot(2.49, 4.10)
def s02():
    plaza(f=False); box((40,2,.1),'#5a5f6b',None,(0,1.9,-.02)); k_ = Car((.2,1.9,0),-90); m = meter((.42,-.25,0)); y = you(loc=(-.30,-.1,0),rz=14); pk = [box((.11,.03,.15),'#ffffff',y.hip,(.25*d,-.10,-.08),(0,-50*d,0),top=.8) for d in (-1,1)]; c = Cam(42)
    def u(t, T): y.idle(t); both(y,10,26,40,hand=-20); y.face(t,0,-22,.03,(.7,-.2),yaw=10); m.rotation_euler = (0,R(3*math.sin(t*12)),0); c.go(t,1.61,(.2,-4.4,1.5),(.1,-3.9,1.45),(.05,0,1.26),-3)
    return u
@shot(4.10, 6.64)
def s03():
    F = plaza(.8,260); W = jets(F); S_ = sparkles([(.4,.15,.78),(-.45,.35,.80),(.1,-.0,.76),(-.2,.2,.9),(.6,.5,.85)]); rn = random.Random(8); H = [cyl(.045,.014,SIL if i%3 else '#ffd24a',F,(.0,0,0),(rn.uniform(-40,40),rn.uniform(-40,40),0),n=8) for i in range(120)]
    for i,o in enumerate(H): a = rn.uniform(0,6.28); r = rn.uniform(.15,.82); o.location = (r*math.cos(a),r*math.sin(a),.64+.28*(1-r)*rn.random())
    c = Cam(44)
    def u(t, T): spray(W,t); [setattr(o,'scale',(.5*max(.001,math.sin(t*5+i*1.3)),)*3) for i,o in enumerate(S_)]; c.go(t,2.54,(.3,-3.3,2.5),(0,-1.9,1.75),(0,.6,.80),-5)
    return u
@shot(6.64, 7.97)
def s04(): return grab(1,1.33)
@shot(7.97, 9.42)
def s05():
    yard(); p = pony(loc=(0,0,0),rz=-38); k = kid(); k.root.parent = p.bod; k.root.scale = (.94,)*3; k.root.location = (0,.12,-.60); [k.l(d,70,34,40) for d in (-1,1)]; H = [mesh([(0,0,-.07),(-.07,0,.02),(-.035,0,.06),(0,0,.03),(.035,0,.06),(.07,0,.02)],[(0,5,4,3,2,1)],'#ff6a9a',None,emit=.4) for _ in range(5)]; c = Cam(42)
    def u(t, T):
        b = abs(math.sin(t*8)); p.root.location.z = .14*b; p.face(t,.3,0,(0,0),nod=6*math.sin(t*16)); [p.leg[i].__setattr__('rotation_euler',(R(24*math.sin(t*16+i*1.6)),0,0)) for i in range(4)]; both(k,130+14*math.sin(t*16),56,6); k.face(t,.9,-10,.06,(0,0)); k.pr.rotation_euler = (0,0,t*25)
        for i,o in enumerate(H): q = (t*.8+i/5)%1; o.location = (-.7+.35*i,-.3,1.2+.9*q); o.scale = (min(1,4*q)*1.3,)*3
        c.go(t,1.45,(.2,-4.3,1.4),(0,-3.7,1.4),(0,0,1.02),3)
    return u
@shot(9.42, 10.50)
def s06():
    yard(); k = kid(loc=(0,0,0)); P = puff(10,'#ffc4e2'); [k.l(d,70,34,40) for d in (-1,1)]; c = Cam(44)
    def u(t, T): z = .62 if t<.42 else max(-.24,.62-6*(t-.42)**2); k.root.location.z = z; both(k,60,40,40); k.face(t,.9*(t>.3),-26,.05,(0,-.6 if t<.42 else .2),eye=1.15,blink=False); k.pr.rotation_euler = (0,0,t*25); poof(P,t,(0,-.1,.55),0,.8,.6); c.go(t,1.08,(.1,-4.0,1.3),(0,-3.5,1.25),(0,0,lerp(t,1.15,.72,.42,.75)),-4)
    return u
@shot(10.50, 11.90)
def s07():
    F = plaza(.8); k = kid(loc=(-.50,-.45,0),rz=40); b = empty(None,(.26,-.3,1.88)); ico((.44,.14,.36),'#8f7fe0',b,sub=2,jit=.03); [ico(r,'#8f7fe0',None,l,sub=1) for r,l in ((.07,(-.10,-.4,1.48)),(.045,(-.22,-.4,1.36)))]; h = Horse(col='#ffffff',mane='#ff8ac0',sock='#ffd0e6'); h.root.parent = b; h.root.scale = (.26,)*3; h.root.location = (.02,-.25,-.24); h.root.rotation_euler = (0,0,R(-50)); k_ = coin(None,(0,0,0),1.6); c = Cam(42)
    def u(t, T): k.idle(t); q = lerp(t,0,1,.5,1.1); k.a(1,70+50*snap(t,[(0,0),(.45,1)]),6,20); k.a(-1,40,-4,60,inn=-20); k.face(t,.2,-20,.05,(.3,.5),yaw=-20); [setattr(k.eye[d],'scale',(1,1,.12)) for d in (-1,1)] if t<.5 else None; k_.location = (-.28+.45*q,-.5+.7*q,.98+.5*math.sin(math.pi*q)-.3*q); k_.rotation_euler = (q*12,q*5,0); b.scale = (pop(t,.12),)*3; c.go(t,1.40,(.1,-4.3,1.6),(0,-3.9,1.55),(0,0,1.28),3)
    return u
@shot(11.90, 13.14)
def s08(): return grab(2,1.24)
def bath():
    reset('#e9d8f2',.6); room('#c6a8dc','#e0d4c0',back=1.5,base='#ffffff'); cyl(.62,.05,'#f3b62b',None,(0,1.44,1.75),(90,0,0),n=18,**GOLD); cyl(.54,.06,'#dff2fb',None,(0,1.43,1.75),(90,0,0),n=18); area((1.2,-3,3),(0,0,1.3),125,1.4)
@shot(13.14, 14.52)
def s09():
    bath(); m = baldy(); w = mane(m.head); cb = empty(m.hand[1],(0,-.05,-.12)); box((.26,.03,.05),PUR,cb); [box((.015,.02,.07),PUR,cb,(-.11+.03*i,0,-.05)) for i in range(8)]; sp = sparkles([(-.32,-.45,1.95),(.36,-.45,1.75)]); c = Cam(52)
    def u(t, T): m.idle(t); m.a(1,128+10*math.sin(t*9),58,34); m.a(-1,20,16,90); m.face(t,0,0,.06,(0,0),tilt=8*math.sin(t*4)); squint(m,.7); w.scale = (1+.03*math.sin(t*9),1,1+.05*math.sin(t*9)); [setattr(o,'scale',(.45*max(.001,math.sin(t*6+i*2)),)*3) for i,o in enumerate(sp)]; c.go(t,1.38,(.1,-3.6,1.65),(0,-3.1,1.65),(0,0,1.56),4)
    return u
@shot(14.52, 16.05)
def s10():
    bath(); m = baldy(); w = mane(None); sh = sparkles([(.10,-.34,1.93)])[0]; c = Cam(52)
    def u(t, T): k = lerp(t,0,1,.05,.62); w.location = (.0+1.5*k*k,-.05,1.62+.75*math.sin(math.pi*min(1,k*.75))); w.rotation_euler = (0,R(260*k),0); w.location.z = m.base.z+1.60+.7*k-.2*k*k if hasattr(m,'base') else 1.6+.7*k; m.idle(t); q = snap(t,[(0,0),(.55,1)]); both(m,60+90*q,26,110-10*q); m.face(t,.9*q*(t<1.2),-24*q,.02,(.6*(1-q),.9*q),blink=False,eye=1+.1*q); sh.scale = (.5*max(.001,math.sin((t-.75)*6)) if t>.75 else .001,)*3; c.go(t,1.53,(.1,-3.3,1.65),(0,-2.9,1.65),(0,0,1.60),-4)
    return u
@shot(16.05, 17.28)
def s11(): return grab(3,1.23)
@shot(17.28, 18.52)
def s12():
    mansion(); m = rich(loc=(0,-3.0,0)); P = rain(18,'$100',3,1.1,(-3.2,-2.4),.8); gl = empty(m.hand[1],(0,-.05,-.12),(70,0,0)); cyl(.012,.16,'#ffffff',gl); cyl(.03,.10,'#ffe9a0',gl,(0,0,.11),n=8,r2=.06); c = Cam(42)
    def u(t, T): drift(P,t,3.2,.5); m.idle(t); m.a(1,70,16,80); m.a(-1,30,24,90); m.face(t,env(T),0,.06,(0,0),tilt=5*math.sin(t*5)); c.go(t,1.24,(.1,-7.2,1.4),(0,-6.7,1.45),(0,-3.0,1.42),3)
    return u
@shot(18.52, 20.02)
def s13():
    mansion(); m = rich(loc=(0,-3.0,0)); f = frog((0,-3.0,0),0,1.25); P = puff(11,'#c8f0a8'); [setattr(o,'hide_render',False) for o in P]; M_ = all_(m.root); c = Cam(44)
    def u(t, T): g = t>.28; m.root.location.z = -6 if g else 0; f['r'].location.z = (.28*max(0,math.sin((t-.95)*9))*(.95<t<1.3)) if g else -6; f['r'].scale = (1.25,1.25,1.25*(1+.12*math.sin(t*20)*max(0,1-(t-.28)*2))); m.idle(t); both(m,60,40,40); m.face(t,.8,-20,.05,(0,0),eye=1.15); fface(f,t,.9*(.68<t<.95 or t>1.2),(.6*math.sin(t*4),0)); poof(P,t,(0,-3.1,.85),.14,.8,.7); c.go(t,1.50,(.1,-6.7,1.2),(0,-5.5,.9),(0,-3.0,lerp(t,1.25,.66,.25,.7)),-4)
    return u
@shot(20.02, 21.66)
def s14():
    F = plaza(); y = you(loc=(0,-1.5,0)); k = kid(loc=(-.80,-.95,0),rz=14); m = baldy(loc=(.62,-.45,0),rz=-8); f = frog((.24,-1.25,0),0,.8); c = Cam(40)
    def u(t, T): y.idle(t); both(y,10,4,24); y.face(t,0,-26,.05,(.9*math.sin(t*6),0),eye=1.12,blink=False); y.root.location.x = -.08; q = snap(t,[(0,0),(.5,1)]); k.idle(t); both(k,30,16,84); k.face(t,0,24*q,0,(.3,.3),yaw=6,nod=-8); m.idle(t+1); both(m,30,16,84); m.face(t,0,22*q,0,(-.5,0),yaw=-8); f['r'].location = (.42,-1.35,0); fface(f,t,0,(-.7,.5)); c.go(t,1.64,(.1,-5.9,1.7),(0,-5.2,1.6),(0,-.8,1.20),3)
    return u
@shot(21.66, 22.84)
def s15():
    plaza(f=False); k = kid(loc=(-.42,0,0),rz=14); L = Char(skin='#8a5a3c',shirt='#3d3a5c',pants='#3d3a5c',hair='#20140f',style='bangs',sleeve='long',shoes='#111116',loc=(.30,.1,0),rz=-8); suit(L); g = case(L.hand[1],(0,-.04,-.34),.85); c = Cam(42)
    def u(t, T): L.idle(t,2); L.a(1,8,10,6); L.a(-1,84*snap(t,[(0,0),(.35,1)]),6,8,hand=-60); L.face(t,.5*(t>.5),22,0,(-.1,0)); k.idle(t); both(k,34,14,90); k.face(t,0,24,.03,(0,.2)); k.pr.rotation_euler = (0,0,t*20); c.go(t,1.18,(.1,-4.3,1.5),(0,-3.8,1.45),(-.03,0,1.20),-3)
    return u
def lawset(): plaza(f=False); L = froglaw(loc=(.12,.1,0)); f = frog((-.58,-.25,0),12,.9); g = case(None,(0,0,0),1.15); return L, f, g
@shot(22.84, 24.25)
def s16():
    L, f, g = lawset(); q = sign(None,(.12,-.60,1.50),.01,.01,PAPER); nw = sign(None,(.12,-.52,1.70),.90,.84,PAPER,('LAW NEWS',.125,INK,.26),('FROG SUES',.09,RED,.10)); [box((.30,.006,.012),'#9aa0aa',nw,(.19*d,-.018,-.05-.05*i)) for d in (-1,1) for i in range(4)]; g.location = (.50,-.05,.25); c = Cam(42)
    def u(t, T): L.idle(t); both(L,66,16,50,inn=-14); nw.rotation_euler = (0,R(2*math.sin(t*5)),0); f['r'].rotation_euler = (0,0,R(14)); fface(f,t,.8*abs(math.sin(t*9))*(t<.9),(.4,.5)); c.go(t,1.41,(.1,-4.4,1.5),(0,-3.9,1.45),(-.08,0,1.20),4)
    return u
@shot(24.25, 26.45)
def s17():
    L, f, g = lawset(); nw = sign(None,(.12,-.52,1.70),.90,.84,PAPER,('LAW NEWS',.125,INK,.26),('FROG SUES',.09,RED,.10)); [box((.30,.006,.012),'#9aa0aa',nw,(.19*d,-.018,-.05-.05*i)) for d in (-1,1) for i in range(4)]; g.location = (.50,-.05,.25); tg = box((.06,.02,.01),'#ff6a8a',None); c = Cam(50)
    def u(t, T): L.idle(t); k = snap(t,[(0,0),(.72,1)],.3); both(L,66-26*k,16,50,inn=-14); nw.location.z = 1.70-1.05*k; nw.rotation_euler = (R(-20*k),0,0); fface(L.f,t,.9*(1.45<t<1.75),(0,-.1)); fface(f,t,0,(.4,.6)); L.head.rotation_euler = (0,R(5*math.sin(t*4)*k),0); w = clamp((t-1.45)/.12)*(1-clamp((t-1.68)/.1)); tg.scale = (1,1+22*w,1); tg.location = (.12,-.32-.22*w,1.56) if w>0 else (0,0,-5); z = lerp(t,-3.8,-2.7,.7,1.3); c.at((.1,z,1.6),(.10,0,1.52),lerp(t,3,-5,.6,1.4))
    return u
@shot(26.45, 27.30)
def s18():
    plaza(); y = you(loc=(0,-1.2,0)); P = drops(y,10); c = Cam(52)
    def u(t, T): y.idle(t,3); both(y,110,26,120+10*math.sin(t*30)); y.face(t,1,-28,.05,(.9*math.sin(t*22),0),eye=1.2,tilt=8*math.sin(t*24),blink=False); sweat(P,t); c.go(t,.85,(.1,-4.3,1.6),(0,-3.7,1.6),(0,-1.2,1.52),-5)
    return u
@shot(27.30, 28.48)
def s19():
    F = plaza(); W = jets(F); y = you(loc=(-.55,-.75,0),rz=150); q = [coin(None,(0,0,0),1.7) for _ in range(9)]; S_ = puff(5,'#bfe8fb'); c = Cam(38)
    def u(t, T): spray(W,t); k = snap(t,[(0,0),(.35,1)],.14); both(y,150-90*k,10,20); y.tor.rotation_euler = (R(-10+26*k),0,0); y.face(t,yaw=10)
    def u2(t, T):
        u(t,T)
        for i,o in enumerate(q): z = clamp((t-.32-.03*i)/.45); o.location = (-.30+(.25+.07*(i%4))*z,-.85+(1.2+.1*(i%3))*z,1.35+.65*math.sin(math.pi*z)-.7*z) if z>0 else (0,0,-5); o.rotation_euler = (z*14,z*9,i)
        poof(S_,t,(.05,.35,.75),.75,.35,.35); c.go(t,1.18,(.4,-5.0,1.9),(.2,-4.5,1.8),(0,.0,1.12),4)
    return u2
@shot(28.48, 30.72)
def s20():
    plaza(); y = you(loc=(0,-1.2,0)); S_ = sparkles([(.4,-1.6,1.9),(-.42,-1.6,1.6),(.36,-1.6,1.25)]); c = Cam(54)
    def u(t, T): y.idle(t); both(y,62,-12,74,inn=-48); y.face(t,tk(T,(29.0,30.7)),-26,.02,(0,.5),nod=-8,blink=False); [setattr(y.eye[d],'scale',(1,1,.12)) for d in (-1,1)]; [setattr(o,'scale',(.45*max(.001,math.sin(t*5+i*2)),)*3) for i,o in enumerate(S_)]; c.go(t,2.24,(.1,-4.4,1.6),(0,-3.5,1.6),(0,-1.2,1.50),3)
    return u
@shot(30.72, 31.34)
def s21():
    plaza(); k = kid(loc=(-.66,-.3,0)); m = baldy(loc=(.0,-.1,0)); L = froglaw(loc=(.66,-.2,0)); f = frog((.30,-.9,0),0,.8); P = [puff(7) for _ in range(4)]; c = Cam(38)
    def u(t, T):
        for i,(e,x,yy,z) in enumerate(((k.root,-.66,-.3,.7),(m.root,0,-.1,1.1),(L.root,.66,-.2,1.1),(f['r'],.3,-.9,.4))): t0 = .04+.07*i; e.location.z = -6 if t>t0+.06 else 0; poof(P[i],t,(x,yy-.3,z),t0,.6,.55)
        for c_ in (k,m): both(c_,60,30,60); c_.face(t,.8,-20,.05,eye=1.15)
        both(L,60,30,60); fface(L.f,t,.8); fface(f,t,.8); c.go(t,.62,(.1,-5.2,1.6),(0,-4.9,1.55),(0,-.3,1.25),-4)
    return u
@shot(31.34, 32.46)
def s22():
    F = plaza(); W = jets(F); y = you(loc=(0,-1.1,0)); tw = ico(.13,'#a8864f',None,sub=1,jit=.3); c = Cam(36)
    def u(t, T): spray(W,t); y.idle(t); both(y,10,6,14); y.face(t,0,-10,.04,(.9*math.sin(t*5),0),yaw=26*math.sin(t*5)); tw.location = (-1.6+2.6*t,-1.7,.14+.10*abs(math.sin(t*8))); tw.rotation_euler = (0,t*9,0); c.go(t,1.12,(.1,-5.6,1.7),(0,-5.1,1.6),(0,-.8,1.22),3)
    return u
@shot(32.46, 33.34)
def s23():
    plaza(); y = you(loc=(0,-1.1,0)); cf = confetti(44,3,1.2); c = Cam(44)
    def u(t, T): fall(cf,t+1,3.2,.5); k = abs(math.sin(t*9)); y.root.location.z = .24*k; both(y,140+10*math.sin(t*18),54,6); y.face(t,1,-16,.07,(0,.2),eye=1.15); [y.l(d,20*k,6,-40*k) for d in (-1,1)]; c.go(t,.88,(.1,-5.2,1.2),(0,-4.8,1.3),(0,-1.1,1.45),-5)
    return u
def spot(car=False):
    plaza(f=False); box((40,2.4,.1),'#5a5f6b',None,(0,1.7,-.02)); [box((.06,2.2,.02),'#ffffff',None,(x,1.7,.04)) for x in (-1.75,1.75)]; return meter((1.05,.25,0),'EXPIRED')
@shot(33.34, 34.90)
def s24():
    plaza(f=False); y = you(rz=62); N = [(note(),i*.33) for i in range(3)]; c = Cam(42)
    def u(t, T): x = -.9+1.1*t; y.root.location.x = x; y.walk(t,9,26); y.a(1,10,10,90); y.a(-1,-26*math.sin(t*9),8,30); y.face(t,.25,-8,.07,(0,.2),tilt=7*math.sin(t*9)); [(setattr(o,'location',(x+.30+.25*math.sin((t+p)*6),-.5,1.75+.55*((t+p)%1))),setattr(o,'scale',(max(.001,math.sin(math.pi*((t+p)%1))),)*3)) for o,p in N]; c.at((x*.6+.1,-4.9,1.5),(x*.6,0,1.28),-3)
    return u
@shot(34.90, 36.55)
def s25():
    m = spot(); y = you(loc=(-.35,-.1,0)); D_ = [box((.16,.05,.02),YEL,None,(1.45*math.cos(a),1.7+.72*math.sin(a),.045),(0,0,math.degrees(a)+90),emit=.5) for a in [i*.314 for i in range(20)]]; oil = ico((.3,.2,.005),'#2a2d36',None,(.2,1.6,.035),sub=2); W = [box((.03,.03,.30),YEL,None,(.1+.28*(i-1),1.4,.55),(0,24*(i-1),0),emit=.5) for i in range(3)]; c = Cam(38)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.72,1)]); both(y,20+60*k,24,20+96*k); y.face(t,.9*k,-26*k,.05*k,(.5*(1-k),0),yaw=24*(1-k),eye=1+.15*k,blink=False); [setattr(o,'scale',(1+.08*math.sin(t*14),)*3) for o in D_]; c.go(t,1.65,(.2,-4.9,2.3),(0,-4.1,2.0),(0,.4,1.12),4)
    return u
@shot(36.55, 37.92)
def s26():
    spot(); y = you(loc=(0,-.4,0)); e = [empty(None,(.62,-.6,1.62),(0,a,0)) for a in (-28,0,28)]; [box((.20,.02,.04),YEL,q,(.12,0,0),emit=.6) for q in e]; c = Cam(54)
    def u(t, T): k = snap(t,[(0,0),(.48,1)],.1); y.idle(t); both(y,74-50*k,24,112-60*k); y.face(t,0,-24,.03,(.9*k,0),yaw=46*k,eye=1.05,blink=False); [setattr(q,'scale',(max(.001,math.sin(math.pi*((t*3)%1))) if t>.42 else .001,)*3) for q in e]; c.go(t,1.37,(.1,-3.7,1.6),(.05,-3.2,1.6),(.10,-.4,1.52),-4)
    return u
@shot(37.92, 38.97)
def s27():
    street(); k_ = Car((0,0,0),0); h = homie(); drive(h,k_); h.root.location.x = 0; k_.sw.location.x = 0; g = h.shades(); c = Cam(50,5)
    def u(t, T): k_.shake(t,.8); h.face(t,.7*(t>.3),0,.07,(0,0),tilt=8*math.sin(t*6)); z = lerp(t,-5.2,-3.2,0,.5); c.at((.1,z,1.7),(0,0,1.22),lerp(t,6,-4,0,.9))
    return u
@shot(38.97, 40.90)
def s28():
    street(); road(); k_ = Car((0,.3,0),-90); h = homie(); h.shades(); drive(h,k_,1); sm = Smoke(7,'#cfc8ba',.12); y = you(loc=(-.9,-.75,0),rz=70); c = Cam(36)
    def u(t, T): x = -.7+.72*t; k_.root.location.x = x; k_.shake(t,1); h.face(t,.6*abs(math.sin(t*7)),0,.07,(0,0),yaw=-56); h.a(1,110+14*math.sin(t*12),40,20); sm.at(t,(x-1.7,.3,.35),(-.9,0,.35)); y.root.location.x = -1.55+.72*t; run(y,t,14); y.face(t,.8,-24,.05,(.2,0),yaw=-20); c.at((.45*t-.15,-6.2,1.7),(.45*t-.15,0,.98),-3)
    return u
@shot(40.90, 42.82)
def s29():
    street(); k_ = Car((-.33,.25,0),0); h = homie(); drive(h,k_); g = h.shades(); q = coin(None,(.34,-.95,1.35),2.6,(80,0,0)); H = paw(None,'#6b3f26','#7b3fb5',loc=(.36,-.90,1.16)); c = Cam(52,5); sp = sparkles([(.45,-1.1,1.48)])
    def u(t, T): k_.shake(t,.6); h.face(t,tk(T,(41.3,42.75)),0,.07,(0,0),tilt=-7+4*math.sin(t*5)); k = snap(t,[(0,0),(.95,1)]); H.location.z = .50+.66*k; q.location.z = .70+.68*k; q.rotation_euler = (R(80),0,R(6*math.sin(t*5))); sp[0].scale = (.5*max(.001,math.sin((t-1.1)*5)) if t>1.1 else .001,)*3; c.go(t,1.92,(.05,-3.9,1.75),(.02,-3.3,1.65),(.02,0,1.28),-4)
    return u
main()
