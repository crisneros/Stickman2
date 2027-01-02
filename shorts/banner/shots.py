"""YouTube channel banner: python3 shorts/banner/shots.py OUT.png WIDTH SPP (16:9; key content inside the central 1546x423 of 2560x1440)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../../engine')
from studio import *
RED = '#d93a30'; DRD = '#a82820'; INK = '#22262e'; PAPER = '#fbf8ef'; YEL = '#ffe14a'; MET = '#aab3bf'; BC = ['#2f7fd8','#6cbf4b','#e86ab0','#e9773a','#7b3fb5','#8fd0ff','#f4f4f2']
borrow('mom','mom'); borrow('trial','goat'); _goat = goat; borrow('goat','Goat'); borrow('hungry','Shark'); borrow('vending','bag','ring','Eyes','Vend')
def city():
    reset('#8fd0f2',.75); sun((48,14,26),2.9); box((40,14,.1),'#5a6070',None,(0,0,-.05)); box((40,1.6,.16),'#c9ccd2',None,(0,2.4,.08)); rn = random.Random(8); C = ['#e9875a','#7fc7a8','#b77fd6','#f2c65a','#6fa8dc','#e88ab0']
    for i in range(13):
        x = -7.8+1.3*i; h = 3.3+1.3*rn.random(); box((1.25,1,h),C[i%6],None,(x,3.9,h/2)); box((1.33,1.1,.12),'#ffffff',None,(x,3.88,h)); [box((.26,.04,.34),'#dff3fb',None,(x-.3+.6*(k%2),3.38,.9+.62*(k//2))) for k in range(2*int((h-.5)/.62))]
    [box((.9,.12,.02),'#f4f4f2',None,(-7.2+1.8*i,-1.35,.01)) for i in range(9)]
def line(s, size, col, z): e = empty(None,(0,-.30,z)); text(s,size,INK,e,(.022,.035,-.022)); text(s,size,INK,e,(-.012,.035,.012)); text(s,size,col,e); return e
def banner(out, w, spp):
    city(); t = .3
    y = you(loc=(-2.32,-.05,0),rz=10); y.a(1,70,38,62,hand=-40); y.a(-1,70,38,62,hand=-40); y.face(t,1.0,-22,.06,(.5,0),eye=1.15,blink=False); g = Goat((-1.66,.30,.52),12,1.12,'$100'); box((.8,1.3,.52),'#b8864f',None,(-1.66,.45,.26)); [box((.82,1.32,.05),'#8f6238',None,(-1.66,.45,z)) for z in (.04,.48)]; g.look(t,0,tilt=4)
    h = homie(loc=(1.60,-.10,0),rz=-10); s = h.shades(); s.location.z = .045-.02; h.a(1,36,-6,70,inn=-16); h.a(-1,50,24,100,hand=-30); h.face(t,.5,0,.03,(0,0),tilt=5,blink=False); f = empty(None,(1.58,-.52,1.02)); [bill('$100',f,(.07*(i-2),-.012*i,.02*abs(2-i)*-1),(0,13*(i-2),0),.85) for i in range(5)]
    k = Horse(loc=(2.50,.75,-.12),rz=-22); k.face(t,.7,-6,(-.3,0),blink=False,yaw=-6); k.chain()
    m = mom(loc=(-3.02,.15,0),rz=14); m.a(1,46,16,60,hand=-20); m.a(-1,12,40,96,inn=30); m.face(t,0,20,.02,(.6,0),tilt=-4,blink=False)
    v = Vend((-3.86,.45,0),16,eyes=True); v.eyes.face(.5,(.6,0),14,.85); v.talk(.5)
    q = Shark(None,(3.35,.25,1.28),(-52,0,-16),.95); q.face(t,-16,(-.5,0),.6)
    j = judge(loc=(3.98,.3,0),rz=-16); j.a(1,70,16,70); j.a(-1,10,10,20); j.face(t,.2,14,0,(-.5,0),blink=False)
    box((2.52,.08,1.12),YEL,None,(0,-.16,1.55)); box((2.40,.10,1.00),'#3b2466',None,(0,-.18,1.55)); [box((.12,.12,1.0),'#6b4a36',None,(.95*d,-.12,.5)) for d in (-1,1)]; line('NEVER TRUST',.325,'#ffffff',1.76); line('YOUR HOMEBOY',.29,YEL,1.35); [ico(.035,'#fff6c0',None,(1.215*math.cos(0)*d,-.23,1.08+.235*i),emit=2.5) for d in (-1,1) for i in range(5)]
    rn = random.Random(12)
    for i in range(64):
        x = rn.uniform(-4.5,4.5); z = rn.uniform(.2,3.9); yy = rn.uniform(-.9,1.8)
        if z < 2.35 and yy < .9: z = rn.uniform(2.45,3.9)
        bill(rn.choice(('$1','$20','$100')),None,(x,yy,z),(rn.uniform(-60,60),rn.uniform(-70,70),rn.uniform(-60,60)),rn.uniform(.7,1.2))
    [bill('$20',None,(rn.uniform(-4.4,4.4),rn.uniform(-3.2,-.6),.02),(-90,0,rn.uniform(0,360)),.8) for _ in range(40)]
    c = Cam(108); c.at((0,-15.6,2.1),(0,0,1.50),0); setup(w,spp); sc = bpy.context.scene; r = sc.render; r.resolution_x = w; r.resolution_y = w*9//16; r.image_settings.file_format = 'PNG'; r.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)
banner(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
