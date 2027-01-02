import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
borrow('lend20','court')
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#d93a30'; DRD = '#a82820'; INK = '#22262e'; PAPER = '#fbf8ef'; YEL = '#ffe14a'; MET = '#aab3bf'; BC = ['#2f7fd8','#6cbf4b','#e86ab0','#e9773a','#7b3fb5','#8fd0ff','#f4f4f2']

def bag(par, loc, c, sc=1, txt=None):
    e = empty(par,loc); e.scale = (sc,)*3; box((.17,.09,.20),c,e,(0,0,.115),top=.92,topy=.5); box((.17,.02,.03),'#f4f4f2',e,(0,0,.225)); box((.17,.05,.02),'#f4f4f2',e,(0,0,.01)); cyl(.055,.01,YEL,e,(0,-.046,.115),(84,0,0),n=8)
    if txt: text(txt,.042,INK,e,(0,-.056,.115),(84,0,0))
    return e
def ring(par, loc, r, w=.02, n=14, c=MET):
    e = empty(par,loc); [box((2*r*math.tan(math.pi/n)*1.05,w,w),c,e,(r*math.sin(2*math.pi*i/n),0,r*math.cos(2*math.pi*i/n)),(0,360*i/n,0)) for i in range(n)]; return e
class Eyes:
    def __init__(s, par, loc, r=.10, dx=.15):
        s.e = {}; s.p = {}; s.b = {}; s.r = r
        for d in (-1,1):
            k = s.e[d] = empty(par,(loc[0]+dx*d,loc[1],loc[2])); cyl(r,.07,'#f6f6f4',k,rot=(90,0,0)); q = s.p[d] = empty(k,(0,-.042,0)); cyl(r*.48,.015,'#101014',q,rot=(90,0,0)); b = s.b[d] = empty(par,(loc[0]+dx*d,loc[1]-.05,loc[2]+r*1.35)); box((r*2,.04,.04),INK,b)
    def face(s, t, look=(0,0), brow=0, sq=1):
        b = .1 if (t+.3)%2.0<.1 else sq
        for d in (-1,1): s.e[d].scale = (1,1,b); s.p[d].location = (look[0]*s.r*.45,-.042,look[1]*s.r*.45); s.b[d].rotation_euler = (0,R(-brow*d),0)
class Vend:
    """faces -Y; 1.2 wide, .8 deep, 2.05 tall; display/slot/keypad at x=.43"""
    def __init__(s, loc=(0,0,0), rz=0, disp='$1.00', eyes=False, par=None, name='SNACKS'):
        s.root = e = empty(par,loc,(0,0,rz)); s.body = b = empty(e); box((1.2,.06,2.05),RED,b,(0,.37,1.025)); box((.06,.8,2.05),RED,b,(-.57,0,1.025)); box((.34,.8,2.05),RED,b,(.43,0,1.025)); box((.80,.8,.20),RED,b,(-.14,0,1.95)); box((.80,.8,.52),RED,b,(-.14,0,.26)); box((.80,.02,1.35),'#f2f5f8',b,(-.14,.33,1.18),emit=.35)
        box((1.24,.84,.06),DRD,b,(0,0,2.07)); [box((.1,.1,.06),INK,b,(x,y,.0)) for x in (-.5,.5) for y in (-.3,.3)]; text(name,.15,'#ffffff',b,(-.10,-.41,1.945)); s.bags = {}; rn = random.Random(3)
        for r in range(4):
            z = .55+.325*r; box((.80,.62,.025),MET,b,(-.14,.0,z)); box((.80,.02,.04),INK,b,(-.14,-.32,z-.005))
            for i in range(4):
                x = -.44+.20*i; [ring(b,(x,y,z+.11),.085,.008,8) for y in (-.14,-.02)]; box((.07,.012,.03),YEL,b,(x,-.332,z-.005))
                if (r,i)==(1,1): s.chip = bag(b,(x,-.20,z+.012),'#f2c230',1.0,'CHIPS')
                else: s.bags[r,i] = bag(b,(x,-.20,z+.012),BC[(r*3+i*2)%7])
        [box((.035,.006,.55-.18*i),'#ffffff',b,(-.30+.10*i,-.385,1.45),(0,28,0),emit=.5) for i in range(0 if eyes else 2)]; s.flap = empty(b,(-.14,-.40,.39)); box((.62,.03,.22),INK,s.flap,(0,-.01,-.11)); text('PUSH',.07,'#8a93a3',s.flap,(0,-.03,-.11))
        box((.25,.02,.12),'#0d1a12',b,(.43,-.405,1.56)); s.disp = empty(b,(.43,-.42,1.555)); text(disp,.075 if len(disp)<6 else .052,'#7cf0a0',s.disp,emit=1.2); box((.20,.03,.07),'#c3c9d1',b,(.43,-.41,1.36)); box((.15,.035,.018),INK,b,(.43,-.415,1.36)); s.btn = {}
        for i in range(9): k = s.btn[i] = empty(b,(.36+.07*(i%3),-.41,1.20-.075*(i//3))); box((.055,.03,.055),'#e8eaee',k); text('ABC123456'[i],.035,INK,k,(0,-.018,0))
        box((.22,.02,.14),'#3a4048',b,(.43,-.405,.80)); s.eyes = Eyes(b,(-.14,-.42,1.50),.13,.17) if eyes else None
    def wob(s, t, a=1, sp=30): s.body.rotation_euler = (0,R(a*math.sin(t*sp)),0)
    def talk(s, k): s.flap.rotation_euler = (R(-38*k),0,0)
def hall(amb=.55):
    reset('#b9d6cf',amb); room('#7fb8ad','#c9ced6',back=1.6,base='#f2e3c0'); [box((.62,.62,.012),'#b3bac5',None,(-2.48+1.24*i+.62*(j%2),-3+.62*j,.004)) for i in range(5) for j in range(6)]; area((1.2,-3,3.2),(0,0,1.1),130,1.5); area((-1.4,-1.5,3),(0,.4,1.2),45,1)
def capon(c): h = c.head; box((.47,.47,.24),RED,h,(0,0,.27),top=.86); box((.36,.20,.03),DRD,h,(0,-.30,.16)); text('STAFF',.10,'#ffffff',h,(0,-.236,.26),(84,0,0)); return h

# ---------- shots
@shot(0, 2.14)
def s01():
    hall(); v = Vend((.36,.45,0),-16,eyes=True); y = you(loc=(-.58,-.55,0),rz=128); c = Cam(36)
    def u(t, T): v.wob(t,.6,16); v.eyes.face(t,(-.8,-.1),16,.75); v.talk(.5*abs(math.sin(t*6))*(t>.7)); y.idle(t); y.a(1,30,20,60); y.a(-1,8,6,10); y.face(t,.4*env(T),yaw=12); c.go(t,2.14,(.4,-5.2,1.6),(.1,-4.6,1.55),(.0,0,1.20),3)
    return u
@shot(2.14, 3.21)
def s02():
    hall(); y = you(); b = bill('$1',None,(0,-.62,1.2),(0,-4,0),1.7); c = Cam(52,5)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.32,1)]); y.a(1,50+14*k,-10,54,inn=-8); y.a(-1,50+14*k,-10,54,inn=-8); b.location = (0,-.68,1.0+.18*k); b.rotation_euler = (0,R(-4+4*math.sin(t*15)),0); y.face(t,.3*env(T),-22,.04,(0,-.4)); c.go(t,1.07,(.1,-3.0,1.6),(0,-2.75,1.55),(0,0,1.38),-3)
    return u
@shot(3.21, 4.77)
def s03():
    hall(.3); y = you(); w = empty(None,(0,-.52,.98)); box((.46,.05,.24),'#8a5634',w,(0,0,-.02)); mesh([(-.23,0,.10),(.23,0,.10),(.23,-.22,.02),(-.23,-.22,.02)],[(0,1,2,3)],'#a86f3e',w); m = [empty(None) for _ in range(2)]
    for o in m: box((.03,.03,.05),'#c9b48f',o); [box((.07,.012,.07),'#e9dfc8',o,(.045*d,0,.02),(0,20*d,0)) for d in (-1,1)]
    c = Cam(50,5)
    def u(t, T): y.idle(t); y.a(1,48,-4,62,inn=-14); y.a(-1,48,-4,62,inn=-14); y.face(t,0,-26,.05,(0,-.7),nod=10*(t<1.05),tilt=-4); w.rotation_euler = (R(20),0,R(4*math.sin(t*20)*(t<.6))); [setattr(o,'location',(.16*(1-2*i)+.10*math.sin(t*6+i*2),-.70,1.05+.38*t+.05*math.sin(t*9+i))) for i,o in enumerate(m)]; [setattr(o,'rotation_euler',(0,0,R(50*math.sin(t*40)))) for o in m]; c.go(t,1.56,(.1,-3.0,1.75),(0,-2.7,1.7),(0,0,1.36),3)
    return u
@shot(4.77, 5.76)
def s04():
    hall(); v = Vend(); sp = sparkles([(-.40,-.55,1.16),(-.08,-.55,1.02)]); c = Cam(50,8); pl = point((-.24,-.9,1.2),14,'#fff1b0',.1)
    def u(t, T): v.chip.scale = (1+.10*math.sin(t*12),)*3; [setattr(o,'scale',(.55*max(.001,math.sin(t*6+i*2)),)*3) for i,o in enumerate(sp)]; c.go(t,.99,(-.20,-2.6,1.1),(-.24,-1.7,1.05),(-.24,0,.96),-3)
    return u
def slot(flip, disp):
    hall(); v = Vend(disp='$1.00'); d2 = empty(v.body,(.43,-.43,1.555)); box((.24,.01,.11),'#0d1a12',d2); text(disp,.085,'#ff6a5a',d2,(0,-.008,-.005),emit=1.3); q = empty(v.body,(.43,-.42,1.36)); b = bill('$1',q,(0,-.16,0),(0,0,0),.36); h = empty(q); box((.11,.13,.10),'#e8b48f',h,(0,-.06,-.05)); [box((.025,.09,.035),'#e8b48f',h,(-.04+.027*i,.03,.0)) for i in range(4)]; box((.12,.40,.12),'#2f9a55',h,(0,-.23,-.21),(48,0,0)); return v, d2, q, b, h
def slotu(t, k0, k1, flip, v, d2, b, h):
    inn = snap(t,[(0,0),(k0,1)],.16); out = snap(t,[(0,0),(k1,1)],.07); y = -.30+.24*inn; b.rotation_euler = (R(-62+40*inn),R(180*snap(t,[(0,0),(.12,1)],.14) if flip else 0),0); b.location = (0,y-.30*out*(1+2*clamp((t-k1)*3)),.0+.10*inn*0+.25*out*clamp((t-k1)*4)); b.scale = (.36,.36,.36*(1-.75*inn*(1-out))); h.location = (0,-.28+.10*inn-.5*clamp((t-k0-.1)*5),-.05-.3*clamp((t-k0-.1)*4)); d2.scale = (1 if t>k1 else .001,)*3; v.wob(t,1.3*max(0,1-(t-k1)*4)*(t>k1),70)
@shot(5.76, 7.55)
def s05():
    v, d2, q, b, h = slot(False,'NO.'); c = Cam(44,8)
    def u(t, T): slotu(t,.38,1.28,False,v,d2,b,h); c.go(t,1.79,(.60,-2.1,1.55),(.50,-1.9,1.50),(.42,-.4,1.34),4)
    return u
@shot(7.55, 8.80)
def s06():
    v, d2, q, b, h = slot(True,'NOPE'); c = Cam(44,8)
    def u(t, T): slotu(t,.62,1.16,True,v,d2,b,h); c.go(t,1.25,(.25,-2.0,1.50),(.34,-1.85,1.50),(.42,-.4,1.34),-5)
    return u
@shot(8.80, 9.45)
def s07():
    hall(); y = you(); b = bill('$1',None,(0,-.3,1.62),(0,0,0),1.15); c = Cam(60,4)
    def u(t, T): k = snap(t,[(0,0),(.08,1)],.07); b.location = (0,-1.6+1.30*k,1.60-.10*clamp((t-.4)*3)); b.rotation_euler = (R(-10+4*math.sin(t*20)),R(-9),0); y.head.rotation_euler = (R(0),0,0); y.a(1,6,10,12); y.a(-1,6,10,12); y.face(t,0,0,0,(0,0),nod=-10*k*(t<.25)); c.go(t,.65,(0,-2.8,1.55),(0,-2.5,1.55),(0,0,1.50),5)
    return u
@shot(9.45, 10.39)
def s08():
    hall(); y = you(loc=(0,.25,0)); box((1.3,.42,.06),'#8fb4dd',None,(0,-.38,.86)); [box((.05,.05,1.1),MET,None,(0,-.38,.42),(0,32*d,0)) for d in (-1,1)]; b = bill('$1',None,(0,-.40,.90),(-90,0,0),1.5); i = empty(None); mesh([(-.10,.16,0),(.10,.16,0),(-.10,-.05,0),(.10,-.05,0),(0,-.22,0),(-.07,.14,.10),(.07,.14,.10),(-.07,-.03,.10),(.07,-.03,.10),(0,-.12,.08)],[(0,1,3,4,2),(5,7,9,8,6),(0,5,6,1),(1,6,8,3),(3,8,9,4),(4,9,7,2),(2,7,5,0)],'#2f7fd8',i); box((.05,.20,.04),INK,i,(0,.05,.19)); [box((.04,.04,.08),INK,i,(0,y_,.14)) for y_ in (-.03,.13)]; st = [ico(.06,'#ffffff',None,jit=.1,seed=k) for k in range(6)]; c = Cam(44,5)
    def u(t, T):
        s = math.sin(t*11); i.location = (.20*s,-.38,.93); i.rotation_euler = (0,0,R(90)); y.a(1,52+4*s,-6+14*s,30); y.a(-1,46,14,40); y.face(t,0,-14,.02,(.3*s,-.7),nod=12); y.head.location = y.head.location
        for k,o in enumerate(st): q = (t*1.3+k/6)%1; o.location = (-.3+.12*k+.05*math.sin(q*6),-.34,.98+.75*q); o.scale = (.4+1.3*q if q<.9 else .001,)*3
        c.go(t,.94,(.2,-3.7,1.9),(0,-3.2,1.8),(0,0,1.20),-3)
    return u
@shot(10.39, 11.80)
def s09():
    reset('#8fa3c8',.8); room('#5a6f9a','#3d5078',back=1.6,base=YEL); area((1,-3,3),(0,0,.8),130,1.3); e = empty(None,(0,0,.62)); bill('$1',e,(0,0,.42),(0,0,0),2.0); k = '#22222e'; J = empty(e); [box((.44,.10,.46),k,J,(0,-.02,-.06)),box((.18,.04,.42),'#ffffff',J,(0,-.075,-.04),top=1.5),box((.06,.03,.30),RED,J,(0,-.10,-.04)),box((.13,.05,.07),RED,J,(0,-.105,.14))]; [box((.13,.05,.44),'#33333f',J,(.15*d,-.085,-.05),(0,-9*d,0)) for d in (-1,1)]; A = {}
    for d in (-1,1): a = A[d] = empty(J,(.25*d,0,.10)); box((.10,.10,.34),k,a,(0,0,-.15)); box((.09,.09,.08),'#9ed6a0',a,(0,0,-.35)); box((.11,.11,.34),k,e,(.11*d,0,-.42)); box((.12,.2,.07),'#101014',e,(.11*d,-.05,-.59))
    ey = Eyes(e,(0,-.06,.56),.07,.11); hat = empty(e,(0,0,.80)); cyl(.20,.03,k,hat,n=10); cyl(.13,.22,k,hat,(0,0,.11),n=10); box((.01,.01,.01),RED,hat); sp = sparkles([(-.45,-.3,1.45),(.45,-.3,1.15)]); c = Cam(44)
    def u(t, T): q = snap(t,[(0,0),(.80,1)]); J.scale = (pop(t,.72),)*3; hat.location.z = .80+1.0*(1-snap(t,[(0,0),(1.0,1)],.12)); ey.face(t,(0,0),6,.9); e.rotation_euler = (0,R(5*math.sin(t*7)),R(8*math.sin(t*3))); [setattr(A[d],'rotation_euler',(R(-20*q),R(-38*d*q),0)) for d in (-1,1)]; [setattr(o,'scale',(max(.001,math.sin(t*6+i*2))*(t>.9)+.001,)*3) for i,o in enumerate(sp)]; c.go(t,1.41,(.2,-3.8,1.2),(0,-3.2,1.1),(0,0,.92),3)
    return u
@shot(11.80, 13.15)
def s10():
    hall(); v = Vend((.38,.45,0),-14); y = you(loc=(-.52,-.2,0),rz=22); d2 = empty(v.body,(.43,-.43,1.555)); box((.24,.01,.11),'#0d1a12',d2); text('OK!',.085,'#7cf0a0',d2,(0,-.008,-.005),emit=1.3); c = Cam(36)
    def u(t, T): k = snap(t,[(0,0),(.25,1)]); y.a(1,40+118*k,18,20); y.a(-1,40+118*k,18,20); y.hip.location.z = .86+.13*abs(math.sin(t*11))*k; y.face(t,.9*k,-18,.06,(0,0),tilt=6*math.sin(t*10),eye=1.2); v.wob(t,.8*k,28); d2.scale = (1 if t>.2 else .001,)*3; c.go(t,1.35,(.2,-5.2,1.6),(.05,-4.5,1.55),(.02,0,1.28),-3)
    return u
@shot(13.15, 14.37)
def s11():
    hall(); v = Vend(); c = Cam(50,8); rg = [ring(v.body,(-.24,-.24-.05*i,.875+.13),.105,.012,10) for i in range(2)]; pl = point((-.24,-.9,1.2),10,'#fff1b0',.1)
    def u(t, T): k = clamp((t-.15)/1.0); v.chip.location.y = -.20-.115*k; v.chip.rotation_euler = (0,R(2*math.sin(t*26)),0); [setattr(o,'rotation_euler',(0,R(260*t),0)) for o in rg]; c.go(t,1.22,(.05,-2.0,1.15),(-.10,-1.75,1.05),(-.24,0,.96),4)
    return u
@shot(14.37, 15.56)
def s12():
    hall(); v = Vend(); c = Cam(50,8); q = empty(None,(-.24,-.62,1.135),(0,-5,0)); box((.46,.02,.15),YEL,q); text('STUCK',.10,RED,q,(0,-.015,0)); pl = point((-.24,-.9,1.2),10,'#fff1b0',.1)
    def u(t, T): k = snap(t,[(0,0),(.40,1)],.12); v.chip.location = (-.24,-.315-.02*k,.887+.0*k); v.chip.rotation_euler = (R(20*k),R(13*k+2.5*math.sin(t*22)*max(0,1-(t-.4)*2)*(t>.4)),0); q.scale = (.58*pop(t,.52),)*3; c.go(t,1.19,(-.12,-1.95,1.08),(-.24,-1.5,1.03),(-.24,0,.96),-3)
    return u
@shot(15.56, 16.64)
def s13():
    hall(); v = Vend((.42,.35,0),-24); y = you(loc=(-.52,-.15,0),rz=66); c = Cam(36); S_ = [box((.16,.02,.045),YEL,None,emit=.6) for _ in range(6)]
    def u(t, T):
        k = snap(t,[(0,0),(.14,1),(.42,0),(.58,1),(.80,0),(.94,1)],.09); y.a(1,40+66*k,4,70-62*k); y.a(-1,30,10,80); y.tor.rotation_euler = (R(10*k),0,R(-12*k)); y.face(t,.7*k,22,.02,(.3,0)); v.wob(t,2.4*k,60)
        for i,o in enumerate(S_): a = i*60+20; o.location = (.02+.22*k*math.cos(R(a)),-.45,1.35+.22*k*math.sin(R(a))); o.rotation_euler = (0,R(-a),0); o.scale = (k+.001,)*3
        c.go(t,1.08,(.2,-4.9,1.6),(.0,-4.5,1.5),(.02,0,1.22),4)
    return u
@shot(16.64, 17.36)
def s14():
    hall(); v = Vend((.48,.35,0),-24); y = you(loc=(-.58,-.15,0),rz=80); c = Cam(36); S_ = [box((.16,.02,.045),YEL,None,emit=.6) for _ in range(6)]
    def u(t, T):
        k = snap(t,[(0,0),(.16,1),(.50,.3)],.09); y.l(1,78*k,10*k,0); y.l(-1,-6*k,4,0); y.tor.rotation_euler = (R(-16*k),0,0); y.a(1,-30*k,24,40); y.a(-1,50*k,24,40); y.face(t,.9*k,24,.02); v.wob(t,3*k,60)
        for i,o in enumerate(S_): a = i*60+20; o.location = (.12+.22*k*math.cos(R(a)),-.45,.85+.22*k*math.sin(R(a))); o.rotation_euler = (0,R(-a),0); o.scale = (k+.001,)*3
        c.go(t,.72,(-.2,-4.9,1.3),(.0,-4.6,1.3),(.02,0,1.12),-5)
    return u
@shot(17.36, 18.28)
def s15():
    hall(); v = Vend((.16,.35,0),-30); y = you(loc=(-.34,-.18,0),rz=60); c = Cam(44,6); H = [mesh([(0,0,-.07),(-.07,0,.02),(-.035,0,.06),(0,0,.03),(.035,0,.06),(.07,0,.02)],[(0,5,4,3,2,1)],'#ff6a9a',None,emit=.3) for _ in range(5)]
    def u(t, T):
        y.a(1,78,26,18,inn=-20); y.a(-1,78,-2,24,inn=-20); y.face(t,.15,-26,.03,(0,.4),tilt=10,yaw=-26); v.wob(t,.5,8)
        for i,o in enumerate(H): q = (t*.9+i/5)%1; o.location = (-.45+.22*i,-.75,1.35+.9*q); o.scale = (min(1,4*q)*1.2,)*3; o.rotation_euler = (0,R(15*math.sin(t*6+i)),0)
        c.go(t,.92,(-.2,-4.0,1.5),(-.08,-3.6,1.5),(-.02,0,1.32),3)
    return u
@shot(18.28, 18.96)
def s16():
    hall(); v = Vend(disp='LOL'); c = Cam(60,6)
    def u(t, T): v.disp.scale = (1+.12*math.sin(t*16),)*3; c.go(t,.68,(.50,-1.7,1.55),(.45,-1.35,1.55),(.43,-.4,1.47),-4)
    return u
@shot(18.96, 20.63)
def s17():
    hall(); v = Vend((.55,.45,0),60); q = empty(None,(.25,-.62,1.34),(0,-3,0)); box((.74,.02,.44),YEL,q); text('PROBLEMS?',.105,INK,q,(0,-.016,.13)); text('1-800-',.10,RED,q,(0,-.016,0)); text('TOO-BAD',.13,RED,q,(0,-.016,-.13)); y = you(loc=(-.42,-.35,0),rz=14); p = phone(y.hand[-1],(.03,-.06,-.06),(0,0,-90),1.2); c = Cam(46,7)
    def u(t, T): y.idle(t); y.a(-1,38,16,148,inn=-26); y.a(1,10,8,20); y.face(t,.3*env(T),16,0,(.8,-.2),yaw=12); q.scale = (snap(t,[(0,.8),(.3,.88)]),)*3; c.go(t,1.67,(.15,-4.0,1.5),(.05,-3.5,1.5),(.0,0,1.38),3)
    return u
def caller():
    hall(.45); v = Vend(eyes=True,disp='BUSY'); h = empty(v.body,(.60,-.48,1.42),(0,-8,0)); box((.09,.09,.44),INK,h); [box((.13,.17,.11),INK,h,(0,-.05,z)) for z in (-.20,.20)]; [box((.03,.03,.03),INK,v.body,(.66-.02*i,-.44,1.14-.06*i)) for i in range(8)]; return v, h
@shot(20.63, 21.92)
def s18():
    v, h = caller(); c = Cam(44,5)
    def u(t, T): k = snap(t,[(0,0),(.22,1)]); h.location = (.60+.5*(1-k),-.48,1.42-.6*(1-k)); v.eyes.face(t,(.6*(t<.6),0),-6+10*k,.95); v.wob(t,.8*(t<.4),40); c.go(t,1.29,(.15,-3.5,1.55),(.05,-3.1,1.5),(.06,0,1.30),-4)
    return u
@shot(21.92, 24.48)
def s19():
    v, h = caller(); c = Cam(50,5); n = [empty(None) for _ in range(4)]
    for o in n: cyl(.045,.02,YEL,o,rot=(90,0,0),n=8); box((.02,.02,.18),YEL,o,(.04,0,.09)); box((.08,.02,.035),YEL,o,(.075,0,.17))
    def u(t, T):
        k = env(T)*(T>22.45)*(T<24.35); v.talk(k); v.eyes.face(t,(0,0),-10,.62); v.body.rotation_euler = (0,R(2.5*math.sin(t*3)),0)
        for i,o in enumerate(n): q = (t*.55+i/4)%1; o.location = (-.60+.06*math.sin(q*7)+.02*i,-.65,1.15+.85*q); o.scale = (min(1,5*q)*(q<.92)+.001,)*3
        c.go(t,2.56,(.1,-3.7,1.45),(.06,-3.3,1.38),(.07,0,1.20),3)
    return u
def coffee(loc):
    e = empty(None,loc); W = '#4a5160'; box((.95,.6,.30),W,e,(0,0,.15)); box((.95,.25,1.0),W,e,(0,.18,.55)); box((.95,.62,.36),W,e,(0,0,.98)); box((.5,.3,.03),MET,e,(0,-.14,.31)); cyl(.04,.10,MET,e,(0,-.14,.76)); cyl(.10,.20,'#ffffff',e,(0,-.14,.42),n=10,r2=.12); text('COFFEE',.11,YEL,e,(0,-.31,.15)); ey = Eyes(e,(0,-.32,.98),.12,.17); w = '#e9e6dc'; box((1.02,.60,.14),w,e,(0,.04,1.22),top=.85); [cyl(.085,.40,w,e,(.53*d,-.05+.0*i,1.10-.17*i),(90,0,0),n=8) for d in (-1,1) for i in range(5)]; [cyl(.07,.60,w,e,(-.33+.165*i,-.02,1.29),(90,0,0),n=8) for i in range(5)]; dr = ico((.02,.02,.05),'#5a3418',e); return e, ey, dr
def trial():
    j = court(); j.root.location.z = -20; return coffee((0,1.85,1.54))
def vendbench(x): box((1.3,.5,.72),'#8a5634',None,(x,-1.0,.36)); box((1.4,.6,.07),'#6e4227',None,(x,-1.0,.75))
@shot(24.48, 25.70)
def s20():
    e, ey, dr = trial(); v = Vend((.66,-.1,0),168,disp='$1.00'); y = you(loc=(-.62,-.2,0),rz=172); box((.7,.1,.45),'#1d1d26',v.body,(0,.43,1.2)); text('SUES YOU',.13,'#ffffff',v.body,(0,.50,1.22),(90,0,180)); c = Cam(33)
    def u(t, T): ey.face(t,(0,-.3),14); y.idle(t); y.a(1,6,8,10); y.a(-1,6,8,10); y.face(t); v.wob(t,.5,9); dr.location = (0,-.14,.70-.25*((t*2)%1)); c.go(t,1.22,(.3,-5.9,2.2),(.1,-5.1,2.1),(0,1,1.72),3)
    return u
@shot(25.70, 27.58)
def s21():
    e, ey, dr = trial(); c = Cam(50,4); st = [ico(.06,'#ffffff',None,jit=.1,seed=k) for k in range(6)]
    def u(t, T):
        ey.face(t,(.5*math.sin(t*2.5),-.2),16,.8); dr.location = (0,-.14,.70-.25*((t*2)%1)); e.rotation_euler = (0,R(1.5*math.sin(t*5)),0)
        for k,o in enumerate(st): q = (t*.9+k/6)%1; o.location = (.05*math.sin(q*7+k),1.7-.2,2.1+.35*q); o.scale = (.3+.8*q if q<.9 else .001,)*3
        c.go(t,1.88,(.3,-1.6,2.35),(.05,-1.1,2.2),(0,1.85,1.93),-3)
    return u
@shot(27.58, 28.54)
def s22():
    court().root.location.z = -20; h = empty(None,(0,1.35,1.60)); g = empty(h,(0,0,0)); cyl(.045,.9,'#6e4227',g,(.45,0,.02),(0,90,0)); cyl(.15,.42,'#8a5634',g,(0,0,0),n=10); cyl(.25,.06,'#6e4227',None,(0,1.5,1.57),n=12); q = empty(None,(0,1.3,2.42),(0,-7,0)); box((1.25,.04,.40),RED,q); text('YOU LOSE',.21,'#ffffff',q,(0,-.03,0)); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.20,1),(.42,.35),(.56,1)],.07); h.location = (0,1.5,1.80+.0*k); g.rotation_euler = (0,R(-48*(1-k)),0); g.location = (0,0,.75*(1-k)); q.scale = (snap(t,[(0,2.6),(.28,.80)],.09) if t>.22 else .001,)*3; s = .05*math.sin(t*90)*max(0,1-(t-.2)*4)*(t>.2); c.go(t,.96,(.2,-1.9,2.3),(0,-1.5,2.2),(s,1.5,2.02+s),4)
    return u
@shot(28.54, 30.35)
def s23():
    hall(); v = Vend((.28,.45,0),-12,eyes=True,disp='$1.00'); y = you(loc=(-.62,-.35,0),rz=120); q = empty(None,(.10,-.62,2.34),(0,-5,0)); box((.86,.02,.34),PAPER,q); text('INVOICE',.085,INK,q,(0,-.016,.09)); text('YOU OWE: $1',.115,RED,q,(0,-.016,-.05)); c = Cam(38)
    def u(t, T): v.eyes.face(t,(-.6,-.1),18,.8); v.talk(.5*env(T)); q.scale = (pop(t,.45),)*3; q.location.y = -.72; y.idle(t); y.a(1,10,6,16); y.a(-1,10,6,16); y.face(t,yaw=12); c.go(t,1.81,(.3,-4.9,1.6),(.05,-4.3,1.5),(-.02,0,1.20),-3)
    return u
@shot(30.35, 31.66)
def s24():
    hall(); y = you(); pk = [box((.10,.02,.18),'#f4f4f2',y.hip,(.20*d,-.06,-.02),(0,24*d,0)) for d in (-1,1)]; m = empty(None); box((.03,.03,.05),'#c9b48f',m); W = [box((.07,.012,.07),'#e9dfc8',m,(.045*d,0,.02),(0,20*d,0)) for d in (-1,1)]; c = Cam(48,5)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.25,1)]); y.a(1,20,20+26*k,50-20*k,hand=-30); y.a(-1,20,20+26*k,50-20*k,hand=-30); y.face(t,tk(T,(30.5,31.6)),-26,.05,(0,0),tilt=5*math.sin(t*5)); m.location = (.25+.1*math.sin(t*6),-.5,.95+.45*t); m.rotation_euler = (0,0,R(50*math.sin(t*40))); c.go(t,1.31,(.1,-3.7,1.5),(0,-3.3,1.45),(0,0,1.26),4)
    return u
@shot(31.66, 33.46)
def s25():
    hall(); v = Vend((.36,.45,0),-14,eyes=True,disp='BOSS'); y = you(loc=(-.50,-.3,0),rz=8); capon(y); m = empty(None,(-.86,-.5,0)); cyl(.02,1.4,'#a86f3e',m,(0,0,.75)); [box((.05,.05,.16),'#e8e8ea',m,(-.08+.04*i,0,.06),(0,6*(i-2),0)) for i in range(5)]; c = Cam(38,7)
    def u(t, T): v.eyes.face(t,(-.7,-.1),12,.8); v.talk(.35*abs(math.sin(t*7))*(t<1.1)); y.idle(t); s = math.sin(t*6); y.a(-1,38,8+3*s,64); y.a(1,8,6,12); m.location.x = -.74+.10*s; m.rotation_euler = (0,R(-4*s),0); y.face(t,0,-18,.0,(0,0),nod=4); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.7)) for d in (-1,1)]; c.go(t,1.80,(.2,-4.7,1.6),(.02,-4.2,1.5),(-.04,0,1.22),3)
    return u
def inside(amb=.5, tag='YOU  $1', streak=True, chips=True):
    """life-size shelf inside the machine, seen through the glass"""
    reset('#8a2a24',amb); F = {'x':1.12}; box((5,.1,5),'#eef2f6',None,(0,1.5,1.6),emit=.25); box((3.2,2.6,.08),MET,None,(0,.25,-.04)); box((3.2,.05,.20),INK,None,(0,-1.05,-.10)); q = empty(None,(0,-1.09,-.10)); box((.72,.02,.16),YEL,q); text(tag,.11,INK,q,(0,-.016,0)); box((3.2,2.6,.08),MET,None,(0,.25,2.75)); [box((.5,.3,6),RED,None,(1.32*d,-1.2,1.5)) for d in (-1,1)]; box((4,.3,.9),RED,None,(0,-1.2,-.72)); box((4,.3,1.2),RED,None,(0,-1.2,3.30))
    if chips: [bag(None,(.80*d,.35-.1*d,0),c,3.6) for d,c in ((-1,'#2f7fd8'),(1,'#e86ab0'))]
    if streak: [box((.07,.006,1.1-.35*i),'#ffffff',None,(-.62+.22*i,-1.06,2.05),(0,28,0),emit=.4) for i in range(2)]
    area((.6,-3.5,3.2),(0,0,1.1),120,1.5); point((0,-.6,2.5),14,'#eaf4ff',.2)
@shot(33.46, 34.85)
def s26():
    inside(); y = you(); capon(y); [ring(None,(0,-.34+.34*i,.80),.78,.035) for i in range(3)]; c = Cam(36); z = empty(None,(0,-1.4,2.98)); text('SNACKS',.34,'#ffffff',z)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.15,1)]); y.a(1,76*k,16,76,hand=-70); y.a(-1,76*k,16,76,hand=-70); y.face(t,.4*(t>.5)*abs(math.sin(t*8)),-26,.05,(.6*math.sin(t*4),0),eye=1.1); c.go(t,1.39,(.25,-4.6,1.5),(.05,-5.6,1.45),(0,0,1.30),3)
    return u
@shot(34.85, 35.97)
def s27():
    inside(tag='CHIPS  $1',chips=False); b = bag(None,(.34,-.3,0),'#f2c230',4.6,'CHIPS'); y = you(loc=(-.50,-.1,0),rz=72); capon(y); c = Cam(38)
    def u(t, T): k = (t*1.6)%1; s = math.sin(t*9); y.tor.rotation_euler = (R(18+5*s),0,0); y.a(1,86,4,8+10*s); y.a(-1,86,4,8+10*s); y.l(1,24*s,20,0); y.l(-1,-24*s,20,0); y.face(t,.3+.3*s,20,-.02,(.3,0),yaw=-22); b.location.x = .36+.06*t+.03*s; b.rotation_euler = (0,R(3*s),0); c.go(t,1.12,(.2,-4.8,1.4),(.0,-4.5,1.35),(.03,0,1.12),-3)
    return u
@shot(35.97, 37.33)
def s28():
    inside(tag='EXPIRED'); y = you(); capon(y); y.beard('#b9b3a8',True); sit(y); y.root.location.z = -.72; w = empty(None,(0,1.42,2.15)); [(box((.03,.02,.17),INK,w,(-.72+.05*(i%5)+.33*(i//5),0,-.24*(i//25))) if i%5<4 else box((.03,.02,.28),INK,w,(-.72+.075+.33*(i//5),-.01,0),(0,62,0))) for i in range(25)]; web = [box((.012,.012,.6),'#ffffff',None,(.78,-.95,2.42),(0,a,0)) for a in (20,45,70)]; c = Cam(42,6)
    def u(t, T): y.idle(t,.5); y.a(1,34,4,40); y.a(-1,34,4,40); y.face(t,0,-26,-.01,(0,-.1),tilt=-5,nod=5); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.65)) for d in (-1,1)]; c.go(t,1.36,(.2,-4.6,1.4),(.0,-4.2,1.35),(0,0,1.08),3)
    return u
@shot(37.33, 39.03)
def s29():
    hall(); v = Vend(disp='$1.00'); d2 = empty(v.body,(.43,-.43,1.555)); box((.24,.01,.11),'#0d1a12',d2); text('OK!',.085,'#7cf0a0',d2,(0,-.008,-.005),emit=1.3); q = empty(v.body,(.43,-.42,1.36)); b = bill('$1',q,(0,-.16,0),(0,0,0),.36); h = empty(q); box((.11,.13,.10),'#7a4a30',h,(0,-.06,-.05)); [box((.025,.09,.035),'#7a4a30',h,(-.04+.027*i,.03,.0)) for i in range(4)]; box((.12,.40,.12),'#7b3fb5',h,(0,-.23,-.21),(48,0,0)); c = Cam(44,8)
    def u(t, T): k = snap(t,[(0,0),(.20,.5),(.72,1)],.18); b.rotation_euler = (R(-60+40*k),0,0); b.location = (0,-.30+.24*k,0); b.scale = (.36,.36,.36*(1-.8*max(0,2*k-1))*(t<1.0)+.001); h.location = (0,-.30+.12*k-.4*clamp((t-1.0)*3),-.05-.2*clamp((t-1.0)*3)); d2.scale = (1 if t>1.0 else .001,)*3; c.go(t,1.70,(.62,-2.2,1.58),(.50,-1.9,1.52),(.42,-.4,1.34),-4)
    return u
def outside():
    """looking out of the machine: red frame in front, hallway behind"""
    hall(); [box((.3,.2,5),RED,None,(.72*d,-1.3,1.5)) for d in (-1,1)]; box((3,.2,.5),DRD,None,(0,-1.3,2.42)); [box((.05,.006,.8-.25*i),'#ffffff',None,(-.36+.15*i,-1.2,1.85),(0,28,0),emit=.4) for i in range(2)]
@shot(39.03, 40.18)
def s30():
    outside(); h = homie(); g = h.shades(); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.32,1)]); h.root.location = (.9*(1-k),0,0); h.idle(t); h.a(1,60,20,90,hand=-60); h.a(-1,20,10,30); h.face(t,.5*(t>.5)*abs(math.sin(t*10)),0,.05,(0,0),tilt=-6*k); g.location.z = .045-.085*snap(t,[(0,0),(.55,1)]); c.go(t,1.15,(.05,-3.5,1.55),(0,-3.1,1.55),(0,0,1.50),4)
    return u
@shot(40.18, 42.15)
def s31():
    inside(tag='YOU  $1'); y = you(loc=(0,-.55,0)); capon(y); y.beard('#b9b3a8',True); c = Cam(46)
    def u(t, T): y.idle(t,2); s = math.sin(t*20); y.a(1,78+7*s,20,70,hand=-70); y.a(-1,78-7*s,20,70,hand=-70); y.face(t,tk(T,(40.65,42.0)),-26,.06,(0,0),eye=1.25,tilt=4*math.sin(t*9),blink=False); c.go(t,1.97,(.1,-4.1,1.6),(0,-3.5,1.55),(0,0,1.40),-4)
    return u
@shot(42.15, 43.64)
def s32():
    outside(); h = homie(); g = h.shades(); c = Cam(50)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.55,1)]); h.a(1,40+16*k,30*k,90-20*k,hand=-30); h.a(-1,40+16*k,30*k,90-20*k,hand=-30); g.location.z = .045-.085*(1-k); h.face(t,tk(T,(42.3,43.5)),0,.03,(0,0),nod=6*math.sin(clamp((t-.55)*2.5)*math.pi),tilt=5*k); c.go(t,1.49,(0,-3.4,1.58),(0,-3.1,1.58),(0,0,1.53),3)
    return u
@shot(43.64, 44.73)
def s33():
    hall(); v = Vend(); h = empty(v.body); box((.10,.14,.10),'#7a4a30',h,(0,-.08,0)); box((.07,.04,.07),'#7a4a30',h,(0,.0,0)); box((.11,.40,.11),'#7b3fb5',h,(0,-.24,-.16),(48,0,0)); c = Cam(56,8)
    def u(t, T): k = snap(t,[(0,0),(.10,1),(.45,0)],.08); h.location = (.43,-.62+.17*k,1.125-.05*(1-k)); v.btn[4].location.y = -.41+.02*k; c.go(t,1.09,(.66,-1.9,1.38),(.56,-1.6,1.33),(.42,-.4,1.17),4)
    return u
@shot(44.73, 45.65)
def s34():
    inside(tag='YOU  $1'); y = you(); capon(y); y.beard('#b9b3a8',True); rg = [ring(None,(0,-.34+.34*i,.80),.78,.035) for i in range(3)]; c = Cam(38)
    def u(t, T): y.root.location = (.02*math.sin(t*30),.1-.75*t/.9,0); y.a(1,86,44,60,hand=-50); y.a(-1,86,44,60,hand=-50); y.face(t,.9,-22,.07,(0,0),eye=1.2,tilt=5*math.sin(t*12)); [setattr(o,'rotation_euler',(0,R(300*t),0)) for o in rg]; c.go(t,.92,(.3,-5.3,1.5),(.1,-4.9,1.45),(0,0,1.30),-3)
    return u
@shot(45.65, 47.50)
def s35():
    inside(tag='YOU  $1'); y = you(loc=(-.10,-.72,0)); capon(y); y.beard('#b9b3a8',True); rg = [ring(None,(0,-.64+.34*i,.80),.78,.035) for i in range(3)]; q = empty(None,(0,-1.42,2.28),(0,-4,0)); box((.92,.02,.30),YEL,q); text('STUCK',.20,RED,q,(0,-.016,0)); c = Cam(42)
    def u(t, T): k = snap(t,[(0,0),(.50,1)],.11); w = 2*math.sin(t*26)*max(0,1-(t-.5)*2.5)*(t>.5); y.root.rotation_euler = (R(7*k),R(15*k+w),0); y.a(1,110+20*k,20,40,hand=-60); y.a(-1,60*k,34,50,hand=-60); y.face(t,.5*(t<.5),-20*(1-k),.03*(1-k),(0,0),eye=1.1,blink=t>1.1); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*(.68 if t>.75 else 1))) for d in (-1,1)]; q.scale = (pop(t,.62),)*3; c.go(t,1.85,(.15,-4.9,1.55),(.03,-4.2,1.5),(.04,0,1.50),lerp(t,-4,2,0,1.8))
    return u
main()
