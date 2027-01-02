import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
start(__file__)
borrow('trial','confetti','fall','street'); borrow('lend20','bedroom'); borrow('monday','kitchen','table')
TW = '#fbf6ea'
def tooth(par, loc=(0,0,0), rot=(0,0,0), sc=1, face=False):
    """molar about .3 tall, centre of the crown at origin"""
    e = empty(par,loc,rot); e.scale = (sc,)*3; box((.24,.20,.18),TW,e,(0,0,0),top=1.08); [box((.10,.18,.05),TW,e,(.06*d,0,.105),top=.7) for d in (-1,1)]; [box((.085,.13,.15),TW,e,(.07*d,0,-.16),(180,0,0),top=.45) for d in (-1,1)]
    return e
def wings(c, col='#d8f0ff'): w = {}; [w.__setitem__(d,empty(c.tor,(.06*d,.16,.45))) for d in (-1,1)]; [(box((.42,.02,.30),col,w[d],(.24*d,0,.14),(0,-28*d,0),top=.55,emit=.3),box((.30,.02,.20),col,w[d],(.18*d,0,-.10),(0,24*d,0),top=.55,emit=.3)) for d in (-1,1)]; return w
def crown(c): cyl(.17,.08,'#f3b62b',c.head,(0,0,.30),n=8,**GOLD); [cyl(.035,.11,'#f3b62b',c.head,(.15*math.cos(a),.15*math.sin(a),.38),n=5,r2=.005,**GOLD) for a in [i*1.047 for i in range(6)]]
def skirt(c): [cyl(.30+.04*i,.11,['#ff8ac0','#ffa8d2','#ffc4e2'][i],c.hip,(0,0,.02-.06*i),n=12,r2=.20) for i in range(3)]
def wand(c, d=1): e = empty(c.hand[d],(0,-.05,-.08),(-90,0,0)); cyl(.014,.46,'#ffffff',e,(0,0,.2)); k = empty(e,(0,0,.46)); [box((.22,.03,.06),YEL,k,rot=(0,a,0),top=.9,emit=.8) for a in (0,60,120)]; return k
def fairy(**k): f = homie(**k); f.shades(); skirt(f); f.wi = wings(f); return f
SH_ = '#3d3a8c'
def shade(**k):
    c = Char(skin=SH_,shirt=SH_,pants=SH_,hair=SH_,style='short',shoes=SH_,sleeve='long',**k); [o.data.materials.clear() or o.data.materials.append(mat('#2a2768')) for o in c.mouth.children]; return c
def grin(c, teeth=True):
    """big mouth plate with (or without) teeth; returns empty to scale"""
    q = empty(c.head,(0,-.245,-.115)); box((.24,.02,.11),'#6e1420',q)
    if teeth: [box((.042,.02,.042),'#ffffff',q,(-.092+.046*i,-.012,z)) for i in range(5) for z in (.026,-.022)]
    return q
def gums(c): box((.10,.03,.035),'#e88a94',c.mouth,(0,-.02,.012))
def dentist():
    reset('#dff0f4',.6); room('#9fd4dc','#dfe3e8',back=2.2,base='#ffffff'); sign(None,(0,2.12,2.55),1.9,.55,'#ffffff',('DR. OUCH',.25,BLU,.06),('PAY FIRST. SCREAM LATER.',.08,RED,-.17)); tooth(None,(-1.05,2.0,1.75),sc=1.7); area((1.3,-3,3.2),(0,0,1.1),130,1.5); area((-1.4,-1.2,3),(0,.5,1.2),45,1); box((.05,.05,2.6),MET,None,(1.05,.9,1.3)); cyl(.20,.10,'#ffffff',None,(1.0,.85,2.10),n=10); cyl(.16,.03,'#fff6c8',None,(1.0,.85,2.04),n=10,emit=2)
def doc(**k):
    c = Char(skin='#c98d63',shirt='#ffffff',pants='#8fb4dd',hair='#8b8b92',style='short',sleeve='long',**k); box((.26,.05,.15),'#a8dcf0',c.neck,(0,-.13,.0)); cyl(.085,.03,MET,c.head,(0,-.24,.23),(80,0,0),n=10); return c
def castle(door=True):
    """house built of teeth"""
    reset('#c9b6ee',.8); sun((48,14,26),2.6); box((40,40,.1),'#8fc98a',None,(0,4,-.05)); box((1.1,8,.02),'#f4c8dc',None,(0,-3,.01)); rn = random.Random(4)
    for r in range(6):
        for i in range(8):
            x = -1.75+.5*i+(.12 if r%2 else -.12)
            if not (abs(x)<.50 and r<4): tooth(None,(x,1.0,.28+.46*r),(0,rn.uniform(-5,5),0),1.75)
    [tooth(None,(-1.5+.6*i,1.0,3.05),(180,0,0),1.9) for i in range(6)]; [tooth(None,(s*2.35,1.3,.5+.62*r),(0,0,20*s),2.4) for s in (-1,1) for r in range(6)]
    box((3.6,.4,2.6),'#e9dff5',None,(0,1.4,1.3)); d = empty(None,(-.47,.78,0)); 
    if door: box((.94,.08,1.9),'#ff8ac0',d,(.47,0,.95)); ico(.05,'#f3b62b',d,(.80,-.07,.95),**GOLD); [box((.34,.03,.6),'#ffb0d4',d,(.25+.44*i,-.05,z)) for i in range(2) for z in (.5,1.3)]
    return d
def lair():
    reset('#e9c8e4',.55); room('#c98ad0','#8f5f9a',back=2.2,base='#ffffff'); rn = random.Random(7); [tooth(None,(rn.uniform(-1.9,1.9),rn.uniform(.8,1.8),.14+.10*rn.random()),(rn.uniform(0,90),rn.uniform(-60,60),rn.uniform(0,360)),1.0) for _ in range(46)]; sign(None,(0,2.12,2.55),1.7,.5,YEL,('TOOTH CO.',.24,PUR,.06),('WE BITE',.10,INK,-.15)); area((1.3,-3,3.2),(0,0,1.1),130,1.5); area((-1.5,-1.2,3),(0,.5,1.2),50,1,'#ffb8e0')

@shot(0, 2.39)
def s01():
    bedroom(True); y = you(loc=(-.52,-.9,0),rz=140); f = shade(loc=(.42,-.25,0),rz=-20); w = wings(f); [cyl(.34-.03*i,.10,SH_,f.hip,(0,0,.02-.05*i),n=12,r2=.2) for i in range(2)]; T = tooth(None,(.0,-.75,1.25),sc=.8); pl = point((.35,.5,1.9),60,'#b9a8ff',.2); b = bill('$20',f.hand[-1],(0,-.05,-.14),(0,0,90),1.0); c = Cam(36)
    def u(t, T_): f.idle(t); [setattr(w[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; f.a(-1,70,-4,14); f.a(1,10,10,30); f.face(t,0,0,0,(-.4,0),yaw=-14); f.root.location.z = .12+.04*math.sin(t*5); k = snap(t,[(0,0),(.5,1)]); y.idle(t); y.a(1,10+66*k,-2,20-10*k); y.a(-1,8,6,10); y.face(t,yaw=14); T.location = (-.22+.04*k,-.95,.85+.45*k); T.rotation_euler = (0,R(6*math.sin(t*6)),R(t*60)); c.go(t,2.39,(.35,-5.0,1.7),(.1,-4.4,1.6),(0,-.2,1.28),3)
    return u
@shot(2.39, 3.30)
def s02():
    bedroom(); y = you(loc=(0,-1.3,0)); gums(y); T = tooth(None,(0,0,0),sc=.55); c = Cam(56)
    def u(t, T_): k = snap(t,[(0,0),(.35,1)],.3); y.idle(t); both(y,40,16,90,hand=-60); y.face(t,.9*(t>.3),-24,.05,(.3*k,-.7*k),eye=1.1,tilt=5*k); T.location = (.03+.30*k,-1.55-.35*k,1.55+.35*math.sin(k*2.6)-.18*k); T.rotation_euler = (R(400*t),R(300*t),0); c.go(t,.91,(.1,-4.3,1.6),(0,-4.0,1.6),(0,-1.3,1.50),-4)
    return u
@shot(3.30, 4.65)
def s03():
    bedroom(); y = you(loc=(0,-1.3,0)); gums(y); [box((.22,.01,.02),INK,y.tor,(.0,-.146,.0)) for _ in range(1)]; T = tooth(None,(0,-1.98,1.22),sc=.8); c = Cam(48); q = sign(None,(.0,-.2,2.30),1.05,.24,PAPER,('AGE: 34',.15,RED,0))
    def u(t, T_): y.idle(t); both(y,62,-10,62,inn=-10); T.rotation_euler = (0,0,R(40*t)); y.face(t,0,-14,.02,(0,-.6),nod=5); q.scale = (pop(t,.45),)*3; c.go(t,1.35,(.1,-5.0,1.7),(0,-4.5,1.65),(0,-1.3,1.45),3)
    return u
@shot(4.65, 6.03)
def s04():
    bedroom(True); y = you(loc=(-.48,1.0,.58)); y.root.rotation_euler = (R(-84),0,0); y.root.location = (-.48,-.55,.62); box((.94,1.25,.12),'#c9503f',None,(-.48,-.05,.78)); T = tooth(None,(0,0,0),sc=.8); h = paw(None); h.scale = (.9,)*3; c = Cam(44)
    def u(t, T_): k = snap(t,[(0,0),(.55,1)],.25); y.face(t,0,-10,.02,(.5,.3),yaw=-20); T.location = (.10-.32*k,.55+.35*k,.95-.05*k); h.location = (.14-.32*k,.40+.35*k,.86-.05*k); h.rotation_euler = (R(-60),0,R(20)); h.scale = (.9 if t<1.0 else .9*(1-clamp((t-1)*5))+.001,)*3; c.go(t,1.38,(.9,-2.2,2.5),(.7,-1.7,2.35),(-.25,.7,.75),-4)
    return u
@shot(6.03, 6.84)
def s05():
    bedroom(); y = you(loc=(-.48,.35,.30)); [y.l(d,90,10,4) for d in (-1,1)]; [setattr(o,'hide_render',True) for d in (-1,1) for o in y.shin[d].children]; box((.94,1.1,.14),'#c9503f',None,(-.48,-.05,.66)); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.15,1)],.12); y.root.location = (-.48,.70,-.22); y.root.rotation_euler = (R(-50*(1-k)),0,0); both(y,20,18,20); y.face(t,.6*k,-22,.05,(0,0),eye=1.0+.15*k,blink=False); c.go(t,.81,(.2,-3.0,1.7),(.0,-2.7,1.6),(-.42,.7,1.10),4)
    return u
@shot(6.84, 8.12)
def s06():
    bedroom(); y = you(loc=(0,-1.3,0)); gums(y); b = bill('$20',None,(0,-1.95,1.2),(0,0,0),1.6); sp = sparkles([(-.36,-1.9,1.50),(.38,-1.9,1.08),(.34,-1.9,1.62)]); c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(.12,1)]); y.idle(t,2); both(y,54+12*k,-10,54,inn=-8); b.location.z = .95+.33*k; b.rotation_euler = (0,R(5*math.sin(t*14)),0); y.face(t,.9*(t<.9),-16,.06,(0,-.4),eye=1.15); [setattr(o,'scale',(.8*max(.001,math.sin(t*8+i*2)),)*3) for i,o in enumerate(sp)]; c.go(t,1.28,(.1,-4.5,1.6),(0,-4.1,1.55),(0,-1.3,1.42),-3)
    return u
@shot(8.12, 9.14)
def s07():
    bedroom(); y = you(loc=(-.18,-1.3,0)); gums(y); L = [sign(None,(.36,-1.5,2.12-.18*i),.01,.01,INK,(s,.085,c_,0)) for i,(s,c_) in enumerate((('1 TOOTH','#ffffff'),('= $20','#bff0a8'),('x 31',YEL)))]; c = Cam(50)
    def u(t, T): y.idle(t); y.a(1,60,10,112,hand=-20,inn=-10); y.a(-1,30,-4,80,inn=-40); y.face(t,0,8,.0,(.6,.8),tilt=7); [setattr(o,'scale',(pop(t,.05+.22*i),)*3) for i,o in enumerate(L)]; c.go(t,1.02,(.1,-4.9,1.6),(.05,-4.6,1.6),(.10,-1.3,1.55),3)
    return u
@shot(9.14, 10.91)
def s08():
    bedroom(); y = you(loc=(0,-1.3,0)); gums(y); q = grin(y); q.scale = (1,1,1); c = Cam(62); q2 = sign(None,(0,-1.0,2.20),.62,.20,GRN,('31 x $20',.10,'#ffffff',0))
    def u(t, T): k = snap(t,[(0,0),(.55,1)]); y.face(t,0,14*k,.03,(0,0),blink=False,tilt=5*k); squint(y,1-.25*k); q.scale = (.5+.5*k,1,.4+.7*k); both(y,50,10,112-10*k,hand=-10); y.idle(t,.5); q2.scale = (pop(t,.62),)*3; c.go(t,1.77,(0,-4.3,1.66),(0,-3.5,1.64),(0,-1.3,1.60),lerp(t,0,-6,0,1.7))
    return u
def candy(n, seed, x=1.2, z=(.05,.1), y=(-.6,.6)): rn = random.Random(seed); C = ['#ff5a8a','#5ac8fa','#ffe14a','#7be07b','#ff9a3c','#b77fd6']; return [(ico(.07,rn.choice(C),None,(rn.uniform(-x,x),rn.uniform(*y),rn.uniform(*z)),jit=.05,seed=i) if i%3 else cyl(.10,.04,rn.choice(C),None,(rn.uniform(-x,x),rn.uniform(*y),rn.uniform(*z)),(rn.uniform(0,90),rn.uniform(0,90),0),n=8)) for i in range(n)]
def lolly(par, loc, c_='#ff5a8a', sc=1): e = empty(par,loc); e.scale = (sc,)*3; cyl(.015,.34,'#ffffff',e,(0,0,-.2)); cyl(.13,.05,c_,e,(0,0,.05),(90,0,0),n=10); cyl(.075,.055,'#ffffff',e,(0,0,.05),(90,0,0),n=10); cyl(.035,.06,c_,e,(0,0,.05),(90,0,0),n=8); return e
@shot(10.91, 12.03)
def s09():
    street(); y = you(loc=(0,0,0)); C = candy(40,3,1.2,(0,3),(-.4,.5)); P = [(o,o.location.x,o.location.y,o.location.z) for o in C]; c = Cam(40)
    def u(t, T):
        both(y,120,40,20,hand=-30); y.face(t,1,-10,.05,(0,.6),nod=-16,tilt=4*math.sin(t*9)); y.idle(t,2)
        for o,x,yy,z in P: q = (z/3+t*.8)%1; o.location = (x*(.35+.65*q),yy-.1,3.3*(1-q))
        c.go(t,1.12,(.2,-4.6,1.3),(0,-4.1,1.4),(0,0,1.42),-4)
    return u
def eatset(y, t, sp=15): y.face(t,abs(math.sin(t*sp)),-4,.04,(0,-.3),nod=5*math.sin(t*sp))
@shot(12.03, 12.90)
def s10():
    kitchen(); table(); y = you(loc=(0,.02,0)); box((.5,.1,1.0),'#c9503f',None,(0,.36,.75)); sit(y); y.root.location.z = -.27; [o.location.__setattr__('z',.9) for o in []]; cyl(.20,.14,'#ffffff',None,(0,-.62,.90),n=12,r2=.28); rn = random.Random(3); [ico(.06,rn.choice(['#ff5a8a','#5ac8fa','#ffe14a','#7be07b']),None,(rn.uniform(-.2,.2),-.62+rn.uniform(-.2,.2),.99+.06*rn.random()),jit=.05) for _ in range(26)]; k_ = ico(.06,'#ff5a8a',y.hand[1],(0,-.05,-.12)); sign(None,(.0,-.96,.60),.01,.01,INK,('',.1,INK,0)); c = Cam(46)
    def u(t, T): s = .5+.5*math.sin(t*16); y.a(1,40+34*s,-4,40+66*s,inn=-10); y.a(-1,46,8,30); eatset(y,t,16); c.go(t,.87,(.1,-3.7,1.7),(0,-3.4,1.6),(0,0,1.22),3)
    return u
@shot(12.90, 13.72)
def s11():
    street(); y = you(); l = [lolly(y.hand[d],(0,-.05,-.10),c_,1.2) for d,c_ in ((-1,'#5ac8fa'),(1,'#ff5a8a'))]; [setattr(o,'rotation_euler',(R(180),0,0)) for o in l]; c = Cam(50)
    def u(t, T): s = math.sin(t*14); y.a(1,58+16*s,0,92,inn=-14); y.a(-1,58-16*s,0,92,inn=-14); y.face(t,.4+.5*abs(s),-4,.04,(.5*s,-.2),tilt=6*s); y.idle(t); c.go(t,.82,(-.1,-3.5,1.6),(0,-3.2,1.55),(0,0,1.42),-4)
    return u
@shot(13.72, 14.70)
def s12():
    reset('#cfe8f2',.6); room('#8fcfdc','#c9dce2',back=1.2,base='#ffffff'); [box((.02,.02,3.2),'#ffffff',None,(-2+.4*i,1.14,1.6)) for i in range(11)]; [box((5,.02,.02),'#ffffff',None,(0,1.14,.4*i)) for i in range(9)]; cyl(.03,.5,MET,None,(.0,.9,2.52),(70,0,0)); cyl(.16,.08,MET,None,(0,.55,2.42),n=10); area((1.2,-3,3),(0,0,1.2),120,1.4); y = Char(skin='#e8b48f',shirt='#e8b48f',pants='#e8b48f',hair='#c2562a',style='spiky',loc=(0,.1,0)); cyl(.34,.10,'#ffe14a',y.hip,(0,0,-.05),n=12); box((.72,.42,.60),'#ffe14a',y.hip,(0,0,-.22),top=.85); cap = ico((.29,.29,.24),'#5ac8fa',y.head,(0,.01,.10),sub=2,cut=lambda c:c.z<.0); [ico(.05,'#ffffff',y.head,(.2*math.cos(a),.2*math.sin(a)-.02,.12)) for a in [i*.8 for i in range(8)]]; W = [box((.014,.014,.12),'#6fc0f0',None,emit=.3) for _ in range(34)]; l = lolly(y.hand[1],(0,-.05,-.10),'#ff5a8a',1.3); l.rotation_euler = (R(180),0,0); rn = random.Random(5); P = [(rn.uniform(-.34,.34),rn.uniform(.2,.6),rn.random()) for _ in W]; c = Cam(44)
    def u(t, T):
        y.a(1,62,0,92,inn=-12); y.a(-1,150,20,60+30*math.sin(t*14),inn=-20); eatset(y,t,14); y.idle(t,2)
        for o,(x,yy,q0) in zip(W,P): q = (t*2.2+q0)%1; o.location = (x*(1+q),yy-.55*q*(.5),2.38-1.9*q)
        c.go(t,.98,(.1,-3.8,1.6),(0,-3.4,1.55),(0,0,1.38),4)
    return u
@shot(14.70, 17.36)
def s13():
    bedroom(); y = you(loc=(0,-1.3,0)); g = grin(y,False); box((.20,.02,.022),'#e88a94',g,(0,-.01,.045)); box((.20,.02,.022),'#e88a94',g,(0,-.01,-.045)); T = [tooth(None,(0,0,0),sc=.42) for _ in range(12)]; cal = sign(None,(.34,-.5,2.16),.50,.30,PAPER,('FRIDAY',.11,RED,0)); rn = random.Random(3); P = [(rn.uniform(-1,1),rn.random()) for _ in T]; c = Cam(56)
    def u(t, T_):
        k = snap(t,[(0,0),(1.05,1)]); g.scale = (.5+.6*k,1,.5+.9*k); y.face(t,0,-22,.05*k,(0,0),eye=1+.14*k,tilt=4*math.sin(t*3),blink=t<1); y.idle(t); both(y,20+30*k,24,20+60*k,hand=-40*k)
        for i,o in enumerate(T): q = t*1.5-.06*i; o.location = (.05*P[i][0]+.34*P[i][0]*q,-1.62-.25*q,1.58+.9*q-1.9*q*q) if q>0 else (0,-1.2,1.55); o.rotation_euler = (q*9,q*7*P[i][0],0); o.scale = (.42 if 0<q<1.3 else .001,)*3
        c.go(t,2.66,(.1,-4.4,1.6),(0,-3.8,1.6),(0,-1.3,1.55),lerp(t,-3,3,0,2.6))
    return u
@shot(17.36, 18.32)
def s14():
    bedroom(); y = you(loc=(0,-1.3,0)); gums(y); R_ = rain(34,'$20',3,1.1,(-1.0,-.2),.9); c = Cam(42)
    def u(t, T): both(y,158+8*math.sin(t*18),22,16); y.hip.location.z = .86+.13*abs(math.sin(t*9)); y.face(t,1,-18,.06,(0,.2),eye=1.2,blink=False); drift(R_,t+1,3.2,.6); c.go(t,.96,(.1,-5.4,1.5),(0,-5.0,1.5),(0,-1.3,1.40),-4)
    return u
def steak(par, loc, sc=1): e = empty(par,loc); e.scale = (sc,)*3; cyl(.34,.03,'#ffffff',e,(0,0,.015),n=14,r2=.38); ico((.24,.17,.06),'#8a4326',e,(0,0,.07),sub=2,jit=.06); ico((.05,.04,.035),'#f6e9d2',e,(.10,.03,.10)); [box((.34,.018,.012),'#4e2413',e,(0,-.09+.06*i,.125),(0,0,20)) for i in range(4)]; return e
@shot(18.32, 19.31)
def s15():
    kitchen(); table(); y = you(loc=(0,.02,0)); gums(y); box((.5,.1,1.0),'#c9503f',None,(0,.36,.75)); sit(y); y.root.location.z = -.27; s = steak(None,(0,-.60,.84),1.15); St = [ico(.06,'#ffffff',None,jit=.1,seed=k) for k in range(6)]; f = [box((.02,.02,.30),MET,y.hand[d],(0,-.05,-.14),(60,0,0)) for d in (-1,1)]; c = Cam(46)
    def u(t, T):
        both(y,44,12,60); y.face(t,.5*(t>.2),-12,.06,(0,-.6),eye=1.1,nod=5)
        for k,o in enumerate(St): q = (t*1.1+k/6)%1; o.location = (-.25+.1*k+.05*math.sin(q*6),-.5,1.0+.6*q); o.scale = (.4+.8*q if q<.9 else .001,)*3
        c.go(t,.99,(.2,-3.6,2.0),(.05,-3.2,1.85),(0,-.1,1.16),-3)
    return u
@shot(19.31, 21.34)
def s16():
    kitchen(); table(); y = you(loc=(0,.02,0)); box((.5,.1,1.0),'#c9503f',None,(0,.36,.75)); sit(y); y.root.location.z = -.27; m = empty(None,(0,-.34,1.19)); ico((.22,.14,.06),'#8a4326',m,sub=2,jit=.06); [box((.3,.018,.012),'#4e2413',m,(0,-.09+.06*i,.055),(0,0,20)) for i in range(4)]; P = drops(y,8); c = Cam(54)
    def u(t, T): s = math.sin(t*19); both(y,60,-6,80,inn=-16); y.face(t,.25+.15*s,22,-.01,(0,-.6),tilt=6*s,nod=4*s); m.rotation_euler = (R(66),R(7*s),0); m.location = (.01*s,-.33-.05*abs(s),1.15); sweat(P,t); c.go(t,2.03,(.1,-3.0,1.5),(0,-2.5,1.45),(0,0,1.26),lerp(t,4,-4,0,2))
    return u
@shot(21.34, 22.56)
def s17():
    dentist(); box((.7,1.3,.18),'#5ac8fa',None,(-.25,.3,.52)); box((.7,.2,1.0),'#5ac8fa',None,(-.25,.95,.95),(-20,0,0)); y = you(loc=(-.25,.35,-.22)); gums(y); [y.l(d,84,40,4) for d in (-1,1)]; d = doc(loc=(.58,.0,0),rz=-40); cl = box((.3,.03,.38),WOOD,d.hand[-1],(0,-.05,-.08)); c = Cam(40)
    def u(t, T): y.tor.rotation_euler = (R(-12),0,0); both(y,30,10,30); y.face(t,.9,-22,.03,(.5,0)); d.idle(t); d.a(-1,54,10,60); d.a(1,30,10,80,inn=-20); d.face(t,0,-8,.02,(-.5,-.3)); c.go(t,1.22,(.25,-4.7,1.7),(.1,-4.2,1.6),(.10,.1,1.16),3)
    return u
@shot(22.56, 25.62)
def s18():
    dentist(); d = doc(); q = sign(None,(0,-.62,1.16),.78,.34,PAPER,('NEW TEETH',.085,INK,.085),('$40,000',.15,RED,-.06)); c = Cam(54)
    def u(t, T): d.idle(t); k = snap(t,[(0,0),(1.55,1)]); both(d,40+20*k,-8,60,inn=-10); q.location.z = .55+.70*k; d.face(t,tk(T,(23.3,25.5)),-6,.03,(0,0),tilt=-4*k); c.go(t,3.06,(.1,-3.3,1.6),(0,-2.7,1.55),(0,0,1.48),-3)
    return u
@shot(25.62, 26.82)
def s19():
    bedroom(True); y = you(loc=(0,-1.3,0),rz=8); gums(y); phone(y.hand[-1],(.03,-.06,-.06),(0,0,-90),1.2); c = Cam(50)
    def u(t, T): y.idle(t); y.a(-1,38,16,148,inn=-26); y.a(1,30,10,100,inn=-20); y.face(t,0,20,0,(.6,0),yaw=6,tilt=4); c.go(t,1.20,(.1,-4.7,1.6),(0,-4.3,1.58),(0,-1.3,1.45),4)
    return u
@shot(26.82, 28.98)
def s20():
    bedroom(True); y = you(loc=(0,-1.3,0),rz=4); gums(y); phone(y.hand[-1],(.03,-.06,-.06),(0,0,-90),1.2); c = Cam(62)
    def u(t, T): y.idle(t,2); y.a(-1,38,16,148,inn=-26); k = snap(t,[(0,0),(.7,1)]); y.a(1,70+14*math.sin(t*16)*k,20,80,hand=-20); y.face(t,tk(T,(27.5,28.9)),-16,.03,(0,0),eye=1.1,tilt=6*math.sin(t*5)); c.go(t,2.16,(.05,-4.4,1.64),(0,-3.7,1.64),(0,-1.3,1.58),-4)
    return u
@shot(28.98, 31.20)
def s21():
    reset('#2c2350',.45); room('#4a3a80','#3a2d60',back=2.0,base='#ff8ac0'); area((-1.6,-1.5,2.8),(0,0,1.3),30,1,'#b9a8ff'); area((.2,1.6,2.6),(0,0,1.5),120,1,'#ff9ad0'); f = shade(); w = wings(f); [cyl(.34-.03*i,.10,SH_,f.hip,(0,0,.02-.05*i),n=12,r2=.2) for i in range(2)]; h = f.hat('#322f78','#2a2768'); phone(f.hand[-1],(.03,-.06,-.06),(0,0,-90),1.2); k_ = wand(f); q = sign(None,(0,1.9,2.55),1.25,.30,PAPER,('ALL SALES FINAL',.12,RED,0)); c = Cam(50)
    def u(t, T): f.idle(t); f.a(-1,38,16,148,inn=-26); f.a(1,50,26,80+10*math.sin(t*7)); k_.rotation_euler = (0,R(t*120),0); [setattr(w[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; f.face(t,tk(T,(29.7,31.1)),10,0,(0,0)); c.go(t,2.22,(.1,-3.7,1.6),(0,-3.1,1.6),(0,0,1.50),3)
    return u
@shot(31.20, 32.45)
def s22():
    street(); f = shade(loc=(1.1,.3,0),rz=80); w = wings(f); [cyl(.34-.03*i,.10,'#ff8ac0',f.hip,(0,0,.02-.05*i),n=12,r2=.2) for i in range(2)]; f.hat('#322f78','#2a2768'); y = you(loc=(-1.1,-.4,0),rz=72); gums(y); bu = [ico((.34,.24,.36),'#4f8a45',None,(0,0,0),sub=2,jit=.1,seed=i) for i in range(3)]; c = Cam(36)
    def u(t, T):
        x = .5*t; f.root.location.x = .45+x; f.walk(t,10,24); [setattr(w[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; y.root.location.x = -.62+x; y.walk(t,10,20); y.tor.rotation_euler = (R(22),0,0); y.hip.location.z = .74; both(y,50,10,60); y.face(t,0,20,0,(.5,0),yaw=-18); [setattr(o,'location',(-.95+.3*i+x,-.75,.22)) for i,o in enumerate(bu)]; c.at((x+.1,-5.0,1.5),(x-.02,0,1.12),-3)
    return u
@shot(32.45, 34.73)
def s23():
    castle(); y = you(loc=(-.55,-2.2,0),rz=165); q = sign(None,(.98,-.4,.72),.74,.34,PAPER,('DO NOT',.10,INK,.075),('FLOSS',.14,RED,-.06)); box((.05,.05,.6),WOOD,None,(.98,-.36,.3)); c = Cam(34)
    def u(t, T): y.idle(t); both(y,10,8,14); y.face(t,nod=-10); c.go(t,2.28,(.2,-6.6,1.2),(.05,-5.9,1.7),(0,.5,1.62),lerp(t,-4,2,0,2.2))
    return u
@shot(34.73, 35.99)
def s24():
    d = castle(); y = you(loc=(.16,-.55,0),rz=180); e, _ = hit(None,8,YEL,.34); P = puff(8,'#f4e6f0'); c = Cam(38)
    def u(t, T): k = snap(t,[(0,0),(.45,1)],.09); y.l(1,86*k,14*k,0); y.tor.rotation_euler = (R(-14*k),0,0); both(y,30,30,40); y.face(t); d.rotation_euler = (R(-70*clamp((t-.48)*3.2)**2),0,0); e.location = (-.05,.55,1.0); e.scale = ((1.2 if .45<t<.72 else .001),)*3; poof(P,t,(0,.9,.3),.78); c.go(t,1.26,(.35,-3.9,1.5),(.25,-3.4,1.45),(0,.4,1.10),-5)
    return u
@shot(35.99, 37.27)
def s25():
    lair(); f = fairy(); k_ = wand(f); c = Cam(44)
    def u(t, T): f.idle(t); f.a(1,56,34,80); f.a(-1,30,30,90,hand=-20); [setattr(f.wi[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; k_.rotation_euler = (0,R(t*120),0); f.face(t,0,0,.06,(0,0),tilt=4*math.sin(t*5)); z = snap(t,[(0,-4.6),(.30,-3.3)],.2); c.at((.0,z,1.55),(0,0,1.45),4)
    return u
@shot(37.27, 38.96)
def s26():
    lair(); f = fairy(); k_ = wand(f); c = Cam(40)
    def u(t, T): z = lerp(t,.55,1.15,.1,1.4); f.root.rotation_euler = (0,0,R(30*math.sin(t*6))); f.hip.location.z = .86+.05*abs(math.sin(t*6)); both(f,30,64,30,hand=-50); [setattr(f.wi[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; f.face(t,0,0,.05,(0,0)); c.at((.1,-3.9,1.0),(0,0,z-.05),-4)
    return u
@shot(38.96, 40.96)
def s27():
    lair(); f = fairy(); y = you(loc=(-.62,-1.1,0),rz=150); q = sign(None,(-.0,-.55,1.05),.01,.01,INK,('',.1,INK,0)); g = grin(f); g.scale = (.01,)*3; c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(1.0,1)]); f.idle(t); both(f,30+20*k,20,60+40*k,hand=-20); g.scale = (.4+.7*k,1,.3+.9*k); f.face(t,0,0,.05,(-.3,0),yaw=-8*k); y.idle(t); y.a(1,10+60*k,4,20); y.a(-1,8,6,10); y.face(t,yaw=14); [setattr(f.wi[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; c.go(t,2.0,(.35,-4.2,1.7),(.2,-3.7,1.65),(.0,0,1.42),3)
    return u
@shot(40.96, 42.00)
def s28():
    lair(); f = fairy(); g = grin(f); sp = sparkles([(.13,-.40,1.58)]); c = Cam(76)
    def u(t, T): k = snap(t,[(0,0),(.25,1)]); g.scale = (.6+.6*k,1,.5+.85*k); f.face(t,0,0,.06,(0,0),tilt=-6*k,blink=False); f.idle(t,.5); sp[0].scale = (.5*max(.001,math.sin((t-.4)*5))*(t>.4)+.001,)*3; c.go(t,1.04,(0,-3.0,1.66),(0,-2.7,1.64),(0,0,1.62),lerp(t,-3,-7,0,1))
    return u
@shot(42.00, 44.34)
def s29():
    lair(); f = fairy(); g = grin(f); s = steak(None,(0,-.66,1.02),.9); c = Cam(50)
    def u(t, T): f.idle(t); k = snap(t,[(0,0),(1.0,1)]); both(f,46,-8,50,inn=-10); m = tk(T,(42.5,44.3)); g.scale = (1.05,1,.75+.75*m); s.location = (0,-.66,.80+.34*k); s.rotation_euler = (R(28),0,R(5*math.sin(t*5))); f.face(t,0,0,.05,(0,-.3*k),tilt=5*math.sin(t*4),nod=4*k); [setattr(f.wi[d],'rotation_euler',(0,0,R(d*24*math.sin(t*22)))) for d in (-1,1)]; c.go(t,2.34,(.1,-3.5,1.7),(0,-2.9,1.65),(0,0,1.44),3)
    return u
main()
