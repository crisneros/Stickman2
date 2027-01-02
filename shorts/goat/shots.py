import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
borrow('trial','confetti','fall','suit','street'); borrow('trial','goat'); borrow('lend20','sea'); _goat = goat
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#e2483d'; INK = '#22262e'; PAPER = '#fbf8ef'; GRN = '#1f9a55'; PUR = '#7b3fb5'; YEL = '#ffe14a'

class Goat:
    """wraps the free-trial goat: look(), chew(), legs"""
    def __init__(s, loc=(0,0,0), rz=0, sc=1.2, tag=None, par=None):
        s.root, s.b, s.h, s.j, s.L = _goat(loc, rz); s.root.scale = (sc,)*3; s.root.parent = par
        if tag: q = s.tag = empty(s.h,(.0,-.10,-.38),(0,-6,0)); box((.34,.02,.17),YEL,q); text(tag,.085,RED,q,(0,-.015,0))
    def look(s, t, talk=0, tilt=0, yaw=0, nod=0, chew=False):
        c = .35*max(0,math.sin(t*14)) if chew else 0; s.j.scale = (1,1,1+2.0*talk+1.6*c); s.h.rotation_euler = (R(nod),R(tilt+(3*math.sin(t*7) if chew else 0)),R(yaw)); s.b.location.z = .62+.008*math.sin(t*6)
    def trot(s, t, sp=14, am=32): [setattr(l,'rotation_euler',(R(am*math.sin(t*sp+p)),0,0)) for l,p in zip(s.L,(0,3.1,3.1,0))]
def desk(txt='BIG DEALS'): box((1.7,.7,.82),'#3a2a55',None,(0,-.65,.41)); box((1.82,.8,.06),'#5a4480',None,(0,-.65,.85)); q = empty(None,(0,-1.08,.60)); box((.9,.03,.26),YEL,q); text(txt,.13,INK,q,(0,-.025,0)); return q
def firm():
    reset('#bda9dc',.55); room('#5f4690','#4a3a66',back=2.4,base='#f2c230'); q = empty(None,(0,2.3,2.58)); box((2.0,.05,.58),'#2a1f45',q); text('HOMEBOY CAPITAL',.18,YEL,q,(0,-.035,.10)); text('EST. THIS MORNING',.105,'#ffffff',q,(0,-.035,-.13))
    e = empty(None,(-.85,2.32,1.70)); box((.86,.04,.66),'#ffffff',e); P = [(-.36,-.22),(-.18,-.12),(-.02,-.16),(.14,.06),(.34,.22)]; seg(e,P,GRN,.035); text('TRUST ME',.07,INK,e,(-.16,-.03,.24)); area((1.4,-3,3),(0,0,1.2),135,1.4); area((-1.6,-1,3),(0,.4,1.2),50,1,'#ffd9a8')
def seg(par, P, col, w=.05, y=-.03, **k):
    out = []
    for (a,b),(c,d) in zip(P,P[1:]): L = math.hypot(c-a,d-b); o = box((L+w*.6,.02,w),col,par,((a+c)/2,y,(b+d)/2),(0,-math.degrees(math.atan2(d-b,c-a)),0),**k); out.append(o)
    return out
def yard():
    reset('#a9dcf5',.78); sun((46,10,30),2.9); box((40,40,.1),'#6fb052',None,(0,4,-.05)); box((1.2,7,.02),'#bdb6ab',None,(.0,-3,.01)); box((3.4,2.4,2.1),'#e9d3a8',None,(0,2.2,1.05)); [box((3.42,.02,.02),'#cdb585',None,(0,.99,.3+.3*i)) for i in range(6)]
    mesh([(-1.95,.75,2.05),(1.95,.75,2.05),(-1.95,3.6,2.05),(1.95,3.6,2.05),(-1.95,2.2,3.15),(1.95,2.2,3.15)],[(0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5),(0,2,3,1)],'#b8553f'); box((.75,.06,1.55),'#3f6ea8',None,(-.55,.97,.78)); ico(.04,'#f3b62b',None,(-.28,.92,.75)); box((.95,.06,.80),'#ffffff',None,(.75,.97,1.20)); box((.82,.07,.68),'#8fc4dd',None,(.75,.96,1.20)); box((.35,.35,.9),'#9a6a50',None,(1.15,2.6,3.15))
    for x in (-2.6,2.7): cyl(.14,1.2,'#7a5636',None,(x,2.6,.6)); ico((.8,.8,.9),'#4f8a45',None,(x,2.6,1.9),sub=2,jit=.09,seed=int(x*3)+9)
ROOF = (0,2.2,3.15)
def chart(title, P, val, vc=GRN, col=GRN):
    reset('#4d5a78',.9); e = empty(); box((8,.1,9),'#101a30',None,(0,.8,0)); [box((.012,.02,5),'#2b3a5c',None,(-1.2+.3*i,.7,0)) for i in range(9)]; [box((4,.02,.012),'#2b3a5c',None,(0,.7,-1.5+.3*i)) for i in range(13)]; area((1,-3,2),(0,0,0),70,2)
    text(title,.17,'#ffffff',e,(0,-.05,1.24)); L = seg(e,P,col,.07,emit=.9); v = empty(e,(0,-.08,.90)); text(val,.28 if len(val)<11 else .225,vc,v,emit=.8); return e, L, v
def grow(L, t, T0, T1):
    n = len(L); p = clamp((t-T0)/(T1-T0))*n
    for i,o in enumerate(L): o.scale = (max(.001,clamp(p-i)),1,1)
def sweat(c, t, P):
    for i,o in enumerate(P): q = (t*1.6+i/len(P))%1; d = 1 if i%2 else -1; o.location = (d*(.20+.22*q),-.20,.14+.20*q-.55*q*q); o.scale = (min(1,5*q),)*3
def drops(c, n=6): return [ico((.025,.025,.04),'#6fc0f0',c.head,emit=.15) for _ in range(n)]

@shot(0, 2.38)
def s01():
    firm(); desk(); h = homie(loc=(.42,-.05,0),rz=-12); h.shades(); y = you(loc=(-.52,-1.45,0),rz=150); b = bill('$100',None,(-.10,-1.02,1.22),(0,-6,0),1.25); c = Cam(36)
    def u(t, T): h.idle(t); h.a(1,40,24,80,inn=-20); h.a(-1,54+4*math.sin(t*7),-6,40,hand=-60); h.face(t,0,0,.03,(-.4,0),yaw=-16,tilt=5*math.sin(t*3)); y.idle(t); k = snap(t,[(0,0),(.5,1)]); y.a(1,10+56*k,0,14+14*k); y.a(-1,6,6,10); y.face(t,yaw=14); b.location = (-.14+.10*k,-1.05,.95+.28*k); c.go(t,2.38,(.4,-5.1,1.85),(.12,-4.5,1.7),(.0,-.3,1.34),2)
    return u
@shot(2.38, 3.73)
def s02():
    firm(); y = you(); b = bill('$100',None,(.0,-.62,1.2),(0,-4,0),1.7); c = Cam(52,5)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.40,1)]); y.a(1,50+14*k,-10,54,inn=-8); y.a(-1,50+14*k,-10,54,inn=-8); b.location = (0,-.62-.06*k,1.02+.16*k); b.rotation_euler = (0,R(-4+3*math.sin(t*16)),0); y.face(t,.3*env(T),-22,.04,(0,-.5+.5*k),tilt=4); c.go(t,1.35,(.1,-3.0,1.6),(0,-2.75,1.55),(0,0,1.38),-3)
    return u
@shot(3.73, 5.26)
def s03():
    firm(); h = homie(); g = h.shades(); c = Cam(56,4); sp = sparkles([(.24,-.5,1.82)])
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.55,1)]); h.a(1,40+16*k,10+28*k,90-20*k,hand=-30); h.a(-1,40+16*k,10+28*k,90-20*k,hand=-30); h.face(t,tk(T,(4.3,5.2)),0,.03,(0,0),tilt=-7*k); g.location.z = .045; sp[0].scale = (.6*max(.001,math.sin((t-1.0)*6))*(t>1.0)+.001,)*3; c.go(t,1.53,(.1,-2.8,1.6),(0,-2.45,1.6),(0,0,1.52),4)
    return u
@shot(5.26, 6.21)
def s04():
    yard(); g = Goat((0,-.6,0),-10,1.25,'$100'); cf = confetti(18,3); c = Cam(36); h = homie(loc=(-.95,.3,0),rz=26); h.shades()
    def u(t, T): k = snap(t,[(0,0),(.35,1)],.16); g.root.location.z = 2.6*(1-k); g.root.scale = (1.25,1.25,1.25*(1-.25*(.50<t<.58))); g.look(t,.8*(t>.55)*max(0,math.sin(t*20)),tilt=6); h.a(1,70,30,20,hand=-20); h.a(-1,10,10,20); h.face(t,0,0,.03,(.4,-.3)); c.go(t,.95,(.3,-4.6,1.4),(.1,-4.2,1.25),(-.1,-.4,.95),-4)
    return u
@shot(6.21, 8.80)
def s05():
    yard(); h = homie(loc=(-.40,0,0),rz=6); h.shades(); g = Goat((.30,-.15,0),-16,1.15,'$100'); q = empty(None,(.20,-.95,.58),(0,-5,0)); box((.50,.02,.21),GRN,q); text('ASSET',.13,'#ffffff',q,(0,-.016,0)); c = Cam(44,8)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(1.70,1)]); h.a(1,24,42,24,hand=-10); h.a(-1,30+30*k,20+24*k,70-20*k,hand=-30); h.face(t,tk(T,(6.75,7.6),(7.62,8.7)),6*k,.02,(.1,0),tilt=5*math.sin(t*4)); g.look(t,0,tilt=4,chew=True); q.scale = (pop(t,1.78),)*3; g.tag.scale = (.001 if t>1.78 else 1,)*3; c.go(t,2.59,(.2,-3.9,1.5),(.05,-3.3,1.45),(.06,0,1.30),3)
    return u
@shot(8.80, 10.19)
def s06():
    yard(); y = you(); c = Cam(56,4)
    def u(t, T): y.idle(t); y.a(1,36,26,84,hand=-40); y.a(-1,36,26,84,hand=-40); y.face(t,tk(T,(9.4,10.15)),10,0,(0,0),tilt=-8*snap(t,[(0,0),(.6,1)])); y.brow[1].location.z += .035; c.go(t,1.39,(.1,-2.85,1.55),(0,-2.6,1.6),(0,0,1.48),-3)
    return u
@shot(10.19, 11.65)
def s07():
    yard(); h = homie(); h.shades(); ar = empty(None,(-.34,-.3,1.5)); box((.10,.03,.34),GRN,ar,(0,0,-.10),emit=.3); mesh([(-.16,0,.06),(.16,0,.06),(0,0,.28)],[(0,1,2)],GRN,ar,emit=.3); c = Cam(54,4)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.95,1)]); h.a(1,40+70*k,24,60-40*k,hand=-20); h.a(-1,30,20,80); h.face(t,tk(T,(10.75,11.5)),-6*k,.03+.03*k,(0,.6*k),nod=-7*k); ar.scale = (pop(t,.98),)*3; ar.location.z = 1.45+.25*clamp((t-.98)*2); c.go(t,1.46,(.05,-2.9,1.55),(.05,-2.6,1.6),(.04,0,1.52),4)
    return u
@shot(11.65, 13.04)
def s08():
    yard(); y = you(loc=(-.95,-1.0,0),rz=150); g = Goat((.55,.55,0),180,1.2); P = [ico(.10,'#e9e0d2',None,jit=.15,seed=i) for i in range(8)]; c = Cam(32)
    def u(t, T):
        k = clamp((t-.30)/.85); z = 2.35*k; g.root.location = (.55,.62,z); g.root.rotation_euler = (R(-84*snap(t,[(0,0),(.22,1)])),0,R(180)); g.trot(t,26,46); g.look(t,.5,nod=-20); y.a(1,10+60*k,14,20); y.a(-1,10+60*k,14,20); y.face(t,nod=-22*k,yaw=14)
        for i,o in enumerate(P): q = clamp((t-.25-.1*i)*1.8); o.location = (.55+.3*math.sin(i*2.3)*q,.3,.1+2.3*clamp((.1*i)/.8)+.1*q); o.scale = (max(.001,math.sin(math.pi*q)),)*3
        c.go(t,1.39,(.3,-6.0,1.3),(.1,-6.0,1.9),(0,.4,1.0+1.1*k),lerp(t,-3,4,0,1.3))
    return u
@shot(13.04, 14.00)
def s09():
    yard(); g = Goat((.1,2.2,3.15),-20,1.35); y = you(loc=(-.6,-.9,0),rz=165); c = Cam(33)
    def u(t, T): g.look(t,0,chew=True); y.a(1,120,18,20); y.a(-1,20,16,20); y.face(t,nod=-20); c.go(t,.96,(-.3,-6.6,1.5),(-.1,-6.1,1.6),(0,1,2.10),3)
    return u
@shot(14.00, 15.03)
def s10():
    yard(); g = Goat(ROOF,-4,1.3); w = empty(None,(.40,1.4,3.72),(0,6,0)); box((.52,.02,.24),'#ffffff',w); text('NO.',.17,INK,w,(0,-.016,0)); c = Cam(50,8)
    def u(t, T): g.look(t,0,yaw=26*math.sin(t*9)*(t<.72),chew=t>.75); w.scale = (pop(t,.45),)*3; c.go(t,1.03,(.3,-2.1,3.9),(.15,-1.6,4.05),(.12,2,4.15),-3)
    return u
@shot(15.03, 16.32)
def s11():
    yard(); g = Goat((.55,2.2,3.15),-20,1.3); r = Char(skin='#c98d63',shirt='#3b5ea8',pants='#3b4257',hair='#2b1b14',style='bangs',sleeve='long',loc=(-.15,-1.1,0)); suit(r); m = empty(r.hand[1],(0,-.05,-.07),(-20,0,0)); cyl(.022,.24,INK,m,(0,0,0)); ico(.05,INK,m,(0,0,.15)); box((.10,.10,.08),RED,m,(0,0,.07)); lt = empty(None,(0,-1.75,.45),(0,0,0)); box((1.55,.02,.17),RED,lt,(0,0,.11)); text('BREAKING NEWS',.10,'#ffffff',lt,(-.02,-.016,.11)); box((1.55,.02,.19),'#ffffff',lt,(0,0,-.07)); text('GOAT GOES UP',.13,INK,lt,(0,-.016,-.07)); c = Cam(33)
    def u(t, T): r.idle(t); r.a(1,44,-6,98,inn=-14); k = snap(t,[(0,0),(.55,1)]); r.a(-1,20+90*k,-10+36*k,20,hand=-10); r.face(t,.25+.6*env(T),-8,.05,(0,0),tilt=3*math.sin(t*5)); g.look(t,0,chew=True); lt.location.x = 2.2*(1-snap(t,[(0,0),(.15,1)],.2)); c.go(t,1.29,(.1,-5.5,1.7),(.0,-5.3,1.75),(.05,0,1.80),2)
    return u
@shot(16.32, 18.08)
def s12():
    street(); rn = random.Random(4); A = []; SK = ['#e8b48f','#8a5a3c','#c98d63','#eab896']; SC = ['#e2483d','#2f7fd8','#f2c230','#e86ab0','#e9773a','#6fa8a0']
    for i,(x,y) in enumerate(((-.62,-.4),(.60,-.5),(0,.35),(-1.0,.9),(1.0,.9),(-.45,1.7),(.5,1.7))): p = Char(skin=SK[i%4],shirt=SC[i%6],pants='#3b4257',hair=('#2b1b14','#a8482a','#d8b04a','#20140f')[i%4],style=('short','bangs','afro')[i%3],sleeve='long',loc=(x,y,0),rz=-14*x); g = Goat((x+.05,y-.34,.72),90 if i%2 else -90,.62); A.append((p,g,rn.random()*6))
    q = empty(None,(0,1.9,3.0),(0,3,0)); box((2.1,.05,.66),YEL,q); text('GOATS: $5,000',.23,INK,q,(0,-.035,.10)); text('(LIMIT 9)',.13,RED,q,(0,-.035,-.18)); c = Cam(34)
    def u(t, T):
        for p,g,f in A: z = .07*abs(math.sin(t*10+f)); p.hip.location.z = .86+z; p.a(1,54,-8,64,inn=-6); p.a(-1,54,-8,64,inn=-6); p.face(t,.8*abs(math.sin(t*9+f)),-14,.05,(0,0),eye=1.12,tilt=5*math.sin(t*7+f)); g.root.location.z = .78+z; g.look(t+f,.6*max(0,math.sin(t*11+f*2)))
        c.go(t,1.76,(.4,-5.6,1.9),(.1,-4.9,1.9),(0,.3,1.50),-3)
    return u
UP1 = [(-.62,-.95),(-.42,-.80),(-.28,-.88),(-.08,-.45),(.08,-.55),(.28,.05),(.40,-.10),(.52,.18)]
@shot(18.08, 20.40)
def s13():
    e, L, v = chart('GOAT COIN' if False else 'GOAT STOCK',[(a,b) for a,b in UP1],'$1,000,000'); c = Cam(42); g = Goat((0,0,0),90,.45,par=e)
    w = empty(e,(0,-.08,.90)); text('$100',.30,'#ffffff',w,emit=.4)
    def u(t, T):
        grow(L,t,.15,1.25); k = clamp((t-.15)/1.1)*7; i = min(6,int(k)); f = k-i if k<7 else 1; a, b = UP1[i], UP1[i+1]; g.root.location = (a[0]+(b[0]-a[0])*f,-.15,a[1]+(b[1]-a[1])*f+.0); g.trot(t,24,30); g.look(t); v.scale = (snap(t,[(0,2.4),(1.15,1)],.1) if t>1.1 else .001,)*3; w.scale = (1 if t<1.1 else .001,)*3; c.go(t,2.32,(-.25,-4.2,.1),(0,-3.5,.12),(0,0,.12),-3)
    return u
@shot(20.40, 21.68)
def s14():
    yard(); y = you(); P = drops(y); c = Cam(60,3)
    def u(t, T): k = snap(t,[(0,0),(.52,1)]); y.idle(t,3); y.a(1,40+30*k,44,70,hand=-30); y.a(-1,40+30*k,44,70,hand=-30); y.face(t,max(.3*k,env(T))*k,16,.03,(0,0),eye=1+.25*k,blink=False); sweat(y,t,P); c.go(t,1.28,(0,-2.9,1.55),(0,-2.2,1.6),(0,0,1.56),5)
    return u
@shot(21.68, 23.51)
def s15():
    yard(); h = homie(); g = h.shades(); c = Cam(58,4)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(1.10,1)]); h.a(1,40+34*k,16,80-50*k,hand=-70*k); h.a(-1,24,16,70); h.face(t,tk(T,(22.1,22.75),(22.8,23.5)),0,.03,(0,0),tilt=-5,yaw=5*math.sin(t*3)*(1-k)); g.location.z = .045-.07*k; c.go(t,1.83,(.05,-2.8,1.58),(0,-2.35,1.6),(0,0,1.55),-4)
    return u
UP2 = [(-.62,-.95),(-.38,-.72),(-.22,-.84),(0,-.25),(.14,-.38),(.36,.35),(.46,.22),(.66,1.9)]
@shot(23.51, 24.91)
def s16():
    e, L, v = chart('GOAT STOCK',UP2,'$10,000,000'); c = Cam(42); cf = confetti(26,6,1.0)
    def u(t, T): grow(L,t,0,.6); v.location.x = -.14; v.scale = (snap(t,[(0,2.4),(.35,1)],.1) if t>.3 else .001,)*3; fall(cf,t); [setattr(o[0].location,'z',o[0].location.z-1.5) for o in cf]; s = .05*math.sin(t*90)*max(0,1-(t-.38)*5)*(t>.38); c.go(t,1.40,(.25,-4.0,.1),(0,-3.5,.12),(s,0,.12+s),4)
    return u
@shot(24.91, 26.19)
def s17():
    yard(); y = you(); P = drops(y,10); c = Cam(66,3)
    def u(t, T): k = snap(t,[(0,0),(.42,1)]); y.idle(t,5); y.a(1,60+24*k,46,70+10*math.sin(t*30),hand=-20); y.a(-1,60+24*k,46,70-10*math.sin(t*30),hand=-20); y.face(t,1.2*k*max(.4,env(T)),24,.02,(0,0),eye=1.1+.25*k,blink=False,tilt=6*math.sin(t*25)*k); sweat(y,t*1.4,P); c.at((.03*math.sin(t*60)*k,-2.55+.45*t,1.55),(0,0,1.58),-7)
    return u
@shot(26.19, 27.55)
def s18():
    yard(); h = homie(); g = h.shades(); c = Cam(80,3)
    def u(t, T): h.idle(t,.3); h.a(1,20,10,20); h.a(-1,20,10,20); k = snap(t,[(0,0),(.58,1)]); h.face(t,tk(T,(26.7,27.5)),12*k,.02,(0,0),blink=False); g.location.z = .045-.085*k; c.go(t,1.36,(0,-2.9,1.6),(0,-2.15,1.62),(0,0,1.62),lerp(t,0,6,0,1.3))
    return u
@shot(27.55, 29.29)
def s19():
    reset('#0d1230',.35); rn = random.Random(2); [box((.05,.02,.05),'#ffffff',None,(rn.uniform(-5,5),12,rn.uniform(-2,9)),(0,45,0),emit=3) for _ in range(70)]; sun((50,-10,40),3.2); ico((3.2,3.2,1.2),'#b9bcc8',None,(0,1.5,-1.12),sub=3,jit=.02); [cyl(r,.05,'#9a9eac',None,(x,y,z),n=10,r2=r*.8) for x,y,z,r in ((-.8,-.3,-.16,.25),(.95,.1,-.12,.3),(.35,-.9,-.24,.16))]; ea = ico(.9,'#2f7fd8',None,(1.3,9,4.2),sub=2); ico((.5,.3,.4),'#6cbf4b',None,(1.1,8.35,4.4),sub=1,jit=.2)
    g = Goat((-.05,0,.03),-28,1.15); ico(.38,'#bfe6ff',g.h,(0,-.06,.05),sub=2) if False else None; cyl(.02,1.5,'#dddddd',None,(.55,.2,.75)); f = empty(None,(.55,.2,1.3)); box((.62,.02,.36),GRN,f,(.32,0,0)); text('UP',.22,'#ffffff',f,(.32,-.02,0)); v = empty(None,(0,-.2,2.28)); text('$1,000,000,000',.20,'#7cf0a0',v,emit=1); c = Cam(36)
    def u(t, T): v.scale = (snap(t,[(0,3),(.30,1)],.1) if t>.25 else .001,)*3; z = .30*abs(math.sin(t*3.2)); g.root.location.z = .03+z; g.look(t,.6*(t>.9)*max(0,math.sin(t*15)),tilt=6*math.sin(t*3)); f.rotation_euler = (0,0,R(10*math.sin(t*5))); c.go(t,1.74,(.4,-4.8,1.1),(.1,-4.3,1.2),(.02,0,1.42),-4)
    return u
def hay(loc, n=16): e = empty(None,loc); box((.8,.5,.42),'#e8c65a',e,(0,0,.21)); [box((.2,.014,.014),'#f7e08a',e,(-.35+.05*i,-.26,.06+.3*((i*7)%10)/10),(0,i*47,0)) for i in range(n)]; [box((.03,.52,.44),RED,e,(x,0,.215)) for x in (-.2,.2)]; return e
@shot(29.29, 30.72)
def s20():
    yard(); g = Goat(ROOF,-6,1.3); b = empty(None,(.50,1.3,4.12)); [ico(r,'#ffffff',None,(x,1.3,z)) for r,x,z in ((.03,.26,3.92),(.045,.30,4.0))]; ico((.30,.08,.22),'#ffffff',b,sub=2); h = hay((0,0,0)); h.parent = b; h.location = (0,-.10,-.10); h.scale = (.42,.1,.42); c = Cam(48,8)
    def u(t, T): g.look(t,.5*(t>.9)*max(0,math.sin(t*14)),tilt=-8*snap(t,[(0,0),(.55,1)]),nod=6); b.scale = (pop(t,.66),)*3; c.go(t,1.43,(.1,-2.2,3.8),(.1,-1.8,3.95),(.12,2,4.10),3)
    return u
@shot(30.72, 31.67)
def s21():
    yard(); g = Goat((0,0,0),0,1.25); hay((-.1,-1.5,0)); c = Cam(32); P = [ico(.11,'#e9e0d2',None,jit=.15,seed=i) for i in range(8)]
    def u(t, T):
        q = clamp((t-.12)/.48); g.root.location = (.1-.2*q,1.9-2.6*q,3.1+.8*q*(1-q)*2-3.1*q*q); g.root.rotation_euler = (R(-22+30*q),0,0); g.look(t,.8*(q<1)); [setattr(l,'rotation_euler',(R(-40*(1-q)+20*i%3),0,0)) for i,l in enumerate(g.L)]
        for i,o in enumerate(P): k = clamp((t-.60)*3); a = i*.8; o.location = (-.1+.9*k*math.cos(a),-.7+.5*k*math.sin(a),.1+.2*k); o.scale = (max(.001,math.sin(math.pi*k)*1.3),)*3
        c.go(t,.95,(.3,-6.2,1.5),(.1,-5.6,1.3),(0,0,1.9-.9*q),-5)
    return u
DN = [(-.66,.55),(-.46,.66),(-.34,.52),(-.18,.60),(-.05,-.2),(.06,-.05),(.22,-.9),(.30,-.8),(.44,-2.1)]
@shot(31.67, 33.24)
def s22():
    e, L, v = chart('GOAT STOCK',DN,'-100%',RED,RED); w = text('OOPS',.20,'#ffffff',e,(0,-.05,-1.05)); c = Cam(42)
    def u(t, T): grow(L,t,.15,.98); v.location = (.32,-.08,.42); v.scale = (snap(t,[(0,3),(.85,1)],.1) if t>.8 else .001,)*3; w.scale = (pop(t,1.2),)*3; s = .07*math.sin(t*85)*max(0,1-(t-.88)*2.5)*(t>.88); e.rotation_euler = (0,R(7*snap(t,[(0,0),(.9,1)])),0); c.go(t,1.57,(.2,-4.0,.2),(0,-3.5,.1),(s,0,.10+s),lerp(t,-2,5,0,1.5))
    return u
def flame(loc, sc=1, seed=0):
    e = empty(None,loc); rn = random.Random(seed); out = []
    for i,(c,r,h) in enumerate((('#e2483d',.34,1.0),('#ff8a2a',.24,.76),('#ffe14a',.13,.5))): o = cyl(r*sc,h*sc,c,e,(0,-.10*i,h*sc/2),n=6,r2=.01,emit=1.3); out.append(o)
    return e, rn.random()*6
@shot(33.24, 34.46)
def s23():
    reset('#e9a070',.6); sun((50,10,30),2.2,'#ffd0a0'); box((40,40,.1),'#8a8f98',None,(0,4,-.05)); box((3.2,1.6,2.4),'#e6dcc8',None,(0,1.4,1.2)); [cyl(.16,2.2,'#ffffff',None,(-1.2+.8*i,.45,1.1),n=8) for i in range(4)]; box((3.5,2.0,.24),'#ffffff',None,(0,1.3,2.42)); mesh([(-1.75,.3,2.54),(1.75,.3,2.54),(0,.3,3.2),(-1.75,2.3,2.54),(1.75,2.3,2.54),(0,2.3,3.2)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],'#d9cdb4'); text('BANK',.38,INK,None,(0,.26,2.75)); box((.8,.05,1.5),'#4a3a30',None,(0,.58,.75)); box((3.6,.9,.14),'#d9cdb4',None,(0,.2,.05))
    F = [flame(l,s,i) for i,(l,s) in enumerate((((-1.1,.3,2.5),1.0),((1.0,.3,2.5),1.2),((0,1.0,3.0),1.3),((.0,.2,.1),1.0),((-1.25,.1,.1),.8),((1.3,.1,.1),.9)))]; point((0,-.6,1.5),60,'#ff9a3a',.3); K = [ico(.3,'#4a4a52',None,jit=.2,seed=i) for i in range(8)]
    m = Char(skin='#eab896',shirt='#3b4257',pants='#3b4257',hair='#2b1b14',style='short',sleeve='long',rz=90); suit(m); m.root.scale = (.8,)*3; c = Cam(32)
    def u(t, T):
        for e,p in F: e.scale = (1+.12*math.sin(t*19+p),1,1+.22*math.sin(t*15+p))
        for i,o in enumerate(K): q = (t*.5+i/8)%1; o.location = (-1+.3*i+.3*q,1.2,3.2+2.0*q); o.scale = (.6+1.4*q,)*3
        m.root.location = (-1.6+2.2*t,-.9,0); m.walk(t,20,48); m.a(1,165,-10+20*math.sin(t*22),8); m.a(-1,165,-10-20*math.sin(t*22),8); m.face(t,1,-20,.06,yaw=-30); c.go(t,1.22,(.3,-7.2,1.6),(0,-6.6,1.7),(0,0,1.75),4)
    return u
@shot(34.46, 36.27)
def s24():
    street(); m = Char(skin='#eab896',shirt='#3b4257',pants='#3b4257',hair='#5a3a22',style='short',sleeve='long'); suit(m); box((.5,.45,.35),'#a8763f',None,(0,.05,.17)); sit(m); m.root.location = (0,0,-.48); [setattr(o,'hide_render',True) for o in list(m.shin[-1].children)[1:]]; box((.11,.2,.07),'#eab896',m.shin[-1],(0,-.03,-.39)); s = empty(None,(0,-.40,.9)); box((.14,.34,.10),'#1a1a1f',s,(0,0,0),top=.85); box((.13,.15,.13),'#1a1a1f',s,(0,.09,.09)); box((.10,.02,.06),'#eab896',s,(0,-.17,.02)) if False else None; q = empty(None,(.47,-.30,.26),(0,-6,0)); box((.56,.03,.42),'#c9a06a',q); text('NEED',.11,INK,q,(0,-.02,.09)); text('KETCHUP',.10,INK,q,(0,-.02,-.07)); c = Cam(44,6)
    def u(t, T): k = snap(t,[(0,0),(.45,1)]); w = .05*math.sin(t*16)*(t>.6); m.a(1,54+14*k,-12,70+8*k,inn=-4); m.a(-1,54+14*k,-12,70+8*k,inn=-4); s.location = (0,-.42+.08*k+w,.76+.17*k); s.rotation_euler = (R(-10),0,R(180)); m.face(t,(.9*abs(math.sin(t*16)) if t>.5 else .2),-20,.05,(0,-.3),tilt=3*math.sin(t*5)); c.go(t,1.81,(.35,-3.7,1.25),(.15,-3.2,1.2),(.08,0,.85),-3)
    return u
@shot(36.27, 37.31)
def s25():
    yard(); y = you(hood=False,shirt='#e8b48f',pants='#e8b48f',shoes='#e8b48f'); b = empty(y.hip,(0,0,-.02)); cyl(.40,.38,'#a86f3e',b,(0,0,-.19),n=12,r2=.45); cyl(.45,.38,'#a86f3e',b,(0,0,.19),n=12,r2=.40); [cyl(r,.05,'#6a6f78',b,(0,0,z),n=12) for z,r in ((-.24,.43),(.24,.455))]; [box((.045,.03,.34),'#7a4b30',b,(.19*d,-.30,.50),(-28,0,0)) for d in (-1,1)]; c = Cam(44,6); fl = box((.03,.02,.02),INK,None)
    def u(t, T): y.idle(t); y.a(1,6,34,20,hand=-20); y.a(-1,6,34,20,hand=-20); y.face(t,0,-22,.04,(0,0),tilt=-4); a = t*8; fl.location = (.4*math.cos(a),-.3+.3*math.sin(a),1.95+.06*math.sin(a*2)); c.go(t,1.04,(.15,-3.6,1.4),(.0,-3.2,1.35),(0,0,1.18),3)
    return u
def yacht():
    e = empty(); W = '#ffffff'; mesh([(-.95,-1.7,.75),(.95,-1.7,.75),(-.95,1.9,.70),(.95,1.9,.70),(0,-3.0,.95),(-.7,-1.5,-.3),(.7,-1.5,-.3),(-.75,1.8,-.3),(.75,1.8,-.3),(0,-2.3,-.3)],[(0,1,3,2),(0,4,1),(0,2,7,5),(1,6,8,3),(2,3,8,7),(0,5,9,4),(1,4,9,6),(5,7,8,6),(5,6,9)],W,e); box((1.92,3.6,.06),PUR,e,(0,.1,.66)); box((1.3,1.7,.55),W,e,(0,.9,1.0),top=.9); box((1.24,1.5,.24),'#1d2a44',e,(0,.9,1.06),top=1.05); box((1.0,1.1,.4),W,e,(0,1.1,1.45),top=.9); [cyl(.02,.5,'#dddddd',e,(.82*d,-1.5+.7*i,.95)) for d in (-1,1) for i in range(4)]; return e
@shot(37.31, 38.95)
def s26():
    w = sea(); b = yacht(); text('GOAT MONEY',.27,YEL,b,(-.95,-.1,.36),(90,0,-90)); h = homie(); h.shades(); h.root.parent = b; h.root.location = (0,-1.1,.72); gl = empty(h.hand[1],(0,-.05,-.12)); cyl(.05,.10,'#ffd34a',gl,(0,0,.05),r2=.08); b.rotation_euler = (0,0,R(42)); c = Cam(33)
    def u(t, T): b.location = (.1,0,.12+.06*math.sin(t*3)); b.rotation_euler = (R(2*math.sin(t*3+1)),0,R(42)); w.location.y = .6*t; h.idle(t); h.root.rotation_euler = (0,0,R(-42)); h.a(1,70+50*snap(t,[(0,0),(1.0,1)]),24,60); h.a(-1,30,36,90,inn=40); h.face(t,.4*(t>1)*abs(math.sin(t*9)),0,.03,(0,0),tilt=6*math.sin(t*3)); c.go(t,1.64,(.9,-7.2,1.7),(.4,-6.3,1.7),(.1,-.3,1.55),-3)
    return u
def dock():
    w = sea(); [box((.30,3.2,.10),'#a8763f' if i%2 else '#b8864f',None,(-1.5+.32*i,.2,.45)) for i in range(10)]; [cyl(.10,1.0,'#7a5636',None,(x,-.9,.2)) for x in (-1.2,1.2)]; return w
@shot(38.95, 41.50)
def s27():
    dock(); y = you(loc=(0,0,.5),hood=False,shirt='#e8b48f',pants='#e8b48f',shoes='#e8b48f'); b = empty(y.hip,(0,0,-.02)); cyl(.40,.38,'#a86f3e',b,(0,0,-.19),n=12,r2=.45); cyl(.45,.38,'#a86f3e',b,(0,0,.19),n=12,r2=.40); [cyl(r,.05,'#6a6f78',b,(0,0,z),n=12) for z,r in ((-.24,.43),(.24,.455))]; [box((.045,.03,.34),'#7a4b30',b,(.19*d,-.30,.50),(-28,0,0)) for d in (-1,1)]; c = Cam(50,5)
    def u(t, T): y.idle(t,2); k = snap(t,[(0,0),(.60,1),(1.20,.5),(1.85,1)]); y.a(1,40+40*k,40,60-20*k,hand=-30); y.a(-1,40+40*k,40,60-20*k,hand=-30); y.face(t,tk(T,(39.5,41.45)),18*(t>.5),.02,(0,0),eye=1.05+.15*k,tilt=5*math.sin(t*7)); c.go(t,2.55,(.1,-3.5,2.0),(0,-2.7,2.05),(0,0,1.93),-4)
    return u
@shot(41.50, 43.49)
def s28():
    dock(); h = homie(loc=(0,0,.5)); g = h.shades(); c = Cam(56,5)
    def u(t, T): h.idle(t); h.a(1,24+20*snap(t,[(0,0),(1.1,1)]),-6,40,hand=-20); h.a(-1,24+20*snap(t,[(0,0),(1.1,1)]),-6,40,hand=-20); h.face(t,tk(T,(42.0,43.4)),0,.03,(0,0),nod=5*math.sin(clamp((t-.5)*3)*math.pi),tilt=-6*snap(t,[(0,0),(1.1,1)])); g.location.z = .045-.08*snap(t,[(0,0),(1.15,1)]); c.go(t,1.99,(.05,-2.9,2.1),(0,-2.35,2.1),(0,0,2.03),4)
    return u
def broke(loc):
    y = you(loc=loc,hood=False,shirt='#e8b48f',pants='#e8b48f',shoes='#e8b48f'); b = empty(y.hip,(0,0,-.02)); cyl(.40,.38,'#a86f3e',b,(0,0,-.19),n=12,r2=.45); cyl(.45,.38,'#a86f3e',b,(0,0,.19),n=12,r2=.40); [cyl(r,.05,'#6a6f78',b,(0,0,z),n=12) for z,r in ((-.24,.43),(.24,.455))]; [box((.045,.03,.34),'#7a4b30',b,(.19*d,-.30,.50),(-28,0,0)) for d in (-1,1)]; return y
@shot(43.49, 45.30)
def s29():
    dock(); y = broke((.06,0,.5)); h = homie(loc=(.78,.35,.5),rz=-26); h.shades(); g = Goat((-.02,-.66,1.05),-90,1.0); c = Cam(42,6)
    def u(t, T): k = snap(t,[(0,0),(.40,1)],.16); g.root.location = (.9*(1-k)+.06,-.64,1.12+.35*(1-k)); g.h.rotation_euler = (0,0,0); g.look(t,.9*(1.05<t<1.5)*abs(math.sin(t*18)),yaw=60*snap(t,[(0,0),(.75,1)]),chew=t>1.5); [setattr(l,'rotation_euler',(R(18*math.sin(t*4+i)),0,0)) for i,l in enumerate(g.L)]; y.a(1,58,-4,60,hand=-20); y.a(-1,58,-4,60,hand=-20); y.root.location.z = .5-.05*(.42<t<.55); y.face(t,0,4*(t>.6),0,(0,-.0),blink=t>1.2); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*(.65 if t>.7 else 1.1))) for d in (-1,1)]; h.idle(t); h.a(1,10,10,20); q = snap(t,[(0,1),(.5,0)]); h.a(-1,20+50*q,6,30); h.face(t,0,0,.03,(-.3,0),yaw=-10); c.go(t,1.81,(.3,-4.6,2.05),(.10,-4.0,2.0),(.13,0,1.82),lerp(t,-4,0,0,1.8))
    return u
main()
