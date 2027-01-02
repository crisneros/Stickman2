import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#e2483d'; RUST = '#b5673a'; CAR = '#6fa3a0'

class Car:
    """junk car, faces -Y, about 3.1 long and 1.5 wide; parts: hood, door[d], wheel[i], body"""
    def __init__(s, loc=(0,0,0), rz=0, col=CAR, rust=True, race=None):
        s.root = empty(None, loc, (0,0,rz)); b = s.b = empty(s.root, (0,0,.34)); dk = '#22262e'; gl = '#bfe3ef'
        box((1.42,1.15,.10), dk, b, (0,-.95,.02)); [box((.07,1.15,.46), col, b, (.68*d,-.95,.25)) for d in (-1,1)]; box((1.42,.08,.46), col, b, (0,-1.50,.25)); box((1.42,.06,.46), dk, b, (0,-.40,.25))
        box((1.42,1.25,.14), col, b, (0,.25,.07)); box((1.42,.78,.50), col, b, (0,1.22,.25)); box((1.42,.10,.36), col, b, (0,-.34,.42))
        for d in (-1,1): box((.07,.40,.36), col, b, (.68*d,.68,.30)); box((.06,.06,.66), col, b, (.63*d,-.32,.90), (18,0,0)); box((.06,.07,.66), col, b, (.63*d,.86,.90), (-10,0,0))
        box((1.34,1.22,.07), col, b, (0,.30,1.22)); box((.55,.5,.12), '#8a5a3c', b, (-.33,.45,.22)); box((.55,.5,.12), '#8a5a3c', b, (.33,.45,.22)); [box((.55,.12,.62), '#7a4b30', b, (.33*d,.72,.52)) for d in (-1,1)]
        s.sw = empty(b, (.33,-.16,.62), (-25,0,0)); 
        for i in range(8): a = R(45*i); box((.13,.03,.035), dk, s.sw, (.15*math.cos(a),0,.15*math.sin(a)), (0,90-45*i,0))
        s.hood = empty(b, (0,-.40,.50)); box((1.40,1.14,.05), col, s.hood, (0,-.57,0)); s.door = {}
        if rust: box((.45,.3,.055), RUST, s.hood, (.3,-.75,.001)); box((.28,.24,.055), '#8c4a2c', s.hood, (-.42,-.32,.001))
        for d in (-1,1):
            q = s.door[d] = empty(b, (.70*d,-.34,.10)); box((.06,.84,.40), '#d9c27a' if (rust and d>0) else col, q, (0,.42,.18)); box((.05,.06,.42),'#d9c27a' if (rust and d>0) else col,q,(0,.80,.58)); box((.05,.05,.03), '#eee', q, (.04*d,.70,.28))
            cyl(.13,.05,'#fff3c4',b,(.46*d,-1.55,.32),(90,0,0),n=8,emit=.5 if d>0 or not rust else 0)
        if rust: box((.34,.02,.05),'#cfc9bf',b,(-.46,-1.58,.32),(0,40,0)); box((.34,.02,.05),'#cfc9bf',b,(-.46,-1.585,.32),(0,-40,0))
        box((.62,.03,.16), dk, b, (0,-1.55,.26)); box((1.5,.10,.10), '#b9bec6', b, (0,-1.58,.05), (0,4 if rust else 0,0)); pl = empty(b,(0,-1.64,.06)); box((.42,.02,.15),'#ffffff',pl); text('BROKE' if rust else (race or 'FAST'),.095,'#22262e',pl,(0,-.015,0))
        s.wheel = {}
        for i,(x,y) in enumerate(((-.70,-.98),(.70,-.98),(-.70,1.02),(.70,1.02))): w = s.wheel[i] = empty(s.root,(x,y,.30)); cyl(.30,.20,dk,w,rot=(0,90,0),n=10); cyl(.15,.22,'#c9ced6' if i!=1 or not rust else RUST,w,rot=(0,90,0),n=6)
        if race:
            box((1.5,.28,.05), dk, b, (0,1.52,.78)); [box((.06,.1,.3),dk,b,(.5*d,1.5,.63)) for d in (-1,1)]; box((.34,1.12,.055),'#ffffff',s.hood,(0,-.57,.002)); q = empty(s.hood,(0,-.62,.03)); cyl(.26,.02,'#ffffff',q,n=12); text(race,.28,dk,q,(0,0,.014),(0,0,0))
            box((1.22,.03,.44),gl,b,(0,-.24,.83),(22,0,0)); ico((.24,.24,.27),'#f4f4f2',b,(.33,.36,.90),sub=2); box((.34,.04,.12),dk,b,(.33,.13,.92))
    def shake(s, t, a=1): s.b.rotation_euler = (R(a*.8*math.sin(t*47)),R(a*1.1*math.sin(t*39)),0); s.b.location.z = .34+.012*a*math.sin(t*55)
def drive(y, car, d=1):
    sit(y); area((.3,-3.2,1.7),(0,0,1.1),45,1); [setattr(o,'hide_render',True) for q in (-1,1) for o in y.shin[q].children]; y.root.parent = car.b; y.root.location = (.33*d,.38,-.80); y.root.rotation_euler = (0,0,0); y.a(1,70,-6,26,inn=-14); y.a(-1,70,-6,26,inn=-14)
class Smoke:
    def __init__(s, n, col='#8b8b92', sc=.13): s.P = [ico(sc,col,None,jit=.2,seed=i) for i in range(n)]
    def at(s, t, o, v=(0,0,1), sp=.9, spread=.35, on=True):
        for i,p in enumerate(s.P): q = (t*sp+i/len(s.P))%1; p.location = tuple(o[k]+v[k]*q+spread*q*math.sin(i*2.4+k*1.7) for k in range(3)) if on else (0,0,-9); p.scale = (.4+1.5*math.sin(math.pi*min(1,q*1.1)) if q<.9 else .001,)*3

def lot():
    reset('#b4e2f7',.9); sun((48,12,28),2.7); box((40,40,.1),'#a79f92',None,(0,8,-.05)); box((40,.4,2.2),'#c98a52',None,(0,5.2,1.1)); [box((.06,.42,2.2),'#a86f3e',None,(-8+.8*i,5.19,1.1)) for i in range(21)]
    sg = empty(None,(0,4.6,3.15)); box((4.0,.14,.95),'#7b3fb5',sg); text("HOMEBOY'S CARS",.36,'#ffe14a',sg,(0,-.09,.15)); text('NO REFUNDS. EVER.',.19,'#ffffff',sg,(0,-.09,-.24)); [box((.14,.14,3.0),'#6e4a30',None,(x,4.7,1.5)) for x in (-1.6,1.6)]
    for i in range(13): mesh([(-.14,0,0),(.14,0,0),(0,0,-.3)],[(0,1,2)],['#e2483d','#f2c230','#2f7fd8'][i%3],None,(-3+.5*i,3.6,2.35-.25*math.sin(math.pi*((i%6)/6))))
def horse(**k): return Horse(**k)
def skyroad():
    reset('#b4e2f7',.92); sun((48,12,30),2.7); box((90,60,.1),'#8fb36a',None,(0,20,-.06)); box((90,7,.1),'#5a5f6b',None,(0,1,-.05)); [box((1.4,.16,.02),'#f4f4f2',None,(-40+2.8*i,-.4,.01)) for i in range(30)]
def stands(y=7):
    box((60,2.5,2.0),'#8b93a5',None,(0,y,1.0)); rn = random.Random(6); C = ['#e2483d','#f2c230','#2f7fd8','#6cbf4b','#e86ab0','#ffffff']; out = []
    for j in range(2):
        for i in range(40): x = -12+.6*i+.3*j; e = empty(None,(x,y-1.0+.9*j,2.0+.45*j)); box((.34,.24,.5),rn.choice(C),e,(0,0,.1)); ico(.17,rn.choice(['#e8b48f','#8a5a3c','#c98d63']),e,(0,0,.5)); out.append((e,rn.random()*6,2.0+.45*j))
    return out
def cheer(S, t): [setattr(e.location,'z',z+.12*abs(math.sin(t*9+p))) for e,p,z in S]
class Rig:
    """what is left of the car: a couch on wheels, faces -Y"""
    def __init__(s, loc=(0,0,0), rz=0):
        s.root = empty(None,loc,(0,0,rz)); b = s.b = empty(s.root,(0,0,.34)); c = '#c9503f'; box((1.5,.72,.28),'#d8604d',b,(0,0,.12)); s.back = empty(b,(0,.38,.0)); box((1.5,.20,.85),c,s.back,(0,0,.42)); s.arm = [empty(b,(.80*d,0,0)) for d in (-1,1)]; [box((.20,.80,.55),'#b8432f',a,(0,0,.24)) for a in s.arm]
        s.wheel = []
        for x,y in ((-.72,-.3),(.72,-.3),(-.72,.4),(.72,.4)): w = empty(s.root,(x*1.25,y,.24)); cyl(.24,.14,'#22262e',w,rot=(0,90,0),n=10); cyl(.11,.16,'#c9ced6',w,rot=(0,90,0),n=6); s.wheel.append(w)
        s.pl = empty(b,(0,-.38,.10)); box((.46,.03,.17),'#ffffff',s.pl); text('BROKE',.10,'#22262e',s.pl,(0,-.02,0))
def mech(**k):
    m = Char(skin='#c98d63',shirt='#3f6ea8',pants='#3f6ea8',hair='#2b1b14',style='short',sleeve='long',shoes='#3a3230',**k); m.stache('#2b1b14'); cyl(.255,.14,'#e2483d',m.head,(0,.01,.20),n=10,r2=.22); box((.30,.22,.03),'#e2483d',m.head,(0,-.27,.15),(8,0,0)); box((.17,.02,.09),'#ffffff',m.tor,(.10,-.15,.44)); text('GARY',.055,'#22262e',m.tor,(.10,-.165,.44)); return m
def garage():
    reset('#8d949c',.5); room('#8fa0a8','#5f646b',back=3.0,base='#4a5058'); box((1.9,.05,.55),'#f2c230',None,(-.0,2.92,2.65)); text("GARY'S GARAGE",.18,'#22262e',None,(0,2.88,2.73)); text('IT WILL COST YOU',.10,'#a33a45',None,(0,2.88,2.50))
    for s in (-1,1): box((1.1,.5,.08),'#6e4a30',None,(1.7*s,2.6,1.6)); [cyl(.10,.24,RED if i%2 else '#2f7fd8',None,(1.7*s-.35+.24*i,2.55,1.76),n=8) for i in range(4)]; [cyl(.34,.18,'#22262e',None,(1.75*s,2.3,.10+.2*j),n=12) for j in range(4)]
    area((1.5,-2.8,3.0),(0,0,1.1),130,1.4); area((-1.6,0,3.0),(0,1,1),60,1)

# ---------- at the lot
@shot(0, 1.52)
def s01():
    lot(); k = Car((.10,.7,0),-28); y = you(loc=(-.62,-1.35,0),rz=14); h = homie(loc=(.72,-1.25,0),rz=-20); h.shades(); sm = Smoke(7); c = Cam(36); pr = empty(None,(.05,-.55,1.15)); 
    def u(t, T):
        y.idle(t); y.a(1,8,10,16); y.a(-1,8,10,16); y.face(t,0,-16,.03,(snap(t,[(0,.7),(.8,0)]),-.1),yaw=snap(t,[(0,24),(.8,2)])); h.idle(t,2); h.a(-1,70,24+6*math.sin(t*9),20); h.a(1,20,20,60); h.face(t,.5*max(0,math.sin(t*15)),0,.03,tilt=5); k.shake(t,1); sm.at(t,(-.1,-.1,.95),(0,0,1.0)); c.at((lerp(t,.35,.05,0,1.5),lerp(t,-5.1,-4.4,0,1.5),1.6),(0,0,1.28),roll=2)
    return u
@shot(1.52, 2.92)
def s02():
    lot(); k = Car((-.2,1.1,0),-62); h = homie(loc=(.12,-.35,0)); g = h.shades(); c = Cam(52,4)
    def u(t, T):
        q = snap(t,[(0,0),(.95,1)]); h.idle(t,2); h.a(-1,44+20*q,30,44-20*q,hand=-20*q); h.a(1,40+20*q,18,50-10*q,hand=-20*q); g.location.z = .045-.08*q; h.face(t,tk(T,(2.0,2.95)),0,.04,(0,0),tilt=7*q); k.shake(t,.6); c.at((.1,-3.0+.2*t,1.6),(.06,-.3,1.48),roll=-3)
    return u
def street(x0=0):
    skyroad(); C = ['#e88f6a','#7fb7a4','#c98ad0','#f0c76a','#7fa0d8']
    for i in range(12): h = 3.4+(i*7%5)*.5; x = x0-15+2.7*i; box((2.5,2,h),C[i%5],None,(x,6.4,h/2)); [box((.5,.06,.6),'#e6f6ff',None,(x+u,5.37,1.5+1.1*v)) for u in (-.6,.6) for v in range(2)]
@shot(2.92, 4.14)
def s03():
    street(); k = Car((0,0,0),0); y = you(); drive(y,k); y.root.location.x = .0; k.sw.location.x = .0; sm = Smoke(9); c = Cam(44,8)
    def u(t, T):
        b = max(0,math.sin(t*16)); k.shake(t,1.8*(t<.95)+.1); y.a(1,70,-6,26,inn=-14); y.a(-1,70,-6,26,inn=-14); y.face(t,0,-20,.04,(0,0),eye=1.1,tilt=3*math.sin(t*30)*(t<.95)); k.hood.rotation_euler = (R(-3*b),0,0); sm.at(t,(-.55,-1.3,.8),(-.35,0,1.1),1.1,.22); c.at((.25,-4.2+.2*t,1.55),(0,0,1.05),roll=-4)
    return u
@shot(4.14, 5.10)
def s04():
    street(); k = Car((0,.3,0),-90); y = you(); drive(y,k,1); c = Cam(38); d = k.door[1]; sm = Smoke(5,'#cfc8ba',.10)
    def u(t, T):
        k.shake(t,.8); q = max(0,t-.40); a = min(1,q/.20); d.rotation_euler = (R(0),R(92*a*a),0); d.location.z = .10-.40*a*a; d.location.x = .70+.06*a; y.face(t,.5*(q>.1),-22,.05*(q>.0),(-.5 if q>.1 else 0,-.5 if q>.1 else 0),yaw=50*snap(q,[(0,0),(.12,1)]),nod=8); sm.at(q*1.4,(0,-1.1,.1),(0,-.3,.4),.9,.5,0<q<.75); c.at((.15,-4.4+.1*t,1.35),(.0,0,.82),roll=3)
    return u
@shot(5.10, 6.22)
def s05():
    street(); k = Car((0,.3,0),-90); [setattr(o,'hide_render',True) for o in k.door[1].children]; y = you(); drive(y,k,1); w = k.wheel[1]; w.parent = None; c = Cam(36); sm = Smoke(5,'#cfc8ba',.10)
    def u(t, T):
        q = max(0,t-.46); k.shake(t,.5); a = snap(q,[(0,0),(.001,1)],.14) if q>0 else 0; k.root.rotation_euler = (R(8*a),R(6*a),R(-90)); k.root.location.z = -.05*a; X = -.98-1.9*q; w.location = (X,-.40-.5*q,.30+.10*abs(math.sin(q*12))*max(0,1-q)); w.rotation_euler = (0,R(-q*400),R(90)); y.face(t,.7*(q>0),-26,.05,(-.4,-.6*(q>0)),yaw=50,eye=1.15); sm.at(q*1.3,(-.95,-.5,.1),(0,-.2,.4),.9,.5,0<q<.7); c.at((-.25,-4.9+.1*t,1.3),(-.22,0,.78),roll=-4)
    return u
@shot(6.22, 7.82)
def s06():
    street(); k = Car((0,0,0),0); y = you(); drive(y,k); y.root.location.x = 0; k.sw.location.x = 0; c = Cam(64,5)
    def u(t, T):
        k.b.rotation_euler = (R(2*math.sin(t*9)),R(3*math.sin(t*7)),0); s = math.sin(t*22); y.a(1,70+6*s,-6,26,inn=-14); y.a(-1,70-6*s,-6,26,inn=-14); k.sw.rotation_euler = (R(-25),R(16*math.sin(t*11)),0); y.l(1,88+14*max(0,s),86,5); y.face(t,tk(T,(6.5,7.82)),-26,.05,(0,0),eye=1.15,blink=False,tilt=3*math.sin(t*12)); c.at((.05,-3.7+.2*t,1.35),(0,0,1.10),roll=4*math.sin(t*5))
    return u
@shot(7.82, 9.20)
def s07():
    lot(); h = homie(loc=(0,-.3,0)); h.shades(); c = Cam(50,4); tg = empty(None,(.14,-.95,.93),(0,6,0)); box((.50,.02,.34),'#ffffff',tg); text('BRAKES',.10,'#22262e',tg,(0,-.015,.07)); text('+$500',.12,RED,tg,(0,-.015,-.07)); k = Car((-1.1,2.4,0),-50)
    def u(t, T): h.idle(t,2); q = snap(t,[(0,0),(.48,1)]); h.a(1,20+34*q,10,30+30*q); tg.scale = (max(.001,q),)*3; tg.rotation_euler = (0,R(6*math.sin(t*6)),0); h.a(-1,30,20,70); h.face(t,tk(T,(8.3,9.2)),0,.04,(0,0),tilt=-6*q); c.at((.05,-3.0+.15*t,1.55),(.10,-.3,1.38),roll=3)
    return u
@shot(9.20, 10.84)
def s08():
    lot(); k = Car((.35,1.5,0),-60); y = you(loc=(-.06,-.3,0),rz=6); c = Cam(52,4)
    def u(t, T): y.idle(t); q = snap(t,[(0,0),(.60,1)]); k.shake(t,.6); y.a(1,40+10*q,10+12*q,80-10*q); y.a(-1,40+10*q,10+12*q,80-10*q); y.face(t,tk(T,(9.7,10.84)),16*q,.02,(.2,0),yaw=8,tilt=-5*q); c.at((-.1,-3.0+.15*t,1.6),(0,-.3,1.46),roll=-4)
    return u
@shot(10.84, 12.78)
def s09():
    lot(); h = homie(loc=(0,-.3,0)); g = h.shades(); c = Cam(66,4); sp = sparkles([(.33,-.7,1.95)])
    def u(t, T): h.idle(t); q = snap(t,[(0,0),(.55,1)]); g.location.z = .045-.085*q; h.a(1,20,10,30); h.a(-1,20,10,30); h.face(t,tk(T,(11.3,12.78)),snap(t,[(0,0),(.9,8)]),.04*q,(0,0),tilt=5*q,blink=False); h.brow[1].location.z += .03*snap(t,[(0,0),(1.25,1)]); sp[0].scale = (max(.001,1.1*math.sin(max(0,min(1,(t-1.3)*2.2))*math.pi)),)*3; c.at((.04,lerp(t,-3.0,-2.45,0,1.9),1.62),(0,-.3,1.60),roll=3)
    return u
# ---------- the engine
@shot(12.78, 13.66)
def s10():
    lot(); k = Car((0,1.2,0),0); y = you(loc=(-.78,-.55,0),rz=150); c = Cam(40); sm = Smoke(6)
    def u(t, T): q = snap(t,[(0,0),(.42,1)],.26); k.hood.rotation_euler = (R(-62*q),0,0); k.shake(t,.8); y.a(-1,70+60*q,-6,20); y.a(1,30,10,40); y.face(t,0,-10,.03,(0,0),yaw=-15); sm.at(t,(.1,.0,.9),(0,0,1.2),1.2,.6); c.at((.35,-4.3,1.75),(0,.1,1.15),roll=-3)
    return u
def engine_bay(rz=0):
    k = Car((0,1.25,0),0); k.hood.rotation_euler = (R(-68),0,0); H = horse(loc=(0,.95,-.62)); [setattr(o,'hide_render',True) for i in range(4) for e in (H.leg[i],H.shin[i]) for o in e.children]; return k, H
@shot(13.66, 15.44)
def s11():
    lot(); k, H = engine_bay(); c = Cam(44,8); hay = [box((.20,.014,.014),'#e8c65a',None,(-.5+.1*i,-.05-.25*(i%3),.86),(0,0,i*47)) for i in range(11)]; n = empty(None,(-.34,-.25,2.02),(0,-8,0)); box((.50,.03,.30),'#ffe14a',n); text('1 HP',.17,'#22262e',n,(0,-.025,0)); hy = H.root.location.y
    def u(t, T): q = snap(t,[(0,0),(.10,1)],.2); H.root.location.z = -1.30+.68*q; H.root.location.y = hy+.55*(1-min(1,q)); H.face(t,.8*(.15<t<.55),0,(0,0),neck=2,yaw=0,blink=t>.9); k.shake(t,.4); n.scale = (pop(t,.88),)*3; c.at((lerp(t,.3,.1,0,1.7),lerp(t,-3.9,-3.0,0,1.7),1.85),(0,0,1.45),roll=lerp(t,-5,-2,0,1))
    return u
@shot(15.44, 16.64)
def s12():
    lot(); k, H = engine_bay(); H.shades().location.z = .10; c = Cam(48,8); n = empty(None,(0,-.66,1.02),(0,3,0)); box((1.05,.04,.52),'#f3ead2',n); text('ON STRIKE',.15,RED,n,(0,-.03,.12)); text('MORE HAY. LESS YOU.',.072,'#22262e',n,(0,-.03,-.10)); 
    def u(t, T): H.face(t,.6*max(0,math.sin(t*15)),16,(0,0),tilt=5*math.sin(t*5)); H.root.location.z = -.62; n.location.z = .80-.9*(1-snap(t,[(0,0),(.12,1)],.16)); n.rotation_euler = (0,R(4*math.sin(t*9)),0); c.at((-.15,-3.2+.2*t,1.75),(0,-.1,1.42),roll=3)
    return u
# ---------- the mechanic
@shot(16.64, 17.78)
def s13():
    garage(); k = Car((0,1.0,0),-18); k.hood.rotation_euler = (R(-4),0,0); m = mech(loc=(-.62,-.55,0),rz=20); y = you(loc=(.66,-.75,0),rz=-20); c = Cam(36); wr = empty(m.hand[-1],(0,-.05,-.10)); box((.05,.05,.42),'#c9ced6',wr,(0,0,-.05))
    def u(t, T): m.idle(t); m.a(-1,40,10,80); m.a(1,10,14,20); m.face(t,0,4,0,(.5,-.2),yaw=20); y.idle(t); y.a(1,60,-6,40,hand=-20); y.a(-1,10,10,10); y.face(t,.5*max(0,math.sin(t*16)),-18,.02,(-.5,0),yaw=-15); k.shake(t,.5); c.at((lerp(t,-.35,.1,0,1.1),-5.0+.3*t,1.65),(0,0,1.25),roll=3)
    return u
@shot(17.78, 18.62)
def s14():
    garage(); m = mech(loc=(0,0,0)); c = Cam(66,4)
    def u(t, T): q = snap(t,[(0,0),(.45,1)]); m.tor.rotation_euler = (R(8),0,0); m.a(1,30,10,40); m.a(-1,30,10,40); m.face(t,0,snap(t,[(0,0),(.45,10)]),.0,(0,-.2),eye=1,tilt=-6*q,nod=4); [setattr(m.eye[d],'scale',(1,1,m.eye[d].scale.z*(1-.5*q))) for d in (-1,1)]; c.at((.04,-2.8+.5*t,1.6),(0,-.1,1.60),roll=-3)
    return u
@shot(18.62, 19.66)
def s15():
    garage(); k, H = engine_bay(); c = Cam(66,6)
    def u(t, T): q = snap(t,[(0,0),(.45,1)]); H.face(t,0,10*q,(0,0),tilt=6*q,nod=0,blink=False); [setattr(H.eye[d],'scale',(1,1,1-.5*q)) for d in (-1,1)]; c.at((-.04,-3.2+.5*t,1.55),(0,-.1,1.52),roll=3)
    return u
@shot(19.66, 20.48)
def s16():
    garage(); m = mech(loc=(0,0,0)); c = Cam(54,4); cb = empty(m.hand[1],(-.06,-.08,-.06),(100,0,0)); box((.28,.02,.38),'#6e4a30',cb); box((.24,.024,.32),'#ffffff',cb)
    def u(t, T): m.idle(t); m.a(1,58,0,62,inn=-14); m.a(-1,54+8*math.sin(t*20),-6,76,inn=-24); m.face(t,tk(T,(20.0,20.5)),0,.03,(.2,-.6),nod=6); c.at((.05,-2.9+.2*t,1.6),(0,0,1.46),roll=-2)
    return u
def invoice(t1):
    reset('#39424a',.9); box((8,.1,8),'#5d6b76',None,(0,.8,0)); e = empty(); box((1.35,.03,2.5),'#fffaf0',e,emit=.15); box((1.35,.035,.36),'#f2c230',e,(0,0,1.07)); text("GARY'S GARAGE",.125,'#22262e',e,(0,-.03,1.07)); text('ENGINE SNACKS',.12,'#7a6a58',e,(0,-.03,.66)); area((1,-3,2),(0,0,0),60,2); return e
@shot(20.48, 21.72)
def s17():
    e = invoice(0); m = empty(e,(0,-.06,.30)); text('$9,000',.37,RED,m); b = empty(e,(0,-.06,-.72),(0,5,0)); box((1.05,.02,.24),'#22262e',b); text('CASH ONLY',.13,'#ffffff',b,(0,-.02,0)); c = Cam(40)
    def u(t, T): m.scale = (snap(t,[(0,3.0),(.10,1)],.1),)*3; b.scale = (pop(t,.72),)*3; sh = .05*math.sin(t*95)*max(0,1-(t-.14)*6)*(t>.14); c.at((-.12+sh,lerp(t,-4.0,-3.4,0,1.3),.1),(0,0,.1+sh),roll=lerp(t,4,0,0,1.2))
    return u
def bale(par, loc, rz=0): e = empty(par,loc,(0,0,rz)); box((.70,.42,.40),'#e0b94a',e); [box((.02,.43,.41),'#a8442f',e,(.18*d,0,0)) for d in (-1,1)]; [box((.16,.012,.012),'#f2d77a',e,(-.3+.06*i,-.215,-.15+.03*(i*7%11)),(0,i*37,0)) for i in range(11)]; return e
@shot(21.72, 22.56)
def s18():
    garage(); y = you(loc=(0,.0,0)); B = [(bale(None,(x,yy,0),rz),z,k) for x,yy,z,rz,k in ((-.50,-.42,.20,6,0),(.42,-.50,.20,-8,.06),(-.06,-.46,.60,3,.16),(.02,-.0,2.06,-6,.30))]; st = Smoke(6,'#e8cf7a',.08); c = Cam(42,6)
    def u(t, T):
        for b,z,k in B: b.location.z = z+3.0*(1-snap(t,[(0,0),(k,1)],.14)) if t>k else 9
        q = max(0,t-.38); y.a(1,10,14,20); y.a(-1,10,14,20); y.hip.location.z = .86-.10*snap(q,[(0,0),(.001,1)],.1)*(q>0); y.face(t,.5*(t<.35),-20,.04,(0,.6 if t<.35 else 0),eye=1.15,blink=False); B[3][0].location.z -= .10*(q>0); st.at(q*1.4,(0,-.2,1.9),(0,0,.5),1,.8,0<q<.6); sh = .03*math.sin(t*90)*max(0,1-q*6)*(q>0); c.at((.1+sh,-3.9+.2*t,1.5),(0,0,1.28+sh),roll=-3)
    return u
@shot(22.56, 23.66)
def s19():
    garage(); y = you(); c = Cam(58,4); w = empty(y.hand[1],(-.05,-.08,-.06),(70,0,0)); box((.24,.03,.15),'#7a4b30',w,(0,0,-.05)); box((.24,.03,.15),'#8a5a3c',w,(0,0,.11),(0,0,0)); mo = [(ico((.03,.02,.02),'#8a7a6a',None),i/3) for i in range(3)]; fl = [box((.16,.012,.012),'#e8c65a',y.head,(-.12+.08*i,-.16,.30-.02*i),(0,40*i,30*i)) for i in range(4)]
    def u(t, T):
        y.idle(t); y.a(1,52,-4,70,inn=-16); y.a(-1,46,-4,76,inn=-20); q = snap(t,[(0,0),(.55,1)]); y.face(t,0,-26,.03,(.1,-.7*(1-q)),nod=10*(1-q)); 
        for o,p in mo: a = (t*1.1+p)%1; o.location = (.16+.25*math.sin(a*7+p*5),-.5,1.25+.8*a)
        c.at((.05,-2.9+.2*t,1.6),(0,0,1.50),roll=3)
    return u
# ---------- the race
@shot(23.66, 24.74)
def s20():
    skyroad(); S = stands(); g = empty(None,(0,3.0,0)); [box((.18,.18,4.2),'#22262e',g,(3.0*s,0,2.1)) for s in (-1,1)]; bn = box((6.2,.16,1.0),RED,g,(0,0,3.9)); text('BIG DUMB RACE',.56,'#ffffff',g,(0,-.1,3.9)); y = you(loc=(0,-1.2,0),rz=180); c = Cam(30)
    def u(t, T): cheer(S,t); y.walk(t,8,20); y.root.location.y = -1.6+.8*t; y.face(t,0); c.at((.5,-6.6+.5*t,1.3),(0,0,2.05),roll=-3)
    return u
@shot(24.74, 26.84)
def s21():
    reset('#3a4f8a',.7); box((10,.1,8),'#3d5078',None,(0,1.2,0)); area((1,-3,2),(0,0,0),70,2); e = empty(None,(0,0,.2)); box((1.75,.05,.92),'#e6f4e0',e); box((1.68,.055,.84),'#bfe3b4',e); text('FIRST PRIZE',.14,'#24592c',e,(0,-.04,.28)); m = empty(e,(0,-.06,-.02)); text('$1,000,000',.25,'#1f7a3a',m); text('(WOW)',.09,'#24592c',e,(0,-.04,-.30)); sp = sparkles([(-.75,-.2,.75),(.75,-.2,.55),(.6,-.2,-.15)]); cyl(.16,.3,'#f3c75a',None,(0,-.05,.98),n=8,r2=.24,**GOLD); cyl(.05,.16,'#f3c75a',None,(0,-.05,.76),n=6,**GOLD); [box((.05,.04,.18),'#f3c75a',None,(.27*d,-.05,1.0),(0,20*d,0),**GOLD) for d in (-1,1)]; rn = random.Random(2); cf = [(box((.05,.012,.07),rn.choice(['#f2c230',RED,'#6cbf4b'])),rn.uniform(-1.2,1.2),rn.random()) for _ in range(26)]; c = Cam(38)
    def u(t, T):
        m.scale = (snap(t,[(0,3),(.66,1)],.1)*(1+.04*math.sin(t*13)) if t>.62 else .001,)*3; [setattr(o,'scale',(max(.001,abs(math.sin(t*5+i*1.4))),)*3) for i,o in enumerate(sp)]; e.rotation_euler = (0,R(3*math.sin(t*4)),0)
        for o,x,p in cf: q = (t*.6+p)%1; o.location = (x+.1*math.sin(q*12),-.4,2-3.6*q); o.rotation_euler = (q*9,q*7,p*6)
        sh = .05*math.sin(t*95)*max(0,1-(t-.7)*6)*(t>.7); c.at((.1+sh,lerp(t,-4.3,-3.55,0,2.1),.3),(0,0,.25+sh),roll=lerp(t,-4,3,0,2.1))
    return u
RC = (('#e2483d','1'),('#f2c230','7'),('#2f7fd8','99'))
@shot(26.84, 28.20)
def s22():
    skyroad(); S = stands(8); K = [Car((-1.75+1.75*i,.6+.5*(i%2),0),0,cc,False,n) for i,(cc,n) in enumerate(RC)]; sm = Smoke(8,'#d5d8de',.14); c = Cam(36)
    def u(t, T): cheer(S,t); [k.shake(t+i,1.2) for i,k in enumerate(K)]; sm.at(t,(0,2.6,.4),(0,0,1.0),1.3,1.6); c.at((lerp(t,-1.5,1.3,0,1.35),-4.4,1.15),(lerp(t,-.8,.6,0,1.35),0,.95),roll=-5)
    return u
def team(rz=0, y=None):
    g = Rig((0,1.25,0)); H = horse(loc=(0,-.85,0)); y = y or you(); sit(y); y.root.parent = g.b; y.root.location = (0,.05,-.58); return g, H, y
@shot(28.20, 29.68)
def s23():
    skyroad(); S = stands(9); g = Rig((.50,.25,0),-20); y = you(); sit(y); y.root.parent = g.b; y.root.location = (0,.05,-.58); H = horse(loc=(-.62,-.25,0),rz=-8); k = Car((2.5,1.6,0),0,*RC[0][:1],False,'1'); [box((.03,.03,.9),'#6e4a30',None,(-.15,-.1,.85),(0,70,20))]; c = Cam(34)
    def u(t, T): cheer(S,t); y.idle(t); y.a(1,46,4,40); y.a(-1,46,4,40); y.face(t,0,-16,.02,(0,0)); H.face(t,.5*max(0,math.sin(t*14)),-6,(.2,0),yaw=8); k.shake(t,1); c.at((lerp(t,.5,.1,0,1.4),-5.6+.35*t,1.45),(-.02,0,1.10),roll=3)
    return u
@shot(29.68, 30.80)
def s24():
    reset('#a9dcf5',.9); sun((45,12,20),2.2); p = empty(None,(0,0,0)); box((.62,.36,1.7),'#22262e',p,(0,0,.1)); box((.1,.1,3),'#3a3f48',p,(0,.1,-2)); L = []
    for i,(on,off) in enumerate((('#ff4a3a','#5a2622'),('#ffd03a','#5a4a1e'),('#4dff7a','#1f5a30'))): z = .62-.52*i; a = cyl(.21,.10,on,p,(0,-.20,z),(90,0,0),n=12,emit=1.6); b = cyl(.21,.10,off,p,(0,-.20,z),(90,0,0),n=12); L.append((a,b))
    cl = [ico((.6,.3,.3),'#ffffff',None,(-1.4+1.3*i,3,.9-.5*i),jit=.12,seed=i,emit=.2) for i in range(3)]; c = Cam(44)
    def u(t, T):
        s = 0 if t<.28 else (1 if t<.62 else 2); [(setattr(a,'hide_render',i!=s),setattr(b,'hide_render',i==s)) for i,(a,b) in enumerate(L)]; q = snap(t,[(0,0),(.62,1)],.1); c.at((.3,-3.9+.7*q,-.15),(0,0,.02),roll=-6+4*q)
    return u
@shot(30.80, 31.90)
def s25():
    skyroad(); S = stands(9); g = Rig((0,.2,0),0); y = you(loc=(0,.2,0)); sit(y); sm = Smoke(9,'#cfc8ba',.14); c = Cam(38); hoof = None
    def u(t, T):
        q = max(0,t-.42); a = min(1,q/.22); cheer(S,t); e = snap(q,[(0,0),(.001,1)],.16) if q>0 else 0; g.back.rotation_euler = (R(-88*a*a),0,0); g.b.location.z = .34-.22*e; g.arm[0].rotation_euler = (0,R(-82*a*a),0); g.arm[1].rotation_euler = (0,R(82*a*a),0); g.pl.rotation_euler = (0,R(-48*e),0)
        for i,w in enumerate(g.wheel): d = (-1,1)[i%2]; w.location = (d*(.90+2.2*q),(-.3 if i<2 else .4)-.6*q*(i<2),.24+.25*abs(math.sin(q*9))*max(0,1-1.4*q)); w.rotation_euler = (R(500*q),0,R(d*30*a))
        y.root.location.z = -.24-.22*e; y.a(1,46+80*a*(q<.4),14,30); y.a(-1,46+80*a*(q<.4),14,30); y.face(t,.8*(0<q<.45),-22,.05,(0,0),eye=1.15); sm.at(q*1.2,(0,-.3,.2),(0,-.1,.6),1,1.4,0<q<.75); sh = .05*math.sin(t*90)*max(0,1-q*5)*(q>0); c.at((.2+sh,-4.4,1.3),(0,0,.90+sh),roll=-4)
    return u
def gallopset(): skyroad(); S = stands(5.6); return S
@shot(31.90, 33.24)
def s26():
    S = gallopset(); H = horse(rz=90); y = you(rz=90); c = Cam(34); sm = Smoke(8,'#cfc8ba',.12); rp = box((.02,1.0,.02),'#6e4a30',None); cu = box((.7,.6,.14),'#d8604d',None)
    def u(t, T):
        X = -4+5.5*t; cheer(S,t); H.root.location = (X+.75,0,0); H.gallop(t,17); H.face(t,.5*max(0,math.sin(t*17)),14,(0,0),neck=14); y.root.location = (X-1.45,0,-.50+.10*abs(math.sin(t*15))); sit(y); cu.location = (X-1.45,0,.14+.10*abs(math.sin(t*15))); y.a(1,86,-4,6); y.a(-1,86,-4,6); y.tor.rotation_euler = (R(-16),0,0); y.face(t,.9,-20,.05,eye=1.2,blink=False); rp.location = (X-.55,0,1.02); rp.rotation_euler = (0,R(0),R(90)); sm.at(t*1.4,(X-1.9,0,.1),(-1.2,0,.4),1,.5); c.at((X-.05,-7.2,1.1),(X-.12,0,1.02),roll=-4)
    return u
@shot(33.24, 34.58)
def s27():
    S = gallopset(); K = [Car((0,1.7-.0*i,0),90,cc,False,n) for i,(cc,n) in enumerate(RC)]; H = horse(rz=90); g = H.shades(); D = []; c = Cam(32); sl = [box((1.6,.015,.02),'#ffffff',None,emit=.5) for _ in range(10)]; rn = random.Random(4); P = [(rn.uniform(-3,3),rn.uniform(.3,2.6),rn.random()) for _ in sl]
    def u(t, T):
        X = -6+8*t; cheer(S,t); H.root.location = (X,-.25,0); H.gallop(t,19); H.face(t,.7*abs(math.sin(t*12)),10,(0,0),neck=16); [(setattr(k.root,'location',(X+2.6+2.3*i-4.9*t,1.75,0)),k.shake(t+i,1)) for i,k in enumerate(K)]; [setattr(w,'rotation_euler',(R(-t*900),0,0)) for k in K for w in k.wheel.values()]
        for o,(x,z,p) in zip(sl,P): o.location = (X+3.5-7*((t*2.2+p)%1),-1.2,z)
        c.at((X+.15,-6.2,1.2),(X+.1,0,1.08),roll=4)
    return u
@shot(34.58, 35.36)
def s28():
    skyroad(); S = stands(7); g = empty(None,(0,2.2,0)); [box((.16,.16,3.6),'#22262e',g,(1.9*s,0,1.8)) for s in (-1,1)]; [box((.25,.1,.25),'#22262e' if (i+j)%2 else '#ffffff',g,(-1.875+.25*i,0,3.1+.25*j)) for i in range(16) for j in range(3)]; H = horse(); H.shades(); tp = [box((1.5,.02,.14),RED,None) for _ in (0,1)]; rn = random.Random(3); cf = [(box((.07,.015,.09),rn.choice(['#f2c230',RED,'#6cbf4b','#2f7fd8','#e86ab0']),None,emit=.2),rn.uniform(-2,2),rn.uniform(-1,2),rn.random()) for _ in range(46)]; c = Cam(36)
    def u(t, T):
        cheer(S,t); H.root.location = (0,lerp(t,4.0,.2,0,.75),0); H.gallop(t,18); H.face(t,.9,0,(0,0),neck=10); q = max(0,t-.2); [setattr(o,'location',(d*(.75+.5*q),H.root.location.y-.95+.3*q,1.25+.1*math.sin(t*20))) for o,d in zip(tp,(-1,1))]; [setattr(o,'rotation_euler',(0,R(d*12*math.sin(t*22)),R(d*40*min(1,q*5)))) for o,d in zip(tp,(-1,1))]
        for o,x,y,p in cf: a = (t*.8+p)%1; o.location = (x+.15*math.sin(a*12),y,3.6-3.6*a); o.rotation_euler = (a*12,a*9,p*6)
        c.at((.35,-4.3,.95),(0,.2,1.55),roll=-5)
    return u
def podium():
    skyroad(); S = stands(7); box((1.3,.9,.5),'#f3c75a',None,(0,.2,.25),**GOLD); text('1',.36,'#7a4b00',None,(0,-.27,.27)); return S
def cheque(par, loc, rot=(0,0,0), sc=1): e = empty(par,loc,rot); e.scale = (sc,)*3; box((1.3,.03,.58),'#e6f4e0',e); box((1.24,.035,.52),'#bfe3b4',e); text('$1,000,000',.19,'#1f7a3a',e,(0,-.025,.0)); return e
@shot(35.36, 36.44)
def s29():
    S = podium(); y = you(loc=(0,.2,.5)); g = y.shades(); ck = cheque(None,(0,-.2,2.9)); H = horse(loc=(1.05,.9,0),rz=-20); H.shades(); rn = random.Random(5); B = [(bill('100',None,sc=.75),rn.uniform(-1.3,1.3),rn.uniform(-.5,1.2),rn.random()) for _ in range(22)]; c = Cam(36)
    def u(t, T):
        cheer(S,t); y.a(1,160,-8,8); y.a(-1,160,-8,8); k = .05*abs(math.sin(t*12)); y.hip.location.z = .86+k; ck.location.z = 2.88+k; ck.rotation_euler = (0,R(4*math.sin(t*12)),0); y.face(t,.9,0,.05,tilt=6*math.sin(t*12)); H.face(t,.7*max(0,math.sin(t*15)),0,(0,0),tilt=5*math.sin(t*8))
        for o,x,yy,p in B: q = (t*.7+p)%1; o.location = (x+.1*math.sin(q*12),yy-.3,3.8-3.8*q); o.rotation_euler = (q*7+p*6,q*5,p*6)
        c.at((.15,-5.3+.5*t,1.3),(.08,0,1.85),roll=3)
    return u
# ---------- the twist
@shot(36.44, 37.68)
def s30():
    S = podium(); h = homie(loc=(0,1,0)); h.shades(); c = Cam(36,6)
    y = you(loc=(-.62,-.9,0),rz=150)
    def u(t, T): cheer(S,t*.2); q = lerp(t,0,1,0,1.05); h.root.location = (.35,lerp(t,-.2,-.9,0,1.1)+.0,0); h.walk(t,9,18 if t<1.05 else 1); h.face(t,0,6,.02); y.idle(t); y.a(1,8,8,10); y.a(-1,8,8,10); y.face(t,0,0,0,yaw=-20); c.at((.25,-4.3+.2*t,1.6),(.08,0,1.32),roll=-3)
    return u
@shot(37.68, 39.00)
def s31():
    S = podium(); h = homie(loc=(0,-.6,0)); g = h.shades(); c = Cam(56,4)
    def u(t, T): cheer(S,t*.2); h.idle(t,2); k = .5+.5*math.sin(t*15); h.a(1,62+5*k,-16,64,inn=-34); h.a(-1,62+5*k,-16,64,inn=-34); h.face(t,tk(T,(38.1,39.0)),0,.03,(0,0),tilt=-5); c.at((-.06,-3.3+.15*t,1.58),(0,-.6,1.50),roll=3)
    return u
@shot(39.00, 40.48)
def s32():
    S = podium(); h = homie(loc=(0,-.6,0)); g = h.shades(); c = Cam(60,4); ct = empty(None,(.14,-1.28,1.02),(0,4,0)); box((.50,.02,.23),'#fffaf0',ct); text('1 CAR',.085,'#22262e',ct,(0,-.014,.045)); text('0 HORSES',.08,RED,ct,(0,-.014,-.055))
    def u(t, T): h.idle(t); q = snap(t,[(0,0),(.20,1)]); h.a(1,20+34*q,10,30+30*q); ct.scale = (max(.001,q),)*3; ct.rotation_euler = (0,R(5+3*math.sin(t*6)),0); h.a(-1,24,14,60); g.location.z = .045-.085*snap(t,[(0,0),(.95,1)]); h.face(t,tk(T,(39.0,40.48)),snap(t,[(0,0),(.95,8)]),.03,(0,0),tilt=5*snap(t,[(0,0),(.95,1)])); c.at((.10,-3.35+.08*t,1.55),(.12,-.6,1.42),roll=-3)
    return u
@shot(40.48, 41.92)
def s33():
    skyroad(); S = stands(8); H = horse(loc=(.5,0,0),rz=90); H.shades(); H.chain(); h = homie(rz=90); h.shades(); y = you(loc=(-1.6,.8,0),rz=60); c = Cam(33)
    for d in (-1,1): h.l(d,62,58,24)
    def u(t, T):
        X = lerp(t,-.55,.75,0,1.45); cheer(S,t*.2); H.root.location = (X,0,0); H.walk(t,8); H.face(t,0,0,(0,0)); h.root.location = (X-.15,0,.42+.02*math.sin(t*16)); h.a(1,40,6,50); h.a(-1,70,24+8*math.sin(t*10),20); h.face(t,0,0,.03,yaw=-40); y.idle(t); y.a(1,60,10,30); y.a(-1,10,10,10); y.face(t,.0,-28,.03,(.3,0)); c.at((.0,-6.2,1.3),(-.06,0,1.30),roll=3)
    return u
@shot(41.92, 43.26)
def s34():
    skyroad(); S = stands(8); H = horse(loc=(.0,0,0),rz=180); h = homie(rz=180); ck = cheque(None,(0,0,1.0),sc=1.0); c = Cam(38,8); rn = random.Random(5); B = [(bill('100',None,sc=.6),rn.uniform(-.5,.5),rn.random()) for _ in range(9)]
    for d in (-1,1): h.l(d,62,58,24)
    def u(t, T):
        Y = .3+.9*t; cheer(S,t*.2); H.root.location = (0,Y,0); H.walk(t,8); H.face(t,0); h.root.location = (0,Y+.12,.42+.02*math.sin(t*16)); h.a(1,30,10,50); h.a(-1,30,10,50); h.face(t,0); ck.location = (0,Y-.28,1.66+.02*math.sin(t*16)); ck.rotation_euler = (R(-4),R(4*math.sin(t*8)),0)
        for o,x,p in B: q = (t*.9+p)%1; o.location = (x+.5*q*math.sin(p*9),Y-.4-1.3*q,1.8+.5*q-2.2*q*q); o.rotation_euler = (q*7,q*5,p*6)
        c.at((.2,-4.3,1.7),(.0,0,1.35),roll=-3)
    return u
@shot(43.26, 44.88)
def s35():
    skyroad(); S = stands(8); y = you(); c = Cam(56,4); w = [cyl(.24,.14,'#22262e',None,(-.55,.5,.24),(0,90,20),n=10)]
    def u(t, T): cheer(S,t*.2); y.idle(t); q = snap(t,[(0,0),(.35,1)]); y.a(1,40*q+12,14+14*q,50); y.a(-1,40*q+12,14+14*q,50); y.face(t,tk(T,(43.6,44.88)),-28,.04,(0,0),eye=1.1,tilt=4*math.sin(t*4)); c.at((.05,lerp(t,-3.2,-2.7,0,1.5),1.62),(0,0,1.54),roll=4)
    return u
@shot(44.88, 46.22)
def s36():
    skyroad(); S = stands(8); H = horse(loc=(0,.2,0),rz=150); c = Cam(44,8)
    def u(t, T): cheer(S,t*.2); H.walk(t,7) if t<.45 else None; q = snap(t,[(0,0),(.42,1)],.3); H.face(t,0,0,(0,0),yaw=-78*q,nyaw=-62*q,neck=-4*q,blink=t>1.0); c.at((-.15,-3.7+.2*t,1.65),(.05,.0,1.42),roll=-3)
    return u
@shot(46.22, 48.0)
def s37():
    skyroad(); S = stands(8); H = horse(loc=(0,.3,0)); H.chain(); g = H.shades(); c = Cam(62,6); sp = sparkles([(.30,-.7,2.0)])
    def u(t, T): cheer(S,t*.2); g.location.z = .10+.9*(1-snap(t,[(0,0),(.02,1)],.18)); H.face(t,tk(T,(46.22,47.5))*.9,0,(0,0),tilt=snap(t,[(0,0),(.1,-4),(.85,5)])); sp[0].scale = (max(.001,.6*math.sin(clamp((t-1.2)*2.2)*math.pi)),)*3; c.at((.03,-3.6+.2*t,1.72),(0,-.3,1.68),roll=2)
    return u
main()
