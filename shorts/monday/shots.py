import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
start(__file__)

def kitchen(night=False):
    reset('#d8cdb8', .5); room('#e3c98f', '#b98a5a', back=3.2, ceil='#ddd')
    for i in range(9):
        for j in range(4): box((.46,.02,.28), '#8fc4bd' if (i+j) % 2 else '#a9d6cf', None, (-2.0+i*.5,3.13,1.12+j*.3))
    box((4.6,.7,.9), '#4f7fa8', None, (-.2,2.8,.45)); box((4.7,.8,.07), '#f2ead9', None, (-.2,2.78,.93))
    for i in range(5): box((.78,.04,.68), '#6396c0', None, (-2.0+i*.9,2.43,.46)); box((.16,.05,.03), '#eee', None, (-2.0+i*.9,2.39,.70))
    for i in (-2,-1,2): box((.84,.4,.75), '#4f7fa8', None, (.05+i*.9,2.95,2.55)); box((.74,.04,.65), '#6396c0', None, (.05+i*.9,2.73,2.55))
    box((1.5,.08,1.0), '#f4efe2', None, (.45,3.1,2.05)); box((1.35,.1,.86), '#a9dcf5', None, (.45,3.08,2.05), emit=.5)
    box((.95,.85,2.1), '#eef1f2', None, (2.25,2.7,1.05)); box((.97,.03,.03), '#9aa', None, (2.25,2.26,1.4)); box((.3,.02,.24), '#fff6b0', None, (2.2,2.25,1.75)); text('RENT?', .07, '#c22', None, (2.2,2.235,1.75))
    area((1.6,-2.8,3.0), (0,.6,1.2), 120, 1.4); area((-1.2,.6,3.0), (0,2.2,1.2), 60, 1.2)
def table():
    box((1.9,.8,.07), '#9c5f38', None, (0,-.62,.80))
    for x in (-.8,.8): box((.1,.1,.8), '#7d4a2a', None, (x,-.62,.4))
def seat(y):
    box((.55,.1,1.0), '#c9503f', None, (0,.33,.75)); box((.55,.5,.08), '#c9503f', None, (0,.1,.52)); sit(y); y.root.location = (0,0,-.27)
def hold(y, p=True):
    y.a(1, 42, -8, 88, inn=-10); y.a(-1, 24, 10, 62)
def bowl(par, loc):
    e = empty(par, loc); cyl(.13,.13,'#e8345a',e,(0,0,.065),n=10,r2=.22); cyl(.19,.02,'#fff6e0',e,(0,0,.12),n=10); rn = random.Random(3)
    for i in range(14): ico(.032, rn.choice(['#f2c230','#e9773a','#7bc86c']), e, (rn.uniform(-.13,.13),rn.uniform(-.13,.13),.14))
    return e

@shot(0, 1.80)
def s01():
    kitchen(); table(); y = you(); seat(y); phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); point((0,-.7,1.2), 5, '#9fd0ff', .1); h = Horse(loc=(1.9,1.5,0), rz=-72); c = Cam(40)
    mug = cyl(.07,.16,'#f4f4f2',None,(-.55,-.6,.92)); text('MONDAY', .05, '#c22', None, (-.55,-.675,.92))
    def u(t, T):
        y.idle(t); hold(y); y.face(t, 0, -18-8*snap(t,[(0,0),(1.05,1)]), .03, (.1,-.6), eye=1+.15*snap(t,[(0,0),(1.05,1)]))
        h.root.location.x = lerp(t,2.9,1.62,.2,1.3); h.walk(t); h.face(t, .5*max(0,math.sin(t*17)), -5, (.3,0), yaw=18)
        c.at((lerp(t,.25,.05,0,1.8), lerp(t,-3.2,-2.7,0,1.8), 1.6), (.04,0,1.34), roll=2)
    return u
def app(title='BROKE BANK', col='#1f8a5b'):
    e = phoneui('#f4f6f4'); box((1.26,.02,.38), col, e, (0,-.065,1.06)); text(title, .125, '#ffffff', e, (0,-.08,1.06)); return e
def thumb(e):
    th = empty(e, (.5,-.34,-1.3)); box((.21,.16,.85), '#e8b48f', th, (0,0,0), (0,-16,0), top=.8); box((.13,.02,.16), '#f6d0b4', th, (-.115,-.085,.31), (0,-16,0)); return th
pop = lambda t, k, d=.14: snap(t, [(0,.001),(k,1)], d)
def popup(e, l1, l2=None, btn=True):
    g = empty(e, (0,-.1,.28)); box((1.08,.04,.98), '#d5dbe2', g); box((1.0,.05,.9), '#ffffff', g, (0,-.005,0)); text('!', .2, '#e2483d', g, (0,-.04,.31)); text(l1, .13, '#22262e', g, (0,-.04,.1)); 
    if l2: text(l2, .13, '#22262e', g, (0,-.04,-.05))
    b = []
    for x, s, cc in ((-.25,'NO','#9aa3ad'),(.25,'YES','#1f8a5b')): q = empty(g, (x,-.04,-.28)); box((.42,.04,.2), cc, q); text(s, .11, '#fff', q, (0,-.03,0)); b.append(q)
    return g, b
@shot(1.80, 3.90)
def s02():
    e = app(); lg = empty(e, (0,-.08,.0)); box((.5,.03,.5), '#1f8a5b', lg); text('$', .42, '#fff', lg, (0,-.03,0)); g, b = popup(e, 'ARE YOU', 'SURE?'); th = thumb(e); c = Cam(40)
    def u(t, T):
        lg.scale = (pop(t,.15) if t<1.35 else .001,)*3; lg.rotation_euler = (0,R(8*math.sin(t*10)),0); g.scale = (pop(t,1.35),)*3
        th.location = (.5,-.34+.1*(abs(t-.3)<.09),-1.3+.25*(abs(t-.3)<.09)); c.at((lerp(t,-.25,.05,0,2), lerp(t,-4.3,-3.5,0,2), .1), (0,0,.05), roll=lerp(t,-5,-2,0,2))
    return u
@shot(3.90, 4.80)
def s03():
    kitchen(); table(); y = you(); seat(y); phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); point((0,-.7,1.2), 7, '#9fd0ff', .1); c = Cam(56, 2)
    dr = [ico((.022,.02,.035), '#7cc8ff', y.head, (.2*s,-.16,.15), emit=.3) for s in (-1,1)]
    def u(t, T):
        y.idle(t, 2.5); hold(y); y.face(t, 0, -22, .02, (.1,-.7), tilt=4*math.sin(t*28)*.5); 
        for o, k in zip(dr,(0,.4)): o.location.z = .15-.3*((t*1.3+k)%1)
        c.at((.1,-2.35+.3*t,1.5), (0,0,1.42), roll=-3)
    return u
@shot(4.80, 6.35)
def s04():
    e = app(); g, b = popup(e, 'ARE YOU', 'SITTING DOWN?'); th = thumb(e); c = Cam(40)
    def u(t, T):
        g.scale = (1+.1*(pop(t,.55,.1)-1 if t>.55 else -1+min(1,t*9)),)*3; c.at((lerp(t,.2,-.05,0,1.5), lerp(t,-4.0,-3.0,0,1.5), .15), (0,0,lerp(t,.05,.2,0,1.5)), roll=3)
    return u
def fly(e):
    f = empty(e); ico((.03,.03,.022), '#222', f); [box((.05,.004,.03), '#cfe6ff', f, (.03*s,0,.025), (0,-25*s,0)) for s in (-1,1)]; return f
@shot(6.35, 7.68)
def s05():
    e = app(); text('BALANCE', .11, '#7a828c', e, (0,-.08,.62)); m = empty(e, (0,-.08,.28)); text('$4.00', .38, '#1f8a5b', m); text('(YIKES)', .1, '#9aa3ad', e, (0,-.08,-.05)); f = fly(e); thumb(e); c = Cam(40)
    def u(t, T):
        k = pop(t,.35); m.scale = (k*(1+.12*max(0,math.sin((t-.35)*14))*(t<.8)),)*3; f.location = (.42*math.sin(t*5),-.16-.05*math.sin(t*9),.3+.22*math.sin(t*7+1)); c.at((lerp(t,-.2,.1,0,1.3), lerp(t,-4.0,-3.1,0,1.3), .2), (0,0,lerp(t,.05,.2,0,1.3)), roll=-4)
    return u
@shot(7.68, 8.45)
def s06():
    kitchen(); y = you(); seat(y); c = Cam(70); point((0,-.9,1.25), 7, '#9fd0ff', .1)
    def u(t, T):
        y.idle(t,.5); hold(y); y.face(t, tk(T,(7.7,8.4)), -26, .05, (0,0), eye=1.28, blink=False); c.at((.05, lerp(t,-2.6,-1.85,0,.35), 1.5), (0,0,1.42), roll=lerp(t,0,6,0,.35))
    return u
def taco(par, loc, rot=(0,0,0), sc=1):
    e = empty(par, loc, rot); e.scale = (sc,)*3; n = 8; 
    for s, yy in ((-1,-.045),(1,.045)):
        v = [(.16*math.cos(math.pi*i/n), 0, .15*math.sin(math.pi*i/n)) for i in range(n+1)]; mesh([(a,yy+s*.0,b) for a,_,b in v]+[(a*.98,yy*.35,b*.02-.05) for a,_,b in v[:1]+v[-1:]], [tuple(range(n+1)),(0,n,n+2,n+1)], '#f0b64a', e)
    for i in range(5): ico(.035, '#6cbf4b' if i%2 else '#d8402f', e, (-.11+.055*i,0,.12+.03*math.sin(i*1.2)), jit=.2, seed=i)
    ico((.12,.035,.09), '#7a4526', e, (0,0,.05)); return e
ROWS = ((9.67,'TACOS','-$38'),(10.39,'TACOS','-$41'),(11.30,'TACOS','-$52'),(12.55,'1 HORSE','-$900'))
def charges(T0):
    e = app('CHARGES', '#c8413a'); rows = []
    for i, (k, n, p) in enumerate(ROWS):
        g = empty(e, (0,-.085,.48-.33*i)); big = i == 3; box((1.16,.03,.3), '#fff0a8' if big else '#e6ebf0', g)
        text(n, .125, '#22262e', g, (-.18 if not big else -.13,-.03,0)); text(p, .11, '#c8413a', g, (.38,-.03,0))
        if not big: taco(g, (-.48,-.06,-.04), (0,0,0), .48)
        rows.append((g,k-T0))
    lb = empty(e,(0,-.08,.75)); text('SATURDAY NIGHT', .105, '#7a828c', lb); rows.append((lb,.25)); thumb(e); return e, rows
@shot(8.45, 11.10)
def s07():
    e, rows = charges(8.45); c = Cam(40)
    def u(t, T):
        for g, k in rows: g.scale = (pop(t,k),)*3
        c.at((lerp(t,.25,-.1,0,2.6), lerp(t,-4.2,-3.4,0,2.6), .1), (0,0,.1), roll=4)
    return u
@shot(11.10, 12.05)
def s08():
    reset('#2a1f4a', .35); room('#5a3a86', '#3b2a5c', back=2.2); rn = random.Random(5); y = you(loc=(0,.7,.0)); c = Cam(36); tc = []
    for i in range(46):
        r = rn.uniform(.1,1.25); a = rn.uniform(0,6.28); tc.append((taco(None,(r*math.cos(a),.1+.6*r*math.sin(a),max(0.05,.95-.75*r)+rn.uniform(0,.08)),(rn.uniform(-30,30),rn.uniform(-30,30),rn.uniform(0,360)),1.3),rn.random()))
    hatb = cyl(.52,.05,'#e9a13a',y.head,(0,0,.17),n=12,r2=.5); cyl(.2,.3,'#e9a13a',y.head,(0,0,.33),n=10,r2=.1); cyl(.205,.06,'#d8402f',y.head,(0,0,.22),n=10)
    t1 = taco(y.hand[1],(0,-.05,-.12),(0,0,20),1.1); t2 = taco(y.hand[-1],(0,-.05,-.12),(0,0,20),1.1); area((-1.5,-2.5,3),(0,.5,1),70,.8,'#ff7ad0'); area((1.8,-2.2,2.6),(0,.5,1),80,.8,'#ffd27a')
    cf = [(box((.05,.01,.08), rn.choice(['#f2c230','#e8345a','#5ac8fa','#7bc86c']), None, emit=.3), rn.uniform(-1.3,1.3), rn.uniform(-.6,1.2), rn.random()) for _ in range(40)]
    def u(t, T):
        y.root.location.z = .28+.1*abs(math.sin(t*11)); y.a(1, 150+12*math.sin(t*22), -26, 12); y.a(-1, 150-12*math.sin(t*22), -26, 12); y.face(t, 1, 0, .04, blink=False, tilt=9*math.sin(t*11))
        for o, x, yy, p in cf: o.location = (x, yy, 3-3*((t*.7+p)%1)); o.rotation_euler = (t*9+p*9, t*7, p*6)
        c.at((.1,-3.6+.4*t,1.5), (0,.5,1.3), roll=-4)
    return u
@shot(12.05, 13.50)
def s09():
    e, rows = charges(8.45); c = Cam(40); g = rows[3][0]
    def u(t, T):
        for i, (q, k) in enumerate(rows): q.scale = (pop(T-8.45,k)*(1.0 if i!=3 else 1+.06*math.sin(max(0,t-.5)*16)*(t<1.1)),)*3
        k = lerp(t,0,1,.45,.75); c.at((-.1*k, -3.6+1.3*k, .1-.45*k), (0,0,.1-.5*k), roll=-3-2*k)
    return u
@shot(13.50, 15.05)
def s10():
    kitchen(); table(); y = you(); seat(y); phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); point((0,-.7,1.2), 5, '#9fd0ff', .1); h = Horse(loc=(.56,1.75,0), rz=4); c = Cam(43, 3.5)
    def u(t, T):
        y.idle(t); hold(y); y.face(t, 0, snap(t,[(0,0),(.5,18)]), .0, (snap(t,[(0,-.7),(.45,.7),(.9,0)]),.3), eye=.95, tilt=snap(t,[(0,0),(.4,9)]))
        h.face(t, .6*max(0,math.sin(t*17)), 0, (-.2,-.4), neck=snap(t,[(0,34),(.55,2)],.3)); c.at((.08,-2.7+.15*t,1.52), (.1,0,1.4), roll=2)
    return u
@shot(15.05, 15.92)
def s11():
    kitchen(); table(); y = you(loc=(0,0,0)); seat(y); phone(y.hand[1], (.02,-.05,-.08), (70,0,0)); c = Cam(50, 3)
    def u(t, T):
        y.idle(t); hold(y); k = snap(t,[(0,0),(.25,70),(.55,128)],.2); y.tor.rotation_euler = (0,0,R(k*.45)); y.face(t, 0, -14, .03, (.7,0), yaw=k*.55, blink=False); c.at((.5,-2.5,1.6), (0,0,1.4), roll=-3)
    return u
def counterbowl(): box((1.0,.6,.95), '#9c5f38', None, (0,-.15,.475)); box((1.1,.7,.07), '#7d4a2a', None, (0,-.15,.97)); b = bowl(None,(0,-.15,1.0)); return b
def cerealbox(loc): e = empty(None, loc, (0,0,-14)); box((.34,.13,.5), '#e9773a', e, (0,0,.25)); text('OATS', .11, '#fff', e, (0,-.075,.36)); text('(YOURS)', .055, '#fff', e, (0,-.075,.1)); ico((.08,.03,.08), '#f2c230', e, (0,-.07,.22))
def eat(h, t): h.face(t, .9*max(0,math.sin(t*19)), 0, (0,0), neck=24, nod=10)
@shot(15.92, 17.35)
def s12():
    kitchen(); h = Horse(loc=(0,1.25,0), rz=0); counterbowl(); cerealbox((.38,-.2,1.0)); c = Cam(34)
    def u(t, T):
        k = snap(t,[(0,1),(.95,0)],.2); h.face(t, .8*max(0,math.sin(t*19)) if t<1 else 0, 0, (0,-.3*k), neck=8+22*k, nod=8*k); c.at((.3, lerp(t,-3.5,-2.6,0,1.4), 1.65), (.03,.5,1.42), roll=-2)
    return u
@shot(17.35, 19.0)
def s13():
    kitchen(); h = Horse(loc=(0,1.25,0), rz=-5); counterbowl(); cerealbox((.44,-.0,1.0)); c = Cam(40, 4); rn = random.Random(2)
    bt = [(ico(.03, rn.choice(['#f2c230','#e9773a','#7bc86c'])), rn.uniform(-1,1), rn.uniform(.6,1.6), rn.random()) for _ in range(26)]
    def u(t, T):
        h.face(t, .9*max(0,math.sin(t*21)), snap(t,[(0,0),(.9,-8)]), (snap(t,[(0,-.3),(.7,.1)]),0), neck=16, nod=6+3*math.sin(t*21), tilt=5*math.sin(t*10)); bpy.context.view_layer.update(); m = h.head.matrix_world @ Vector((0,-.55,-.2))
        for o, vx, vz, p in bt: q = (t*1.5+p)%1; o.location = (m.x+vx*q*.7, m.y-.5*q, m.z+vz*q*.6-1.6*q*q); o.rotation_euler = (q*9,q*7,0)
        c.at((.25,-2.5+.3*t,1.75), (-.02,.35,1.54), roll=4)
    return u
@shot(19.0, 20.0)
def s14():
    kitchen(); h = Horse(loc=(-.75,1.9,0), rz=-20); y = you(loc=(.15,0,0)); p = phone(y.hand[1], (0,-.02,-.08), (0,0,0)); c = Cam(40, 4)
    def u(t, T):
        y.idle(t,2); y.a(1, 78, 44, 122, inn=16); y.a(-1, snap(t,[(0,20),(.3,45)]), 16, 90); y.face(t, .0, 20, -.01, (-.3,0), tilt=-6); h.face(t, .8*max(0,math.sin(t*17)), 0, (.3,0), yaw=8); c.at((-.1,-3.3+.3*t,1.55), (0,0,1.38), roll=-3)
    return u

# ---------------- bank
def teller(**k):
    a = dict(skin='#c98d63', shirt='#1f8a5b', pants='#26332c', hair='#2b1b14', style='bangs', sleeve='long'); a.update(k); c = Char(**a)
    for d in (-1,1):
        box((.06,.03,.13), '#f5f5f5', c.tor, (.06*d,-.145,.53), (0,24*d,0))
        for i in range(3): box((.012,.02,.05), '#15151b', c.eye[d], (-.04+.04*i,-.01,.085), (0,(i-1)*18,0))
        ico(.028, '#f3b62b', c.head, (.24*d,-.01,-.1), **GOLD)
    box((.15,.02,.07), '#ffffff', c.tor, (.13,-.145,.36)); text('KAREN', .035, '#222', c.tor, (.13,-.16,.36)); return c
def bank(counter=True):
    reset('#cfd8d4', .55); box((12,.2,5), '#dfe8de', None, (0,4.0,2.5)); box((12,16,.1), '#c9c2b2', None, (0,-2,-.05)); box((12,.24,.25), '#1f8a5b', None, (0,3.95,.12)); box((12,.22,.18), '#1f8a5b', None, (0,3.93,3.3))
    for i in range(-4,5):
        for j in range(-6,5):
            if (i+j)%2: box((.9,.9,.01), '#aab5ab', None, (i*.9,j*.9,.003))
    text('BROKE BANK', .5, '#1f8a5b', None, (0,3.85,2.75)); text('YOUR PROBLEM IS OUR FEE', .13, '#5f7468', None, (0,3.85,2.35))
    for s in (-1,1): cyl(.24,4.5,'#f4f4ee',None,(2.0*s,3.3,2.2),n=8); box((.2,16,5),'#d3ddd2',None,(3.6*s,-2,2.5))
    if counter:
        box((3.3,.7,1.05), '#8a5634', None, (0,1.6,.52)); box((3.5,.85,.08), '#e9e2d2', None, (0,1.6,1.09))
        for x in (-1.1,0,1.1): box((.9,.04,.75), '#6e4227', None, (x,1.24,.52))
    area((1.5,-2.5,4.2), (0,1.5,1.3), 230, 1.6); area((-1.2,-1.5,3.2), (0,2.2,1.5), 60, 1)
def monitor(loc, rz=0): e = empty(None, loc, (0,0,rz)); box((.56,.06,.4), '#26262e', e, (0,0,.34)); box((.08,.06,.18), '#26262e', e, (0,.03,.1)); box((.3,.2,.03), '#26262e', e, (0,0,.015)); return e
@shot(20.0, 21.30)
def s15():
    bank(); k = teller(loc=(0,2.3,.12)); monitor((.62,1.55,1.13), 155); c = Cam(46, 3.5); hs = box((.04,.10,.12), '#26262e', k.head, (-.27,0,0)); box((.02,.24,.02), '#26262e', k.head, (-.24,-.13,-.1), (0,0,16))
    def u(t, T):
        k.idle(t,.6); k.a(1,50,4,40); k.a(-1,48+5*math.sin(t*24),4,44); k.face(t, .0, snap(t,[(0,0),(.55,-16)]), snap(t,[(0,0),(.55,.04)]), (snap(t,[(0,.9),(.95,.3)]),-.3), yaw=14, eye=snap(t,[(0,1),(.55,1.2)])); c.at((-.3,-1.0+.35*t,1.8), (.1,2.3,1.6), roll=3)
    return u
def laugh(q, t, p=0, am=1):
    s = math.sin(t*19+p); q.tor.rotation_euler = (R(-10+9*s*am),R(4*math.sin(t*7+p)),0); q.face(t, .75+.25*s, -18, .04, blink=False, eye=1, nod=-12+8*s); [setattr(q.eye[d],'scale',(1,1,.28)) for d in (-1,1)]
@shot(21.30, 22.35)
def s16():
    bank(); k = teller(loc=(0,2.3,.12)); c = Cam(56, 3); ts = [(ico((.03,.025,.045),'#7cc8ff',None,emit=.3),s,i/3) for s in (-1,1) for i in range(3)]
    def u(t, T):
        laugh(k,t); k.a(1,70+15*math.sin(t*19),0,95,inn=-20); k.a(-1,30,6,120,inn=-20); bpy.context.view_layer.update()
        for o, s, p in ts: q = (t*1.6+p)%1; o.location = k.head.matrix_world @ Vector((s*(.14+.3*q),-.22,.05+.25*q-.8*q*q))
        c.at((.1,-.5+.3*t,1.75), (0,2.3,1.68), roll=-5)
    return u
@shot(22.35, 23.55)
def s17():
    bank(False); box((3,1.6,.2), '#e9e2d2', None, (0,0,.9)); b = empty(None,(0,-.1,1.0)); box((1.05,.8,.16), '#26262e', b, (0,0,.06), top=.9); bt = cyl(.24,.14,'#e2483d',b,(0,-.05,.19),n=12); text('SPEAKER', .13, '#ffffff', b, (0,-.33,.15), (20,0,0)); led = ico(.045,'#7bff8a',b,(.38,.2,.16),emit=2)
    hn = empty(None,(0,-.1,2)); box((.2,.2,.9), '#1f8a5b', hn, (0,.16,.75), (-14,0,0)); box((.17,.13,.24), '#c98d63', hn, (0,.02,.2)); box((.055,.06,.22), '#c98d63', hn, (0,-.02,.0)); c = Cam(44); area((-1,-2,2.6),(0,0,1),8,.8)
    def u(t, T):
        k = snap(t,[(0,0),(.52,1),(.8,.45)],.1); hn.location = (.02,-.13,2.0-.68*k); bt.location.z = .19-.06*(k>.9); led.scale = (1.6 if t>.55 and t%.2<.12 else .6,)*3; c.at((.25,-2.4+.25*t,2.3), (0,0,1.4), roll=-4)
    return u
@shot(23.55, 25.25)
def s18():
    bank(); rn = random.Random(4); P = []
    for i, (x, y, z, r) in enumerate(((0,2.3,.12,0),(-1.05,2.3,.12,0),(1.05,2.3,.12,0),(-.95,.3,0,30),(.95,.25,0,-30),(-1.5,-.6,0,60),(1.45,-.7,0,-60))):
        P.append((teller(loc=(x,y,z),rz=r) if i==0 else Char(shirt=['','#1f8a5b','#1f8a5b','#e9b84a','#4a6ea8','#d85a8a','#3b4257'][i], sleeve='long', skin=rn.choice(['#e8b48f','#8a5a3c','#f0c8a8','#c98d63']), hair=rn.choice(['#2b1b14','#8b8b92','#d9a441','#6e3a1e']), style=rn.choice(['short','afro','bald','bangs']), loc=(x,y,z), rz=r), i*1.3))
    c = Cam(32)
    def u(t, T):
        for i, (q, p) in enumerate(P):
            laugh(q,t,p); d = 1 if i%2 else -1; q.a(d, snap(t,[(0,70),(.5,88)]),0,8); q.a(-d,35,-10,110,inn=-25); q.root.location.z = q.base.z+.05*abs(math.sin(t*9.5+p))
        c.at((lerp(t,-.4,.3,0,1.7),-5.2+.5*t,1.9), (0,1.2,1.25), roll=3*math.sin(t*3))
    return u
@shot(25.25, 28.42)
def s19():
    e = app('NEW FEE!', '#c8413a'); a = empty(e,(0,-.09,.45)); text('-$35', .42, '#c8413a', a); text('REASON:', .11, '#7a828c', e, (0,-.08,.02)); b = empty(e,(0,-.10,-.28),(0,-7,0)); box((1.14,.03,.34),'#c8413a',b); box((1.08,.035,.28),'#ffffff',b); text('BEING BROKE', .135, '#c8413a', b, (0,-.035,0)); c = Cam(40); thumb(e)
    def u(t, T):
        k = snap(t,[(0,3.2),(.82,1)],.1); a.scale = (k if t>.78 else .001,)*3; k = snap(t,[(0,3),(2.28,1)],.1); b.scale = (k if t>2.2 else .001,)*3
        sh = .05*math.sin(t*95)*(max(0,1-(t-.86)*6)*(t>.86)+max(0,1-(t-2.34)*6)*(t>2.34)); z = lerp(t,.1,-.05,1.9,2.4); c.at((-.1+sh, lerp(t,-4.0,-3.1,0,3), .1), (0,0,z+sh), roll=lerp(t,-4,4,0,3))
    return u
@shot(28.42, 29.90)
def s20():
    e = app(); text('BALANCE', .11, '#7a828c', e, (0,-.08,.62)); m = empty(e,(0,-.08,.28)); tx = text('$4.00', .32, '#1f8a5b', m); red = text('-$31.00', .32, '#e2483d', m); text('(IMPRESSIVE)', .1, '#9aa3ad', e, (0,-.08,-.05)); thumb(e); c = Cam(40); bg = box((1.26,.01,2.1),'#ffd0cc',e,(0,-.068,-.19))
    def u(t, T):
        v = 4-35*max(0,min(1,(t-.25)/.5)); neg = v < 0; s = ('-' if neg else '')+'$%.2f' % abs(v); tx.data.body = s; red.data.body = s; tx.scale = (.001 if neg else 1,)*3; red.scale = (1 if neg else .001,)*3; bg.scale = (1,1,1) if neg else (.001,)*3
        m.scale = (1+.14*max(0,math.sin((t-.75)*14))*(.75<t<1.2),)*3; sh = .03*math.sin(t*90)*(.25<t<.85); c.at((.1+sh, lerp(t,-3.9,-3.0,0,1.4), .2), (sh,0,.2), roll=4)
    return u
@shot(29.90, 30.66)
def s21():
    kitchen(); y = you(skin='#e87a5c'); seat(y); c = Cam(60); pf = [(ico(.07,'#ffffff',None,jit=.1,seed=i),s,i/4) for s in (-1,1) for i in range(4)]
    def u(t, T):
        y.tor.rotation_euler = (R(8),R(2*math.sin(t*50)),0); y.a(1,60,20,110); y.a(-1,60,20,110); y.face(t,.9,30,-.01,(0,0),eye=1.1,blink=False,tilt=2*math.sin(t*60)); bpy.context.view_layer.update()
        for o, s, p in pf: q = (t*2.2+p)%1; o.location = y.head.matrix_world @ Vector((s*(.28+.5*q),0,.02+.25*q)); o.scale = (1.5*math.sin(math.pi*q)+.01,)*3
        c.at((0,-2.3+.5*t,1.5), (0,0,1.4), roll=-5+2*math.sin(t*40))
    return u
def mount(y, h):
    y.root.parent = h.bod; y.root.location = (0,.10,-.58); y.root.rotation_euler = (0,0,0)
    for d in (-1,1): y.l(d, 48, 62, 24); y.a(d, 52, -4, 26)
@shot(30.66, 32.30)
def s22():
    reset('#a9dcf5', .75); sun((48,10,35), 3); g = empty(); box((60,5,.1),'#5b5f68',None,(0,0,-.06)); box((60,3,.16),'#c9c2b2',None,(0,3.6,-.03)); rn = random.Random(6)
    for i in range(16): box((1.0,.14,.01),'#f2e6b0',g,(-16+i*2.6,-1.3,.0))
    for i in range(15):
        w = rn.uniform(2.2,3); hh = rn.uniform(3,5.5); x = -16+i*3.0; box((w,1,hh), rn.choice(['#e0907a','#8fb8c9','#e9c98a','#b9a0cc','#9cc9a0']), g, (x,5.6,hh/2))
        for a in (-.6,.6):
            for z in (1.2,2.5): box((.6,.06,.8),'#dff2fb',g,(x+a,5.08,z+.4))
        if i%2: cyl(.07,.7,'#6e4a30',g,(x+1.4,3.2,.35)); ico(.42,'#5aa552',g,(x+1.4,3.2,.9),sub=2,jit=.1)
    h = Horse(loc=(0,.2,0), rz=-90); y = you(); mount(y,h); tie = box((.10,.03,.34),'#e2483d',y.tor,(0,-.16,.32)); c = Cam(34); dst = [(ico(.1,'#d9d2c4',None,jit=.15,seed=i),rn.random(),rn.uniform(-.3,.3)) for i in range(12)]
    def u(t, T):
        g.location.x = 9*t; h.gallop(t); h.face(t,.5+.4*math.sin(t*15),14,(0,0),neck=12); y.hip.location.z = .86+.05*math.sin(t*15+2); y.tor.rotation_euler = (R(14),0,0); y.a(1,52,-4,26); y.a(-1,snap(t,[(0,60),(.35,150)]),-12,12); y.face(t,.85,24,-.01,blink=False)
        for o, p, yy in dst: q = (t*2.4+p)%1; o.location = (.9+2.0*q,.2+yy,.1+.5*q); o.scale = (1.3*math.sin(math.pi*q)+.01,)*3
        c.at((-.9,-4.7,1.3), (-.15,.2,1.4), roll=3)
    return u
@shot(32.30, 33.55)
def s23():
    reset('#cfd8d4', .45); w = '#dfe8de'
    box((12,16,.1),'#c9c2b2',None,(0,-2,-.05)); [box((4,.25,5),w,None,(2.95*s,2,2.5)) for s in (-1,1)]; box((1.9,.25,2.2),w,None,(0,2,3.9)); box((20,.1,9),'#bfe6fa',None,(0,9,4),emit=1.1); box((14,8,.1),'#d8d2c4',None,(0,6,-.06)); text('EXIT (BROKE)',.16,'#1f8a5b',None,(0,1.84,3.0))
    dl = empty(None,(-.95,2,0)); dr = empty(None,(.95,2,0)); [box((.93,.1,2.75),'#8a5634',d,(s*.47,0,1.38)) for d, s in ((dl,1),(dr,-1))]; [box((.6,.12,.9),'#a8714a',d,(s*.47,0,z)) for d, s in ((dl,1),(dr,-1)) for z in (.7,1.95)]
    y = you(loc=(0,2.3,0)); h = Horse(loc=(.75,3.9,0),rz=10); c = Cam(32); rn = random.Random(1); area((0,-2,3.4),(0,2,1),90,1.5); sun((-52,0,0),2.2)
    db = [(box((rn.uniform(.05,.3),.05,rn.uniform(.05,.2)),'#8a5634'),rn.uniform(-1.6,1.6),rn.uniform(-4,-1.5),rn.uniform(.5,3.4)) for _ in range(26)]
    def u(t, T):
        q = t-.42; k = snap(t,[(0,0),(.42,1)],.09); dl.rotation_euler = (0,R(-4*k),R(-112*k)); dr.rotation_euler = (0,R(5*k),R(104*k)); kk = snap(t,[(0,.2),(.34,1),(.85,0)],.12)
        y.l(-1,92*kk,10*(1-kk)); y.l(1,-8*kk,6); y.tor.rotation_euler = (R(-12*kk),0,0); y.a(1,-20,40,40); y.a(-1,30,40,60); y.face(t,.7*(t>.42),28,-.01,blink=False); h.face(t,0,14,(0,0))
        for o, vx, vy, vz in db: a = max(0,q); o.location = (vx*a*1.3,1.8+vy*a,max(.03,1.3+vz*a-5*a*a)) if q>0 else (0,0,-5); o.rotation_euler = (a*9,a*vx*8,a*5)
        sh = .05*math.sin(t*90)*max(0,1-q*4) if q>0 else 0; c.at((.35+sh,-3.0+lerp(t,0,.6,.4,1.2),1.15+sh), (.1,2.2,1.35), roll=-4)
    return u
@shot(33.55, 35.05)
def s24():
    reset('#cfd8d4', .55); box((12,.25,6),'#dfe8de',None,(0,2.6,2.5)); box((1.9,.3,2.8),'#bfe6fa',None,(0,2.5,1.4),emit=.9); area((1.2,-3,3),(0,0,1.5),110,1.2); y = you(loc=(-.28,0,0)); y.finger(1); h = Horse(loc=(.60,.75,0),rz=-4); c = Cam(38, 4)
    def u(t, T):
        y.idle(t,2.5); k = snap(t,[(0,0),(.4,1),(.75,.8),(.95,1.05)]); y.a(1,86*k,-6,8); y.a(-1,30,24,85); y.face(t,tk(T,(33.9,35.1)),28,-.01,blink=False,eye=1.06); h.face(t,snap(t,[(0,0),(.95,.7),(1.3,0)]),16,(-.1,0)); c.at((-.05,-2.9+.3*t,1.5), (.14,0,1.5), roll=4)
    return u
@shot(35.05, 37.15)
def s25():
    bank(); k = teller(loc=(0,2.3,.12)); c = Cam(48, 3); box((.5,.05,.16),'#26332c',None,(-.55,1.25,1.21)); text('NO REFUNDS',.055,'#fff',None,(-.55,1.21,1.21))
    def u(t, T):
        k.idle(t,.3); k.a(1,46,-6,64,inn=-22); k.a(-1,46,-6,64,inn=-22); k.face(t,tk(T,(35.9,37.2)),snap(t,[(0,8),(1.0,-4)]),snap(t,[(0,0),(1.4,.035)]),(0,0),eye=snap(t,[(0,1),(.5,.9)]),tilt=snap(t,[(0,0),(1.4,8)])); [setattr(k.eye[d],'scale',(1,1,k.eye[d].scale.z*.62)) for d in (-1,1)]; c.at((.05,-.9+.25*t,1.75), (0,2.3,1.6), roll=-2)
    return u
@shot(37.15, 38.92)
def s26():
    bank(); k = teller(loc=(0,2.3,.12)); h = Horse(loc=(.35,-2.6,0),rz=180); y = you(loc=(-.95,-.3,0),rz=180); c = Cam(34)
    def u(t, T):
        h.root.location.y = lerp(t,-3.0,-.05,0,1.6); h.walk(t,11); h.face(t,0,0,neck=-4); h.tail.rotation_euler = (R(10),R(28*math.sin(t*6)),0); g = snap(t,[(0,0),(.55,1)]); y.a(1,10,8,16); y.a(-1,10,8,16); y.tor.rotation_euler = (0,0,0); y.face(t,.3*g,-18,.03,(-.6,0),yaw=-15-45*g,eye=1.1); k.face(t,0,0,.02); k.a(1,40,0,50); k.a(-1,40,0,50); c.at((-.15,-5.4+.5*t,1.95), (0,1,1.2), roll=2)
    return u
@shot(38.92, 39.98)
def s27():
    bank(); k = teller(loc=(-.35,2.3,.12)); h = Horse(loc=(.44,-.1,0),rz=172); cd = empty(None,(.05,1.38,1.22),(0,-12,0)); box((.34,.02,.21),'#f3b62b',cd,**GOLD); text('MR. HORSE',.045,'#5a3600',cd,(0,-.02,.05)); text('VIP',.07,'#5a3600',cd,(0,-.02,-.04)); sp = sparkles([(.25,1.3,1.42),(-.14,1.3,1.16)]); [setattr(s,'scale',(.5,)*3) for s in sp]; c = Cam(44, 5)
    def u(t, T):
        k.tor.rotation_euler = (R(snap(t,[(0,0),(.35,14)],.2)),0,0); k.a(1,70,-10,100,inn=-26); k.a(-1,70,-10,100,inn=-26); k.face(t,snap(t,[(0,0),(.3,.55)]),-16,.05,(.35,-.3),eye=1.2,blink=False); h.face(t,.3*max(0,math.sin(t*12)),0,yaw=14); cd.scale = (pop(t,.18),)*3
        for i, e in enumerate(sp): e.scale = (max(.001,.6*math.sin(t*9-i*1.6)),)*3
        c.at((-.42,-1.9+.3*t,1.85), (.08,2.0,1.5), roll=-3)
    return u
@shot(39.98, 41.55)
def s28():
    reset('#1b3a2c', .7); box((8,.1,8),'#215c43',None,(0,1,0)); e = empty(); box((1.72,.12,1.9),'#26262e',e); box((1.6,.02,1.78),'#f4fbf6',e,(0,-.065,0),emit=.25); box((1.6,.03,.3),'#f3b62b',e,(0,-.07,.74),**GOLD); text('VIP ACCOUNT',.13,'#5a3600',e,(0,-.09,.74)); area((1,-3,2),(0,0,0),70,2)
    pc = empty(e,(0,-.1,.28)); box((.5,.03,.5),'#bfe3cf',pc); pc.scale = (1,1,1)
    hh = Horse(); hh.root.parent = e; hh.root.scale = (.42,.1,.42); hh.root.location = (0,-.14,-.5); [setattr(o,'hide_render',True) for o in hh.root.children_recursive if o not in hh.head.children_recursive]
    text('MR. HORSE',.12,'#22262e',e,(0,-.09,-.08)); m = empty(e,(0,-.09,-.42)); tx = text('$0',.235,'#1f8a5b',m); sp = sparkles([(-.62,-.2,-.25),(.62,-.2,-.55),(.5,-.2,.35)]); c = Cam(42)
    def u(t, T):
        v = int(2000000*lerp(t,0,1,.1,.75)); tx.data.body = '$'+format(v,','); m.scale = (1+.1*max(0,math.sin((t-.75)*13))*(.75<t<1.25),)*3
        for i, s in enumerate(sp): s.scale = (max(.001,math.sin(t*8-i*1.5))*.8,)*3
        c.at((lerp(t,-.35,.1,0,1.5), lerp(t,-3.9,-3.4,0,1.5), -.2), (0,0,-.38), roll=-4)
    return u
@shot(41.55, 43.46)
def s29():
    bank(); y = you(loc=(-.50,-.7,0), rz=16); h = Horse(loc=(.50,-.05,0), rz=-10); h.chain(); c = Cam(40, 5)
    def u(t, T):
        y.idle(t,2); y.a(1,snap(t,[(0,20),(.3,82)]),22,snap(t,[(0,10),(.3,16)])); y.a(-1,snap(t,[(0,10),(.9,58)]),10,snap(t,[(0,20),(.9,60)]),hand=-40); y.face(t,tk(T,(42.1,43.5)),-20,.04,(.7,0),yaw=snap(t,[(0,0),(.3,24)]),tilt=-7); h.face(t,0,snap(t,[(0,0),(1.2,10)]),(snap(t,[(0,0),(.7,-.9)]),0),yaw=-6); c.at((.0,-3.9+.3*t,1.6), (.02,-.6,1.38), roll=3)
    return u
@shot(43.46, 45.55)
def s30():
    bank(); h = Horse(loc=(0,.6,0), rz=0); h.chain(); c = Cam(50, 4)
    def u(t, T):
        h.face(t,0,snap(t,[(0,0),(.9,9)]),(snap(t,[(0,-.9),(.75,0)]),0),yaw=snap(t,[(0,-34),(.7,0)],.3),blink=t>1.5); c.at((.0,lerp(t,-3.0,-1.75,.3,2.0),1.98), (0,-.2,lerp(t,1.72,1.84,.3,2.0)), roll=0)
    return u
@shot(45.55, 47.50)
def s31():
    bank(); h = Horse(loc=(0,.6,0), rz=0); h.chain(); g = h.shades(); c = Cam(44, 4)
    def u(t, T):
        k = snap(t,[(0,1),(.06,0)],.16); g.location = (0,-.27,.10+.5*k); h.face(t,1.15*tk(T,(45.6,47.0)),0,blink=False,tilt=snap(t,[(0,0),(.45,-7),(.9,6)]),nod=-3); c.at((lerp(t,.2,-.05,0,1.9),-2.35+.25*t,1.72), (0,-.1,1.55), roll=-3)
    return u
main()
