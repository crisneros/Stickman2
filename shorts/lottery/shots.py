import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
start(__file__)
FC = ['#e2483d','#f2c230','#2f7fd8','#6cbf4b','#e86ab0','#e9773a','#8fd0ff']
borrow('trial','confetti','fall','street'); borrow('lend20','sea'); borrow('hungry','lady','Shark'); borrow('mom','sandwich')
GO = '#ffcf3f'
class Ticket:
    """gold lottery ticket .62 x .34 centred at origin, L and R halves with a zigzag tear"""
    def __init__(s, par, loc=(0,0,0), rot=(0,0,0), sc=1):
        s.root = e = empty(par,loc,rot); e.scale = (sc,)*3; z = [.17,.085,0,-.085,-.17]; x = [.0,.03,-.03,.03,0]; s.h = {}
        for d in (-1,1):
            h = s.h[d] = empty(e); n = 5; V = [(x[i],y,z[i]) for y in (-.006,.006) for i in range(n)]+[(.31*d,y,zz) for y in (-.006,.006) for zz in (.17,-.17)]; F = [(0,1,2,3,4,11,10),(5,6,7,8,9,13,12),(10,11,13,12),(0,10,12,5),(4,9,13,11)]+[(i,i+1,i+6,i+5) for i in range(4)]; mesh(V,F,GO,h); box((.30,.004,.018),RED,h,(.155*d,-.008,.145)); box((.30,.004,.018),RED,h,(.155*d,-.008,-.145)); text('LOT' if d<0 else 'TO',.10,RED,h,(.165*d-(.0 if d<0 else .02),-.009,.06)); [cyl(.032,.006,'#ffffff',h,(d*(.08+.085*i),-.009,-.06),(90,0,0),n=10) for i in range(3)]; [text(str([9,3,7,1,4,2][i+(3 if d>0 else 0)]),.04,INK,h,(d*(.08+.085*i),-.014,-.06)) for i in range(3)]
    def only(s, d): [setattr(o,'hide_render',True) for o in s.h[-d].children]; s.h[d].location.x = -.155*d; return s
def shop(amb=.55):
    reset('#cfe6d8',amb); room('#3f9a78','#cfd3d8',back=2.2,base=YEL); sign(None,(0,2.12,2.72),2.3,.52,PUR,('LUCKY MART',.24,YEL,.05),('NOBODY WINS HERE',.09,'#ffffff',-.16)); rn = random.Random(2)
    for s in (-1,1):
        for r in range(4): box((.95,.3,.05),'#dfe3e8',None,(1.25*s,2.0,.55+.42*r)); [box((.13,.14,.26),rn.choice(FC),None,(1.25*s-.38+.15*i,1.95,.71+.42*r)) for i in range(6)]
    area((1.3,-3,3.2),(0,0,1.1),130,1.5); area((-1.5,-1.2,3),(0,.5,1.2),45,1)
def counter(y=-.5, txt='LOTTO $2'): box((2.3,.6,.92),BLU,None,(0,y,.46)); box((2.4,.7,.06),'#f4f4f2',None,(0,y,.95)); sign(None,(0,y-.32,.66),1.1,.26,YEL,(txt,.15,RED,-.005))
def beach():
    reset('#9fdcf7',.85); sun((46,10,32),3); box((40,14,.1),'#f0d79a',None,(0,2,-.05)); box((60,30,.06),'#2c8fd0',None,(0,22,-.02)); box((60,.5,.05),'#ffffff',None,(0,7.1,.02)); cyl(.05,2.5,'#f4f4f2',None,(.85,.7,1.2)); cyl(1.25,.55,RED,None,(.85,.7,2.45),n=10,r2=.05); cyl(.85,.57,'#ffffff',None,(.85,.7,2.56),n=10,r2=.04)
    for x in (-3,3.4): cyl(.16,3,'#8a5a35',None,(x,5,1.5),(0,6,0),r2=.10); [box((1.3,.3,.06),'#3f9a5c',None,(x+.25+.55*math.cos(a*1.05),5+.5*math.sin(a*1.05),3.0),(0,25*math.cos(a*1.05),a*60),top=.3) for a in range(6)]
def lounger(x=0): e = empty(None,(x,.1,0)); box((.62,1.3,.07),'#ffffff',e,(0,-.25,.36)); box((.62,.07,.95),'#ffffff',e,(0,.50,.76),(-28,0,0)); [box((.06,.06,.36),WOOD,e,(a,b,.18)) for a in (-.26,.26) for b in (-.8,.3)]
def recline(h): h.root.location.z = -.40; h.root.location.y = .12; [h.l(d,86,18,4) for d in (-1,1)]; h.tor.rotation_euler = (R(-18),0,0)
def stand():
    reset('#a9dcf5',.75); sun((46,12,26),2.7); box((40,40,.1),'#b9b2a6',None,(0,4,-.05)); box((40,1,4),'#e0a070',None,(0,4.5,2)); box((2.2,.7,.95),'#e9773a',None,(0,-.05,.47)); box((2.3,.8,.06),'#fff4e0',None,(0,-.05,.97)); [box((.07,.07,2.6),'#ffffff',None,(1.08*s,.25,1.3)) for s in (-1,1)]; [box((.33,1.1,.07),'#ffffff' if i%2 else RED,None,(-.99+.33*i,-.05,2.62),(14,0,0)) for i in range(7)]; sign(None,(.42,-.42,.62),1.1,.30,YEL,('SANDWICH GUY',.115,INK,-.005))
def sguy(**k): c = Char(skin='#eab896',shirt='#ffffff',pants='#3b4257',hair='#3a2f2a',style='short',sleeve='long',**k); c.stache('#3a2f2a'); cyl(.20,.14,'#ffffff',c.head,(0,0,.27),n=10); cyl(.25,.16,'#ffffff',c.head,(0,0,.40),n=10,r2=.22); box((.34,.02,.5),RED,c.tor,(0,-.145,.25),top=.8); return c
def minihouse(par, sc=1): e = empty(par); e.scale = (sc,)*3; box((.9,.7,.6),'#e9d3a8',e,(0,0,.3)); mesh([(-.55,-.45,.6),(.55,-.45,.6),(-.55,.45,.6),(.55,.45,.6),(-.55,0,1.0),(.55,0,1.0)],[(0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5),(0,2,3,1)],'#b8553f',e); box((.20,.04,.38),'#3f6ea8',e,(-.15,-.36,.19)); box((.24,.04,.22),'#8fc4dd',e,(.22,-.36,.34)); box((.12,.12,.3),'#9a6a50',e,(.3,.2,.95)); return e

@shot(0, 2.47)
def s01():
    shop(); y = you(loc=(-.50,0,0),rz=42); h = homie(loc=(.50,0,0),rz=-42); h.shades(); T = Ticket(None,(0,-.42,1.22),sc=1.05); c = Cam(38)
    def u(t, T_): k = .05*math.sin(t*13); T.root.location.x = k; T.root.rotation_euler = (0,R(5*math.sin(t*13)),0); y.a(1,66,-8,34,inn=-10); y.a(-1,62,-20,34,inn=-20); h.a(-1,66,-8,34,inn=-10); h.a(1,62,-20,34,inn=-20); y.face(t,.4*env(T_),18,0,(.5,-.3),yaw=-16,tilt=-4); h.face(t,0,0,.03,(0,0),yaw=16,tilt=4*math.sin(t*5)); y.root.location.x = -.50+k*.5; h.root.location.x = .50+k*.5; c.go(t,2.47,(.3,-4.9,1.6),(.05,-4.2,1.5),(0,0,1.28),3)
    return u
@shot(2.47, 3.51)
def s02():
    shop(); T = Ticket(None,(0,-.9,1.46),sc=1.35); q = sign(None,(.24,-1.0,1.74),.34,.22,RED,('$2',.16,'#ffffff',0),rot=(0,10,0)); paw(None,loc=(-.34,-.84,1.22),rot=(0,24,0)); c = Cam(50)
    def u(t, T_): T.root.rotation_euler = (0,R(-5+3*math.sin(t*6)),R(4*math.sin(t*4))); q.scale = (pop(t,.2)*1.0,)*3; c.go(t,1.04,(.1,-3.6,1.5),(0,-3.3,1.45),(0,-.9,1.36),-4)
    return u
@shot(3.51, 4.84)
def s03():
    shop(); counter(); y = you(loc=(0,.15,0)); B = [bill('$1',None,(0,0,0),(-90,0,0),1.2) for _ in range(2)]; c = Cam(44)
    def u(t, T):
        for i, b in enumerate(B): k = snap(t,[(0,0),(.25+.32*i,1)],.12); b.location = (-.22+.44*i,-.52+.05*i,1.0+.012*i+.7*(1-k)); b.scale = (1.2*k+.001,)*3; b.rotation_euler = (R(-62),0,R(12-22*i))
        y.a(1,40+18*(t<.5),14,40); y.a(-1,40+18*(t>.5),14,40); y.idle(t); y.face(t,0,-16,.03,(0,-.5),nod=6); c.go(t,1.33,(.1,-3.8,1.9),(0,-3.4,1.8),(0,0,1.30),3)
    return u
@shot(4.84, 6.11)
def s04():
    shop(); h = homie(); h.shades(); sp = sparkles([(-.42,-.4,1.85),(.44,-.4,1.72),(-.46,-.3,1.05),(.46,-.3,1.0)]); c = Cam(46)
    def u(t, T): w = math.sin(t*9); h.a(1,62+14*w,30,70,hand=-40); h.a(-1,62-14*w,30,70,hand=-40); h.tor.rotation_euler = (0,R(6*w),0); h.face(t,0,0,.05,(0,0),tilt=-7*w); [setattr(o,'scale',(max(.001,math.sin(t*8+i*1.6)),)*3) for i,o in enumerate(sp)]; c.go(t,1.27,(-.1,-3.7,1.55),(0,-3.2,1.55),(0,0,1.40),-4)
    return u
@shot(6.11, 7.17)
def s05():
    shop(.35); box((1.5,.4,1.3),INK,None,(0,.2,1.5)); q = sign(None,(0,-.02,1.55),1.3,1.0,'#102a1c',('WINNER!',.27,'#7cf0a0',.18),('7 3 9 1 4 2',.17,YEL,-.16),emit=.3); L = [ico(.05,YEL,None,(.75*math.cos(a)*1.0,-.05,1.5+.66*math.sin(a)),emit=2) for a in [i*.524 for i in range(12)]]; c = Cam(50)
    def u(t, T): q.scale = (1+.06*math.sin(t*26),)*3; [setattr(o,'scale',(1.3 if int(t*12+i)%2 else .5,)*3) for i,o in enumerate(L)]; c.go(t,1.06,(.3,-4.6,1.7),(.0,-4.0,1.5),(0,0,1.36),5)
    return u
@shot(7.17, 9.13)
def s06():
    shop(); y = you(); R_ = rain(46,'$100',3,1.5,(-1.3,1.2),.95); c = Cam(38)
    def u(t, T): both(y,158+8*math.sin(t*18),22,16); y.hip.location.z = .86+.16*abs(math.sin(t*9)); y.face(t,1,-20,.06,(0,.2),eye=1.25,blink=False,tilt=6*math.sin(t*9)); drift(R_,t+1,3.4,.55); c.go(t,1.96,(.2,-5.2,1.3),(0,-4.3,1.5),(0,0,1.42),lerp(t,-4,3,0,1.9))
    return u
@shot(9.13, 10.64)
def s07():
    shop(); y = you(); R_ = rain(14,'$100',5,1.2,(.4,1.2)); c = Cam(54)
    def u(t, T): y.idle(t,2); both(y,74,26,112,hand=-20); y.face(t,tk(T,(9.9,10.5)),-18,.05,(0,0),eye=1.15,tilt=5*math.sin(t*6)); drift(R_,t,3.2,.45); c.go(t,1.51,(.1,-3.0,1.6),(0,-2.7,1.6),(0,0,1.52),3)
    return u
@shot(10.64, 12.14)
def s08():
    shop(); y = you(loc=(-.24,.1,0)); h = homie(loc=(.30,-.05,0),rz=-10); h.shades(); c = Cam(52)
    def u(t, T): k = snap(t,[(0,0),(.35,1)]); h.root.location.x = 1.0-.68*k; h.a(-1,60,66,40); h.a(1,40,16,90,hand=-30); h.face(t,tk(T,(11.35,12.1)),0,.04,(0,0),yaw=-14*k,tilt=-7*k); y.idle(t); both(y,10,6,12); y.face(t,0,-10+26*k,0,(.9*k,0),yaw=10*k); c.go(t,1.50,(0,-3.2,1.6),(.05,-2.9,1.6),(.03,0,1.50),-3)
    return u
@shot(12.14, 13.82)
def s09():
    shop(); T = Ticket(None,(0,-.9,1.48),sc=1.2); hl = paw(None,loc=(-.36,-.94,1.36),rot=(0,26,0)); hr = paw(None,'#8a5a3c',PUR,(.36,-.94,1.36),(0,-26,0),-1); e, _ = hit(None,8,'#ffffff',.5); e.location = (0,-.86,1.48); c = Cam(50)
    def u(t, T_):
        k = snap(t,[(0,0),(.55,.12),(1.16,1)],.10); [(setattr(T.h[d],'location',(.11*k*d,0,0)),setattr(T.h[d],'rotation_euler',(0,R(16*k*d),0))) for d in (-1,1)]; s = .012*math.sin(t*50)*(t<1.16); T.root.location.x = s; hl.location.x = -.36-.15*k+s; hr.location.x = .36+.15*k+s; e.scale = (1.3*(1-clamp((t-1.16)*4)) if t>1.16 else .001,)*3; c.go(t,1.68,(.1,-3.7,1.5),(0,-3.3,1.45),(0,-.9,1.36),lerp(t,4,-4,0,1.6))
    return u
@shot(13.82, 15.28)
def s10():
    shop(); y = you(); T = Ticket(None,(0,-.66,1.24),sc=1.2).only(-1); c = Cam(52)
    def u(t, T_): y.idle(t); both(y,62,-14,56,inn=-10); T.root.location.z = 1.22; T.root.rotation_euler = (0,R(4*math.sin(t*5)),0); y.face(t,0,-26,.03,(0,-.7+.7*(t>.8)),tilt=-4,nod=6*(t<.8)); c.go(t,1.46,(.1,-3.1,1.65),(0,-2.7,1.6),(0,0,1.42),3)
    return u
@shot(15.28, 17.78)
def s11():
    shop(); counter(-.5,'PRIZES'); l = lady(loc=(0,.2,0)); T = Ticket(None,(-.02,-.55,1.20),sc=.9).only(-1); c = Cam(50)
    def u(t, T_): l.idle(t); k = snap(t,[(0,0),(1.30,1)]); l.a(1,58,-10,40,inn=-12); l.a(-1,30+26*k,10+20*k,70,hand=-30*k); T.root.location = (.0,-.62,1.22); l.face(t,tk(T_,(16.6,17.7)),14*k,0,(0,-.5*(1-k)),tilt=-5*k); squint(l,1-.35*k); c.go(t,2.5,(.1,-3.5,1.7),(0,-2.9,1.65),(0,0,1.44),-3)
    return u
@shot(17.78, 18.76)
def s12():
    street(); y = you(loc=(0,0,0),rz=10); phone(y.hand[-1],(.03,-.06,-.06),(0,0,-90),1.2); c = Cam(46)
    def u(t, T): y.idle(t,2); y.a(-1,38,16,148,inn=-26); y.a(1,40+20*math.sin(t*12),10,70); y.face(t,.7*abs(math.sin(t*11)),24,.0,(.3,0),yaw=6); c.go(t,.98,(.1,-3.8,1.5),(0,-3.4,1.5),(0,0,1.38),4)
    return u
@shot(18.76, 19.79)
def s13():
    beach(); lounger(); h = homie(loc=(0,0,0)); h.shades(); recline(h); e = empty(h.hand[1],(0,-.06,-.12),(70,0,0)); cyl(.07,.16,'#ff9a3c',e,n=8,r2=.09); cyl(.008,.22,RED,e,(.03,0,.14)); c = Cam(38)
    def u(t, T): h.a(1,40,34,64); h.a(-1,40,20,120,inn=40); h.face(t,0,0,.02,(0,0),tilt=5*math.sin(t*4)); c.go(t,1.03,(-.6,-4.9,1.7),(-.3,-4.3,1.6),(.1,0,1.15),-3)
    return u
@shot(19.79, 20.93)
def s14():
    sea(); y = you(loc=(0,0,-1.25)); e = [ico((.16,.16,.10),'#ffffff',None,jit=.15,seed=i) for i in range(8)]; c = Cam(40)
    def u(t, T):
        y.root.rotation_euler = (R(34),0,R(-30)); y.root.location = (.1+.2*t,.35,-.80+.06*math.sin(t*9)); [y.a(d,100+80*math.sin(t*13+(0 if d>0 else 3.14)),18,10) for d in (-1,1)]; y.face(t,.8*abs(math.sin(t*8)),-20,.05,(0,.3),eye=1.1,nod=-34)
        for i,o in enumerate(e): q = (t*2+i/8)%1; o.location = (-.5+.16*i,-.35+.1*(i%3),.02+.35*q*(1-q)*4); o.scale = (1.1*(1-q)+.01,)*3
        c.go(t,1.14,(.4,-4.3,1.0),(.2,-3.7,.95),(.1,0,.42),4)
    return u
@shot(20.93, 21.97)
def s15():
    sea(); y = you(loc=(-.55,0,-.75),rz=58); s = Shark(None,(.62,.1,.55),(-50,0,-58),1.05); e, _ = hit(None,8); c = Cam(38); w = [ico((.2,.2,.12),'#ffffff',None,(-.9+.25*i,-.3+.1*(i%2),.02),jit=.15,seed=i) for i in range(8)]
    def u(t, T): k = snap(t,[(0,0),(.18,1),(.42,0),(.60,1),(.85,.2)],.07); y.a(1,88,6,100-96*k); y.a(-1,70+20*k,20,110,inn=-30); y.tor.rotation_euler = (R(12*k),0,R(-16*k)); y.face(t,.8*k,26,0,(0,0),yaw=-18); s.face(t,-14,(-.3,0),.9*k); s.root.location = (.62+.12*k,.1,.55+.05*math.sin(t*9)); s.root.rotation_euler = (R(-50),R(12*k),R(-58)); e.location = (.22,-.55,1.05); e.scale = (1.0*k*(k>.6)+.001,)*3; [setattr(o,'scale',(1+.5*math.sin(t*14+i),)*3) for i,o in enumerate(w)]; c.go(t,1.04,(.1,-4.6,1.3),(0,-4.1,1.2),(.02,0,.78),-5)
    return u
@shot(21.97, 23.00)
def s16():
    beach(); y = you(loc=(0,-.3,0)); [box((.05,.02,.34),'#2f8a4a',y.head,(-.16+.1*i,-.18,.20),(0,20*(i-1.5),0)) for i in range(4)]; P = drops(y,6); c = Cam(42)
    def u(t, T): y.root.rotation_euler = (R(20),0,0); y.root.location = (0,-.3,-.35+.0*t); [y.l(d,70 if d>0 else -10,90 if d>0 else 80) for d in (-1,1)]; both(y,40+10*math.sin(t*8),14,20); y.face(t,.7*abs(math.sin(t*7)),-26,.0,(0,.3),nod=-22); squint(y,.8); sweat(P,t); c.go(t,1.03,(.2,-3.9,1.3),(.05,-3.5,1.2),(0,0,.96),3)
    return u
@shot(23.00, 24.57)
def s17():
    beach(); h = homie(); h.shades(); lounger(); recline(h); c = Cam(54)
    def u(t, T): h.a(1,50,26,90,hand=-60); h.a(-1,50,26,90,hand=-60); h.face(t,tk(T,(23.65,24.5)),0,.05,(0,0),tilt=6); c.go(t,1.57,(0,-3.1,1.35),(0,-2.7,1.3),(0,.1,1.12),-3)
    return u
@shot(24.57, 26.17)
def s18():
    beach(); h = homie(); h.shades(); s = sandwich(None,(0,-.70,1.28),1.35); k_ = [ico((.02,.02,.02),'#e6b877',None) for _ in range(8)]; c = Cam(56)
    def u(t, T):
        k = snap(t,[(0,0),(.85,1)]); both(h,66+8*k,-12,62,inn=-10); s.location = (0,-.66+.22*k,1.22+.16*k); s.rotation_euler = (R(12),0,R(6*math.sin(t*5))); h.face(t,tk(T,(24.6,25.4)) if t<.85 else abs(math.sin(t*16)),0,.03,(0,0),tilt=3*math.sin(t*5))
        for i,o in enumerate(k_): q = clamp((t-.9)*1.5-.08*i); o.location = (-.2+.06*i,-.6,1.36-.9*q*q); o.scale = (1 if 0<q<1 else .001,)*3
        c.go(t,1.60,(.05,-2.9,1.6),(0,-2.5,1.55),(0,0,1.46),4)
    return u
@shot(26.17, 27.81)
def s19():
    stand(); g = sguy(loc=(.15,.45,0)); y = you(loc=(-.75,-.95,0),rz=150); [sandwich(None,(.45+.4*i-.2,-.1,1.02),.95) for i in range(2)]; T = Ticket(g.hand[-1],(0,-.06,-.16),(0,0,0),.8).only(1); c = Cam(36)
    def u(t, T_): g.idle(t); g.a(-1,80,44,70,hand=10); g.a(1,20,10,50); g.face(t,0,4,.02,(-.5,-.1),yaw=-12); y.idle(t); k = snap(t,[(0,0),(.7,1)]); y.a(1,10+70*k,0,10); y.a(-1,10,6,10); y.face(t,yaw=10); c.go(t,1.64,(.3,-5.0,1.9),(.1,-4.4,1.8),(-.05,0,1.38),3)
    return u
@shot(27.81, 28.97)
def s20():
    stand(); g = sguy(loc=(0,.45,0)); q = sign(None,(.02,-.16,2.20),1.0,.26,PAPER,('1 TICKET = 1 HOUSE',.082,RED,0)); c = Cam(56)
    def u(t, T): g.idle(t); k = snap(t,[(0,0),(.50,1)]); both(g,46,20*k,100,inn=-30*(1-k),hand=-30*k); g.face(t,tk(T,(27.9,28.95)),12*k,.0,(0,0),blink=False,tilt=-5*k); squint(g,1-.3*k); c.go(t,1.16,(0,-3.2,1.7),(0,-2.5,1.66),(0,.3,1.56),-4)
    return u
@shot(28.97, 30.28)
def s21():
    stand(); g = sguy(loc=(.35,.5,0)); y = you(loc=(-.40,-1.0,0),rz=18); m = minihouse(None,.95); P = drops(y,8); c = Cam(36)
    def u(t, T): w = .03*math.sin(t*22); both(y,172,6,10); y.root.location.z = -.05; [y.l(d,16,30,12) for d in (-1,1)]; m.location = (-.42+w,-1.0,2.02); m.rotation_euler = (0,R(5*math.sin(t*9)),R(12)); y.face(t,.5,-26,-.01,(0,.6),tilt=3*math.sin(t*22)); sweat(P,t); g.idle(t); both(g,70,-4,40,hand=-60); g.face(t,.0,-10,.05,(-.3,.6)); c.go(t,1.31,(.2,-5.6,1.7),(.05,-5.1,1.7),(-.05,-.2,1.52),-4)
    return u
@shot(30.28, 31.39)
def s22():
    shop(); T = Ticket(None,(0,-.9,1.48),sc=1.25); [setattr(T.h[d],'rotation_euler',(0,R(2.5*d),0)) for d in (-1,1)]; tp = [box((.34,.008,.09),'#f4efd0',T.root,(0,-.020-.006*i,[.09,-.09][i]),(0,[14,-10][i],0)) for i in range(2)]; hl = paw(None,loc=(-.38,-.94,1.34),rot=(0,26,0)); hr = paw(None,loc=(.38,-.94,1.34),rot=(0,-26,0),flip=-1); c = Cam(50)
    def u(t, T_): k = snap(t,[(0,0),(.2,1)]); [setattr(T.h[d],'location',(.10*(1-k)*d,0,0)) for d in (-1,1)]; [setattr(o,'scale',(pop(t,.35+.3*i,.1),1,pop(t,.35+.3*i,.1))) for i,o in enumerate(tp)]; c.go(t,1.11,(-.1,-3.7,1.5),(0,-3.3,1.45),(0,-.9,1.36),4)
    return u
@shot(31.39, 32.87)
def s23():
    street(); y = you(rz=72); T = Ticket(y.hand[1],(0,-.04,-.18),(0,0,-90),.8); tp = box((.16,.01,.34),'#f4efd0',T.root,(0,-.02,0)); d_ = puff(6,'#d9d4c8'); c = Cam(40)
    def u(t, T_):
        x = -2.2+2.9*t; y.root.location.x = x; run(y,t,17); y.a(1,150,10,10); y.face(t,.8,-10,.03,(.3,0),yaw=-22)
        for i,o in enumerate(d_): q = (t*2.5+i/6)%1; o.location = (x-.35-.8*q,.1,.1+.25*q); o.scale = (.9*(1-q)+.01,)*3
        c.at((x+.5,-4.9,1.4),(x+.12,0,1.12),-4)
    return u
@shot(32.87, 34.75)
def s24():
    shop(); counter(-.5,'PRIZES'); l = lady(loc=(0,.2,0)); cf = confetti(50,4,1.4); T = Ticket(None,(0,-.62,1.22),sc=.95); box((.2,.01,.36),'#f4efd0',T.root,(0,-.02,0)); c = Cam(46)
    def u(t, T_): k = snap(t,[(0,0),(.60,1)]); l.a(1,58,-10,40,inn=-12); l.a(-1,40+118*k,12,20); l.face(t,tk(T_,(33.5,34.6)),-14,.06,(0,0),eye=1.1,tilt=6*math.sin(t*6)*k); fall(cf,t+.5 if t>.6 else -9+.0*t,3.3,.5); [setattr(o[0],'scale',(1 if t>.6 else .001,)*3) for o in cf]; c.go(t,1.88,(.1,-3.9,1.7),(0,-3.3,1.65),(0,0,1.50),3)
    return u
@shot(34.75, 36.07)
def s25():
    shop(.4); T = Ticket(None,(0,-.9,1.52),sc=1.4); box((.17,.01,.345),'#f4efd0',T.root,(0,-.02,0)); q = sign(None,(0,-1.06,1.54),.86,.36,RED,('EXPIRED',.155,'#ffffff',.06),('FRIDAY',.12,YEL,-.095),rot=(0,-9,0)); c = Cam(50)
    def u(t, T_): k = snap(t,[(0,2.6),(.16,1)],.09); q.scale = (k if t>.05 else .001,)*3; s = .03*math.sin(t*80)*max(0,1-(t-.2)*5)*(t>.2); c.go(t,1.32,(s,-3.6,1.55),(s,-3.2,1.5),(s,-.9,1.42),-4)
    return u
@shot(36.07, 36.98)
def s26():
    street(); y = you(loc=(0,-.1,0)); [box((.10,.02,.18),'#f4f4f2',y.hip,(.20*d,-.06,-.02),(0,24*d,0)) for d in (-1,1)]; c = Cam(44)
    def u(t, T): y.idle(t); both(y,24,26,40,hand=-40); y.face(t,0,-26,.02,(0,0),tilt=-5); c.go(t,.91,(0,-3.4,1.5),(0,-4.3,1.55),(0,0,1.32),2)
    return u
@shot(36.98, 38.58)
def s27():
    street(); y = you(loc=(-.42,0,0),rz=20); h = homie(loc=(.5,-.05,0),rz=-60); h.shades(); c = Cam(40)
    def u(t, T): x = 1.9-1.45*clamp(t/1.1); h.root.location.x = x; (h.walk(t,9,26) if t<1.1 else h.idle(t)); h.face(t,0,0,.04,(0,0),yaw=20,tilt=4); y.idle(t); both(y,8,6,10); y.face(t,0,-20+38*snap(t,[(0,0),(.9,1)]),0,(.9*snap(t,[(0,0),(.8,1)]),0),yaw=12); c.go(t,1.6,(.2,-4.7,1.55),(.05,-4.2,1.5),(.03,0,1.24),-3)
    return u
@shot(38.58, 40.77)
def s28():
    street(); h = homie(); g = h.shades(); T = Ticket(None,(0,0,0),sc=.85); q = sign(T.root,(.24,-.03,.17),.22,.14,RED,('$2',.1,'#ffffff',0),rot=(0,10,0)); c = Cam(52)
    def u(t, T_): h.idle(t); k = snap(t,[(0,0),(1.05,1)]); h.a(1,20+44*k,-4,60-8*k,inn=-10*k); h.a(-1,40,22,96,hand=-40); T.root.location = (.06,-.62,.78+.52*k); T.root.rotation_euler = (0,R(-7+3*math.sin(t*6)),0); g.location.z = .045-.06*k; h.face(t,tk(T_,(39.15,40.7)),0,.04,(0,0),tilt=-6*k,yaw=4); c.go(t,2.19,(.1,-3.3,1.6),(.02,-2.7,1.55),(.03,0,1.46),3)
    return u
main()
