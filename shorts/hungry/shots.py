import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
RUST = '#b5673a'; CAR = '#6fa3a0'
borrow('trial','confetti','fall'); borrow('car','Car'); borrow('lend20','house_front')
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#e2483d'; INK = '#22262e'; PAPER = '#fbf8ef'; FC = ['#e2483d','#f2c230','#2f7fd8','#6cbf4b','#e86ab0','#e9773a','#8fd0ff']

# ---------- props
def shelf(x, y, rz=0, n=7, seed=1, rows=4):
    e = empty(None,(x,y,0),(0,0,rz)); rn = random.Random(seed); box((n*.34+.1,.10,2.35),'#dfe3e8',e,(0,.25,1.17))
    for r in range(rows):
        z = .16+.56*r; box((n*.34+.1,.5,.06),'#c3c9d1',e,(0,0,z)); cc = rn.choice(FC)
        for i in range(n): cc = rn.choice(FC) if i%3==0 else cc; h = .36+.06*(r+i//3)%.14; box((.27,.3,h),cc,e,(-.34*(n-1)/2+.34*i,-.02,z+.03+h/2)) if (i//3+r)%2 else cyl(.125,h*.9,cc,e,(-.34*(n-1)/2+.34*i,-.02,z+.03+h*.45)); 
    return e
def aisle(sign=True):
    reset('#dfe8f0',.6); box((14,16,.1),'#d9dde2',None,(0,2,-.05)); [box((.62,.62,.012),'#bcc4cf',None,(-3.1+1.24*i,-2+1.24*j,.004)) for i in range(6) for j in range(6)]; box((14,.1,4),'#f4e3c0',None,(0,3.6,2)); box((14,.06,.5),RED,None,(0,3.53,3.0))
    for s in (-1,1): [shelf(1.72*s,-.6+2.4*k,90*-s if s<0 else -90,7,seed=3+k+s) for k in range(2)]
    shelf(-1.1,3.1,0,6,9); shelf(1.1,3.1,0,6,12)
    if sign: q = empty(None,(0,2.0,2.95)); box((1.9,.05,.5),'#1f8a5b',q); text('MEGA MART',.24,'#ffffff',q,(0,-.035,.05)); text('BAD IDEAS: AISLE 1',.09,'#ffe14a',q,(0,-.035,-.15))
    area((.8,-3,3.4),(0,0,1.1),140,1.6); area((-.8,1.2,3.5),(0,1.4,0),70,1.5)
def cart(par=None, loc=(0,0,0), rz=0):
    """faces -Y; basket about .7 wide, 1.0 long, floor of basket at z=.55"""
    e = empty(par,loc,(0,0,rz)); g = '#aab3bf'
    for s in (-1,1):
        [box((.022,1.0,.022),g,e,(.35*s,0,.55+.1*i)) for i in range(5)]; [box((.022,.022,.42),g,e,(.35*s,-.5+.166*i,.75)) for i in range(7)]; [cyl(.07,.05,INK,e,(.30*s,y,.07),(0,90,0),n=8) for y in (-.45,.42)]; box((.03,.03,.5),g,e,(.30*s,.42,.32)); box((.03,.95,.03),g,e,(.30*s,0,.15)); box((.03,.03,.42),g,e,(.30*s,-.44,.34))
    for s in (-1,1): [box((.70,.022,.022),g,e,(0,.5*s,.55+.1*i)) for i in range(5)]; [box((.022,.022,.42),g,e,(-.35+.14*i,.5*s,.75)) for i in range(6)]
    box((.70,1.0,.02),g,e,(0,0,.54)); box((.78,.05,.05),RED,e,(0,.64,1.04)); [box((.03,.16,.03),g,e,(.34*s,.57,1.0)) for s in (-1,1)]; return e
def milk(par, loc, sc=1): e = empty(par,loc); e.scale = (sc,)*3; box((.22,.22,.36),'#ffffff',e,(0,0,.18)); box((.222,.222,.14),'#2f7fd8',e,(0,0,.14)); box((.22,.22,.12),'#ffffff',e,(0,0,.42),top=.12,topy=1); box((.05,.2,.06),'#ffffff',e,(0,0,.50)); text('MILK',.075,'#ffffff',e,(0,-.115,.14)); return e
def cheese(par, loc, r=.45, rot=(90,0,0)): e = empty(par,loc,rot); cyl(r,.26,'#ffc53d',e,n=14); cyl(r*1.01,.20,'#e9a020',e,n=14); [cyl(r*k,.27,'#d98f1a',e,(r*a,r*b,0),n=7) for a,b,k in ((.3,.35,.13),(-.4,.1,.16),(.1,-.45,.11),(-.1,.5,.08),(.55,-.15,.09))]; return e
def hotdog(par=None, loc=(0,0,0), sc=1): e = empty(par,loc); e.scale = (sc,)*3; box((.34,.15,.08),'#e6b06a',e,(0,0,0),top=.9); cyl(.045,.40,'#c9503f',e,(0,0,.055),(0,90,0),n=7); [box((.05,.02,.015),'#ffe14a',e,(-.13+.055*i,.012*(-1)**i,.10),(0,0,40*(-1)**i)) for i in range(6)]; return e
class Shark:
    """faces -Y, length about 2, centre at origin"""
    def __init__(s, par=None, loc=(0,0,0), rot=(0,0,0), sc=1, tag=None):
        s.root = e = empty(par,loc,rot); e.scale = (sc,)*3; c = '#7d93a8'; ico((.34,1.0,.32),c,e,sub=2,jit=.03,warp=lambda v:(v.x*(1-.45*max(0,v.y)),v.y,v.z*(1-.4*max(0,v.y)))); ico((.28,.86,.20),'#eef3f6',e,(0,-.06,-.13),sub=2,jit=.02)
        box((.06,.42,.42),c,e,(0,-.02,.42),(-24,0,0),top=.25); t = s.tail = empty(e,(0,.88,0)); box((.06,.24,.52),c,t,(0,.16,.22),(-32,0,0),top=.4); box((.06,.2,.38),c,t,(0,.13,-.16),(212,0,0),top=.4); s.fin = {}; s.eye = {}; s.pup = {}; s.brow = {}
        for d in (-1,1):
            f = s.fin[d] = empty(e,(.28*d,-.25,-.08)); box((.44,.24,.05),c,f,(.2*d,.05,0),(0,18*d,18*d)); k = s.eye[d] = empty(e,(.17*d,-.80,.15),(0,0,24*d)); cyl(.085,.07,'#f4f4f2',k,rot=(90,0,0)); p = s.pup[d] = empty(k,(0,-.04,0)); cyl(.04,.015,'#101014',p,rot=(90,0,0)); b = s.brow[d] = empty(e,(.17*d,-.88,.27)); box((.16,.04,.035),'#4d6072',b)
            [box((.012,.012,.11),'#4d6072',e,(.315*d,-.42+.07*i,.03)) for i in range(3)]
        s.jaw = empty(e,(0,-.78,-.10)); box((.30,.20,.05),'#eef3f6',s.jaw,(0,-.10,-.06)); box((.27,.18,.08),'#8c2030',s.jaw,(0,-.10,0)); [box((.035,.03,.05),'#ffffff',e,(-.10+.05*i,-.965,-.07),top=.1 if False else 1) for i in range(5)]
        if tag: q = empty(e,(.33,-.62,.34),(0,8,0)); box((.34,.02,.17),'#ffe14a',q); text(tag,.085,RED,q,(0,-.015,0))
    def face(s, t, brow=0, look=(0,0), talk=0):
        b = .1 if (t+.4)%2.1<.1 else 1
        for d in (-1,1): s.eye[d].scale = (1,1,b); s.pup[d].location = (look[0]*.04,-.04,look[1]*.04); s.brow[d].rotation_euler = (0,R(-brow*d),0); s.fin[d].rotation_euler = (0,R(d*10*math.sin(t*6)),0)
        s.jaw.rotation_euler = (R(25*talk),0,0); s.tail.rotation_euler = (0,0,R(16*math.sin(t*7)))
def heap(par, loc, n=60, seed=2, r=.42, h=.9):
    rn = random.Random(seed); out = []
    for i in range(n):
        z = h*(i/n); rr = r*(1-.75*z/h); a = rn.uniform(0,6.28); q = rr*math.sqrt(rn.random()); e = empty(par,(loc[0]+q*math.cos(a),loc[1]+q*1.2*math.sin(a),loc[2]+z),(rn.uniform(-35,35),rn.uniform(-35,35),rn.uniform(0,360))); k = i%5; c = rn.choice(FC)
        (box((.22,.13,.28),c,e) if k<2 else cyl(.08,.2,c,e) if k==2 else hotdog(e,sc=.8) if k==3 else ico(.11,rn.choice(['#e2483d','#6cbf4b','#e9773a']),e,jit=.05)); out.append(e)
    return out
def lady(vest=True, hc='#3a2a4a', old=False, **k):
    c = Char(skin='#8a5a3c',shirt='#f2ead9',pants='#3b4257',hair='#d8d8dd' if old else hc,style='afro',sleeve='long',shoes='#22222a',**k); [box((.17,.02,.50),RED,c.tor,(.14*d,-.140,.28)) for d in (-1,1)]; box((.15,.02,.07),'#ffffff',c.tor,(.13,-.155,.42)); text('BARB',.045,INK,c.tor,(.13,-.17,.42)); [ico(.035,'#f3b62b',c.head,(.25*d,-.01,-.10),**GOLD) for d in (-1,1)]; return c
def checkout(sky='#a9dcf5', amb=.55):
    reset('#cfd8e4',amb); room('#f0dfba','#c9ced6',back=2.6,base=RED); w = box((1.5,.05,1.3),sky,None,(.45,2.52,2.05),emit=.8); box((1.66,.04,1.46),'#ffffff',None,(.45,2.54,2.05)); box((.05,.06,1.3),'#ffffff',None,(.45,2.5,2.05))
    box((2.9,.72,.86),'#8a93a3',None,(0,-.45,.43)); box((3.0,.80,.06),'#3a4048',None,(0,-.45,.89)); box((2.9,.02,.14),RED,None,(0,-.82,.68)); q = empty(None,(-.62,2.5,2.35)); box((.6,.04,.5),'#1f8a5b',q); text('LANE',.13,'#ffffff',q,(0,-.03,.13)); text('1',.24,'#ffe14a',q,(0,-.03,-.09)); area((1.4,-3,3.2),(0,0,1.1),120,1.5); return w
def register(loc, amount, rz=0): e = empty(None,loc,(0,0,rz)); box((.40,.3,.26),INK,e,(0,0,.13),top=.9); q = empty(e,(0,-.02,.36)); box((.46,.06,.18),INK,q); T = text(amount,.11,'#7cf0a0',q,(0,-.035,0),emit=1); return T
def parking():
    reset('#a9dcf5',.8); sun((48,10,28),2.8); box((40,30,.1),'#5a5f6b',None,(0,4,-.05)); [box((.10,2.6,.02),'#f4f4f2',None,(-5.2+1.7*i,-.1,.012)) for i in range(8)]; box((12,1,3.6),'#f0dfba',None,(0,6.5,1.8)); box((12,.1,.8),RED,None,(0,5.96,3.3)); text('MEGA MART',.62,'#ffffff',None,(0,5.88,3.28)); box((1.9,.1,2.2),'#8fd0ee',None,(0,5.96,1.1),emit=.3); box((.06,.12,2.2),'#ffffff',None,(0,5.93,1.1)); [box((1.6,.1,1.3),'#8fc4dd',None,(x,5.96,1.4)) for x in (-3,3)]
def munch(y, t, sp=16): y.face(t,abs(math.sin(t*sp)),-6,.03,(0,-.2),nod=4*math.sin(t*sp))

# ---------- shots
@shot(0, 2.10)
def s01():
    aisle(); k = cart(None,(0,-.75,0)); heap(k,(0,.05,.60),70,2,.38,.95); s = Shark(k,(0,-.34,1.24),(-10,0,0),.68); y = you(loc=(0,.42,0)); c = Cam(33)
    def u(t, T): y.idle(t,2); y.a(1,52,2,30); y.a(-1,52,2,30); y.face(t,.5*env(T),-14,.05,(.3*math.sin(t*3),0),eye=1.12); s.face(t,-8,(.5*math.sin(t*4),0),.3*abs(math.sin(t*6))); k.rotation_euler = (0,R(1.2*math.sin(t*16)),0); y.root.location.z = .36; c.go(t,2.1,(.6,-5.0,1.9),(.25,-4.3,1.7),(0,-.4,1.22),3)
    return u
@shot(2.10, 3.17)
def s02():
    reset('#8fa3c8',.8); box((8,.1,9),'#3d5078',None,(0,.9,0)); area((1,-3,2),(0,0,0),75,2); e = empty(None,(0,0,0),(0,-4,0)); box((1.3,.03,1.9),'#fff3b0',e); text('SHOPPING LIST',.125,INK,e,(0,-.03,.70)); box((1.05,.02,.02),INK,e,(0,-.02,.58)); q = text('1. MILK',.26,'#2f5fb8',e,(0,-.03,.28)); z = text('(THAT IS IT)',.11,RED,e,(0,-.03,-.02)); box((.22,.16,.8),'#e8b48f',None,(.52,-.16,-1.15),(0,-12,0)); c = Cam(42)
    def u(t, T): q.scale = (pop(t,.1),)*3; z.scale = (pop(t,.5),)*3; c.go(t,1.07,(.2,-3.9,.1),(0,-3.4,.05),(0,0,-.05),-4)
    return u
@shot(3.17, 4.35)
def s03():
    reset('#39435c',.45); box((6,.1,5),'#2c3550',None,(0,1,1)); box((1.4,.8,.08),'#c3c9d1',None,(0,0,.70)); box((.5,.5,.7),'#c9ced6',None,(0,0,.33)); m = milk(None,(0,-.05,.74),1.9); area((0,-1.6,3.0),(0,0,1),110,.7); sp = sparkles([(-.45,-.4,1.65),(.48,-.3,1.25),(.38,-.3,1.95)]); c = Cam(44)
    def u(t, T): m.rotation_euler = (0,0,R(-14+26*t)); [setattr(o,'scale',(max(.001,math.sin(t*5+i*2)),)*3) for i,o in enumerate(sp)]; c.go(t,1.18,(.2,-4.0,1.5),(0,-3.4,1.45),(0,0,1.10),2)
    return u
@shot(4.35, 5.51)
def s04():
    aisle(False); y = you(); W = [box((.05,.02,.20),'#ffe14a',None,emit=.5) for _ in range(6)]; c = Cam(46,5)
    def u(t, T):
        g = math.sin(t*42)*(t>.45); y.a(1,40,-20,78,inn=-38); y.a(-1,40,-20,78,inn=-38); y.tor.rotation_euler = (R(4),R(2.5*g),0); y.face(t,0,-24,.05,(.05*g,-.8 if t>.45 else 0),nod=8*(t>.45),eye=1.1)
        for i,o in enumerate(W): d = 1 if i%2 else -1; j = i//2; o.location = (d*(.44+.04*g+.05*(j==1)),-.3,1.06+.13*(j-1)) if t>.45 else (0,0,-3); o.rotation_euler = (0,R(d*(90-35*(j-1))),0)
        c.go(t,1.16,(.1,-3.3,1.4),(0,-2.9,1.4),(0,0,1.30),-3)
    return u
@shot(5.51, 7.07)
def s05():
    aisle(False); y = you(); w = cheese(None,(0,-.42,1.02),.52); c = Cam(40,6)
    def u(t, T): k = snap(t,[(0,0),(.55,1)],.2); w.location = (0,-.40,2.9-1.9*k); w.rotation_euler = (R(90),R(6*math.sin(t*4)),0); y.a(1,58,34,34,inn=-34); y.a(-1,58,34,34,inn=-34); y.root.location.z = -.05*(.62<t<.75); y.face(t,.5*(t>.6)*abs(math.sin(t*9)),-20,.07,(0,-.2+.8*(1-k)),eye=1.2); c.go(t,1.56,(.2,-3.6,1.5),(.0,-3.2,1.45),(0,0,1.28),4)
    return u
@shot(7.07, 8.72)
def s06():
    aisle(); k = cart(None,(0,-.45,0)); y = you(loc=(0,.62,.0)); rn = random.Random(5); D = []
    for i in range(44): a = rn.uniform(0,6.28); rr = .30*math.sqrt(rn.random()); D.append((hotdog(None,(0,0,0),.95),rr*math.cos(a),-.45+1.3*rr*math.sin(a),.62+.022*i,rn.uniform(0,360),.02+.030*i))
    c = Cam(36)
    def u(t, T):
        for o,x,yy,z,r,d in D: q = clamp((t-d)/.24); o.location = (x,yy,z+2.4*(1-q)**1.5); o.rotation_euler = (R(30*(1-q)),R(200*(1-q)),R(r))
        s = math.sin(t*20); y.a(1,70+36*s,8,26); y.a(-1,70-36*s,8,26); y.face(t,.7*abs(math.sin(t*10)),-8,.06,(0,-.3),eye=1.25,tilt=5*s); y.root.location.z = .28; c.go(t,1.65,(-.4,-4.3,2.0),(-.1,-3.8,1.9),(0,-.1,1.30),-4)
    return u
@shot(8.72, 10.08)
def s07():
    aisle(); k = cart(None,(0,.1,0)); s = Shark(k,(0,-.2,1.16),(-6,0,0),.95,'$9,999'); y = you(loc=(0,1.25,.30)); c = Cam(36,8)
    def u(t, T): q = snap(t,[(0,0),(.45,1)],.2); s.root.location.z = 1.16+2.4*(1-q); k.location.z = -.03*(.5<t<.62); s.face(t,-14,(0,0),.5*abs(math.sin(t*9))*(t>.6)); y.a(1,150*q,20,20); y.a(-1,150*q,20,20); y.face(t,.9*q,-10,.07,eye=1.2); c.go(t,1.36,(.35,-4.2,1.7),(.1,-3.7,1.55),(0,0,1.28),5)
    return u
@shot(10.08, 11.53)
def s08():
    aisle(False); y = you(loc=(-.50,0,0),rz=42); s = Shark(None,(.42,.05,1.05),(-58,0,-32),.85); c = Cam(40,6)
    def u(t, T): y.idle(t); y.a(1,10,8,16); y.a(-1,10,8,16); y.face(t,tk(T,(10.0,11.4)),8,0,(.4,0),tilt=-5,yaw=snap(t,[(0,0),(.95,-34)])); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.7)) for d in (-1,1)]; s.face(t,-22,(-.6,.1),0); c.go(t,1.45,(.1,-3.6,1.5),(0,-3.2,1.5),(0,0,1.34),-2)
    return u
def till(sky, amb, heapn=46, old=False):
    w = checkout(sky,amb); l = lady(old=old,loc=(.10,.28,0)); y = you(loc=(-.66,-1.25,0),rz=165); T = register((.68,-.35,.92),'$412',-10); H = heap(None,(-.50,-.42,.96),heapn,4,.30,.62); it = box((.2,.14,.26),'#f2c230',None); return l, y, H, it, T
def scan(l, it, t, sp=9): s = math.sin(t*sp); l.a(-1,56+4*s,10-16*s,36); l.a(1,48,-4,50); it.location = (.02+.24*s,-.38,1.10+.04*abs(s)); it.rotation_euler = (0,R(12*s),R(30*s))
@shot(11.53, 12.81)
def s09():
    l, y, H, it, T = till('#a9dcf5',.55); sh = Shark(None,(-.62,-.40,1.66),(0,0,-70),.55); c = Cam(36)
    def u(t, T): l.idle(t); scan(l,it,t); l.face(t,0,0,0,(-.3,-.5),tilt=4); y.idle(t); y.a(1,6,6,10); y.a(-1,6,6,10); y.face(t); sh.face(t,-10,(.3,0)); c.go(t,1.28,(.5,-4.9,1.8),(.25,-4.4,1.7),(0,-.3,1.22),3)
    return u
@shot(12.81, 13.59)
def s10():
    reset('#39435c',.6); box((6,4,.1),'#3a4048',None,(0,0,0)); box((8,.1,6),'#2c3550',None,(0,2,2)); area((1,-2.6,3),(0,0,.5),80,1.5); box((1.1,.9,.05),'#101014',None,(0,0,.06)); la = box((.95,.03,.03),'#ff3a2a',None,(0,-.1,.10),emit=5); pl = point((0,-.1,.35),0,'#ff3a2a',.1); h = hotdog(None,(0,0,.6),1.6); sh = empty(None); box((.30,.3,.5),'#6cbf4b',sh); text('BEANS',.085,'#ffffff',sh,(0,-.16,.05)); T = [text(s,.22,'#7cf0a0',None,(0,1.4,2.05),emit=1.2) for s in ('$412','$1,893')]; box((1.5,.1,.5),INK,None,(0,1.5,2.05)); c = Cam(42)
    def u(t, T_): k = int(t>.38); q = (t%.38)/.38; x = -1.3+2.6*q; h.location = (x if k==0 else 5,0,.55); sh.location = (x if k else 5,0,.50); on = abs(q-.5)<.2; la.location.z = .10 if on else -1; pl.data.energy = 30*on; [setattr(o,'hide_render',i!=k) for i,o in enumerate(T)]; c.at((.1,-3.9,1.9),(0,.3,1.0),-3)
    return u
@shot(13.59, 14.85)
def s11():
    l, y, H, it, T = till('#26335e',.30); ms = mesh([(-.1,0,0),(.1,0,0),(0,0,.1)],[(0,1,2)],'#26335e'); mo = ico((.17,.02,.17),'#fff6d0',None,(.80,2.47,2.35),emit=2); st = [box((.03,.02,.03),'#ffffff',None,(-.15+.23*i,2.47,1.75+.5*((i*7)%5)/5),(0,45,0),emit=3) for i in range(5)]; y.root.location.x = -.62; c = Cam(36)
    def u(t, T): l.idle(t); scan(l,it,t); l.face(t,0,0,0,(-.3,-.5),tilt=-4); [setattr(l.eye[d],'scale',(1,1,l.eye[d].scale.z*.6)) for d in (-1,1)]; y.idle(t); y.tor.rotation_euler = (R(10),R(5*math.sin(t*2)),0); y.a(1,2,2,4); y.a(-1,2,2,4); y.face(t,nod=14); mo.location.z = 1.7+.7*clamp(t/.8); c.go(t,1.26,(-.2,-4.5,1.7),(.1,-4.3,1.7),(0,-.3,1.25),-3)
    return u
@shot(14.85, 16.26)
def s12():
    l, y, H, it, T = till('#ffc9a0',.6); y.root.location.x = -.95; v = cyl(.27,.42,'#ffffff',l.head,(0,.10,.05),n=10,r2=.20); [ico(.05,c,l.head,(-.14+.07*i,-.16,.27),jit=.1) for i,c in enumerate(('#ff9ab8','#ffffff','#ff9ab8','#ffffff','#ff9ab8'))]; g = Char(skin='#e8b48f',shirt='#22222a',pants='#22222a',hair='#3a2a1a',style='short',sleeve='long',loc=(.72,.55,0),rz=-14); box((.15,.02,.42),'#ffffff',g.tor,(0,-.137,.38),top=1.4); box((.14,.03,.05),INK,g.tor,(0,-.155,.56)); cf = confetti(36,4,1.3); c = Cam(36)
    def u(t, T): l.idle(t,2); scan(l,it,t,11); l.face(t,.8*(t>.4),-16,.05,(.4,0),tilt=6*math.sin(t*6),eye=1.1); g.idle(t,2); g.a(1,150,14,20); g.a(-1,20,30,40); g.face(t,.8*abs(math.sin(t*7)),-12,.05,(-.4,0)); y.face(t); y.a(1,4,4,8); y.a(-1,4,4,8); fall(cf,t+.5); c.go(t,1.41,(.5,-4.4,1.7),(.35,-4.0,1.7),(.16,0,1.28),3)
    return u
@shot(16.26, 17.75)
def s13():
    l, y, H, it, T = till('#c9d4e8',.55,20,True); y.beard('#c2562a',True); y.root.rotation_euler = (0,0,R(150)); q = empty(None,(.0,.9,2.42)); box((1.72,.03,.44),'#ffe14a',q); text('HAPPY',.13,INK,q,(0,-.03,.10)); text('RETIREMENT BARB',.125,RED,q,(0,-.03,-.09)); cf = confetti(20,6,1.2); c = Cam(36)
    def u(t, T): l.idle(t); k = snap(t,[(0,0),(.75,1)]); l.a(1,40+90*k,16+30*k,30-16*k); l.a(-1,40+90*k,16+30*k,30-16*k); l.face(t,.8*k,-10,.05*k,tilt=5*math.sin(t*9)*k,eye=1+.1*k); it.location = (0,-.4,1.05); q.scale = (pop(t,.5),)*3; fall(cf,t) if t>.5 else [setattr(o[0],'location',(0,0,-3)) for o in cf]; y.a(1,4,4,8); y.a(-1,4,4,8); y.face(t,yaw=30); c.go(t,1.49,(-.3,-4.6,1.8),(-.05,-4.2,1.75),(0,-.2,1.42),-3)
    return u
@shot(17.75, 19.10)
def s14():
    checkout(); m = Char(skin='#eab896',shirt='#f2ead9',pants='#3b4257',hair='#e0b24a',style='bangs',sleeve='long'); [box((.17,.02,.50),RED,m.tor,(.14*d,-.140,.28)) for d in (-1,1)]; box((.19,.02,.07),'#ffffff',m.tor,(.13,-.155,.42)); text('DAY 1',.045,INK,m.tor,(.13,-.17,.42)); m.root.location.y = .35; c = Cam(54,4)
    def u(t, T): m.idle(t); m.a(1,56,0,60); m.a(-1,56,0,60); m.face(t,tk(T,(18.7,19.1)),0,0,(0,0),tilt=-5,nod=3); [setattr(m.eye[d],'scale',(1,1,m.eye[d].scale.z*.55)) for d in (-1,1)]; c.go(t,1.35,(.1,-2.8,1.6),(0,-2.5,1.6),(0,0,1.47),3)
    return u
@shot(19.10, 20.54)
def s15():
    reset('#39435c',.7); box((8,.1,9),'#2c3550',None,(0,1.2,0)); area((1,-3,2),(0,0,0),70,2); e = empty(); box((1.55,.5,.72),INK,e,(0,.2,.40)); box((1.42,.04,.58),'#0d1a12',e,(0,-.07,.40)); q = empty(e,(0,-.10,.36)); text('$11,000',.33,'#7cf0a0',q,emit=1.4); text('TOTAL',.10,'#7cf0a0',e,(-.44,-.10,.60),emit=.8); z = empty(e,(0,-.1,-.72),(0,-4,0)); box((1.1,.03,.26),PAPER,z); text('BAG: +$0.10',.12,RED,z,(0,-.025,0)); box((1.2,.7,.3),'#3a4048',e,(0,.3,-.12)); c = Cam(42)
    def u(t, T): q.scale = (snap(t,[(0,2.4),(.1,1)],.1),)*3; z.scale = (pop(t,.95),)*3; s = .05*math.sin(t*90)*max(0,1-(t-.1)*5)*(t>.1); c.go(t,1.44,(-.2,-3.9,.3),(0,-3.3,.2),(s,0,.08+s),-3)
    return u
@shot(20.54, 22.17)
def s16():
    checkout(); y = you(loc=(0,-.05,0)); y.beard('#c2562a',True); q = empty(None,(.30,-.50,1.3)); box((.36,.01,.18),'#ffe14a',q); text('COUPON',.07,RED,q,(0,-.012,0)); sp = sparkles([(.12,-.55,1.52),(.52,-.55,1.38)]); c = Cam(52,4)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.55,1)]); y.a(1,20+52*k,2,20+66*k); y.a(-1,14,8,20); q.location = (.27,-.52,.80+.68*k); y.face(t,tk(T,(21.1,22.1)),8,.02,(0,0),tilt=6*k); [setattr(o,'scale',(.5*max(.001,math.sin(t*6+i*2))*(t>.7)+.001,)*3) for i,o in enumerate(sp)]; c.go(t,1.63,(.1,-2.9,1.55),(.04,-2.65,1.55),(.03,0,1.48),-3)
    return u
@shot(22.17, 24.46)
def s17():
    reset('#8fa3c8',.8); box((8,.1,9),'#3d5078',None,(0,.9,0)); area((1,-3,2),(0,0,0),75,2); e = empty(None,(0,0,.1),(0,3,0)); box((1.55,.03,1.25),'#ffe14a',e); [box((.10,.035,.02),INK,e,(-.68+.15*i,-.002,s*.57)) for i in range(10) for s in (-1,1)]; text('COUPON',.15,INK,e,(0,-.03,.42)); q = text('10 CENTS OFF',.19,RED,e,(0,-.03,.16)); text('GOOD UNTIL: 1987',.085,INK,e,(0,-.03,-.13)); m = empty(None,(0,-.12,.05),(0,-15,0)); box((1.5,.03,.44),RED,m); box((1.40,.035,.35),PAPER,m); text('EXPIRED',.28,RED,m,(0,-.03,0)); c = Cam(42)
    def u(t, T): m.scale = (snap(t,[(0,3),(1.48,1)],.1) if t>1.40 else .001,)*3; m.location.z = .22; s = .05*math.sin(t*90)*max(0,1-(t-1.5)*6)*(t>1.5); q.scale = (pop(t,.25),)*3; c.go(t,2.29,(.25,-4.0,.2),(0,-3.3,.05),(s,0,-.02+s),lerp(t,5,-1,0,2.2))
    return u
def sold(loc, sc=1): e = empty(None,loc); e.scale = (sc,)*3; box((1.05,.05,.46),RED,e); box((.96,.055,.38),'#ffffff',e); text('SOLD',.33,RED,e,(0,-.04,0)); return e
@shot(24.46, 25.61)
def s18():
    parking(); k = Car((.2,.5,0),-28,col='#d8a13a',rust=False); y = you(loc=(-.85,-.5,0),rz=20); m = sold((.25,-1.35,1.30),1.1); c = Cam(33)
    def u(t, T): m.scale = (snap(t,[(0,3),(.55,1.1)],.1) if t>.5 else .001,)*3; m.rotation_euler = (0,R(-9),0); y.idle(t); y.a(1,30,30,50,hand=-20); y.a(-1,4,6,10); y.face(t,.4*env(T),-22,.03,(.3,0),yaw=14); s = .03*math.sin(t*90)*max(0,1-(t-.58)*6)*(t>.58); c.go(t,1.15,(.2,-5.8,1.6),(.05,-5.2,1.5),(-.02+s,0,1.02),3)
    return u
@shot(25.61, 26.75)
def s19():
    reset('#a9dcf5',.75); sun((48,8,28),3); house_front(); y = you(loc=(-.55,-1.7,0),rz=12); m = sold((.42,-1.4,2.42),1.6); c = Cam(30)
    def u(t, T): m.scale = (snap(t,[(0,4),(.5,1.6)],.1) if t>.45 else .001,)*3; m.rotation_euler = (0,R(8),0); y.idle(t); y.a(1,50,20,110,hand=-20); y.a(-1,50,20,110,hand=-20); y.face(t,.8*(t>.5),-26,.06,(.3,.3),yaw=10,eye=1.15); s = .04*math.sin(t*90)*max(0,1-(t-.53)*6)*(t>.53); c.go(t,1.14,(-.2,-7.3,1.6),(0,-6.6,1.5),(0+s,0,1.38),-4)
    return u
@shot(26.75, 29.10)
def s20():
    parking(); heap(None,(.35,.9,.1),150,7,.95,1.9); sh = Shark(None,(.35,.55,2.20),(-10,0,-15),.85); w = cheese(None,(-.45,.1,.50),.48,(80,0,12)); y = you(loc=(-.25,-.95,0)); c = Cam(33)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(1.25,1)]); y.a(1,20+20*k,10+34*k,30+30*k,hand=-20); y.a(-1,20+20*k,10+34*k,30+30*k,hand=-20); y.face(t,.3*env(T),-20,.04,(.5*math.sin(t*3),0),yaw=18*math.sin(t*2.6)); sh.face(t,-10,(.4*math.sin(t*2),0)); c.go(t,2.35,(.5,-5.9,1.9),(.1,-5.2,1.75),(.05,0,1.30),2)
    return u
@shot(29.10, 31.44)
def s21():
    parking(); H = heap(None,(0,1.5,.05),110,7,1.15,1.9); y = you(loc=(0,-.1,0)); sit(y); y.root.location.z = -.72; rn = random.Random(3); F = [(hotdog(None,(0,0,0),.8) if i%2 else cyl(.08,.2,rn.choice(FC)),rn.uniform(-.9,.9),rn.random()) for i in range(10)]; c = Cam(36)
    def u(t, T):
        for i,o in enumerate(H): o.scale = (1 if i/len(H) > 0 and i < len(H)*(1-max(0,t-.3)/2.0) else .001,)*3
        s = math.sin(t*24); y.a(1,66+26*s,2,70); y.a(-1,66-26*s,2,70); munch(y,t,20)
        for o,x,p in F: q = (t*2.2+p)%1; o.location = (x*(1-q),.9*(1-q)-.35*q,.3+.70*q+1.1*q*(1-q)*2); o.rotation_euler = (q*8,q*6,p*6); o.scale = (.001 if q>.93 else 1,)*3
        c.go(t,2.34,(.2,-4.4,1.3),(0,-3.5,1.2),(0,0,.95),-3)
    return u
@shot(31.44, 32.53)
def s22():
    parking(); y = you(); s = Shark(None,(0,-1.0,1.52),(0,0,180),.62); c = Cam(44,8)
    def u(t, T): k = snap(t,[(0,0),(.35,.35),(.62,.7),(.85,1.25)],.12); s.root.location = (0,-1.05+.80*k,1.48); s.root.scale = (.62*(1-.45*min(1,k)),.62,.62*(1-.45*min(1,k))); s.tail.rotation_euler = (0,0,R(40*math.sin(t*30))); y.a(1,60,10,76,inn=-10); y.a(-1,60,10,76,inn=-10); y.face(t,1.5,-18,.08,(0,-.3),eye=1.3,blink=False,nod=-4); y.head.scale = (1+.10*math.sin(t*22)**2,1,1); c.go(t,1.09,(1.6,-2.9,1.7),(1.3,-2.6,1.65),(0,-.2,1.42),5)
    return u
@shot(32.53, 34.10)
def s23():
    parking(); y = you(loc=(0,0,0)); b = ico((.44,.42,.40),'#3f9a5c',y.tor,(0,-.16,.26),sub=2,jit=.02); ico(.03,'#2f7a46',y.tor,(0,-.585,.24)); g = y.shades(); [box((.2,.14,.02),random.Random(i).choice(FC),None,(-1.3+.37*i,-.3+.5*((i*3)%4)/4,.03),(0,0,i*40)) for i in range(8)]; c = Cam(40)
    def u(t, T): y.idle(t); k = 1+.03*math.sin(t*7); b.scale = (k,)*3; y.a(1,44,16,64,inn=-26,hand=10*math.sin(t*14)); y.a(-1,44,16,64,inn=-26); g.location.z = .045+.16*(1-snap(t,[(0,0),(.95,1)])); y.face(t,.25*(t>.95),-10,.05,(0,0),tilt=5*math.sin(t*3)); c.go(t,1.57,(.3,-4.0,1.3),(.1,-3.5,1.35),(0,0,1.22),3)
    return u
@shot(34.10, 35.41)
def s24():
    e = phoneui('#1d2433'); q = empty(e,(0,-.10,.38)); cyl(.34,.03,'#7b3fb5',q,rot=(90,0,0),n=12); h = homie(loc=(0,0,0)); h.head.parent = q; h.head.location = (0,-.06,-.03); h.head.scale = (.95,.35,.95); h.root.location = (0,0,-20); text('HOMEBOY',.17,'#ffffff',e,(0,-.09,-.14)); text('CALLING...',.09,'#9fb0d0',e,(0,-.09,.95)); A = [empty(e,(.32*d,-.12,-.86)) for d in (-1,1)]; [cyl(.16,.04,cc,a,rot=(90,0,0),n=12) for a,cc in zip(A,(RED,'#3fbf6a'))]; c = Cam(42)
    def u(t, T): k = math.sin(t*60)*(math.sin(t*9)>-.3); e.rotation_euler = (0,R(1.8*k),0); A[1].scale = (1+.14*math.sin(t*12),)*3; h.face(t,0,0,0,tilt=3*math.sin(t*5)); c.go(t,1.31,(.2,-4.0,.1),(0,-3.5,.05),(0,0,.0),-3)
    return u
@shot(35.41, 37.37)
def s25():
    reset('#c9b4e0',.55); room('#8a6fc0','#6b4a8a',back=2.2,base='#f2c230'); area((1.4,-3,3),(0,0,1.3),130,1.4); q = empty(None,(-.15,2.1,2.66),(0,-3,0)); box((.7,.04,.56),'#f2c230',q); text('WAITING',.12,INK,q,(0,-.03,.1)); text('FOR MILK',.12,INK,q,(0,-.03,-.1)); h = homie(); h.shades(); p = phone(h.hand[1],(-.03,-.06,-.06),(0,0,90),1.3); bw = empty(None,(-.30,-.50,1.02)); cyl(.10,.11,'#ffffff',bw,(0,0,.05),n=10,r2=.19); [ico(.035,'#f2c230' if i%2 else '#e9773a',bw,(.1*math.cos(i*1.1),.1*math.sin(i*1.1),.11)) for i in range(7)]; c = Cam(50,4)
    def u(t, T): h.idle(t); h.a(1,38,16,148,inn=-26); h.a(-1,52,8,50,hand=-50); bw.location.z = 1.02+.01*math.sin(t*6); h.face(t,tk(T,(35.8,37.3)),0,.03,(0,0),tilt=-6); c.go(t,1.96,(.05,-3.0,1.6),(0,-2.7,1.6),(0,0,1.45),3)
    return u
@shot(37.37, 38.47)
def s26():
    reset('#a9dcf5',.8); sun((40,10,28),2.8); box((12,12,.1),'#5a5f6b',None,(0,0,-.05)); rn = random.Random(5)
    for x,rz,cc in ((-.42,12,'#ffffff'),(.36,-14,'#ffe14a')):
        e = empty(None,(x,.1,0),(0,0,rz)); [box((.62,.02,.62),'#c9a06a',e,(0,.2*s,.31)) for s in (-1,1)]; [box((.02,.40,.62),'#b8905c',e,(.30*s,0,.31)) for s in (-1,1)]; box((.58,.38,.02),'#8a6a40',e,(0,0,.02)); text('EMPTY' if x<0 else 'ALSO',.13,INK,e,(0,-.215,.38)); text('' if x<0 else 'EMPTY',.13,INK,e,(0,-.215,.22))
    fb = [(ico(.02,'#8a6a40',None),rn.uniform(-1,1),rn.uniform(-.8,-.2)) for _ in range(12)]; [setattr(o,'location',(x,y,.02)) for o,x,y in fb]; fl = box((.05,.03,.02),INK,None); c = Cam(40)
    def u(t, T): a = t*9; fl.location = (.3*math.cos(a),-.2+.2*math.sin(a),.95+.1*math.sin(a*2)); c.go(t,1.1,(.2,-2.4,2.9),(0,-2.1,2.6),(0,.0,.18),3)
    return u
@shot(38.47, 39.56)
def s27():
    parking(); y = you(loc=(-.35,-.6,0),rz=172); c = Cam(36)
    def u(t, T): y.idle(t); y.a(1,4,6,8); y.a(-1,4,6,8); y.face(t,yaw=-12+14*snap(t,[(0,0),(.35,1)])); c.go(t,1.09,(-.2,-4.9,1.5),(0,-4.2,1.5),(.05,2,1.72),-3)
    return u
@shot(39.56, 40.90)
def s28():
    parking(); y = you(); c = Cam(70,3)
    def u(t, T): y.a(1,2,6,8); y.a(-1,2,6,8); k = snap(t,[(0,0),(.66,1)]); y.face(t,.5*k*env(T),-24*k,.08*k,(0,0),blink=False,eye=1+.35*k); c.go(t,1.34,(0,-3.2,1.5),(0,-1.9,1.6),(0,0,1.60),lerp(t,0,-7,0,1.3))
    return u
@shot(40.90, 42.02)
def s29():
    parking(); y = you(loc=(0,2.2,0),rz=180); D = [box((.95,.06,2.2),'#bfe6f5',None,(.475*s,5.85,1.1),emit=.2) for s in (-1,1)]; c = Cam(38)
    def u(t, T): y.root.location.y = 1.2+2.9*t/1.12; y.walk(t,10,26); y.face(t); k = snap(t,[(0,0),(.35,1)],.3); [setattr(o.location,'x',s*(.475+.9*k)) for o,s in zip(D,(-1,1))]; c.go(t,1.12,(.3,-3.6,1.5),(.1,-2.6,1.5),(0,4,1.42),2)
    return u
@shot(42.02, 44.40)
def s30():
    aisle(); y = you(loc=(-.10,-.1,0)); s = Shark(None,(.62,.55,1.42),(-30,0,-20),.85,None); W = [box((.05,.02,.18),'#ffe14a',None,emit=.5) for _ in range(4)]; c = Cam(40,6)
    def u(t, T):
        g = math.sin(t*44)*(t>1.05); y.a(1,40,-20,78,inn=-38); y.a(-1,40,-20,78,inn=-38); y.tor.rotation_euler = (R(3),R(2.2*g),0); k = snap(t,[(0,0),(1.05,1)]); y.face(t,0,-10-14*k,.05*k,(.9*snap(t,[(0,0),(1.45,1)]),-.7*k*(t<1.45)),blink=t<1,eye=1+.1*k,yaw=8*snap(t,[(0,0),(1.45,1)])); q = snap(t,[(0,0),(.55,1)],.25); s.root.location.x = 1.5-.88*q; s.face(t,-16,(-.5,-.1),.5*(t>1.5)*abs(math.sin(t*9)))
        for i,o in enumerate(W): d = 1 if i%2 else -1; j = i//2; o.location = (-.10+d*(.44+.03*g),-.35,1.0+.15*j) if t>1.05 else (0,0,-3); o.rotation_euler = (0,R(d*(75+35*(1-j))),0)
        c.go(t,2.38,(.1,-3.9,1.6),(.1,-3.2,1.5),(.12,0,1.33),lerp(t,4,0,0,2.3))
    return u
main()
