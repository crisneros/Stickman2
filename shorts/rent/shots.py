import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
start(__file__)
borrow('trial','confetti','fall','street'); borrow('tip','cafe','bar','cup','apron','staff'); borrow('hungry','parking')
BRN = '#6b4230'; CRM = '#fff4e0'; GH = '#dff2ff'
def flat(amb=.5, crack=True):
    """the whole apartment in one room: stove, shower and toilet"""
    reset('#b9c2a8',amb); room('#a3ad84','#8a7a5a',back=2.2,base='#d8cfae',ceil='#8f8f80'); rn = random.Random(6)
    if crack: [box((.03,.02,.34),'#6b7352',None,(-.72+.09*i,2.13,2.75-.24*i),(0,38*(-1)**i,0)) for i in range(4)]; [ico((.24,.02,.18),'#869068',None,(x,2.14,z),sub=2,jit=.15,seed=int(z*9)) for x,z in ((.2,2.75),(1.35,2.3))]
    box((.95,.65,.92),'#e8e8e2',None,(-1.05,1.75,.46)); box((.97,.67,.05),INK,None,(-1.05,1.75,.95)); [cyl(.13,.02,RED if i==0 else '#4a4a52',None,(-1.28+.45*(i%2),1.62+.28*(i//2),.985),n=10) for i in range(4)]; box((.7,.02,.45),'#3a4048',None,(-1.05,1.41,.42)); cyl(.17,.20,'#8b93a5',None,(-.83,1.62,1.09),n=10)
    area((1.3,-3,3.2),(0,0,1.1),125,1.5,'#fff0cc'); area((-1.5,-1.2,3),(0,.5,1.2),45,1,'#e8ffc8'); cyl(.01,.6,INK,None,(0,.5,2.95)); ico(.08,'#fff2b0',None,(0,.5,2.62),emit=3)
def showerhead(x=.0, y=1.2): cyl(.025,1.0,MET,None,(x,y+.5,2.45),(90,0,0)); cyl(.13,.07,MET,None,(x,y,2.40),n=10); cyl(.45,.10,'#f4f4f2',None,(x,y,.05),n=14)
def toilet(loc, rz=0, sc=1): e = empty(None,loc,(0,0,rz)); e.scale = (sc,)*3; cyl(.17,.34,'#ffffff',e,(0,0,.17),n=10,r2=.24); cyl(.25,.06,'#f4f4f2',e,(0,0,.37),n=12); cyl(.16,.065,'#8fd0ff',e,(0,0,.372),n=12); box((.50,.20,.42),'#ffffff',e,(0,.30,.56)); box((.54,.24,.05),'#f4f4f2',e,(0,.30,.79)); box((.10,.03,.03),MET,e,(-.14,.18,.68)); l = box((.46,.05,.46),'#ffffff',e,(0,.20,.62),(-12,0,0)); return e
class Ghost:
    """old-timey ghost landlord: sheet body, top hat, moustache; floats, faces -Y. Eyes about 1.55 high"""
    def __init__(s, loc=(0,0,0), rz=0, hat=True):
        s.root = empty(None,loc,(0,0,rz)); s.b = b = empty(s.root,(0,0,1.0)); k = dict(emit=.22); ico((.30,.27,.34),GH,b,(0,0,.52),sub=2,jit=.02,**k); cyl(.31,.55,GH,b,(0,0,.18),n=10,r2=.27,**k); cyl(.40,.40,GH,b,(0,0,-.26),n=10,r2=.31,**k); s.t = [cyl(.02,.24,GH,b,(.27*math.cos(i*1.05),.27*math.sin(i*1.05),-.54),n=6,r2=.13,**k) for i in range(6)]; s.arm = {}; s.eye = {}; s.pup = {}; s.brow = {}
        for d in (-1,1):
            a = s.arm[d] = empty(b,(.28*d,0,.25)); box((.13,.13,.42),GH,a,(0,0,-.17),top=.8,**k); ico(.085,GH,a,(0,0,-.40),**k); e = s.eye[d] = empty(b,(.11*d,-.25,.58),(0,0,12*d)); cyl(.075,.05,'#ffffff',e,rot=(90,0,0)); p = s.pup[d] = empty(e,(0,-.03,0)); cyl(.036,.012,'#101014',p,rot=(90,0,0)); w = s.brow[d] = empty(b,(.11*d,-.275,.70)); box((.13,.03,.03),'#8fa6b8',w)
        s.m = empty(b,(0,-.265,.36)); box((.11,.04,.07),'#31445a',s.m)
        for d in (-1,1): box((.13,.04,.04),'#8fa6b8',b,(.065*d,-.285,.435),(0,16*d,0),top=.9)
        if hat: cyl(.30,.03,'#2a2f3c',b,(0,0,.80),n=12); cyl(.20,.30,'#2a2f3c',b,(0,0,.96),n=12); cyl(.205,.06,RED,b,(0,0,.85),n=12)
    def go(s, t, talk=0, brow=0, look=(0,0), lift=0):
        b_ = .12 if (t+.5)%2.4<.1 else 1; s.b.location.z = 1.0+.05*math.sin(t*3.2)+lift; s.b.rotation_euler = (0,R(3*math.sin(t*2.3)),0); s.m.scale = (1,1,.4+1.8*talk)
        for d in (-1,1): s.eye[d].scale = (1,1,b_); s.pup[d].location = (look[0]*.035,-.03,look[1]*.035); s.brow[d].rotation_euler = (0,R(-brow*d),0)
        [setattr(o,'location',(o.location.x,o.location.y,-.54+.04*math.sin(t*5+i*1.5))) for i,o in enumerate(s.t)]
    def a(s, d, fwd=0, out=14): s.arm[d].rotation_euler = (R(-fwd),R(-out*d),0)
def yghost(**k):
    c = Char(skin=GH,shirt='#bfe0f4',pants=GH,hair='#9fd0ee',style='spiky',hood=True,sleeve='long',shoes=GH,**k); [o.__setattr__('hide_render',True) for d in (-1,1) for q in (c.leg[d],c.shin[d]) for o in q.children]; c.tl = [cyl(.19-.045*i,.26,GH,c.hip,(0,.02+.03*i*i,-.10-.20*i),(6*i,0,0),n=8,r2=.23-.045*i,emit=.2) for i in range(4)]; return c
def agent(**k): c = Char(skin='#eab896',shirt='#c9903a',pants='#6b4a36',hair='#3a2418',style='short',sleeve='long',shoes='#2a1a14',**k); box((.17,.02,.44),'#f5f5f5',c.tor,(0,-.137,.38),top=1.3); box((.07,.03,.34),PUR,c.tor,(0,-.15,.36),top=.7); c.stache('#3a2418'); return c
def lease(par, sc=1, extra=True): q = empty(par); q.scale = (sc,)*3; box((.44,.02,.58),PAPER,q); text('LEASE',.10,INK,q,(0,-.016,.20)); [box((.34,.008,.016),'#9aa0aa',q,(0,-.013,.11-.05*i)) for i in range(4)]; text('OWNER:',.05,INK,q,(0,-.016,-.11)); text('THE GHOST',.056,RED,q,(0,-.016,-.19)); return q
def block():
    """ugly building outside"""
    reset('#a9c4d4',.75); sun((48,12,28),2.5); box((40,40,.1),'#6a6f78',None,(0,0,-.05)); box((40,2,.14),'#b9b2a6',None,(0,1.3,.02)); box((3.2,2,5),'#8f8a6e',None,(0,3.2,2.5)); [box((.5,.06,.62),'#5a6a78' if (i+j)%3 else '#2a2f38',None,(-1.05+.7*i,2.18,1.9+1.0*j),(0,[0,5,-4][(i*j)%3],0)) for i in range(4) for j in range(3) if not(j==0 and i in (1,2))]; box((.8,.06,1.5),'#6b4a36',None,(0,2.17,.8)); [box((2.6,3,h),c_,None,(x,4.4,h/2)) for x,h,c_ in ((-3.3,6,'#e88f6a'),(3.3,6.6,'#7fa0d8'))]
    q = sign(None,(0,2.10,1.86),1.3,.40,YEL,('FOR RENT',.18,INK,.065),('$50 (DONT ASK)',.085,RED,-.11),rot=(0,-4,0)); return q

@shot(0, 1.98)
def s01():
    flat(); showerhead(.55,1.3); toilet((1.15,1.5,0)); y = you(loc=(-.10,-.5,0),rz=6); g = Ghost((.62,.45,.18),-12); b = [box((.30,.24,.24),'#b8864f',None,(-.72,-.35,.12+.25*i)) for i in range(2)]; sg = sign(None,(-.05,2.12,2.55),.8,.28,YEL,('$50 / MO',.13,RED,0)); c = Cam(36)
    def u(t, T): y.idle(t); both(y,20,16,40); y.face(t,.4*env(T),-16,.03,(-.2,0),yaw=-4); g.root.location.x = .95-.38*snap(t,[(0,0),(.9,1)],.3); g.go(t,0,0,(-.6,-.1)); both_ = [g.a(d,50,20) for d in (-1,1)]; c.go(t,1.98,(.2,-5.3,1.7),(.05,-4.6,1.6),(.10,0,1.28),3)
    return u
@shot(1.98, 3.39)
def s02():
    q = block(); c = Cam(38); cr = [ico((.05,.10,.05),INK,None,(-.9+.5*i,1.6,.17),seed=i) for i in range(3)]
    def u(t, T): q.scale = (snap(t,[(0,1.0),(.2,1.12)]),)*3; q.rotation_euler = (0,R(-4+2*math.sin(t*6)),0); [setattr(o,'location',(-1.2+.6*i+.5*t,1.1,.15+.01*abs(math.sin(t*30+i)))) for i,o in enumerate(cr)]; c.go(t,1.41,(.4,-5.0,1.2),(.1,-3.4,1.5),(0,2,1.72),-4)
    return u
@shot(3.39, 5.08)
def s03():
    flat(); y = you(loc=(.0,-.2,0)); c = Cam(52)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.7,1)]); both(y,34,10+20*k,80,hand=-20*k); y.face(t,tk(T,(4.15,5.0)),14*k,.02,(.5*math.sin(t*3),.4*(t<.7)),tilt=-7*k); c.go(t,1.69,(.1,-3.5,1.6),(0,-3.0,1.6),(0,-.2,1.46),3)
    return u
@shot(5.08, 7.00)
def s04():
    flat(); a = agent(); P = drops(a,8); k_ = empty(a.hand[1],(0,-.04,-.12)); cyl(.05,.015,'#f3b62b',k_,(0,0,0),(90,0,0),n=8,**GOLD); box((.02,.015,.12),'#f3b62b',k_,(0,0,-.09),**GOLD); c = Cam(56)
    def u(t, T): a.idle(t,2); a.a(1,50,16,90,hand=-10); a.a(-1,30,10,70); a.face(t,tk(T,(6.2,6.9)),-22,.05,(.9*math.sin(t*9),0),eye=1.05,tilt=4*math.sin(t*6)); sweat(P,t); c.go(t,1.92,(.1,-3.2,1.6),(0,-2.6,1.6),(0,0,1.52),-4)
    return u
@shot(7.00, 8.93)
def s05():
    street(); a = agent(rz=-72); d_ = puff(7,'#d9d4c8'); B = [bill('$1',None,(0,0,0),sc=.8) for _ in range(3)]; c = Cam(38)
    def u(t, T):
        x = 1.0-.9*t if t<.95 else .145-1.55*(t-.95); a.root.location.x = x; run(a,t,20 if t>.95 else 15); a.face(t,tk(T,(7.1,8.9)),-14,.03,(-.3,0),yaw=24)
        for i,o in enumerate(d_): q = (t*2.5+i/7)%1; o.location = (x+.35+.8*q,.1,.1+.25*q); o.scale = (.9*(1-q)+.01,)*3
        for i,o in enumerate(B): q = (t*1.3+i/3)%1; o.location = (x+.3+1.0*q,-.1,1.1+.3*math.sin(q*6)-.5*q); o.rotation_euler = (q*9,q*5,i)
        c.at((.2-.25*t,-5.1,1.5),(.05-.25*t,0,1.14),4)
    return u
@shot(8.93, 10.35)
def s06():
    flat(); showerhead(-.95,1.45); y = you(loc=(.55,-.1,0),rz=-50); W = [box((.014,.014,.14),'#6fc0f0',None,emit=.3) for _ in range(36)]; rn = random.Random(4); P = [(rn.uniform(-.14,.14),rn.uniform(-.14,.14),rn.random()) for _ in W]; S_ = [ico(.07,'#ffffff',None,jit=.1,seed=i) for i in range(6)]; c = Cam(40)
    def u(t, T):
        for o,(x,yy,q0) in zip(W,P): q = (t*2.2+q0)%1; o.location = (-.95+x*(1+q),1.4+yy,2.34-1.28*q)
        for k,o in enumerate(S_): q = (t*.9+k/6)%1; o.location = (-1.2+.1*k,1.3,1.1+.7*q); o.scale = (.4+1.0*q if q<.9 else .001,)*3
        y.idle(t); y.a(-1,60,20,20,hand=-20); y.a(1,10,6,16); y.face(t,.3,-20,.05,(-.4,0),yaw=18); c.go(t,1.42,(.3,-4.6,1.7),(-.05,-3.9,1.65),(-.20,.5,1.40),-3)
    return u
@shot(10.35, 11.66)
def s07():
    flat(); toilet((.28,.15,0),0,1.25); y = you(loc=(-.62,-.15,0),rz=40); pan = empty(None,(.28,-.0,.52)); cyl(.19,.05,INK,pan,n=12); box((.05,.34,.03),INK,pan,(.10,-.30,.0),(0,0,-20)); ico((.12,.11,.03),'#ffffff',pan,(0,0,.03)); ico(.045,'#ffc53d',pan,(.01,0,.055)); sign(None,(.55,2.12,2.2),.9,.3,PAPER,('OPEN PLAN',.13,INK,0)); c = Cam(42)
    def u(t, T): pan.rotation_euler = (0,R(5*math.sin(t*12)),0); pan.location.z = .50+.05*abs(math.sin(t*6)); y.idle(t); both(y,10,8,14); y.face(t,0,-24,.04,(.4,-.6),yaw=-8,nod=8); c.go(t,1.31,(.25,-4.2,2.0),(.05,-3.6,1.8),(-.10,.1,1.0),4)
    return u
@shot(11.66, 13.01)
def s08():
    flat(); y = you(loc=(-.28,-.4,0)); g = Ghost((.34,.35,.25),-6); c = Cam(46)
    def u(t, T): k = snap(t,[(0,0),(.55,1)],.3); g.root.location = (.36,.35,-1.5+1.75*k); g.go(t,0,0,(-.6,-.1)); g.a(1,90,20); g.a(-1,90,20); y.idle(t); both(y,10,6,14); y.face(t,0,-10-16*k,.04*k,(.9*k,.2*k),yaw=6*k,blink=False); c.go(t,1.35,(.1,-4.2,1.6),(.05,-3.7,1.6),(.05,0,1.44),-3)
    return u
@shot(13.01, 14.10)
def s09():
    flat(.3); g = Ghost((0,0,.05)); c = Cam(52); pl = point((0,-1.2,.6),30,'#b8e8ff',.2)
    def u(t, T): k = snap(t,[(0,0),(.35,1)],.1); g.go(t,.9*k,16,(0,0)); [g.a(d,30+120*k,30) for d in (-1,1)]; z = lerp(t,-3.9,-2.6,.2,.9); c.at((.03*math.sin(t*50)*k,z,1.55),(0,0,1.50),lerp(t,0,-7,.2,1))
    return u
@shot(14.10, 15.98)
def s10():
    reset('#6b5a48',.5); box((8,.1,5),'#7a4a3a',None,(0,.5,1.5)); [box((.02,.02,5),'#8a5a48',None,(-1.6+.2*i,.44,1.5)) for i in range(17)]; f = empty(None,(0,.38,1.58),(0,-3,0)); box((1.24,.08,1.5),'#c9943a',f,**GOLD); box((1.06,.09,1.32),'#d8c49a',f); g = Ghost((0,-.06,.70)); g.root.scale = (.55,.28,.55); q = sign(None,(0,.26,.66),.8,.20,'#c9943a',('1927 - STILL HERE',.07,INK,0)); area((1,-3,2.6),(0,0,1.5),90,1.2,'#ffe0b0'); c = Cam(50)
    def u(t, T): g.go(t,0,0,(.9*math.sin(t*2),0)); [g.a(d,10,8) for d in (-1,1)]; c.go(t,1.88,(.3,-3.0,1.5),(.0,-2.5,1.45),(0,.3,1.36),4)
    return u
@shot(15.98, 17.80)
def s11():
    flat(); g = Ghost((0,0,.05)); yo = empty(None); cyl(.07,.16,'#ffffff',yo,n=10,r2=.09); cyl(.092,.04,'#ff8ac0',yo,(0,0,.0),n=10); text('YOURS',.035,INK,yo,(0,-.095,.0)); sp = empty(None); box((.02,.02,.24),MET,sp); ico((.03,.015,.04),MET,sp,(0,0,.13)); D = [ico(.035,'#ffd8ea',None,jit=.1,seed=i) for i in range(5)]; box((.9,.7,.0101),'#8a7a5a',None,(0,0,.001)); c = Cam(54)
    def u(t, T):
        s = .5+.5*math.sin(t*9); g.go(t,.9*abs(math.sin(t*9)),-8,(0,-.4)); g.a(-1,80,-6); g.a(1,80+30*s,-8); yo.location = (-.18,-.46,1.22); sp.location = (.20-.07*s,-.48,1.24+.14*s); sp.rotation_euler = (0,R(-30),0)
        for i,o in enumerate(D): q = (t*1.1+i/5)%1; o.location = (.03*math.sin(i*3),-.20,1.25-1.1*q); o.scale = (1+.5*q,)*3
        c.go(t,1.82,(.1,-3.1,1.6),(0,-2.6,1.55),(0,0,1.44),-3)
    return u
@shot(17.80, 19.82)
def s12():
    flat(); y = you(loc=(-.46,-.3,0),rz=46); g = Ghost((.55,0,.05),-48); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.7,1)]); y.idle(t,2); y.a(1,40+48*k,4,10,hand=-60); y.a(-1,20,20,70); y.face(t,tk(T,(18.55,19.75)),24,0,(.3,0),yaw=-12); g.go(t,0,-6,(-.5,0)); [g.a(d,40,20) for d in (-1,1)]; c.go(t,2.02,(.15,-4.2,1.6),(.0,-3.5,1.6),(.02,0,1.46),3)
    return u
@shot(19.82, 21.66)
def s13():
    flat(.4); g = Ghost((0,0,.05)); c = Cam(56)
    def u(t, T): k = snap(t,[(0,0),(.85,1)]); g.go(t,tk(T,(20.6,21.6)),14*k,(0,0)); [g.a(d,40+30*k,10+34*k) for d in (-1,1)]; c.go(t,1.84,(0,-3.1,1.58),(0,-2.4,1.58),(0,0,1.54),lerp(t,0,-6,0,1.8))
    return u
@shot(21.66, 23.31)
def s14():
    flat(.45); g = Ghost((0,.25,.05)); q = lease(None,1.15); c = Cam(52)
    def u(t, T): g.go(t,0,10,(0,-.3)); k = snap(t,[(0,0),(.35,1)],.2); g.a(-1,30+50*k,-6); g.a(1,30+50*k,-6); q.location = (0,-.45,.60+.68*k); q.rotation_euler = (0,R(-5+3*math.sin(t*5)),0); c.go(t,1.65,(.05,-3.0,1.55),(0,-2.35,1.45),(0,0,1.38),-3)
    return u
@shot(23.31, 24.55)
def s15():
    flat(); y = you(loc=(0,-.2,0)); c = Cam(56)
    def u(t, T): z = snap(t,[(0,-3.6),(.42,-2.6)],.14); k = snap(t,[(0,0),(.42,1)]); y.idle(t,.5); both(y,74*k,26,112*k,hand=-20); y.face(t,.8*k,-24,.06*k,(0,0),eye=1+.2*k,blink=False); c.at((0,z,1.60),(0,-.2,1.54),5)
    return u
@shot(24.55, 26.05)
def s16():
    flat(.4); q = sign(None,(0,-.3,1.66),.98,.56,'#102a1c',('RENT',.13,'#ffffff',.17),rot=(0,-3,0),emit=.1); N = [text(s,.21,'#ff7a6a',q,(0,-.03,-.08),emit=.9) for s in ('$50','$500','$5,000')]; g = Ghost((.30,.2,.10),-14); c = Cam(50)
    def u(t, T): i = 0 if t<.45 else 1 if t<.85 else 2; [setattr(o,'scale',((1+.25*max(0,1-(t-[0,.45,.85][j])*7) if j==i else .001),)*3) for j,o in enumerate(N)]; g.go(t,0,12,(-.5,-.4),.25); g.a(-1,120,20); g.a(1,30,20); c.go(t,1.50,(.1,-3.3,1.6),(0,-2.7,1.55),(0,-.1,1.50),3)
    return u
@shot(26.05, 27.49)
def s17():
    cafe(); bar(); y = staff(loc=(-.12,.05,0)); q = sign(None,(.34,-.20,1.92),.42,.20,RED,('JOB #1',.085,'#ffffff',0),rot=(0,6,0)); K = [cup(None,(.25+.20*i,-.45,1.02),1.0) for i in range(3)]; c = Cam(44)
    def u(t, T): s = math.sin(t*18); y.idle(t,2); y.a(1,56+10*s,8,40,inn=-12); y.a(-1,56-10*s,8,40,inn=-12); y.face(t,.3,-10,.02,(.5*s,-.4),tilt=3*s); q.scale = (pop(t,.35),)*3; K[1].location.z = 1.02+.2*abs(math.sin(t*9)); c.go(t,1.44,(.2,-4.1,1.75),(.05,-3.6,1.7),(.03,0,1.40),-3)
    return u
@shot(27.49, 28.78)
def s18():
    street(); y = you(rz=70); h = y.head; cyl(.262,.12,RED,h,(0,0,.24),n=10,r2=.24); box((.34,.20,.03),'#a82820',h,(0,-.27,.19)); Z = empty(None); [(box((.44,.44,.07),'#e9d8b0',Z,(0,0,.09*i)),box((.445,.445,.02),RED,Z,(0,0,.09*i+.01))) for i in range(9)]; q = sign(None,(0,0,0),.50,.22,RED,('JOB #2, #3',.075,'#ffffff',0)); dg = []; P = drops(y,8); c = Cam(40)
    def u(t, T): x = -1.2+2.1*t; y.root.location.x = x; run(y,t,18); both(y,70,0,24,inn=-10); y.face(t,.7,-20,.04,(.3,.5),yaw=-20); Z.location = (x+.52,-.0,1.02+.03*abs(math.sin(t*18))); Z.rotation_euler = (0,R(4*math.sin(t*18)),0); sweat(P,t); q.location = (x+.05,-.4,2.12); q.scale = (pop(t,.25),)*3; c.at((x+.5,-4.9,1.4),(x+.12,0,1.30),4)
    return u
@shot(28.78, 30.11)
def s19():
    reset('#39446b',.5); room('#4a5688','#3a4060',back=1.8,base='#8fa0d0'); area((1.0,-3,2.8),(0,0,1.1),80,1.2,'#bcd0ff'); area((-1.4,-.6,2.6),(0,0,1.2),50,.8,'#ffb880'); box((1.7,.6,.85),WOOD,None,(0,-.35,.42)); y = you(loc=(0,.15,0)); [box((.34,.26,.02),PAPER,None,(-.55+.02*(i%3),-.35,.87+.022*i),(0,0,(i*37)%20-10)) for i in range(22)]; [box((.34,.26,.02),PAPER,None,(.58+.02*(i%3),-.35,.87+.022*i),(0,0,(i*41)%20-10)) for i in range(26)]; ck = empty(None,(0,1.72,2.35)); cyl(.34,.05,'#ffffff',ck,(0,0,0),(90,0,0),n=14); H = [empty(ck,(0,-.04,0)) for _ in range(2)]; box((.03,.02,.24),INK,H[0],(0,0,.11)); box((.04,.02,.17),RED,H[1],(0,0,.07)); [box((.10,.015,.03),'#8a5a78',y.head,(.10*d,-.245,-.03)) for d in (-1,1)]; c = Cam(50)
    def u(t, T): y.idle(t); H[0].rotation_euler = (0,R(900*t),0); H[1].rotation_euler = (0,R(120*t),0); both(y,56+10*math.sin(t*20),-6,50,inn=-10); y.face(t,0,-18,-.01,(0,-.5),nod=8+4*math.sin(t*3),tilt=4*math.sin(t*2)); squint(y,.5); c.go(t,1.33,(.1,-3.5,1.7),(0,-3.0,1.65),(0,0,1.40),-3)
    return u
@shot(30.11, 30.96)
def s20():
    street(); y = you(loc=(0,0,0)); S_ = [sparkles([(0,-.5,-9)])[0] for _ in range(4)]; c = Cam(40)
    def u(t, T): k = clamp(t/.42)**2; y.root.rotation_euler = (R(-88*k),0,0); y.root.location = (0,.2*k,.12*k+.06*abs(math.sin((t-.42)*14))*max(0,1-(t-.42)*4)*(t>.42)); both(y,20+140*k,20,10); y.face(t,0,0,.02,blink=False); [setattr(y.eye[d],'scale',(1,1,.12)) for d in (-1,1)]; [setattr(o,'location',(.34*math.cos(t*7+i*1.57),1.5+.1*math.sin(t*7+i*1.57),.62)) for i,o in enumerate(S_)]; [setattr(o,'scale',(.5 if t>.45 else .001,)*3) for o in S_]; c.go(t,.85,(.6,-4.4,2.3),(.4,-3.9,2.2),(0,.5,.82),-6)
    return u
def sky():
    reset('#8fc8f4',.95); sun((40,10,30),2.6); [ico((.8,.5,.34),'#ffffff',None,(x,yy,z),sub=2,jit=.12,seed=i) for i,(x,yy,z) in enumerate(((-1.5,3,.5),(1.7,4,1.3),(-.9,5,3.1),(1.4,5,3.6),(0,6,-.3),(.6,3.5,-.2),(-2.2,5,1.9)))]
@shot(30.96, 32.24)
def s21():
    street(); y = you(loc=(0,.2,.12)); y.root.rotation_euler = (R(-88),0,0); [setattr(y.eye[d],'scale',(1,1,.12)) for d in (-1,1)]; g = yghost(loc=(0,.6,0)); pl = point((0,-.4,1.2),20,'#b8e8ff',.2); c = Cam(40)
    def u(t, T): k = snap(t,[(0,0),(.25,1)],.45); g.root.location = (0,.55,-1.3+1.55*k+.04*math.sin(t*5)); g.idle(t); both(g,24+30*k,20+14*k,50,hand=-30); g.face(t,.5*(t>.5),-20,.05,(0,-.6*(t>.5)),tilt=3); c.go(t,1.28,(.3,-4.6,1.7),(.1,-4.0,1.65),(0,.4,1.30),3)
    return u
def fl(g, t, z=0, k=0): g.hip.rotation_euler = (R(k),0,0); g.root.location.z = z+.08*math.sin(t*4)
@shot(32.24, 33.02)
def s22():
    sky(); g = yghost(); q = sign(None,(.0,-.55,1.14),.66,.26,PAPER,('JOB',.15,INK,0)); x = box((.72,.02,.06),RED,q,(0,-.03,0),(0,-18,0)); c = Cam(50)
    def u(t, T): fl(g,t); both(g,64,-6,50,inn=-10); g.face(t,0,-14,.04,(0,-.3)); x.scale = (snap(t,[(0,.001),(.2,1)],.1),1,1); c.go(t,.78,(.1,-3.4,1.6),(0,-3.1,1.55),(0,0,1.38),-4)
    return u
@shot(33.02, 33.85)
def s23():
    sky(); g = yghost(); q = sign(None,(.0,-.55,1.14),.66,.26,PAPER,('BILLS',.15,INK,0)); x = box((.72,.02,.06),RED,q,(0,-.03,0),(0,18,0)); c = Cam(50)
    def u(t, T): fl(g,t+2); both(g,64,-6,50,inn=-10); g.face(t,.3,-16,.05,(0,0)); x.scale = (snap(t,[(0,.001),(.2,1)],.1),1,1); c.go(t,.83,(-.1,-3.1,1.55),(0,-2.9,1.55),(0,0,1.38),4)
    return u
@shot(33.85, 34.71)
def s24():
    sky(); g = yghost(); cf = confetti(44,3,1.3); c = Cam(44)
    def u(t, T): fl(g,t,.25*snap(t,[(0,0),(.2,1)])); both(g,160+8*math.sin(t*18),24,10); g.root.rotation_euler = (0,0,R(360*lerp(t,0,1,.1,.8))); g.face(t,1,-20,.06,(0,.2),eye=1.15); fall(cf,t+1,3.4,.5); c.go(t,.86,(.1,-4.6,1.3),(0,-4.1,1.45),(0,0,1.50),-5)
    return u
@shot(34.71, 36.02)
def s25():
    flat(); g = yghost(rz=-90+25); P = puff(8,'#cfe0d8'); w = box((.10,2.4,3.2),'#a3ad84',None,(-.05,.3,1.6)); box((.14,2.42,.12),'#d8cfae',None,(-.05,.3,.06)); y = None; c = Cam(40)
    def u(t, T): x = lerp(t,.85,-.75,.0,1.0); g.root.location = (x,-.15,.15+.05*math.sin(t*5)); g.hip.rotation_euler = (R(12),0,0); both(g,92,8,8,hand=-20); g.face(t,.6,-18,.05,(0,0),yaw=20); poof(P,t,(-.1,-.5,1.3),.42,.5,.5); c.go(t,1.31,(-.5,-4.9,1.7),(-.25,-4.4,1.65),(-.05,0,1.30),4)
    return u
def city():
    reset('#ffb98a',.8); sun((62,6,40),2.6,'#ffd9a8'); rn = random.Random(5); C = ['#8f6fb0','#a87fb8','#7f7fc0','#c98a9a','#6f78b0']
    for i in range(46): h = rn.uniform(1.0,4.2); x = rn.uniform(-9,9); yy = rn.uniform(2,22); box((1.3,1.3,h),C[i%5],None,(x,yy,h/2-4.2)); [box((.18,.02,.24),'#ffe9a0',None,(x-.35+.35*(k%3),yy-.66,h-4.2-.4-.5*(k//3)),emit=1.2) for k in range(6) if rn.random()<.7]
    box((60,60,.1),'#5a5088',None,(0,10,-4.3)); cyl(1.4,.1,'#fff0c0',None,(1.6,24,3.4),(90,0,0),n=16,emit=2)
@shot(36.02, 37.36)
def s26():
    city(); g = yghost(rz=-60); c = Cam(36); P = [ico((.07,.16,.05),INK,None,seed=i) for i in range(3)]
    def u(t, T): x = .9-1.3*t; g.root.location = (x*.6,0,.15+.10*math.sin(t*3)); g.hip.rotation_euler = (R(48),0,0); both(g,140,14,8); g.face(t,.7,-20,.05,(0,.3),yaw=20,nod=-40); [setattr(o,'location',(-.9+.45*i+.5*t,2,2.5+.2*i+.06*math.sin(t*9+i))) for i,o in enumerate(P)]; c.go(t,1.34,(.5,-5.0,2.3),(.2,-4.6,2.1),(0,0,1.15),-5)
    return u
@shot(37.36, 39.20)
def s27():
    city(); g = yghost(); H = [mesh([(0,0,-.07),(-.07,0,.02),(-.035,0,.06),(0,0,.03),(.035,0,.06),(.07,0,.02)],[(0,5,4,3,2,1)],'#ff6a9a',None,emit=.4) for _ in range(6)]; c = Cam(54)
    def u(t, T):
        fl(g,t); both(g,40,50+8*math.sin(t*3),30,hand=-40); g.face(t,.35,-26,.06,(0,.3),tilt=6*math.sin(t*2.5),blink=False); [setattr(g.eye[d],'scale',(1,1,.3)) for d in (-1,1)] if t>.8 else None
        for i,o in enumerate(H): q = (t*.6+i/6)%1; o.location = ((-.62+.09*(i%3)) if i<3 else (.44+.09*(i%3)),-.1,1.25+.9*q); o.scale = (min(1,4*q)*1.2,)*3
        c.go(t,1.84,(.1,-3.5,1.6),(0,-2.9,1.6),(0,0,1.48),3)
    return u
@shot(39.20, 41.12)
def s28():
    city(); g = yghost(loc=(-.12,0,0)); G = Ghost((.42,.55,-.1),-10); c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(.55,1)],.25); G.root.location = (1.4-.98*k,.45,-.05); G.go(t,0,0,(-.6,-.2)); G.a(-1,96+14*math.sin(t*16)*(t>.8)*(t<1.5),-26); G.a(1,10,14); fl(g,t); both(g,40,40-30*k,30); q = snap(t,[(0,0),(.95,1)]); g.face(t,0,-26,.06-.03*q,(.9*q,0),yaw=14*q,eye=1+.1*q,blink=False); c.go(t,1.92,(.1,-3.8,1.6),(.06,-3.3,1.6),(.08,0,1.46),-3)
    return u
@shot(41.12, 41.94)
def s29():
    city(); G = Ghost((0,.25,.05)); q = sign(None,(0,-.5,1.24),.74,.36,PAPER,('RENT DUE',.125,RED,.065),('$50,000',.10,INK,-.085)); c = Cam(56)
    def u(t, T): G.go(t,tk(T,(41.15,41.9)),16,(0,0)); [G.a(d,86,-4) for d in (-1,1)]; q.location.z = snap(t,[(0,.9),(.02,1.22)],.12); q.rotation_euler = (0,R(-4),0); c.go(t,.82,(0,-3.0,1.58),(0,-2.5,1.55),(0,0,1.44),lerp(t,0,-6,0,.8))
    return u
main()
