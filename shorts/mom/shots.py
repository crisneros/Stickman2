import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)
borrow('monday','kitchen','table'); borrow('trial','confetti','fall','street'); borrow('lend20','house_front')
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
RED = '#e2483d'; INK = '#22262e'; PAPER = '#fbf8ef'

def mom(old=False, **k):
    hc = '#d5d5da' if old else '#a8482a'; m = Char(skin='#eab896', shirt='#d9688c', pants='#5a6fa0', hair=hc, style='bangs', sleeve='long', shoes='#f2c230', **k)
    for x, z in ((-.13,.25),(0,.29),(.13,.25)): cyl(.065,.15,'#f29ac0' if x else '#8fc4f0',m.head,(x,-.06,z),(0,90,0),n=8)
    box((.34,.02,.42),'#fff4e0',m.tor,(0,-.145,.26),top=.8); box((.30,.03,.40),'#fff4e0',m.hip,(0,-.14,-.14)); text('BOSS',.075,RED,m.tor,(0,-.16,.34)); [ico(.022,'#ffffff',m.tor,(.13*math.cos(R(200+i*20)),-.15,.60+.10*math.sin(R(200+i*20)))) for i in range(8)]
    for d in (-1,1): ico(.03,'#f3b62b',m.head,(.245*d,-.01,-.09),**GOLD)
    return m
def youold(**k): c = you(hair='#dcdce0', **k); c.beard('#dcdce0', True); return c
def atable(y): box((.5,.1,1.0),'#c9503f',None,(y.base.x,.36,.75)); sit(y); y.root.location = (y.base.x,.02,-.27)
def roll(par, loc, L=1.6, w=.42):
    """a receipt hanging down from loc; .scale.z unrolls it"""
    e = empty(par, loc); box((w,.012,L),PAPER,e,pivot=(0,0,-1)); text('MOM',.11,INK,e,(0,-.012,-.10)); rn = random.Random(4)
    for i in range(int(L/.075)-3): z = -.21-.075*i; box((rn.uniform(.12,.2),.006,.018),'#8b8f98',e,(-.09,-.009,z)); box((.07,.006,.018),RED,e,(.14,-.009,z))
    return e
def slip(head='BANK OF MOM'):
    reset('#4d5a78',.9); e = empty(); box((1.55,.04,4.4),PAPER,e,(0,0,-.5)); box((8,.1,9),'#35466e',None,(0,.8,0)); area((1,-3,2),(0,0,0),70,2)
    text(head,.17,INK,e,(0,-.03,1.28)); text('- - - - - - - - - -',.13,'#8b8f98',e,(0,-.03,1.08)); return e
def line(e, z, a, b, sz=.13): q = empty(e,(0,-.04,z)); text(a,sz,INK,q,(-.68,0,0),align='LEFT'); text(b,sz,RED,q,(.68,0,0),align='RIGHT'); return q
def handset(par, i): e = empty(par); box((.16,.02,.28),INK,e); box((.14,.012,.25),('#8fd0ff','#ffe14a','#8ff0b0','#ff9ab8')[i%4],e,(0,-.01,0),emit=.6); return e
def tears(m, n=6): return [ico((.028,.028,.045),'#6fc0f0',m.head,emit=.15) for _ in range(n)]
def cry(P, t):
    for i,o in enumerate(P): d = 1 if i%2 else -1; q = (t*1.3+i/len(P))%1; o.location = (d*(.12+.07*q),-.25-.03*q,.0-.34*q); o.scale = (min(1,5*q),)*3
def sandwich(par, loc, sc=1): e = empty(par,loc); e.scale = (sc,)*3; box((.30,.24,.05),'#e6b877',e,(0,0,.0)); box((.33,.27,.02),'#7ac24f',e,(0,0,.035),(0,0,8)); box((.29,.23,.03),RED,e,(0,0,.06)); box((.31,.25,.02),'#ffd34a',e,(0,0,.085),(0,0,-10)); box((.30,.24,.06),'#e6b877',e,(0,0,.125),top=.88); return e

@shot(0, 2.20)
def s01():
    kitchen(); table(); m = mom(loc=(.42,.15,0),rz=-8); y = you(loc=(-.50,-1.05,0),rz=148); sg = empty(None,(.42,-.80,1.0),(0,4,0)); box((.74,.05,.26),'#2f6b4f',sg); text('BANK OF MOM',.095,'#ffffff',sg,(0,-.035,0)); b = bill('$20',None,(.70,-.40,1.34),(0,8,0),1.25); c = Cam(36)
    def u(t, T):
        m.idle(t); m.a(1,58,10,70,hand=-20); m.a(-1,40,4,70,inn=-20); m.face(t,0,6,.02,(-.5,-.1),yaw=-14); y.idle(t,2); y.a(1,70,6,40,hand=-60); y.a(-1,70+6*math.sin(t*12),6,40,hand=-60); y.face(t,.6*env(T),-20,yaw=22); c.go(t,2.2,(.35,-4.6,1.75),(.10,-3.95,1.65),(.02,-.3,1.28),2)
    return u
@shot(2.20, 3.56)
def s02():
    kitchen(); y = you(); c = Cam(55,4)
    def u(t, T): y.idle(t,2); k = 5*math.sin(t*14); y.a(1,66+k,-10,66,hand=-20,inn=10); y.a(-1,66+k,-10,66,hand=-20,inn=10); y.face(t,tk(T,(2.2,3.56)),-24,.04,(0,.2),eye=1.12,tilt=5*math.sin(t*3),nod=6); c.go(t,1.36,(.1,-2.75,1.6),(.05,-2.5,1.6),(0,0,1.5),-3)
    return u
@shot(3.56, 5.26)
def s03():
    kitchen(); m = mom(); b = bill('$20',None,(0,0,0),(0,0,0),1.15); hearts = [box((.07,.02,.07),'#ff7aa8',None,emit=.5) for _ in range(6)]; c = Cam(54,4)
    def u(t, T):
        m.idle(t); k = snap(t,[(0,0),(.45,1)]); m.a(1,20+38*k,8,30+52*k); m.a(-1,46,-6,80,inn=-20); b.location = (.24,-.56,.75+.60*k); b.rotation_euler = (0,R(-8+4*math.sin(t*5)),0); m.face(t,tk(T,(4.15,5.1)),-14,.05,(0,0),tilt=9*k,eye=1.05)
        for i,o in enumerate(hearts): q = (t*.7+i/6)%1; o.location = ((-.62 if i%2 else .60)+.06*math.sin(q*8+i),.2,1.3+.9*q); o.rotation_euler = (0,R(45),0); o.scale = (math.sin(math.pi*q)+.01,)*3
        c.go(t,1.7,(.0,-2.75,1.6),(.0,-2.5,1.6),(0,0,1.5),3)
    return u
@shot(5.26, 6.88)
def s04():
    kitchen(); m = mom(loc=(.48,0,0),rz=-52); y = you(loc=(-.48,0,0),rz=52); b = bill('20',y.hand[1],(0,-.05,-.12),(0,0,-90),1.2); cal = empty(None,(-.38,2.3,2.25),(0,-3,0)); box((.62,.03,.52),'#ffffff',cal); box((.62,.04,.15),RED,cal,(0,0,.19)); text('FRIDAY',.11,'#ffffff',cal,(0,-.03,.19)); text('$$',.24,INK,cal,(0,-.03,-.06)); c = Cam(36)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.75,1)],.2); y.a(1,10+62*k,-4,10+10*k); y.a(-1,6,8,14); y.face(t,0,-6,.04,(.4,0),tilt=-4); m.idle(t+1); q = snap(t,[(0,0),(1.05,1)]); m.a(-1,10+60*q,-4,14); m.a(1,36,20,90,inn=-40); m.face(t,0,0,.02,(-.4,0)); c.go(t,1.62,(.25,-3.9,1.55),(.0,-3.5,1.5),(0,0,1.30),-2)
    return u
@shot(6.88, 8.61)
def s05():
    kitchen(); m = mom(); c = Cam(60,3)
    def u(t, T): m.idle(t,.4); m.a(1,36,16,96,inn=-46); m.a(-1,36,16,96,inn=-46); k = snap(t,[(0,0),(.55,1)]); m.face(t,tk(T,(7.45,8.5)),14*k,.0,(0,0),blink=False,tilt=-6*k); [setattr(m.eye[d],'scale',(1,1,1-.35*k)) for d in (-1,1)]; c.go(t,1.73,(0,-2.9,1.6),(0,-1.95,1.62),(0,0,1.60),lerp(t,0,-6,0,1.7))
    return u
@shot(8.61, 9.50)
def s06():
    kitchen(); y = you(); c = Cam(66,3)
    def u(t, T): y.idle(t,3); y.a(1,40,46,70,hand=-30); y.a(-1,40,46,70,hand=-30); y.face(t,max(.4,env(T)),-16,.08,(0,0),eye=1.3,blink=False,nod=-5); c.at((.03*math.sin(t*60),-2.3+.5*t,1.55),(0,0,1.58),6)
    return u
@shot(9.50, 10.76)
def s07():
    kitchen(); m = mom(); r = roll(None,(0,-.55,1.42),1.7,.50); c = Cam(36)
    def u(t, T): m.idle(t); k = snap(t,[(0,.02),(.35,.35),(.55,.7),(.75,1)],.16); r.scale = (1,1,k); r.rotation_euler = (R(4*math.sin(t*14)),0,0); m.a(1,70,-12,40,inn=-4); m.a(-1,70,-12,40,inn=-4); m.face(t,0,10,.0,(0,-.2),tilt=3*math.sin(t*4)); c.go(t,1.26,(.3,-3.7,1.7),(.1,-3.5,1.35),(0,0,1.15),-4)
    return u
@shot(10.76, 12.70)
def s08():
    e = slip(); a = line(e,.84,'MAKING YOU','$400'); b = line(e,.62,'BEING BORN','$9,000'); g = line(e,.40,'SCREAMING','$50/HR'); w = line(e,-.80,'COMPLAINING','$12'); z = line(e,-1.02,'ATTITUDE','$700'); c = Cam(40)
    def u(t, T): [setattr(q,'scale',(pop(t,k,.1),)*3) for q,k in ((a,.1),(b,.85),(g,1.3))]; c.go(t,1.94,(.3,-4.2,.6),(.0,-3.5,.25),(0,0,.12),lerp(t,-6,-1,0,1.9))
    return u
def womb():
    reset('#e58aa0',.55); P = '#e88fa6'; room(P,'#c9667f',w=2.4,d=4,h=2.3,back=1.1,base='#d9778f'); box((3,4,.1),'#d97a92',None,(0,0,2.25)); [ico((.5,.3,.4),'#f0a3b6',None,(x,1.0,z),sub=2,jit=.1,seed=i) for i,(x,z) in enumerate(((-1.05,.3),(1.05,.3),(-1.25,1.2),(1.25,1.2)))]
    cyl(.35,.12,'#8a4a5a',None,(.0,0,.06)); point((0,-.9,2.0),45,'#ffd0c0',.3); area((0,-3,1.6),(0,0,.9),35,1.5)
    n = empty(None,(-.42,1.02,1.62),(0,-5,0)); box((.52,.02,.42),PAPER,n); text('RENT',.13,RED,n,(0,-.02,.08)); text('DUE',.13,RED,n,(0,-.02,-.08)); return n
@shot(12.70, 14.31)
def s09():
    womb(); y = you(); c = Cam(34); y.root.scale = (.72,)*3; [y.l(d,118,128,18) for d in (-1,1)]; y.root.location = (0,0,-.38)
    def u(t, T): y.a(1,58,10,66); y.a(-1,58,10,66); y.face(t,0,-8,.02,(.5*math.sin(t*3),.4),tilt=4*math.sin(t*2)); c.go(t,1.6,(.2,-2.9,1.1),(.0,-2.6,1.1),(0,0,.95),3)
    return u
@shot(14.31, 15.66)
def s10():
    womb(); y = you(); y.root.scale = (.72,)*3; f = empty(None,(.42,1.0,1.58),(0,4,0)); box((.60,.03,.46),'#8a5a3c',f); box((.52,.035,.38),'#d9d3c4',f); text('WINDOW',.095,INK,f,(0,-.03,.07)); text('+$80/MO',.095,RED,f,(0,-.03,-.08)); c = Cam(36); [y.l(d,118,128,18) for d in (-1,1)]; y.root.location = (-.05,0,-.38)
    def u(t, T): k = snap(t,[(0,0),(.3,1)]); y.a(1,30+70*k,24,20,hand=-20); y.a(-1,50,30,80,hand=-40); y.face(t,tk(T,(14.31,15.6)),14,.02,(0,0),yaw=8*math.sin(t*5)); c.go(t,1.35,(-.1,-2.7,1.1),(.05,-2.4,1.1),(.04,0,1.0),-3)
    return u
@shot(15.66, 17.44)
def s11():
    reset('#bcd9f0',.75); sun((45,12,30),2.5); box((30,30,.1),'#8fb8dd',None,(0,0,-.05)); rn = random.Random(3); D = []
    for i in range(150):
        a = rn.uniform(0,6.28); rr = 1.5*math.sqrt(rn.random()); z = max(.06,(1.5-rr)*.95*rn.random()+.06); e = empty(None,(rr*math.cos(a),.5+rr*math.sin(a),z),(rn.uniform(-30,30),rn.uniform(-30,30),rn.uniform(0,360))); box((.34,.26,.12),'#ffffff',e,top=.7); box((.30,.05,.03),'#f2c230' if i%3 else '#6cc0e8',e,(0,-.11,.05)); D.append((e,z,rn.random()*1.1))
    y = you(loc=(0,-.1,-.35)); c = Cam(34)
    def u(t, T):
        for e,z,d in D: q = clamp((t-d+.3)/.35); e.location.z = z+4*(1-q)**2
        y.a(1,20,80+10*math.sin(t*12),30); y.a(-1,20,80-10*math.sin(t*12),30); y.face(t,.3,-22,.07,(.4*math.sin(t*6),.6),eye=1.2); c.go(t,1.8,(.3,-4.6,1.5),(0,-4.2,1.6),(0,0,1.0),3)
    return u
@shot(17.44, 18.75)
def s12():
    street(); m = mom(rz=60); y = you(rz=60); c = Cam(33); [y.l(d,70,80,26) for d in (-1,1)]
    def u(t, T):
        X = -3+1.3*t; m.root.location = (X,0,0); m.walk(t,9,26); m.tor.rotation_euler = (R(16),0,0); m.a(1,-20,16,70); m.a(-1,-20,16,70); m.face(t,0,20,0,(0,0),nod=-12); y.root.location = (X-.30,.17,.52+.03*abs(math.sin(t*9))); y.a(1,70,-10,40); y.a(-1,70,-10,40); y.face(t,.4*abs(math.sin(t*8)),-12,.05,(.3,0)); c.at((X+.5,-4.4,1.4),(X-.05,0,1.28),-4)
    return u
@shot(18.75, 20.40)
def s13():
    reset('#39435c',.8); box((8,.1,9),'#2c3550',None,(0,.8,0)); area((1,-3,2),(0,0,0),60,2); e = empty(); box((1.5,.5,1.5),'#f2c230',e,(0,.2,.45),top=.95); box((1.3,.05,1.2),INK,e,(0,-.08,.45)); text('MOM-O-METER',.145,'#ffe14a',e,(0,-.12,.86),emit=.6); text('MILES CARRIED',.09,'#ffffff',e,(0,-.12,.66)); N = [(k,text('$'+f'{v:,}',.28,'#ff5a4a',e,(0,-.12,.34),emit=1)) for k,v in enumerate((90,420,1150,3700,8800,21400,64000,120500))]; f = empty(e,(.62,-.1,1.35)); box((.05,.05,.3),INK,f); box((.34,.06,.16),RED,f,(.0,0,.22)); c = Cam(42)
    def u(t, T): i = min(7,int(t*6.5)); [setattr(o,'hide_render',k!=i) for k,o in N]; e.rotation_euler = (0,R(1.5*math.sin(t*40)),0); f.rotation_euler = (0,R(snap(t,[(0,60),(.3,0)])),0); c.go(t,1.65,(-.3,-4.0,.4),(0,-3.3,.35),(0,0,.25),3)
    return u
@shot(20.40, 22.67)
def s14():
    e = slip(); text('TOTAL',.24,INK,e,(0,-.04,.82)); m = empty(e,(0,-.08,.48)); text('$2,000,000',.25,RED,m); q = empty(e,(0,-.05,-.86),(0,-4,0)); box((1.3,.03,.34),INK,q); text('TIP: 30%',.17,'#ffffff',q,(0,-.03,0)); c = Cam(42)
    def u(t, T): k = t-.78; m.scale = (snap(t,[(0,3),(.84,1)],.1) if t>.76 else .001,)*3; q.scale = (pop(t,1.65),)*3; s = .05*math.sin(t*90)*max(0,1-(t-.9)*5)*(t>.9); c.go(t,2.27,(.2,-4.2,.3),(0,-3.4,.2),(s,0,.15+s),lerp(t,5,0,0,2.2))
    return u
@shot(22.67, 24.95)
def s15():
    kitchen(); y = you(); c = Cam(46,4); [box((.13,.03,.17),'#f4f1ea',y.hip,(.17*d,-.14,-.06),(0,12*d,0),top=.8) for d in (-1,1)]
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.25,1)]); y.a(1,22*k,30,70,hand=-20); y.a(-1,22*k,30,70,hand=-20); y.face(t,tk(T,(23.2,24.95)),-20,.05,(0,0),tilt=-6,eye=1.08); c.go(t,2.28,(.15,-3.1,1.45),(.05,-2.6,1.5),(0,0,1.36),3)
    return u
@shot(24.95, 26.97)
def s16():
    kitchen(); m = mom(); c = Cam(54,4); [m.fingers(d) for d in (-1,1)]
    def u(t, T): m.idle(t,.5); k = snap(t,[(0,0),(.75,1)]); m.a(1,20+20*k,10+62*k,60-50*k,hand=-10); m.a(-1,30,34,100,inn=-30); m.face(t,tk(T,(25.6,26.9)),12,0,(0,0),yaw=-6*k); c.go(t,2.0,(0,-2.9,1.6),(0,-2.35,1.6),(.03,0,1.5),-4)
    return u
@shot(26.97, 28.58)
def s17():
    reset('#a9dcf5',.75); sun((48,8,28),3); house_front(); y = you(loc=(-.3,-1.5,0),rz=60); b = ico((.75,.7,.85),'#2b2e38',None,sub=2,jit=.08,rough=.4); k2 = cyl(.10,.25,'#2b2e38',None,r2=.2); c = Cam(33)
    def u(t, T): X = -1.2+.75*t; y.root.location = (X,-1.5,0); y.walk(t,10,24); y.tor.rotation_euler = (R(24),0,0); y.a(1,-46,0,10); y.a(-1,-46,0,10); y.face(t,.3,-20,.03,(.3,0),nod=-16); b.location = (X-.95,-1.35,.80+.03*abs(math.sin(t*10))); k2.location = (X-.42,-1.42,1.22); k2.rotation_euler = (0,R(60),0); c.at((X+.1,-6.0,1.4),(X-.30,-1.5,1.02),-3)
    return u
@shot(28.58, 29.58)
def s18():
    reset('#a9dcf5',.75); sun((48,8,28),3); house_front(); y = you(rz=62); mw = empty(None,(0,0,0),(0,0,62)); box((.55,.7,.22),RED,mw,(0,0,.22)); cyl(.16,.16,INK,mw,(0,0,.40)); [cyl(.12,.07,INK,mw,(x,yy,.12),(0,90,0),n=10) for x in (-.3,.3) for yy in (-.28,.28)]; [box((.04,.9,.04),INK,mw,(.2*d,.62,.66),(-38,0,0)) for d in (-1,1)]; box((.46,.04,.04),INK,mw,(0,.98,.94)); G = [box((.03,.03,.14),'#4f9a3a' if i%2 else '#8fd05a',None) for i in range(26)]; c = Cam(33)
    def u(t, T):
        X = -1.3+2.0*t; mw.location = (X+.45,-2.35+.01*math.sin(t*90),.01*math.sin(t*80)); y.root.location = (X-.62,-1.85,0); y.walk(t,15,34); y.a(1,52,-4,18); y.a(-1,52,-4,18); y.face(t,.8,-10,.05,(0,0),eye=1.15)
        for i,o in enumerate(G): q = (t*2.2+i/26)%1; o.location = (X+.1-1.4*q*((i%5)/4+.3),-2.5-.3*((i%3)-1),.2+2.6*q*(1-q)*(.6+(i%4)/4)); o.rotation_euler = (q*9+i,q*7,i)
        c.at((X+.1,-6.4,1.4),(X,-2,1.0),4+2*math.sin(t*30)*.3)
    return u
@shot(29.58, 30.65)
def s19():
    e = phoneui('#f6f4fa'); q = empty(e,(0,-.1,.55)); box((1.1,.03,.72),'#ffffff',q); text('STORAGE FULL',.13,RED,q,(0,-.03,.18)); text('91,000 PHOTOS',.105,INK,q,(0,-.03,-.02)); text('OF THE DOG',.105,INK,q,(0,-.03,-.18)); c = Cam(42)
    for i in range(12): f = empty(e,(-.42+.28*(i%4),-.08,-.45-.28*(i//4))); box((.25,.02,.25),('#f2c230','#8fd0ff','#ff9ab8')[i%3],f); ico((.06,.02,.06),'#8a5a3c',f,(0,-.02,0)); [ico((.02,.02,.035),'#5a3420',f,(.055*d,-.02,.05)) for d in (-1,1)]
    def u(t, T): q.scale = (pop(t,.12),)*3; c.go(t,1.07,(.2,-4.1,.1),(0,-3.6,.1),(0,0,.05),4)
    return u
@shot(30.65, 32.05)
def s20():
    kitchen(); table(); y = you(loc=(-.42,0,0)); atable(y); F = []
    for i,(x,yy,sc,hc) in enumerate(((.40,-.02,'#6fa86a','#d5d5da'),(.98,.75,'#c9a04a','#e8e2ee'),(-.02,1.35,'#6a86c9','#cfd6dd'))): f = Char(skin=('#c98d63','#eab896','#8a5a3c')[i],shirt=sc,pants='#6b5a7a',hair=hc,style='afro',sleeve='long',loc=(x,yy,0),rz=-14); p = handset(f.hand[-1],i); p.location = (0,-.06,-.14); p.rotation_euler = (R(-70),0,0); F.append(f)
    ph = [handset(None,i) for i in range(5)]; [(setattr(p,'location',(-.75+.22*i,-.72,.86+.0*i)),setattr(p,'rotation_euler',(R(-80),0,R(20*i)))) for i,p in enumerate(ph)]; c = Cam(36)
    def u(t, T):
        y.a(1,50+6*math.sin(t*22),-12,54); y.a(-1,50-6*math.sin(t*22),-12,54); y.face(t,0,-16,.03,(.6,.2),yaw=12*snap(t,[(0,0),(.35,1)]),eye=1.1)
        for i,f in enumerate(F): f.idle(t+i); f.a(-1,64,2,44+6*math.sin(t*6+i)); f.a(1,20,14,70); f.face(t,.6*max(0,math.sin(t*13+i*2)),-10,.04,(-.3,-.1),tilt=4*math.sin(t*5+i))
        c.go(t,1.4,(.3,-4.0,1.7),(.1,-3.6,1.65),(.08,0,1.30),-3)
    return u
@shot(32.05, 33.53)
def s21():
    kitchen(); table(); y = youold(); atable(y); p = handset(y.hand[1],0); p.location = (0,-.06,-.13); p.rotation_euler = (R(-70),0,0); c = Cam(50,4)
    def u(t, T): y.idle(t); y.a(1,52,-10,72); y.a(-1,52+7*math.sin(t*20),-14,60); y.face(t,0,-14,.02,(.2*math.sin(t*3),-.5*snap(t,[(0,1),(.7,0)])),nod=8*snap(t,[(0,1),(.7,0)])); [setattr(y.eye[d],'scale',(1,1,y.eye[d].scale.z*.75)) for d in (-1,1)]; c.go(t,1.48,(.15,-3.0,1.5),(.05,-2.7,1.45),(0,0,1.28),3)
    return u
@shot(33.53, 35.33)
def s22():
    kitchen(); table(); y = youold(); atable(y); m = mom(True,loc=(.80,-.1,0),rz=-35); q = handset(m.hand[-1],1); q.location = (0,-.06,-.14); q.rotation_euler = (R(-70),0,0); rn = random.Random(8); S = []
    for k,(x,yy,n) in enumerate(((-.70,-.55,17),(-.98,.55,42),(-.62,1.0,50),(.35,1.1,46))):
        for i in range(n): p = handset(None,i+k); p.location = (x+rn.uniform(-.03,.03),yy,(.86 if k==0 else .03)+.035*i); p.rotation_euler = (R(-90),0,R(rn.uniform(-25,25)))
    c = Cam(34)
    def u(t, T): y.idle(t); y.a(1,50+6*math.sin(t*18),-12,54); y.a(-1,50-6*math.sin(t*18),-12,54); k = snap(t,[(0,0),(.55,1)]); y.face(t,0,-18,.03,(.6*k,.3),yaw=14*k); m.idle(t); m.a(-1,20+44*k,0,40); m.a(1,20,20,80); m.face(t,.5*max(0,math.sin(t*14))*(t>.5),-8,.04,(-.3,0),tilt=5); c.go(t,1.8,(-.3,-4.5,1.8),(.0,-4.1,1.7),(-.02,0,1.25),-2)
    return u
@shot(35.33, 37.31)
def s23():
    e = slip(); text('TOTAL',.24,INK,e,(0,-.04,.82)); text('$2,000,000',.25,RED,e,(0,-.05,.48)); m = empty(e,(0,-.14,.30),(0,-16,0)); box((1.34,.03,.56),'#1f8a5b',m); box((1.24,.035,.46),PAPER,m); text('PAID',.38,'#1f8a5b',m,(0,-.03,0)); st = empty(None,(0,-.3,2)); cyl(.10,.5,'#8a5634',st,(0,0,.35)); box((1.3,.5,.14),INK,st,(0,0,.05)); c = Cam(42)
    def u(t, T): h = snap(t,[(0,0),(1.22,1)],.1)-snap(t,[(0,0),(1.5,1)],.25); st.location = (0,-.45,2.6-2.1*h); m.scale = (.001 if t<1.30 else 1,)*3; s = .05*math.sin(t*90)*max(0,1-(t-1.32)*6)*(t>1.32); c.go(t,1.98,(.2,-4.3,.3),(0,-3.5,.25),(s,0,.2+s),-3)
    return u
@shot(37.31, 38.13)
def s24():
    kitchen(); y = youold(); cf = confetti(40,3); c = Cam(36)
    def u(t, T): y.a(1,165,-14,10); y.a(-1,165,-14,10); y.hip.location.z = .86+.12*abs(math.sin(t*13)); y.face(t,1,-10,.07,(0,.3),eye=1.15,tilt=7*math.sin(t*13)); fall(cf,t+.5); c.at((.1,-3.9+.4*t,1.35),(0,0,1.42),4)
    return u
@shot(38.13, 39.58)
def s25():
    kitchen(); m = mom(True); P = tears(m,8); c = Cam(62,3)
    def u(t, T): m.idle(t,3); s = abs(math.sin(t*15)); m.a(1,70,-16,104,hand=20); m.a(-1,70,-16,104,hand=20); m.face(t,.35+.4*s,-26,.05,(0,.2),tilt=5*math.sin(t*8),nod=-4*s); cry(P,t); c.go(t,1.45,(0,-2.5,1.5),(0,-2.25,1.55),(0,0,1.53),-3)
    return u
@shot(39.58, 41.99)
def s26():
    kitchen(); m = mom(True,loc=(.27,.02,0),rz=-20); y = youold(loc=(-.30,-.05,0),rz=14); P = tears(m,4); c = Cam(48,5)
    def u(t, T): m.idle(t); y.idle(t,.5); m.a(-1,-24,48,16); m.a(1,58,-22,60); m.face(t,tk(T,(40.1,41.95)),-18,.05,(-.5,.1),tilt=-9); cry(P,t*.7); y.a(1,8,4,10); y.a(-1,8,4,10); y.face(t,0,-20,.05,(.2,.3),tilt=7,eye=1.15); c.go(t,2.4,(.1,-3.3,1.6),(0,-2.9,1.6),(-.01,0,1.46),3)
    return u
@shot(41.99, 42.65)
def s27():
    kitchen(); m = mom(True); pl = empty(None,(.0,-.50,1.14)); cyl(.20,.03,'#ffffff',pl,n=12,r2=.28); sandwich(pl,(0,0,.05),1.1); c = Cam(52,5)
    def u(t, T): m.idle(t); k = snap(t,[(0,0),(.12,1)]); m.a(1,62,-6,40,hand=-60); m.a(-1,62,-6,40,hand=-60); pl.location.z = .95+.24*k; m.face(t,tk(T,(42,42.6)),-16,.06,(0,0),tilt=8,eye=1.08); c.at((.05,-2.75+.2*t,1.68),(0,0,1.47),-4)
    return u
@shot(42.65, 43.88)
def s28():
    kitchen(); table(); y = youold(); atable(y); s = sandwich(None,(0,-.45,1.15),.9); c = Cam(54,4); bt = [ico(.02,'#e6b877',None) for _ in range(6)]
    def u(t, T):
        k = snap(t,[(0,0),(.35,1)])-.25*snap(t,[(0,0),(.85,1)]); y.a(1,50+20*k,-8,66+10*k,inn=-6); y.a(-1,50+20*k,-8,66+10*k,inn=-6); s.location = (0,-.50+.10*k,.98+.27*k); s.rotation_euler = (R(18),0,0); y.face(t,(1 if .25<t<.52 else .35*abs(math.sin(t*17))*(t>.6)),-12,.05,(0,-.3*(t<.5)),eye=1.1)
        for i,o in enumerate(bt): q = clamp((t-.52)*2); o.location = (.3*(i-2.5)*q*.5,-.45-.1*q,1.25-.9*q*q)
        c.go(t,1.23,(.1,-2.8,1.45),(0,-2.55,1.42),(0,0,1.27),3)
    return u
@shot(43.88, 45.90)
def s29():
    kitchen(); m = mom(True); r = empty(None,(0,-.55,1.36)); box((.62,.014,1.5),PAPER,r,pivot=(0,0,-1)); text('SANDWICH',.088,INK,r,(0,-.02,-.11)); text('$40,000',.125,RED,r,(0,-.02,-.25)); text('BITES: 1',.065,INK,r,(0,-.02,-.74)); text('INTEREST: YES',.065,INK,r,(0,-.02,-.85)); c = Cam(44,8)
    def u(t, T): m.idle(t,.3); k = snap(t,[(0,.02),(.62,1)],.2); r.scale = (1,1,k); r.rotation_euler = (R(2*math.sin(t*8)),0,0); m.a(1,68,-4,44); m.a(-1,68,-4,44); m.face(t,0,14,.0,(0,0),blink=t<1.2); [setattr(m.eye[d],'scale',(1,1,m.eye[d].scale.z*.7)) for d in (-1,1)]; c.go(t,2.0,(0,-3.5,1.5),(0,-3.05,1.5),(0,0,1.30),lerp(t,4,0,0,2))
    return u
main()
