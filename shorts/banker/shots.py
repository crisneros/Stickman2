import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
FELT = '#2f7a55'
start(__file__)
CAR = '#6fa3a0'; RUST = '#b5673a'
borrow('trial','confetti','fall','street'); borrow('goat','yard'); borrow('car','Car','drive'); borrow('mom','youold')
CC = ['#e2483d','#f2c230','#2f7fd8','#6cbf4b','#e86ab0','#e9773a','#7b3fb5','#6fc0f0']
def den(amb=.55):
    reset('#d8b98f',amb); room('#5d7fa8','#a8714a',back=2.2,base='#f4ead4',ceil='#8fa3b8'); [box((.10,.02,3.2),'#6b8cb4',None,(-2.4+.4*i,2.19,1.6)) for i in range(13)]
    q = sign(None,(0,2.16,2.45),1.1,.42,YEL,('GAME NIGHT',.14,INK,.06),('NO CRYING',.08,RED,-.10)); box((1.5,.35,.05),WOOD,None,(1.5,2.0,1.6)); [box((.30,.28,.09),CC[i],None,(1.4,1.95,1.68+.095*i)) for i in range(5)]
    area((1.3,-3,3.2),(0,0,1.1),130,1.5,'#ffe9c8'); area((-1.5,-1.2,3),(0,.5,1.2),50,1,'#ffd0a0')
def hotel(par, loc, sc=1, c=RED, txt=None): e = empty(par,loc); e.scale = (sc,)*3; box((.20,.15,.16),c,e,(0,0,.08)); mesh([(-.12,-.095,.16),(.12,-.095,.16),(-.12,.095,.16),(.12,.095,.16),(-.12,0,.26),(.12,0,.26)],[(0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5),(0,2,3,1)],c,e); [box((.03,.01,.03),'#ffe9a0',e,(-.06+.06*i,-.078,.11)) for i in range(3)]; text(txt,.045,'#ffffff',e,(0,-.08,.045)) if txt else None; return e
def hat(par, loc, sc=1, c='#c3cad4'): e = empty(par,loc); e.scale = (sc,)*3; cyl(.075,.015,c,e,(0,0,.008),n=12); cyl(.048,.09,c,e,(0,0,.055),n=12,r2=.052); cyl(.0495,.02,INK,e,(0,0,.025),n=12); return e
def board(par=None, loc=(0,0,0), sc=1, rot=(0,0,0)):
    e = empty(par,loc,rot); e.scale = (sc,)*3; box((1.24,1.24,.03),INK,e,(0,0,-.005)); box((1.20,1.20,.035),'#d8efdc',e); box((.80,.80,.04),'#c2e3c9',e); q = empty(e,(0,0,.022),(0,0,-38)); box((.78,.17,.004),RED,q); text('GO BROKE',.125,'#ffffff',q,(0,0,.006),(0,0,0))
    n = 7; w = 1.20/n
    for i in range(n):
        for k in range(4):
            a = [(-.6+w*(i+.5),-.6+w/2),(.6-w/2,-.6+w*(i+.5)),(.6-w*(i+.5),.6-w/2),(-.6+w/2,.6-w*(i+.5))][k]
            if 0<i<n-1: box((w*.93,w*.93,.040),PAPER,e,(a[0],a[1],0)); d = [(0,.055),(-.055,0),(0,-.055),(.055,0)][k]; box((w*.93,.045,.043) if k%2==0 else (.045,w*.93,.043),CC[(k*2+i//3)%8],e,(a[0]+d[0],a[1]+d[1],0))
            elif i==0: box((w*.95,w*.95,.042),['#ffe14a','#ff9a5a','#8fd0ff','#c9a0ff'][k],e,(a[0],a[1],0))
    return e
def gtable(y=-.55): box((1.9,1.1,.07),WOOD,None,(0,y,.86)); [box((.08,.08,.84),'#6e4227',None,(.85*a,y+.45*b,.42)) for a in (-1,1) for b in (-1,1)]
def stack(loc, n, v='$100', par=None, sc=.55): return [bill(v,par,(loc[0]+.008*math.sin(i*2.3),loc[1]+.008*math.cos(i*3.1),loc[2]+.012*i),(0,0,8*math.sin(i*1.9)),sc=sc) for i in range(n)]
def visor(h): cyl(.27,.05,'#1f9a55',h.head,(0,0,.18),n=12); box((.44,.22,.02),'#2fd07a',h.head,(0,-.32,.155),(8,0,0),emit=.2)
def banker(**k): h = homie(hat=False,**k) if 'hat' in homie.__code__.co_varnames else homie(**k); return h
def die(par, loc, v=(6,6), s=.16):
    e = empty(par,loc); box((s,s,s),'#ffffff',e); r = s*.10; u_ = s*.27
    P = {1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(a,b) for a in (-1,1) for b in (-1,1)],5:[(a,b) for a in (-1,1) for b in (-1,1)]+[(0,0)],6:[(a,b) for a in (-1,1) for b in (-1,0,1)]}
    for a,b in P[v[0]]: cyl(r,.004,INK,e,(a*u_,-s/2-.001,b*u_),(90,0,0),n=8)
    for a,b in P[v[1]]: cyl(r,.004,INK,e,(a*u_,b*u_,s/2+.001),n=8)
    for a,b in P[3]: cyl(r,.004,INK,e,(s/2+.001,a*u_,b*u_),(0,90,0),n=8); cyl(r,.004,INK,e,(-s/2-.001,a*u_,b*u_),(0,90,0),n=8)
    return e
def stripes(c): 
    for z in (.08,.22,.36,.50): box((.475+.05*z,.285,.06),INK,c.tor,(0,0,z))
    for d in (-1,1): [box((.155,.155,.05),INK,c.leg[d],(0,0,-.10-.14*i)) for i in range(2)]
    return c
def con(**k): return stripes(you(shirt='#f4f4f2',pants='#f4f4f2',hood=False,**k))
def jail(bars=True, amb=.5, tally=6):
    reset('#7d8590',amb); room('#8b93a0','#6a7078',back=1.9,base='#737b88',ceil='#666e7a'); rn = random.Random(4)
    for j in range(9): [box((.54,.02,.27),'#949caa' if (i+j)%3 else '#858d9a',None,(-2.3+.6*i+.3*(j%2),1.89,.25+.32*j)) for i in range(9)]
    box((.62,.06,.56),INK,None,(.72,1.87,2.25)); box((.54,.07,.48),'#8fd0ff',None,(.72,1.865,2.25),emit=.6); [cyl(.018,.5,INK,None,(.56+.16*i,1.80,2.25)) for i in range(3)]
    for g in range(tally): x,z = -.95+.34*(g%4),2.35-.26*(g//4); [box((.016,.01,.16),'#ffffff',None,(x+.05*i,1.865,z)) for i in range(4)]; box((.24,.01,.016),'#ffffff',None,(x+.075,1.86,z),(0,-28,0))
    if bars: [cyl(.028,3.2,MET,None,(-1.6+.32*i,-.75,1.6),n=8) for i in range(11)]; [box((3.6,.05,.07),MET,None,(0,-.75,z)) for z in (.25,2.55)]
    area((1.3,-3,3.0),(0,0,1.2),110,1.3,'#e8f0ff'); area((-1.5,-1.4,2.9),(0,.4,1.2),55,.9,'#ffe0b0')
def guard(**k): c = Char(skin='#c98d63',shirt='#2f4a7a',pants='#22314f',hair='#2b1b14',style='short',sleeve='long',shoes='#16181d',**k); cyl(.255,.10,'#22314f',c.head,(0,0,.24),n=10,r2=.30); box((.34,.18,.03),INK,c.head,(0,-.28,.18)); ico((.05,.03,.05),'#f3b62b',c.head,(0,-.285,.255),**GOLD); ico((.06,.02,.07),'#f3b62b',c.tor,(.12,-.15,.44),**GOLD); c.stache('#2b1b14'); return c

@shot(0, 2.53)
def s01():
    den(); gtable(); b = board(None,(-.05,-.58,.915),.62); y = you(loc=(-.45,.28,0),rz=14); h = homie(loc=(.47,.28,0),rz=-14); visor(h); S_ = [stack((.52+.19*(i%3),-.28-.20*(i//3),.90),[22,30,16,26,34,12][i],sc=.5) for i in range(6)]; stack((-.74,-.35,.90),1,sc=.5); P = rain(10,'$100',2,.35,(.1,.3),.6); c = Cam(36)
    def u(t, T):
        y.idle(t); h.idle(t+1); both(y,40,6,40,inn=-10); y.face(t,0,18,0,(.8,-.1),yaw=14); k = snap(t,[(0,0),(1.0,1)]); both(h,58+14*math.sin(t*8)*k,10,50); h.face(t,.5*env(T),0,.05,(-.3,0),yaw=-6,tilt=5*math.sin(t*4))
        for o,x,yy,p,w in P: q = (t*.8+p)%1; o.location = (.47+x,yy-.1,1.0+1.4*math.sin(math.pi*q)); o.rotation_euler = (q*w,q*w,p*6)
        c.go(t,2.53,(.25,-5.0,2.1),(.05,-4.2,1.95),(.02,-.05,1.28),3)
    return u
@shot(2.53, 3.86)
def s02():
    den(); gtable(); b = board(None,(0,-.58,.915),.95); hat(b,(-.50,-.50,.02),1.5); hotel(b,(.17,-.50,.02),.7); hotel(b,(.50,.17,.02),.7,GRN); hotel(b,(-.17,.50,.02),.7); D = [die(b,(.10+.17*i,.05-.12*i,.07),(5,3+i),.10) for i in range(2)]; c = Cam(44)
    def u(t, T): b.rotation_euler = (0,0,R(-14+12*t)); c.go(t,1.33,(.1,-2.3,2.9),(0,-2.0,2.6),(0,-.58,.90),-5)
    return u
@shot(3.86, 5.10)
def s03():
    den(); gtable(); y = you(loc=(0,.1,0)); B = [bill('$100',None,(0,0,0),sc=.9) for _ in range(2)]; c = Cam(52)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.35,1)]); both(y,50+8*k,-2,58,inn=-12); [setattr(o,'location',(-.02+.05*i,-.44-.02*i,1.20+.05*k+.03*i)) for i,o in enumerate(B)]; [setattr(o,'rotation_euler',(R(-12),R(-10+18*i),0)) for i,o in enumerate(B)]; y.face(t,.3*k,-26,.04,(0,-.6),nod=6); c.go(t,1.24,(.1,-3.4,1.65),(0,-2.9,1.6),(0,0,1.42),3)
    return u
@shot(5.10, 7.42)
def s04():
    den(.5); v = empty(None,(0,1.3,1.35)); cyl(1.25,.25,'#8b93a5',v,(0,0,0),(90,0,0),n=18); cyl(1.05,.30,'#b9c2d0',v,(0,0,0),(90,0,0),n=18); [cyl(.06,.34,'#f3b62b',v,(.92*math.cos(i*.785),0,.92*math.sin(i*.785)),(90,0,0),n=8,**GOLD) for i in range(8)]; h = homie(loc=(0,0,0)); visor(h); rn = random.Random(3); H = [bill('$100',None,(rn.uniform(-1.05,1.05),rn.uniform(-.55,.5),.05+.011*i*(1-.2*rn.random())),(rn.uniform(-.25,.25),rn.uniform(-.25,.25),rn.uniform(0,6)),sc=.8) for i in range(85)]; q = sign(None,(0,-.66,.66),.95,.36,YEL,('THE BANK',.17,INK,0),rot=(-8,-3,0)); P = rain(26,'$100',4,1.2,(-.3,.8),.8); c = Cam(38)
    def u(t, T): drift(P,t,3.2,.5); h.idle(t); k = snap(t,[(0,0),(.25,1)]); both(h,125*k+20,52,8,hand=-30); h.face(t,.9*env(T),0,.06,(0,.2),tilt=7*math.sin(t*5)); q.scale = (pop(t,1.50),)*3; c.at((.1,lerp(t,-3.4,-4.9,.0,1.6),1.5),(0,0,1.32),lerp(t,-5,4,0,2.2))
    return u
@shot(7.42, 9.38)
def s05():
    den(); gtable(); y = you(loc=(-.42,.1,0),rz=34); h = homie(loc=(.52,.15,0),rz=-20); visor(h); cds = [box((.10,.012,.15),CC[i],h.tor,(.16-.03*i,-.15,.14+.05*i),(0,20-16*i,0)) for i in range(4)]; c = Cam(44)
    def u(t, T): y.idle(t,2); y.a(1,80,4,16,hand=-60); y.a(-1,30,14,60); y.face(t,tk(T,(8.0,9.3)),20,0,(.5,0),yaw=-4); squint(y,.75); h.idle(t); both(h,40,-4,60,inn=-20); h.face(t,0,-10,.03,(.9*math.sin(t*5),.4),yaw=10); c.go(t,1.96,(.15,-4.1,1.7),(.02,-3.4,1.65),(.03,0,1.46),-3)
    return u
@shot(9.38, 10.84)
def s06():
    den(); h = homie(); visor(h); P = [bill('$100',None,(0,0,0),sc=.7) for _ in range(14)]; c = Cam(50)
    def u(t, T):
        h.idle(t); k = snap(t,[(0,0),(.65,1)]); both(h,30+30*k,14+26*k,70,hand=-40*k); h.face(t,tk(T,(10.0,10.8)),0,.05,(0,0),tilt=-6*k)
        for i,o in enumerate(P): d = 1 if i%2 else -1; q = (t*1.3+i/14)%1; o.location = (d*(.42+.10*math.sin(i*3)),-.30,1.15-1.0*q); o.rotation_euler = (q*5+i,q*3,i); o.scale = (.7*min(1,q*6),)*3
        c.go(t,1.46,(.1,-3.5,1.6),(0,-3.0,1.58),(0,0,1.42),3)
    return u
@shot(10.84, 12.08)
def s07():
    den(); h = homie(); visor(h); g = h.shades(); c = Cam(60)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.3,1)]); h.a(1,64,-10,80,inn=-26); h.a(-1,20,10,60); g.location.z = -.055*k; h.face(t,env(T),0,.06,(.9*math.sin(t*6),.1),tilt=5*math.sin(t*3),blink=False); c.go(t,1.24,(0,-3.0,1.6),(0,-2.4,1.6),(0,0,1.55),-5)
    return u
@shot(12.08, 13.10)
def s08():
    den(); gtable(); b = board(None,(0,-.58,.915),.95); D = [die(None,(0,0,0),v,.15) for v in ((3,4),(4,3))]; c = Cam(48)
    def u(t, T):
        k = clamp(t/.62); e = 1-(1-k)**2
        for i,o in enumerate(D): o.location = (-.10+.30*i+(1-e)*(-.5+.2*i),-.62-.12*i-(1-e)*.9,1.01+.35*abs(math.sin(k*math.pi*2.5))*(1-k)); o.rotation_euler = (R(900*(1-e)),R(540*(1-e)),R(18-30*i+500*(1-e)))
        c.go(t,1.02,(.0,-2.3,1.95),(0,-2.0,1.75),(.04,-.64,1.0),4)
    return u
@shot(13.10, 14.52)
def s09():
    den(); gtable(); b = board(None,(0,-.58,.915),1.0); H = hat(b,(-.34,-.515,.02),1.35); ho = hotel(b,(.17,-.44,.02),1.35); q = sign(b,(.19,-.33,.50),.44,.18,YEL,('HIS HOTEL',.066,INK,0)); c = Cam(50)
    def u(t, T):
        k = [snap(t,[(0,0),(.12+.16*i,1)],.09) for i in range(3)]; j = sum(k); H.location = (-.34+.171*j,-.515,.02+.10*abs(math.sin(math.pi*(j%1)))); H.scale = (1.35,1.35,1.35*(1-.3*max(0,1-abs(t-.56)*9))); q.scale = (pop(t,.62),)*3; ho.scale = (1.35*(1+.15*max(0,1-abs(t-.66)*6)),)*3; c.go(t,1.42,(.0,-2.5,1.75),(.10,-2.0,1.55),(.10,-.95,1.08),-4)
    return u
@shot(14.52, 16.52)
def s10():
    den(); y = you(loc=(0,.1,0)); r_ = empty(None,(.0,-.62,1.95)); p = box((.56,.012,1.0),PAPER,r_,(0,0,-.5)); L = [text(a,s,c_,r_,(0,-.012,z)) for a,s,c_,z in (('HOTEL',.10,INK,-.13),('BED $900',.05,INK,-.26),('AIR $600',.05,INK,-.34),('HELLO $500',.05,INK,-.42),('$2,000',.135,RED,-.60))]; c = Cam(44)
    def u(t, T):
        k = lerp(t,.05,1,0,.5); r_.scale = (1,1,k); r_.location = (.30,-.62,1.98); r_.rotation_euler = (0,R(4*math.sin(t*3)),0); [setattr(o,'scale',((1 if t>.5 or i<2 else .001)*(1+.3*max(0,1-abs(t-.66)*6)*(i==4)),)*3) for i,o in enumerate(L)]
        y.root.location.x = -.30; y.idle(t); q = snap(t,[(0,0),(.62,1)]); both(y,70*q,24,112*q,hand=-20); y.face(t,.8*q,-26,.05*q,(.7,0),eye=1+.15*q,blink=False); c.go(t,2.0,(.1,-3.9,1.6),(.0,-3.3,1.58),(.0,0,1.48),3)
    return u
@shot(16.52, 18.12)
def s11():
    den(); y = you(); pk = [box((.11,.03,.15),'#ffffff',y.hip,(.25*d,-.10,-.08),(0,-50*d,0),top=.8) for d in (-1,1)]; m = empty(None); W = [box((.07,.01,.06),'#b9a88a',m,(.035*d,0,0)) for d in (-1,1)]; c = Cam(44)
    def u(t, T): y.idle(t); both(y,10,26,40,hand=-20); y.face(t,tk(T,(17.25,18.0)),-24,.03,(.4*math.sin(t*5),-.4)); m.location = (.42+.10*math.sin(t*5),-.35,.95+.42*t+.04*math.sin(t*9)); [setattr(w,'rotation_euler',(0,0,R(55*math.sin(t*40)*(-1)**i))) for i,w in enumerate(W)]; c.go(t,1.60,(.1,-4.1,1.4),(0,-3.6,1.4),(0,0,1.24),-3)
    return u
@shot(18.12, 20.05)
def s12():
    den(); h = homie(); visor(h); g = h.shades(); q = sign(None,(0,-.62,1.10),.80,.34,'#102a1c',('WE ACCEPT',.085,'#ffffff',.08),('SHOES',.13,YEL,-.06),rot=(0,-4,0)); c = Cam(52)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(1.12,1)]); g.location.z = -.055*k; both(h,50+18*k,0,50,inn=-10); h.face(t,tk(T,(18.8,20)),0,.06*k,(0,-.9*k),nod=10*k); q.location.z = .55+.55*k; c.go(t,1.93,(.1,-3.3,1.6),(0,-2.8,1.58),(0,0,1.46),lerp(t,3,-5,0,1.9))
    return u
@shot(20.05, 21.38)
def s13():
    den(); SK = '#e8b48f'; y = you(shoes=SK); rug = cyl(.8,.02,'#a33a45',None,(0,0,.01),n=16); [[ico((.022,.03,.02),SK,y.shin[d],(-.045+.03*i,-.145,-.375)) for i in range(4)] for d in (-1,1)]; sh = [empty(None) for _ in range(2)]; [(box((.13,.28,.10),'#ffffff',e,(0,0,.05),top=.8),box((.135,.30,.03),RED,e,(0,0,.0))) for e in sh]; hh = paw(None,'#6b3f26','#7b3fb5'); hh.rotation_euler = (0,R(-90),0); c = Cam(50)
    def u(t, T): k = lerp(t,0,1,.25,.95); y.idle(t); [y.l(d,0,2,0) for d in (-1,1)]; x = .30+1.0*k; [setattr(e,'location',(x+.17*i,-.40+.06*i,.20+.10*k)) for i,e in enumerate(sh)]; hh.location = (x+.26,-.46,.27+.10*k); c.go(t,1.33,(.1,-2.8,.85),(.1,-2.5,.75),(.12,0,.34),4)
    return u
@shot(21.38, 22.66)
def s14():
    den(); gtable(); b = board(None,(0,-.58,.915),1.0); e = empty(None); e.scale = (.12,)*3; k_ = Car((0,0,0),0,RED,False); k_.root.parent = e; hh = paw(None,'#6b3f26','#7b3fb5'); hh.scale = (.9,)*3; c = Cam(50)
    def u(t, T): k = lerp(t,0,1,.45,1.2); e.location = (-.08+.05*k,-.72-.1*k,.94+.36*k); e.rotation_euler = (0,0,R(38)); q = lerp(t,1,0,0,.4); hh.location = (.10+.05*k,-.80-.1*k-.6*q,1.00+.36*k-.3*q); hh.rotation_euler = (R(-20),0,0); c.go(t,1.28,(.1,-2.4,1.75),(.05,-2.2,1.7),(.02,-.68,1.12),-4)
    return u
@shot(22.66, 24.42)
def s15():
    street(); road(); k_ = Car((0,.3,0),-90); h = homie(); drive(h,k_,1); y = you(loc=(-1.0,-.5,0),rz=70,shoes='#e8b48f'); D_ = puff(7,'#cfc8ba'); c = Cam(36)
    def u(t, T):
        x = -.4+.5*t+1.1*max(0,t-.5)**2; 
        k_.root.location.x = x+.2; k_.shake(t,1); [setattr(w,'rotation_euler',(R(0),0,0)) for w in k_.wheel.values()]; h.face(t,.5*abs(math.sin(t*8)),0,.05,(0,0),yaw=-50); h.a(-1,150,30,20+20*math.sin(t*16))
        y.root.location.x = -1.15+.75*t; run(y,t,15); both(y,90,6,10); y.face(t,.9,-26,.05,(0,0)); [setattr(o,'location',(x-1.4-.9*((t*2+i/7)%1),.2,.2+.3*((t*2+i/7)%1))) for i,o in enumerate(D_)]; c.at((.5*t+.1,-6.0,1.7),(.5*t+.1,0,.95),3)
    return u
@shot(24.42, 25.46)
def s16():
    den(); h = homie(); visor(h); ho = hotel(None,(0,0,0),1.7,RED,'HOTEL'); c = Cam(54)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.35,1)]); h.a(1,40+22*k,-8,60,inn=-20); h.a(-1,20,10,60); ho.location = (.06,-.60,1.04+.14*k); ho.rotation_euler = (0,0,R(-20+30*t)); h.face(t,.4,0,.06,(.1,-.7),tilt=5); c.go(t,1.04,(.1,-3.2,1.6),(0,-2.7,1.55),(0,0,1.46),-4)
    return u
@shot(25.46, 26.95)
def s17():
    yard(); ho = hotel(None,(0,2.2,0),13,RED,'HIS HOTEL'); y = you(loc=(.0,-1.2,0),rz=170,shoes='#e8b48f'); D_ = puff(10,'#e6ddcc'); [setattr(o,'scale',(3,)*3) for o in D_]; c = Cam(34)
    def u(t, T):
        k = clamp(t/.66)**2; ho.location.z = 9*(1-k)+1.55-.0; s = max(0,1-abs(t-.72)*7)*.14*(t>.64); ho.scale = (13*(1+s),13,13*(1-s)); y.idle(t); both(y,150*(t>.66),20,20); y.face(t); y.root.location.z = .22*max(0,math.sin((t-.68)*9))*(.68<t<1.03)
        q = clamp((t-.66)/.7); [setattr(o,'location',(2.6*(q**.5)*math.cos(i*.7)*1.0,.3-.5*q,.3+.9*q*abs(math.sin(i*.7)))) for i,o in enumerate(D_)]; [setattr(o,'scale',((3.2*(1-q)+.001) if t>.66 else .001,)*3) for o in D_]; sh = .06*max(0,1-abs(t-.75)*4)*math.sin(t*90); c.go(t,1.49,(.2+sh,-7.2,1.3),(.1+sh,-6.8,1.5),(0,0,2.05+sh),-3)
    return u
@shot(26.95, 28.56)
def s18():
    den(); y = you(loc=(0,.45,0),shoes='#e8b48f'); g = empty(None,(0,-.35,.86)); box((1.6,1.0,.07),WOOD,g); [box((.08,.08,.8),'#6e4227',g,(.7*a,.4*b,-.42)) for a in (-1,1) for b in (-1,1)]; b = board(g,(0,0,.05),.72); P = [(bill('$100',None,sc=.7) if i%3 else hotel(None,(0,0,0),.8,CC[i%8]),random.Random(i).uniform(-1,1),random.Random(i+50).uniform(.5,1.2),i) for i in range(22)]; h = homie(loc=(.95,.9,0),rz=-24); visor(h); c = Cam(38)
    def u(t, T):
        k = lerp(t,0,1,.36,.95); g.location = (0,-.35-.35*k,.86+.62*math.sin(math.pi*min(1,k*.8))); g.rotation_euler = (R(-150*k),0,R(12*k)); y.idle(t,2); both(y,40+100*snap(t,[(0,0),(.4,1)],.2),10,40-20*k); y.face(t,.9*(t>.3),24,.02,(0,0),eye=1.1); both(h,120*k,20,40); h.face(t,.8*k,-20*k,.05,(-.5,.3))
        for o,x,v,i in P: q = max(0,t-.42); o.location = (x*(.5+.9*q),-.4-.8*q*v,1.0+3.0*v*q-2.6*q*q) if t>.42 else (x*.4,-.35,.93); o.rotation_euler = (q*9+i,q*7,i); o.scale = (.7 if t>.42 else .001,)*3
        c.go(t,1.61,(.2,-5.2,1.6),(0,-4.5,1.6),(0,0,1.35),5)
    return u
@shot(28.56, 30.06)
def s19():
    den(); gtable(); b = board(None,(0,-.58,.915),1.0); q = sign(b,(-.48,-.30,.20),.42,.17,'#ff9a5a',('JAIL',.12,INK,0)); H = hat(b,(-.50,-.50,.02),1.5); B = empty(b,(-.50,-.50,.0)); [cyl(.008,.24,INK,B,(-.09+.045*i,d*.09,.14)) for i in range(5) for d in (-1,1)]; [cyl(.008,.24,INK,B,(d*.09,-.045+.045*i,.14)) for i in range(3) for d in (-1,1)]; box((.21,.21,.015),INK,B,(0,0,.265)); c = Cam(56)
    def u(t, T): k = snap(t,[(0,0),(.22,1)],.16); H.location = (-.50,-.50,.02+.5*(1-k)); j = snap(t,[(0,0),(.68,1)],.1); B.location.z = .7*(1-j); c.go(t,1.50,(-.30,-2.5,1.75),(-.42,-2.1,1.55),(-.47,-1.0,1.06),4)
    return u
@shot(30.06, 31.45)
def s20():
    jail(); y = con(loc=(0,-.45,0)); c = Cam(46)
    def u(t, T): y.idle(t); both(y,62,2,62,inn=-4); k = snap(t,[(0,0),(.1,1)]); y.face(t,.7*(t<.5),-26,.05,(0,0),blink=False,eye=1.1); z = lerp(t,-2.4,-4.2,0,.7); c.at((.1,z,1.55),(0,-.4,1.42),lerp(t,-6,3,0,1))
    return u
@shot(31.45, 33.56)
def s21():
    jail(False); m = Char(skin='#c98d63',shirt='#f4f4f2',pants='#f4f4f2',hair='#2b1b14',style=None,loc=(.34,.3,0),rz=-24); stripes(m); m.root.scale = (1.22,1.1,1.16); m.beard('#2b1b14'); text('MOM',.06,'#2f4a7a',m.up[1] if hasattr(m,'up') else m.tor,(.0,-.16,.10)) ; y = con(loc=(-.52,.0,0),rz=34); c = Cam(42)
    def u(t, T): m.idle(t); both(m,40,-4,70,inn=-24); m.face(t,tk(T,(32.5,33.45)),22,0,(-.5,-.3),nod=6,tilt=4*math.sin(t*3)); y.idle(t); both(y,20,2,50,inn=-10); y.face(t,0,-26,.03,(.5,.6),yaw=-6,nod=-10); c.go(t,2.11,(.1,-4.4,1.65),(.02,-3.7,1.65),(.0,0,1.48),-3)
    return u
@shot(33.56, 35.46)
def s22():
    jail(False); y = con(); H = hat(y.head,(0,0,.22),3.6); P = tears(y,0) if False else [ico((.027,.027,.043),'#6fc0f0',y.head,emit=.15) for _ in range(6)]; c = Cam(56)
    def u(t, T): y.idle(t); y.a(1,56,10,84); y.a(-1,20,6,40,inn=-10); y.face(t,tk(T,(34.1,35.4)),-28,.0,(0,-.6),nod=8); [o.__setattr__('location',(0,0,-9)) for o in P]; tears(P,t) if t>1.0 else None; k = snap(t,[(0,0),(1.30,1)]); H.location.z = .22+.10*math.sin(math.pi*clamp((t-1.25)/.3)); c.go(t,1.9,(.1,-3.3,1.65),(0,-2.7,1.65),(0,0,1.62),3)
    return u
@shot(35.46, 36.96)
def s23():
    jail(); y = con(loc=(-.35,-.1,0),rz=20); g = guard(loc=(.50,-1.35,0),rz=-140); D = [die(None,(0,0,0),v,.11) for v in ((2,5),(5,2))]; c = Cam(40)
    def u(t, T): g.idle(t); k = snap(t,[(0,0),(.35,1)]); g.a(1,20+50*k,4,20); g.a(-1,8,6,10); g.face(t,yaw=-10); y.idle(t); both(y,50,8,40,inn=-10); y.face(t,0,-16,.02,(.6,-.5)); [setattr(o,'location',(.05+.12*i,-.80,1.18+.03*i+.02*math.sin(t*6))) for i,o in enumerate(D)]; [setattr(o,'rotation_euler',(R(-10),R(8),R(20*i+20*t))) for i,o in enumerate(D)]; c.go(t,1.5,(.1,-5.0,1.65),(.05,-4.5,1.6),(.03,0,1.36),-3)
    return u
@shot(36.96, 38.36)
def s24():
    jail(); g = guard(loc=(0,-1.0,0)); c = Cam(54)
    def u(t, T): g.idle(t); g.a(1,66,2,76,inn=-10); g.a(-1,20,16,80); g.face(t,tk(T,(37.45,38.3)),16,.02,(0,-.1),tilt=4*math.sin(t*5)); c.go(t,1.40,(.1,-4.2,1.6),(0,-3.7,1.6),(0,-1.0,1.52),4)
    return u
@shot(38.36, 39.98)
def s25():
    jail(False,.5,22); y = stripes(youold(shirt='#f4f4f2',pants='#f4f4f2',hood=False)); H = hat(y.head,(0,0,.22),3.6); W = [box((.34-.06*i,.006,.006),'#ffffff',y.head,(.28,-.05,.10-.05*i),(0,40,0)) for i in range(3)]; q = sign(None,(0,-.66,1.10),.86,.22,YEL,('10 YEARS LATER',.082,INK,0),rot=(0,-3,0)); D = [die(None,(0,0,0),(6,6),.10) for _ in range(2)]; c = Cam(46)
    def u(t, T): y.idle(t); y.a(1,56,4,70+14*math.sin(t*22),inn=-8); y.a(-1,20,8,30); y.face(t,.0,-20,.0,(0,0),tilt=3*math.sin(t*3)); squint(y,.7); q.scale = (pop(t,.08),)*3; [setattr(o,'location',(.26+.06*i,-.42,1.40+.03*math.sin(t*44+i*3))) for i,o in enumerate(D)]; c.go(t,1.62,(.1,-3.7,1.65),(0,-3.2,1.62),(0,0,1.50),-3)
    return u
@shot(39.98, 41.36)
def s26():
    jail(False); box((3,2,.1),'#5f6670',None,(0,-.6,.05)); D = [die(None,(0,0,0),(6,6),.34) for _ in range(2)]; e, L = hit(None,12,YEL,.62); c = Cam(50)
    def u(t, T):
        k = clamp(t/.72); z = 1-(1-k)**2
        for i,o in enumerate(D): o.location = (-.24+.48*i,-.6-(1-z)*1.2,.27+.7*abs(math.sin(k*math.pi*2.5))*(1-k)); o.rotation_euler = (R(720*(1-z)),R(360*(1-z)*(1 if i else -1)),R(-10+20*i+360*(1-z)))
        j = snap(t,[(0,0),(.76,1)]); e.location = (0,-.3,.36); e.scale = (max(.001,j)*(1+.06*math.sin(t*20)),)*3; c.go(t,1.38,(.0,-2.9,1.2),(0,-2.4,1.05),(0,-.6,.36),lerp(t,5,-4,0,1.2))
    return u
def gate():
    reset('#a9dcf5',.85); sun((46,10,30),2.8); box((40,40,.1),'#8fb36a',None,(0,4,-.06)); box((40,1.5,.1),'#d9d4c8',None,(0,-.9,-.02)); [box((.03,1.5,.02),'#b0aa9c',None,(-6+1.0*i,-.9,.035)) for i in range(13)]; box((40,4,.1),'#5a5f6b',None,(0,-3.7,-.05)); box((12,.6,3.2),'#8b93a0',None,(0,2.4,1.6)); [cyl(.12,.5,MET,None,(-6+.5*i,2.4,3.35),(0,90,0),n=8) for i in range(25)]; box((1.7,.66,2.5),'#5f6670',None,(0,2.4,1.25)); [cyl(.04,2.4,INK,None,(-.7+.23*i,2.04,1.2),n=6) for i in range(7)]; sign(None,(0,2.05,2.88),1.5,.40,'#22314f',('JAIL',.26,'#ffffff',0))
@shot(41.36, 42.38)
def s27():
    gate(); y = stripes(youold(shirt='#f4f4f2',pants='#f4f4f2',hood=False,loc=(0,.5,0))); cf = confetti(44,3,1.3); c = Cam(38)
    def u(t, T): fall(cf,t+1,3.2,.5); k = abs(math.sin(t*9)); y.root.location.z = .22*k; both(y,140+10*math.sin(t*18),54,6); y.face(t,1,-18,.07,(0,.2),eye=1.15); [y.l(d,20*k,6,-40*k) for d in (-1,1)]; c.go(t,1.02,(.1,-4.4,1.0),(0,-4.0,1.15),(0,0,1.45),-5)
    return u
@shot(42.38, 43.88)
def s28():
    gate(); y = stripes(youold(shirt='#f4f4f2',pants='#f4f4f2',hood=False,loc=(-.1,-.12,0),rz=40)); t_ = box((.96,1.46,.02),YEL,None,(.5,-.9,.035),emit=.6); c = Cam(46)
    def u(t, T): k = snap(t,[(0,0),(.86,1)],.3); y.idle(t); [y.l(d,0,0,0) for d in (-1,1)]; y.l(1,50*math.sin(math.pi*k)+14*k,0,-30*math.sin(math.pi*k)); y.l(-1,-12*k,0,0); y.root.location = (-.1+.42*k,-.12-.55*k,.04); t_.scale = (1,1,1 if t>.88 else .001); t_.location.z = .035 if t>.88 else -.5; c.go(t,1.50,(.5,-3.4,.75),(.45,-3.1,.7),(.25,-.55,.42),4)
    return u
@shot(43.88, 45.38)
def s29():
    gate(); y = stripes(youold(shirt='#f4f4f2',pants='#f4f4f2',hood=False,loc=(-.42,-.7,0),rz=20)); h = homie(loc=(.50,-.75,0),rz=-20); visor(h); h.shades(); P = puff(8,'#ffffff'); c = Cam(42)
    def u(t, T): k = snap(t,[(0,0),(.55,1)],.16); h.root.location.z = 1.4*(1-k)*0; h.root.location.x = 1.6-1.1*k; h.idle(t); h.a(-1,20+60*k,30,20,hand=-30); h.a(1,20,16,80); h.face(t,.2,0,.06,(0,0),yaw=8,tilt=-6*k); y.idle(t); both(y,10,8,14); y.face(t,0,-26*k,.04,(.9*k,0),yaw=24*k,blink=False,eye=1+.1*k); poof(P,t,(.6,-.8,.5),.50,.5,.5); c.go(t,1.50,(.1,-5.0,1.6),(.05,-4.4,1.6),(.03,-.7,1.40),-3)
    return u
@shot(45.38, 48.07)
def s30():
    gate(); h = homie(loc=(0,-.7,0)); visor(h); g = h.shades(); q = sign(None,(0,-1.32,.98),.74,.34,PAPER,('SIDEWALK RENT',.072,INK,.085),('$2,000',.13,RED,-.05),rot=(0,-4,0)); c = Cam(52)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(1.20,1)]); h.a(1,60,14,76,hand=-30); h.a(-1,60-10*k,10-12*k,40); g.location.z = -.055*k; h.face(t,tk(T,(46.0,47.95)),0,.06,(0,-.3*k),tilt=-6*k+3*math.sin(t*4)); q.location.z = .35+.68*snap(t,[(0,0),(1.72,1)]); c.go(t,2.69,(.1,-4.3,1.6),(0,-3.5,1.58),(0,-.7,1.48),-4)
    return u
main()
