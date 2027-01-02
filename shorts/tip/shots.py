import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
from kit import *
start(__file__)
borrow('trial','confetti','fall','street'); borrow('monday','kitchen'); borrow('vending','Eyes')
BRN = '#6b4230'; CRM = '#fff4e0'
def cafe(amb=.55, menu=True):
    reset('#d9c3a6',amb); room('#c98a5a','#8a6248',back=2.4,base=CRM,ceil='#7a5a48'); [box((9,.03,.03),'#b5774a',None,(0,2.33,.5+.36*i)) for i in range(4)]
    if menu:
        q = sign(None,(0,2.30,2.50),2.3,.74,'#2b2f33',('BROKE BEANS',.25,YEL,.17),('COFFEE $5    WATER $9',.095,'#ffffff',-.08),('AIR: ASK',.085,'#ffb0a0',-.24))
    for s in (-1,1): box((.9,.34,.05),WOOD,None,(1.25*s,2.2,1.55)); [cyl(.07,.17,['#ffffff','#e2483d','#2f7fd8'][i%3],None,(1.25*s-.3+.2*i,2.15,1.66),n=8,r2=.085) for i in range(4)]
    for x in (-.9,.9): cyl(.012,.7,INK,None,(x,.6,2.95)); cyl(.17,.18,RED,None,(x,.6,2.56),n=8,r2=.05); point((x,.5,2.40),10,'#ffd090',.1)
    area((1.3,-3,3.2),(0,0,1.1),120,1.5); area((-1.5,-1.2,3),(0,.5,1.2),45,1,'#ffd0a0')
def bar(y=-.5): box((2.5,.6,.95),BRN,None,(0,y,.47)); box((2.6,.72,.07),CRM,None,(0,y,.98)); [box((.03,.02,.8),'#573424',None,(-1.1+.275*i,y-.31,.45)) for i in range(9)]
def barista(**k): c = Char(skin='#eab896',shirt='#f4f4f2',pants='#3b4257',hair='#5a2f6a',style='bangs',sleeve='long',**k); apron(c); [ico(.025,MET,c.head,(.245*d,-.01,-.09)) for d in (-1,1)]; return c
def apron(c): box((.34,.02,.50),'#1f6a4a',c.tor,(0,-.145,.25),top=.72); box((.32,.03,.32),'#1f6a4a',c.hip,(0,-.14,-.12)); return c
class Pad:
    """tip screen on a stand, faces -Y; lines on the screen"""
    def __init__(s, par=None, loc=(0,0,0), rz=0, sc=1, opts=('30%','50%','YOUR CAR'), head='ADD A TIP?', eyes=False):
        s.root = e = empty(par,loc,(0,0,rz)); e.scale = (sc,)*3; cyl(.12,.03,'#e8eaee',e,(0,.02,.015),n=10); box((.05,.05,.16),'#e8eaee',e,(0,.04,.10)); s.top = t = empty(e,(0,0,.34)); box((.56,.05,.42),'#f4f4f2',t); box((.50,.02,.36),'#26344a',t,(0,-.022,0),emit=.25)
        text(head,.052,'#ffffff',t,(0,-.036,.125)); n = len(opts); w = .46/n; s.b = []
        for i,o in enumerate(opts): q = empty(t,(-.23+w*(i+.5),-.036,-.005)); box((w*.90,.012,.13),[BLU,GRN,RED][i%3],q,emit=.3); text(o,.046 if len(o)<5 else .024,'#ffffff',q,(0,-.009,0)); s.b.append(q)
        s.no = text('no tip',.014,'#9fb0c8',t,(.17,-.036,-.145)); s.eyes = Eyes(t,(0,-.02,.29),.06,.10) if eyes else None
def cup(par, loc, sc=1, txt=None): e = empty(par,loc); e.scale = (sc,)*3; cyl(.075,.20,'#ffffff',e,(0,0,.10),n=12,r2=.10); cyl(.105,.03,BRN,e,(0,0,.215),n=12); cyl(.092,.08,'#c98a5a',e,(0,0,.10),n=12,r2=.097); text(txt,.05,INK,e,(0,-.102,.10)) if txt else None; return e
def crowd(y=1.0, n=5, x=.62): C = [shopper(i,loc=(-x*(n-1)/2+x*i,y+.25*(i%2),0)) for i in range(n)]; return C
def baby(par=None, loc=(0,0,0)): b = Char(skin='#f0c8a8',shirt='#8fd0ff',pants='#8fd0ff',hair='#c98d63',style=None,loc=loc); b.root.scale = (.55,)*3; b.head.scale = (1.55,)*3; cyl(.02,.10,'#c98d63',b.head,(0,0,.28),n=5,r2=.005); return b

@shot(0, 2.28)
def s01():
    cafe(); bar(); b = barista(loc=(.30,.12,0),rz=-10); y = you(loc=(-.55,-1.35,0),rz=150); P = Pad(None,(.05,-.42,1.02),180,1.25); c = Cam(36)
    def u(t, T): k = snap(t,[(0,0),(.95,1)],.24); P.root.rotation_euler = (0,0,R(180-195*k)); b.idle(t); b.a(-1,58,-4,40,inn=-20); b.a(1,20,10,50); b.face(t,0,8,.0,(-.4,0),yaw=-10,tilt=3); squint(b,.8); y.idle(t); y.a(1,10+30*k,16*k,10+60*k); y.a(-1,8,6,10); y.face(t,yaw=14); c.go(t,2.28,(.4,-5.3,1.95),(.14,-4.5,1.8),(.02,-.3,1.30),3)
    return u
@shot(2.28, 3.43)
def s02():
    cafe(); bar(); y = you(loc=(0,-.95,0)); k_ = cup(None,(0,0,0),1.3); c = Cam(48)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.3,1)]); y.a(1,50+14*k,0,56,inn=-16); y.a(-1,20,8,30); k_.location = (.16,-1.55,.98+.20*k); y.face(t,0,-16,.04,(.2,-.3),tilt=3); c.go(t,1.15,(.1,-4.5,1.6),(0,-4.1,1.55),(0,-.95,1.40),-3)
    return u
@shot(3.43, 4.53)
def s03():
    cafe(.45); bar(); k_ = cup(None,(0,-.5,1.02),2.2,'COFFEE'); q = sign(None,(.17,-.78,1.60),.34,.22,RED,('$5',.16,'#ffffff',0),rot=(0,8,0)); S_ = [ico(.05,'#ffffff',None,jit=.1,seed=i) for i in range(5)]; c = Cam(50)
    def u(t, T):
        q.scale = (pop(t,.22),)*3
        for i,o in enumerate(S_): w = (t*.9+i/5)%1; o.location = (-.1+.05*i+.04*math.sin(w*7),-.5,1.55+.5*w); o.scale = (.5+1.1*w if w<.9 else .001,)*3
        c.go(t,1.10,(-.2,-3.0,1.7),(0,-2.6,1.6),(0,-.5,1.40),4)
    return u
@shot(4.53, 6.78)
def s04():
    cafe(); bar(); b = barista(loc=(0,.05,0)); P = Pad(None,(.0,-.50,1.02),180,1.0); c = Cam(52)
    def u(t, T): b.idle(t); k = snap(t,[(0,0),(1.3,1)],.3); P.root.rotation_euler = (0,0,R(180-180*k)); b.a(-1,54,0,46,inn=-16); b.a(1,54,0,46,inn=-16); b.face(t,tk(T,(5.25,6.75)),-4,.03,(.5*math.sin(t*2.5),.0),tilt=5*math.sin(t*2)); c.go(t,2.25,(.1,-3.3,1.75),(0,-2.7,1.68),(0,0,1.46),-3)
    return u
def screen(i):
    cafe(.5); P = Pad(None,(0,-.9,1.13),0,1.55); return P
def opt(i, roll):
    P = screen(i); h = paw(None); h.scale = (.55,)*3; c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(.08,1)],.1); [setattr(b,'scale',(1+.30*k*(j==i)+.04*math.sin(t*18)*(j==i),)*3) for j,b in enumerate(P.b)]; P.b[i].location.y = -.036-.03*k; h.location = (-.23*1.55+.46/3*1.55*(i+.5)+.06,-1.06,1.30-.03*math.sin(t*14)); c.go(t,1.0,(.0,-3.25,1.72),(.0,-3.0,1.68),(0,-.9,1.56),roll)
    return u
@shot(6.78, 7.80)
def s05(): return opt(0,3)
@shot(7.80, 8.72)
def s06(): return opt(1,-3)
@shot(8.72, 9.69)
def s07(): return opt(2,5)
@shot(9.69, 10.90)
def s08():
    cafe(); y = you(loc=(0,-.2,0)); m = empty(None,(0,-.62,1.60)); [box((.055,.04,.05),INK,m,(.15*math.cos(a),0,.15*math.sin(a)),(0,-math.degrees(a),0)) for a in [i*.524 for i in range(12)]]; box((.05,.05,.24),WOOD,m,(.15,0,-.22),(0,-34,0)); e = cyl(.125,.02,'#f4f4f2',m,(0,-.0,0),(90,0,0),n=12); p = cyl(.06,.025,'#101014',m,(0,-.01,0),(90,0,0),n=10); c = Cam(58)
    def u(t, T): y.idle(t); y.a(1,70,-2,84,inn=-10); y.a(-1,20,8,30); y.face(t,0,14,0,(.6*math.sin(t*6),-.3)); m.location = (.10+.03*math.sin(t*5),-.62,1.60); p.location.x = .05*math.sin(t*6); c.go(t,1.21,(.1,-3.2,1.6),(0,-2.7,1.6),(0,-.2,1.54),-4)
    return u
@shot(10.90, 11.94)
def s09():
    P = screen(0); h = ring_ = empty(P.top,(.17,-.05,-.145)); [box((.016,.01,.01),YEL,h,(.045*math.cos(a),0,.022*math.sin(a)),(0,-math.degrees(a)+90,0),emit=.8) for a in [i*.45 for i in range(14)]]; c = Cam(50)
    def u(t, T): z = lerp(t,-2.7,-1.35,.05,.7); k = lerp(t,0,1,.05,.7); h.scale = (1+.15*math.sin(t*16),)*3; c.at((.26*k,z,1.60-.16*k),(.2635*k,-.9,1.58-.15*k),3)
    return u
@shot(11.94, 12.58)
def s10():
    P = screen(0); h = paw(None); h.scale = (.42,)*3; c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(.22,1)],.09); h.location = (.285,-1.10+.10*k,1.345+.0*k-.06*(1-k)); P.no.scale = (1-.2*k,)*3; P.top.rotation_euler = (R(2*k),0,0); c.go(t,.64,(.22,-1.75,1.5),(.24,-1.6,1.48),(.2435,-.9,1.46),-5)
    return u
@shot(12.58, 14.00)
def s11():
    cafe(.45); cyl(.34,.05,INK,None,(0,-.4,1.02),n=18); cyl(.345,.10,WOOD,None,(0,-.4,.94),n=18); box((.9,.7,.14),RED,None,(0,-.4,.87)); r_ = empty(None,(0,-.4,1.055)); cyl(.30,.012,'#17171d',r_,n=20); cyl(.10,.016,YEL,r_,n=12); box((.03,.012,.018),RED,r_,(.05,0,.005)); [cyl(.16+.05*i,.0125,'#2c2c36',r_,(0,0,-.0005*i-.0001),n=20) for i in range(3)]; a = empty(None,(.34,-.12,1.12)); box((.025,.36,.025),MET,a,(0,-.18,0)); box((.05,.08,.03),INK,a,(0,-.36,-.01)); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.72,1)],.08); r_.rotation_euler = (0,0,R(-260*min(t,.72)-10*k)); a.rotation_euler = (R(20*k),0,R(-44+66*k)); c.go(t,1.42,(.5,-2.0,2.1),(.3,-1.7,1.9),(.03,-.4,1.02),4)
    return u
@shot(14.00, 15.36)
def s12():
    cafe(); C = crowd(.9,5,.50); y = you(loc=(0,-1.0,0)); c = Cam(40); [setattr(x.root,'rotation_euler',(0,0,R(-14*(i-2)))) for i,x in enumerate(C)]
    def u(t, T):
        for i,x in enumerate(C): k = snap(t,[(0,0),(.08+.09*i,1)],.1); both(x,8,6,12); x.face(t+i,0,18*k,0,(0,-.1),yaw=70*(1-k),eye=1+.08*k,blink=False)
        y.idle(t); both(y,10,4,20); y.face(t,0,-26,.05,(.8*math.sin(t*7),0),eye=1.15,blink=False); c.go(t,1.36,(.2,-5.5,1.9),(0,-4.8,1.8),(0,-.3,1.50),-3)
    return u
@shot(15.36, 17.18)
def s13():
    cafe(); b = baby(None,(0,0,.62)); box((.72,.5,.98),'#e86ab0',None,(0,.02,.55)); box((.80,.58,.10),'#f29ac0',None,(0,.02,1.06)); ico((.27,.26,.22),'#8fd0ff',b.head,(0,.03,.10),sub=2,cut=lambda c:c.z<-.1); cyl(.06,.05,'#ffe14a',b.head,(0,-.25,-.12),(90,0,0),n=8); [cyl(.10,.05,INK,None,(.28*d,-.1,.1),(0,90,0),n=10) for d in (-1,1)]; c = Cam(50)
    def u(t, T): both(b,20,10,60); k = snap(t,[(0,0),(.85,1)]); b.face(t,0,24*k,0,(0,0),yaw=40*(1-k),eye=1.05,blink=False); squint(b,1-.35*k); z = lerp(t,-3.9,-2.3,.7,1.7); c.at((.0,z,1.30),(0,0,lerp(t,1.25,1.36,.7,1.7)),lerp(t,0,-6,.7,1.7))
    return u
@shot(17.18, 18.58)
def s14():
    cafe(); bar(); b = barista(loc=(0,.05,0)); k_ = cup(None,(-.10,-.52,1.20),1.5); m = empty(b.hand[1],(0,-.05,-.12),(30,0,0)); cyl(.022,.24,INK,m); c = Cam(52)
    def u(t, T): b.idle(t); s = math.sin(t*26); b.a(-1,58,-8,40,inn=-14); b.a(1,58,-6+4*s,64+5*s,inn=-22); b.face(t,0,20,-.01,(-.2,-.7),nod=8); k_.rotation_euler = (0,R(-6+s),0); c.go(t,1.40,(.1,-3.2,1.7),(0,-2.8,1.65),(0,0,1.44),3)
    return u
@shot(18.58, 19.83)
def s15():
    cafe(.45); bar(); k_ = cup(None,(0,0,0),2.9); q = sign(None,(0,0,0),.62,.26,CRM,('CHEAP',.17,RED,0)); c = Cam(50)
    def u(t, T): k = snap(t,[(0,0),(.66,1)],.2); k_.location = (0,-.5,1.02); k_.rotation_euler = (0,0,R(180*(1-k))); q.location = (0,-.5-.30*math.cos(R(180*(1-k))),1.33); q.rotation_euler = (R(-4),R(-5),R(180*(1-k))); c.go(t,1.25,(.1,-2.9,1.55),(0,-2.3,1.48),(0,-.5,1.36),-4)
    return u
@shot(19.83, 20.88)
def s16():
    street(); y = you(rz=72); k_ = cup(y.hand[1],(0,-.06,-.14),1.0); k_.rotation_euler = (R(120),0,0); cl = ico((.45,.3,.2),'#8b93a5',None,sub=2,jit=.1); W = [box((.012,.012,.10),'#6fc0f0',None,emit=.3) for _ in range(12)]; c = Cam(42)
    def u(t, T):
        x = -1.0+1.3*t; y.root.location.x = x; y.walk(t,8,22); y.a(1,50,4,70); y.face(t,0,-24,0,(0,-.5),nod=14); cl.location = (x,0,2.35)
        for i,o in enumerate(W): q = (t*2+i/12)%1; o.location = (x-.35+.065*i,-.1+.05*(i%3),2.2-.9*q)
        c.at((x+.3,-4.9,1.5),(x+.05,0,1.30),-3)
    return u
def fridge():
    kitchen(); e = empty(None,(.25,.9,0)); box((1.0,.7,2.05),'#eef1f2',e,(0,.35,1.02)); box((.86,.02,1.9),'#cfe6f5',e,(0,-.012,1.02),emit=.25); [box((.86,.05,.03),MET,e,(0,-.03,.4+.42*i)) for i in range(4)]; d = empty(e,(-.5,-.02,0)); box((1.0,.09,2.05),'#eef1f2',d,(.5,0,1.02)); box((.05,.06,.5),MET,d,(.90,-.08,1.1)); milk_ = box((.16,.16,.3),'#ffffff',e,(-.2,-.05,.98)); ico(.10,RED,e,(.18,-.06,.92)); return e, d
@shot(20.88, 22.00)
def s17():
    e, d = fridge(); y = you(loc=(-.15,-.45,0),rz=168); pl = point((.25,.55,1.3),20,'#e6f6ff',.2); c = Cam(40)
    def u(t, T): k = snap(t,[(0,0),(.55,1)],.28); d.rotation_euler = (0,0,R(-105*k)); pl.data.energy = 30*k; y.idle(t); y.a(1,80-30*k,10+30*k,10); y.a(-1,8,6,10); y.face(t); c.go(t,1.12,(.7,-4.4,1.7),(.6,-4.0,1.65),(.08,.1,1.22),3)
    return u
@shot(22.00, 23.38)
def s18():
    e, d = fridge(); P = Pad(e,(.06,-.34,.95),180,1.25,('20%','40%','THE COUCH'),'RATE YOUR FRIDGE'); box((.9,.45,.03),MET,e,(0,-.28,.94)); y = you(loc=(-.52,-.75,0),rz=150); pl = point((.25,.3,1.9),20,'#e6f6ff',.2); d.rotation_euler = (0,0,R(-105)); c = Cam(44)
    def u(t, T): k = snap(t,[(0,0),(.12,1)],.25); P.root.rotation_euler = (0,0,R(180-180*k)); y.idle(t); q = snap(t,[(0,0),(.5,1)]); both(y,10+50*q,20*q,10+60*q); y.face(t,yaw=14); c.go(t,1.38,(.45,-3.6,1.75),(.38,-2.9,1.65),(.12,.3,1.30),-4)
    return u
def bath():
    reset('#cfe8f2',.6); room('#8fcfdc','#c9dce2',back=1.3,base='#ffffff'); [box((.02,.02,3.2),'#ffffff',None,(-2+.4*i,1.24,1.6)) for i in range(11)]; [box((5,.02,.02),'#ffffff',None,(0,1.24,.4*i)) for i in range(9)]; box((1.0,.05,1.0),'#ffffff',None,(0,1.22,1.95)); box((.88,.06,.88),'#cfe3ee',None,(0,1.21,1.95)); area((1.2,-3,3),(0,0,1.2),125,1.4)
def brush(par, sc=1): e = empty(par); e.scale = (sc,)*3; box((.05,.04,.62),BLU,e); box((.08,.05,.16),'#ffffff',e,(0,-.03,.34)); [box((.07,.03,.03),['#8ff0b0','#ffffff'][i%2],e,(0,-.06,.28+.04*i)) for i in range(4)]; return e
@shot(23.38, 24.45)
def s19():
    bath(); y = you(); b = brush(None,.8); F = [ico(.045,'#ffffff',y.head,(.06*math.cos(i),-.235,-.14+.03*math.sin(i*2)),jit=.1,seed=i) for i in range(7)]; c = Cam(56)
    def u(t, T): s = math.sin(t*26); y.a(1,72,0,92+6*s,inn=-16); y.a(-1,10,6,16); b.location = (.20+.03*s,-.46,1.47); b.rotation_euler = (0,R(-62),0); y.face(t,.6,-4,.03,(0,.1),tilt=3*s); y.idle(t); c.go(t,1.07,(.1,-2.9,1.6),(0,-2.6,1.6),(0,0,1.52),4)
    return u
@shot(24.45, 26.02)
def s20():
    bath(); b = brush(None,1.9); b.location = (-.27,-.9,1.36); ey = Eyes(b,(0,-.05,.12),.045,.055); P = Pad(None,(.15,-.95,1.10),0,.86,('20%','40%','GUMS'),'TIP YOUR BRUSH'); h = paw(None,loc=(-.27,-.95,.86)); c = Cam(50)
    def u(t, T): s = math.sin(t*9); b.rotation_euler = (0,R(5*s),0); ey.face(t,(.6,-.2),14); P.root.scale = (pop(t,.12),)*3; P.root.rotation_euler = (0,R(-4+2*s),R(-12)); c.go(t,1.57,(-.05,-3.1,1.55),(-.06,-2.8,1.5),(-.06,-.9,1.42),-4)
    return u
def church():
    reset('#e6dcf0',.6); room('#efe6f4','#c9a071',back=2.8,base='#d9a441',ceil='#d8cbe4'); box((1.3,14,.02),'#d9688c',None,(0,-3,.01)); [(box((.62,.05,1.5),'#ffffff',None,(x,2.74,2.0)),box((.50,.06,.62),a,None,(x,2.73,1.68),emit=.5),box((.50,.06,.62),b,None,(x,2.73,2.36),emit=.5)) for x,a,b in ((-1.3,'#8fd0ff','#f2c230'),(1.3,'#e86ab0','#8ff0b0'))]; cyl(.05,2.4,'#ffffff',None,(-.85,1.0,1.2)); cyl(.05,2.4,'#ffffff',None,(.85,1.0,1.2)); rn = random.Random(3)
    for i in range(13): a = R(180*i/12); ico(.14,rn.choice(['#ff8ac0','#ffffff','#ffc4e2']),None,(.85*math.cos(a),1.0,2.35+.42*math.sin(a)),jit=.12,seed=i)
    area((1.4,-3,3.3),(0,0,1.2),140,1.5); area((-1.5,-1.2,3),(0,.5,1.2),50,1,'#ffe0c0')
def bride(**k): c = Char(skin='#c98d63',shirt='#ffffff',hair='#3a2418',style='bangs',sleeve='long',robe=True,**k); v = box((.56,.04,.95),'#f4f8ff',c.head,(0,.25,-.18),top=.7); cyl(.20,.05,'#ffffff',c.head,(0,0,.27),n=10); return c
def groom(**k): c = you(shirt='#23232b',pants='#23232b',hood=False,**k); box((.17,.02,.44),'#f5f5f5',c.tor,(0,-.137,.38),top=1.3); [box((.08,.03,.07),RED,c.tor,(.045*d,-.155,.55)) for d in (-1,1)]; return c
def priest(**k): c = Char(skin='#8a5a3c',shirt='#1d1d26',hair='#d8d8dd',style='short',sleeve='long',robe=True,**k); box((.12,.02,.07),'#ffffff',c.tor,(0,-.145,.58)); [box((.09,.02,.56),'#ffffff',c.tor,(.13*d,-.15,.26)) for d in (-1,1)]; return c
@shot(26.02, 26.99)
def s21():
    church(); y = groom(loc=(-.34,0,0),rz=10); b = bride(loc=(.34,0,0),rz=-10); cf = confetti(44,3,1.2); c = Cam(40)
    def u(t, T): fall(cf,t+1,3.2,.5); y.idle(t); b.idle(t+1); y.a(1,40,-10,40,inn=-20); y.a(-1,150+10*math.sin(t*14),18,20); b.a(-1,40,-10,40,inn=-20); b.a(1,50,4,80,inn=-20); y.face(t,.9,-16,.05,(0,0),eye=1.1); b.face(t,.5,-12,.05,(0,0)); c.go(t,.97,(.2,-5.0,1.5),(0,-4.5,1.5),(0,0,1.32),-4)
    return u
@shot(26.99, 28.96)
def s22():
    church(); p = priest(loc=(0,.5,0)); y = groom(loc=(-.66,-.75,0),rz=135); b = bride(loc=(.66,-.75,0),rz=-135); bk = empty(None,(0,.02,1.22),(-40,0,0)); [box((.22,.03,.30),'#ffffff',bk,(.11*d,0,0),(0,0,8*d)) for d in (-1,1)]; box((.48,.02,.34),'#8a2a34',bk,(0,.03,0)); c = Cam(44)
    def u(t, T): p.idle(t); both(p,54,-4,46,inn=-10); p.face(t,tk(T,(27.75,28.9)),-6,.02,(-.6*(t>1.0),-.3*(t<.7))); y.idle(t); b.idle(t+1); both(y,8,6,10); both(b,40,0,50,inn=-20); y.face(t,yaw=14); b.face(t,yaw=-14); c.go(t,1.97,(.1,-4.6,1.8),(0,-3.9,1.7),(0,0,1.44),3)
    return u
@shot(28.96, 30.44)
def s23():
    church(); p = priest(loc=(0,.5,0)); box((.5,.4,1.0),WOOD,None,(0,-.15,.5)); P = Pad(None,(0,-.20,1.0),180,1.25,('20%','50%','THE BRIDE'),'TIP YOUR PRIEST'); y = groom(loc=(-.72,-.75,0),rz=140); b = bride(loc=(.72,-.75,0),rz=-140); c = Cam(46)
    def u(t, T): k = snap(t,[(0,0),(.35,1)],.26); P.root.rotation_euler = (0,0,R(180-180*k)); p.idle(t); p.a(-1,54,0,40,inn=-16); p.a(1,54,0,40,inn=-16); p.face(t,0,8*k,.03*k,(-.5*k,0),tilt=5*k); squint(p,1-.25*k); both(y,8,6,10); y.face(t,yaw=14); both(b,40,0,50,inn=-20); b.face(t,yaw=-14); c.go(t,1.48,(.15,-4.2,1.75),(0,-3.2,1.62),(0,0,1.42),lerp(t,3,-4,0,1.4))
    return u
@shot(30.44, 31.66)
def s24():
    street(); y = Char(skin='#e8b48f',shirt='#e8b48f',pants='#e8b48f',hair='#c2562a',style='spiky'); cyl(.36,.72,'#a86f3e',y.hip,(0,0,-.02),n=12,r2=.36); [cyl(.37,.05,'#5a4a40',y.hip,(0,0,z),n=12) for z in (-.28,.24)]; [box((.05,.03,.62),'#5a4a40',y.tor,(.16*d,-.15,.44)) for d in (-1,1)]; q = sign(y.hip,(0,-.40,-.02),.46,.24,PAPER,('BROKE',.11,RED,0)); c = Cam(44)
    def u(t, T): y.idle(t); both(y,34,34,60,inn=-20); y.face(t,0,-26,.03,(0,0),tilt=-5); y.head.rotation_euler.z += .0; c.go(t,1.22,(0,-3.2,1.5),(0,-4.1,1.5),(0,0,1.24),3)
    return u
def staff(**k): c = you(**k); apron(c); h = c.head; cyl(.262,.12,'#1f6a4a',h,(0,0,.24),n=10,r2=.24); box((.34,.20,.03),'#175239',h,(0,-.27,.19)); return c
@shot(31.66, 32.60)
def s25():
    cafe(); bar(); y = staff(loc=(0,.05,0)); q = sign(y.tor,(.12,-.17,.42),.16,.07,PAPER,('NEW GUY',.028,INK,0)); c = Cam(46)
    def u(t, T): y.idle(t); k = snap(t,[(0,0),(.2,1)]); both(y,30,14*k,50,hand=-10); y.face(t,0,-26,.02,(0,0)); c.go(t,.94,(.1,-3.7,1.75),(0,-3.4,1.7),(0,0,1.44),-3)
    return u
@shot(32.60, 33.66)
def s26():
    cafe(); bar(); y = staff(loc=(-.25,.05,0)); K = [cup(None,(.28+.20*i,-.45,1.02+.0),1.0) for i in range(3)]+[cup(None,(.38+.20*i,-.45,1.24),1.0) for i in range(2)]+[cup(None,(.48,-.45,1.46),1.0)]; c = Cam(40)
    def u(t, T): y.idle(t); s = math.sin(t*16); y.a(1,56+6*s,8,40,inn=-12); y.a(-1,46-6*s,8,50,inn=-20); y.face(t,0,-8,0,(.5,-.5),nod=6,yaw=8); K[5].location.z = 1.46+.10*abs(math.sin(t*8)); c.go(t,1.06,(.3,-4.5,1.8),(.1,-4.1,1.75),(.05,0,1.30),3)
    return u
def door():
    cafe(.5,False); sign(None,(0,2.3,2.72),1.3,.30,'#2b2f33',('BROKE BEANS',.14,YEL,0)); box((1.35,.06,2.4),'#ffffff',None,(0,2.33,1.2)); box((1.15,.08,2.2),'#bfe8fb',None,(0,2.31,1.1),emit=.9)
@shot(33.66, 35.10)
def s27():
    door(); h = homie(loc=(0,1.6,0)); h.shades(); P = puff(8,'#ffffff'); c = Cam(44)
    def u(t, T): h.root.location.y = 1.7-1.1*t; h.walk(t,8,26); h.face(t,0,0,.04,(0,0),tilt=5*math.sin(t*4)); poof(P,t,(0,2.0,.25),0,.9,.7); c.go(t,1.44,(0,-3.6,.9),(0,-3.3,1.0),(0,.8,1.22),lerp(t,-6,3,0,1.4))
    return u
@shot(35.10, 36.03)
def s28():
    door(); h = homie(); g = h.shades(); sp = sparkles([(.25,-.5,1.86)]); c = Cam(56)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.25,1)]); both(h,46,10+26*k,100-20*k,hand=-40*k); h.face(t,0,0,.05,(0,0),tilt=-7*k); sp[0].scale = (.6*max(.001,math.sin((t-.4)*6))*(t>.4)+.001,)*3; c.go(t,.93,(0,-3.0,1.6),(0,-2.7,1.6),(0,0,1.54),4)
    return u
@shot(36.03, 37.30)
def s29():
    cafe(); bar(); y = staff(loc=(.28,.1,0),rz=-8); h = homie(loc=(-.58,-1.35,0),rz=150); P = Pad(None,(.05,-.42,1.02),180,1.25); c = Cam(38)
    def u(t, T): k = snap(t,[(0,0),(.45,1)],.24); P.root.rotation_euler = (0,0,R(180-195*k)); y.idle(t); y.a(-1,58,-4,40,inn=-20); y.a(1,20,10,50); y.face(t,.3*k,18*k,.02,(-.5,0),yaw=-10,tilt=5*k); h.idle(t); both(h,10,8,12); h.face(t,yaw=14); c.go(t,1.27,(.4,-5.0,1.95),(.12,-4.3,1.8),(.0,-.3,1.36),-3)
    return u
@shot(37.30, 38.06)
def s30():
    cafe(); h = homie(); g = h.shades(); c = Cam(64)
    def u(t, T): h.idle(t,.5); g.location.z = .045-.10*snap(t,[(0,0),(.1,1)]); h.face(t,0,0,.02,(0,-.9),nod=8,blink=False); c.go(t,.76,(0,-2.9,1.62),(0,-2.7,1.62),(0,0,1.60),-3)
    return u
@shot(38.06, 38.88)
def s31():
    cafe(); h = homie(); g = h.shades(); c = Cam(64)
    def u(t, T): h.idle(t,.5); g.location.z = -.055; h.face(t,0,0,.05,(0,.1),nod=8-10*snap(t,[(0,0),(.1,1)]),blink=False); c.go(t,.82,(0,-2.7,1.62),(0,-2.4,1.62),(0,0,1.61),3)
    return u
@shot(38.88, 40.91)
def s32():
    cafe(); h = homie(loc=(0,0,0)); g = h.shades(); k_ = cup(None,(.20,-.66,1.16),1.3); c = Cam(52)
    def u(t, T): h.idle(t); k = snap(t,[(0,0),(.65,1)]); h.a(1,62,-2,54,inn=-14); h.a(-1,30+40*k,20+10*k,70,hand=-60*k); k_.location = (.18,-.64,1.0+.18*k); g.location.z = -.055+.10*k; h.face(t,tk(T,(39.6,40.9)),0,.04,(0,0),tilt=-6*k+2*math.sin(t*6)); c.go(t,2.03,(.1,-3.2,1.6),(0,-2.6,1.58),(0,0,1.48),-4)
    return u
main()
