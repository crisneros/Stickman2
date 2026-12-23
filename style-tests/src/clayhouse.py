"""Number nine, Plum Street, built like a tabletop set: painted boards, clay props, everything a little crooked."""
from claykit import *
from claywren import Y0
WALL=1.8
def inst(src,loc,rotz=(0,0,0),s=1,par=None): o=bpy.data.objects.new(src.name,src.data); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rotz; o.scale=(s,)*3 if np.isscalar(s) else s; o.parent=par; return o
def leaf(L,W,bend=.3,n=12):
    v=[];f=[]
    for i in range(n): u=i/(n-1); w=W*math.sin(PI*min(1,u*.96+.04))**.8; z=L*u; y=-bend*u*u*L; v+=[(-w,y+.02,z),(0,y-.03,z),(w,y+.02,z)]
    m=len(v); v+=[(a,b+.03,c) for a,b,c in v]; f=grid_faces(n,3)+[x[::-1] for x in grid_faces(n,3,False,m)]
    for i in range(n-1): f+=[(i*3,(i+1)*3,m+(i+1)*3,m+i*3),(i*3+2,m+i*3+2,m+(i+1)*3+2,(i+1)*3+2)]
    return np.array(v),f
class House:
    def __init__(s,font):
        rs=random.Random(7); add=lambda n,m,mt,p=None,loc=None,l=.008,fr=1.5: ob(n,m,mt,p,loc,lumps=l,fr=fr)
        wp=clay('wall','#E9CF9F',.75,bump=.30,scale=.32,var=.07,spec=.2); wp2=clay('wall2','#DDBB86',.75,bump=.30,scale=.32,var=.07,spec=.2); teal=clay('teal','#3B7F80',.55,bump=.30,scale=.4,var=.10); teal2=clay('teal2','#2F696C',.55,bump=.3); wd=clay('wood','#A5622F',.5,bump=.42,var=.14); wd2=clay('wood2','#7E4522',.5,bump=.42,var=.14); wd3=clay('woodl','#C98A4B',.5,bump=.4,var=.12)
        gold=clay('gold','#E0A93A',.30,metal=.62,bump=.3,var=.08); silver=clay('silver','#D5DAE3',.22,metal=.85,bump=.22,var=.05); cream=clay('creamp','#F1E6CC',.5,bump=.35,var=.06); dark=clay('dark','#2A2019',.5); red=clay('red','#C0443A',.6,bump=.45); coral=clay('coral','#E0745E',.55,bump=.35); yel=clay('yellow','#F0B92F',.45); green=clay('green','#4F8F4B',.55,bump=.4)
        # wall: striped paper with pressed-on flowers, panelling below, crooked floor boards
        for i in range(-6,42): x=i*.62; o=add(f'wp{i}',rbox((.635,.12,6.6),.012,(0,0,0),3,2),wp if i%2 else wp2,None,(x,WALL+.06-(.012 if i%2 else 0),4.1),l=.004,fr=.8)
        pet=[(.052*(1+.55*abs(math.cos(2.5*a)))*math.cos(a),.052*(1+.55*abs(math.cos(2.5*a)))*math.sin(a)) for a in np.linspace(0,2*PI,60,endpoint=False)]; fl=flat('flower',[[(x*1.35,z*1.35) for x,z in pet]],.012,.014,2); f0=ob('flower',fl,coral,None,(-9,WALL-.02,1),lumps=.003,fr=6); f1=ob('flc',sphere((.032,.018,.032),(0,-.03,0),14,10),yel,None,(-9,WALL-.02,1),lumps=0); lf=flat('fll',[[(0,0),(.03,.035),(.085,.045),(.055,.01)]],.006,.008,2); f2=ob('fll',lf,green,None,(-9,WALL-.01,1),lumps=0)
        for i in range(-3,22):
            for j in range(5):
                x=i*1.24+(j%2)*.62+rs.uniform(-.02,.02); z=1.66+j*.86+rs.uniform(-.02,.02); r=rs.uniform(-.5,.5)
                if j==0 and 13.8<x<19.3: continue   # behind the kitchen tiles: would show through the joints
                inst(f0,(x,WALL-.022,z),(0,r,0)); inst(f1,(x,WALL-.022,z)); inst(f2,(x+.05,WALL-.016,z-.09),(0,r+.3,0)); inst(f2,(x-.05,WALL-.016,z-.09),(0,r+2.4,0))
        for i in range(-6,48): add(f'wb{i}',rbox((.50,.09,1.06),.026,(0,0,0),5,3),teal,None,(i*.51,WALL-.03+rs.uniform(-.006,.006),.60),l=.007,fr=.9)
        add('rail',rbox((27,.16,.11),.045,(9,WALL-.07,1.155),60,3),teal2,l=.007,fr=.7); add('skirt',rbox((27,.13,.17),.035,(9,WALL-.07,.085),60,3),teal2,l=.007,fr=.7)
        for j in range(9):
            y=1.55-j*.78; x=-4-rs.uniform(0,2.5)
            while x<23: L=rs.uniform(2.8,4.6); add(f'fb{j}{x:.0f}',rbox((L-.03,.755,.16),.022,(0,0,0),14,3),(wd,wd2,wd)[rs.randrange(3)] if j%2 else (wd2,wd)[rs.randrange(2)],None,(x+L/2,y,-.08+rs.uniform(-.006,.006)),l=.006,fr=.7); x+=L
        vd=clay('void','#0B0708',.9,bump=0,var=0,spec=0); add('under',rbox((34,9,.1),.01,(8,-1.5,-.24),2,2),vd,l=0); add('behind',rbox((30,.02,1.2),.005,(9,WALL+.0,.6),2,2),vd,l=0)
        # sideboard with the silver
        def cab(x0,x1,h,y0,y1,body,door,top,n,knob,th=.10):
            w=x1-x0; cx=(x0+x1)/2; add(f'cb{x0}',rbox((w,y1-y0,h-th-.1),.035,(cx,(y0+y1)/2,(h-th)/2+.05),16,3),body,l=.008); add(f'ct{x0}',rbox((w+.16,y1-y0+.12,th),.04,(cx,(y0+y1)/2-.03,h-th/2),24,3),top,l=.008); dw=(w-.10)/n
            for k in range(n):
                dx=x0+.05+dw*(k+.5); add(f'cd{x0}{k}',rbox((dw-.06,.06,h-th-.28),.026,(dx,y0-.015,(h-th)/2+.05),8,3),door,l=.006); add(f'cp{x0}{k}',rbox((dw-.24,.05,h-th-.50),.024,(dx,y0-.05,(h-th)/2+.05),8,3),body,l=.006); add(f'ck{x0}{k}',sphere(.045,(dx+(dw/2-.09)*(1 if k%2==0 else -1),y0-.10,(h-th)/2+.10),16,12),knob,l=.003)
            for a in (x0+.12,x1-.12): add(f'cf{x0}{a}',lathe([(.02,0),(.06,0),(.075,.06),(.05,.12),(.02,.12)],18,c=(a,y0+.12,0)),top,l=0)
        cab(2.55,5.15,1.36,.92,1.66,wd2,wd,wd3,3,gold); top=1.36
        can=[(.02,0),(.20,0),(.205,.03),(.13,.06),(.045,.10),(.035,.20),(.065,.26),(.035,.32),(.03,.52),(.055,.57),(.03,.62),(.02,.64)]; cx,cy=3.12,1.28; add('cand',lathe(can,30,c=(cx,cy,top)),silver,l=.004,fr=3)
        for k in (-1,0,1):
            if k: add(f'carm{k}',tube([(cx,cy,top+.46),(cx+k*.18,cy,top+.36),(cx+k*.33,cy,top+.44),(cx+k*.35,cy,top+.60)],.026,12,20),silver,l=0)
            bx,bz=cx+k*.35,top+.62+(.06 if k==0 else 0); add(f'cup{k}',lathe([(.01,-.02),(.05,-.02),(.085,.03),(.09,.06),(.05,.06),(.01,.05)],22,c=(bx,cy,bz)),silver,l=0); add(f'cdl{k}',lathe([(.01,0),(.043,0),(.041,.20+.05*k),(.045,.30+.05*k),(.03,.335+.05*k),(.01,.34+.05*k)],18,c=(bx,cy,bz+.04)),cream,l=.004,fr=4); add(f'wik{k}',tube([(bx,cy,bz+.37+.05*k),(bx+.012,cy,bz+.43+.05*k)],.008,6),dark,l=0)
        px=3.88; add('pot',lathe([(.02,0),(.17,0),(.18,.03),(.14,.05),(.27,.14),(.335,.27),(.32,.38),(.23,.46),(.14,.485),(.02,.49)],44,c=(px,1.24,top)),silver,l=.006,fr=2); add('lid',lathe([(.01,0),(.15,0),(.145,.04),(.05,.08),(.03,.10),(.055,.135),(.04,.17),(.01,.18)],28,c=(px,1.24,top+.47)),silver,l=.003); add('spout',tube([(px-.26,1.24,top+.20),(px-.41,1.24,top+.26),(px-.47,1.24,top+.42),(px-.56,1.24,top+.47)],[.075,.058,.045,.05],14,20),silver,l=.003); add('hdl',tube([(px+.27,1.24,top+.38),(px+.44,1.24,top+.42),(px+.48,1.24,top+.26),(px+.29,1.24,top+.15)],.032,12,22),silver,l=0)
        pl=rot(lathe([(.02,0),(.20,.0),(.24,.02),(.40,.05),(.405,.07),(.38,.075),(.24,.05),(.02,.035)],52),PI/2-.12,'x'); add('plate',mv(pl,(4.66,1.44,top+.415)),silver,l=.004); add('prim',mv(rot(ring(.245,.012,seg=44,ts=8),PI/2-.12,'x'),(4.66,1.385,top+.42)),silver,l=0); add('pst',rbox((.30,.16,.05),.02,(4.66,1.36,top+.025)),wd2,l=0)
        # the cash, under the window
        tx=7.30; add('ttop',rbox((1.60,.80,.10),.04,(tx,1.22,1.18),16,3),wd3,l=.008); add('tapr',rbox((1.36,.62,.20),.03,(tx,1.22,1.04)),wd2,l=.006); add('tdr',rbox((.62,.06,.15),.025,(tx,.90,1.04)),wd,l=.004); add('tkn',sphere(.036,(tx,.85,1.04),14,10),gold,l=0)
        for a in (-1,1):
            for b in (-1,1): add(f'tl{a}{b}',lathe([(.02,0),(.05,0),(.06,.04),(.045,.10),(.055,.5),(.07,.85),(.075,1.0),(.02,1.0)],18,c=(tx+a*.60,1.22+b*.25,0)),wd2,l=.005)
        t0=1.23; nm=clay('note','#7FB069',.6,bump=.4,var=.10); nb=clay('noteband','#F4EAD6',.6,var=.05); nd=clay('note2','#5C8F4C',.6)
        def stack(x,y,n,r0=0,z=t0):
            for k in range(n): g=empty('st',None,(x+rs.uniform(-.018,.018),y+rs.uniform(-.015,.015),z+.034+k*.064)); g.rotation_euler=(0,0,r0+rs.uniform(-.09,.09)); add(f'n{x}{k}{y}',rbox((.46,.25,.058),.014,(0,0,0),8,2),nm,g,l=.004,fr=3); add(f'nb{x}{k}{y}',rbox((.10,.258,.064),.010,(0,0,0),3,2),nb,g,l=0); add(f'nc{x}{k}{y}',sphere((.045,.006,.02),(.14,-.126,0),12,8),nd,g,l=0)
        stack(6.75,1.30,5,.05); stack(7.17,1.36,8,-.06); stack(6.91,1.02,3,.12); 
        co_=lathe([(.01,0),(.072,0),(.078,.008),(.078,.020),(.072,.028),(.01,.028)],22); c0=ob('coin',co_,gold,None,(-9,0,0),lumps=.002)
        for x,y,n in ((7.33,1.02,4),(7.48,.98,2),(7.21,.95,1)):
            for k in range(n): inst(c0,(x+rs.uniform(-.012,.012),y+rs.uniform(-.012,.012),t0+k*.030))
        o=inst(c0,(7.53,.90,t0+.02),(.5,.2,0)); pk=clay('pig','#F09AA0',.42,bump=.45,var=.08,sss=.1); pk2=clay('pig2','#E0787F',.45,bump=.35); g=empty('pig',None,(7.73,1.20,t0+.27)); g.rotation_euler=(0,0,-.35)
        add('pigb',fuse('pigb',[sphere((.30,.235,.225),(0,0,0),34,24),sphere((.17,.17,.165),(-.20,-.03,.05),26,18)]+[lathe([(.01,0),(.058,0),(.062,.05),(.055,.16),(.01,.16)],16,c=(a,b,-.27)) for a in (-.17,.16) for b in (-.10,.10)],.022,4),pk,g,l=.006,fr=2); add('pigs',mv(rot(lathe([(.01,0),(.078,0),(.085,.02),(.08,.06),(.01,.06)],22),-PI/2,'y'),(-.33,-.035,.045)),pk2,g,l=0)
        for a in (-.026,.026): add(f'pn{a}',sphere((.008,.013,.018),(-.395,-.035+a,.045),8,6),dark,g,l=0)
        for a in (-.13,.07): add(f'pe{a}',sphere((.026,.024,.03),(-.315,a-.03,.13),14,10),clay('black','#0B0A0C'),g,l=0); add(f'pr{a}',rot(scl(tube([(0,0,0),(-.02,0,.07),(-.05,0,.10)],[.05,.045,.012],10,8),(1,1.2,1)),.2*(1 if a>0 else -1),'x',(0,0,0)) if 0 else mv(tube([(0,0,0),(-.02,0,.07),(-.06,0,.10)],[.055,.045,.012],10,8),(-.17,a*1.0-.02,.18)),pk2,g,l=0)
        add('pslot',rbox((.15,.03,.012),.005,(.03,0,.226)),dark,g,l=0); a=np.linspace(0,4.2*PI,34); add('ptail',tube(np.stack([.29+a*.006,np.cos(a)*.03,.04+np.sin(a)*.03],1),.013,8),pk2,g,l=0)
        # window with the moon
        wx,wz=7.30,3.42; W2,H2=.80,.98; sky=clay('sky','#1D2C66',.7,bump=.25,emit=.16,var=.18); add('sky',rbox((W2*2,.03,H2*2),.01,(wx,WALL-.03,wz),20,2),sky,l=.004); mo=clay('moon','#FFF1C9',.6,bump=.4,emit=1.25,var=.06); add('moon',sphere((.27,.05,.27),(wx+.30,WALL-.05,wz+.42),34,22),mo,l=.006,fr=2)
        for x,z,r in ((.20,.50,.05),(.38,.33,.035),(.36,.55,.028)): add(f'cr{x}',sphere((r,.02,r),(wx+x,WALL-.093,wz+z),14,10),clay('moon2','#E8CF9A',.6,emit=.8),l=0)
        st=flat('star',[[((.052 if k%2==0 else .021)*math.sin(k*PI/5),(.052 if k%2==0 else .021)*math.cos(k*PI/5)) for k in range(10)]],.006,.007,2); st0=ob('star',st,clay('starm','#FFE9A8',.5,emit=1.3),None,(-9,0,0),lumps=0)
        for x,z,q in ((-.52,.62,1),(-.22,.28,.7),(-.60,-.05,.8),(-.10,.72,.6),(.55,-.10,.75),(.12,-.22,.6),(-.35,-.42,.7)): inst(st0,(wx+x,WALL-.055,wz+z),(0,rs.uniform(0,1),0),q)
        for k,(x,w_,h_) in enumerate(((-.58,.42,.34),(-.17,.36,.50),(.23,.44,.30),(.60,.38,.44))):
            add(f'roof{k}',flat('rf',[[(-w_/2,0),(-w_/2,h_*.6),(-w_/2-.05,h_*.6),(0,h_),(w_/2+.05,h_*.6),(w_/2,h_*.6),(w_/2,0)]],.02,.012,2),clay('roofn','#0F1738',.8,emit=.05),None,(wx+x,WALL-.055,wz-H2+.08),l=.004)
            if k!=1: add(f'rw{k}',rbox((.07,.02,.085),.012,(wx+x+.03,WALL-.085,wz-H2+.08+h_*.36)),clay('lit','#FFC861',.6,emit=1.1),l=0)
        for sg in (-1,1): add(f'wv{sg}',rbox((.13,.15,H2*2+.25),.035,(wx+sg*W2,WALL-.07,wz),12,3),cream,l=.006)
        for sg,ww in ((-1,.20),(1,.13)): add(f'wh{sg}',rbox((W2*2+.28+(.16 if sg<0 else 0),.15+(.12 if sg<0 else 0),ww),.035,(wx,WALL-.07-(.05 if sg<0 else 0),wz+sg*H2),16,3),cream,l=.006)
        add('wm1',rbox((.06,.10,H2*2),.02,(wx,WALL-.06,wz),4,2),cream,l=.004); add('wm2',rbox((W2*2,.10,.06),.02,(wx,WALL-.065,wz+.02),12,2),cream,l=.004)
        for sg in (-1,1):  # curtains gathered to the sides
            n,m=26,34; v=[]
            for i in range(n):
                u=i/(n-1); z=wz+H2+.20-u*(H2*2+.62); pinch=math.exp(-((u-.60)/.16)**2); w_=.52-.30*pinch-.04*u; xo=wx+sg*(W2+.26); 
                for j in range(m): q=j/(m-1); v.append((xo-sg*(q-.22)*w_*(1+.25*(1-u)*q)*1.15,WALL-.17-.055*math.sin(q*PI*7+u*1.2)*(1-.4*pinch),z+.03*math.sin(q*9)*u))
            f=grid_faces(n,m); k=n*m; v+=[(a,b+.035,c) for a,b,c in v]; f=f+[x[::-1] for x in grid_faces(n,m,False,k)]
            for i in range(n-1): f+=[(i*m,(i+1)*m,k+(i+1)*m,k+i*m),(i*m+m-1,k+i*m+m-1,k+(i+1)*m+m-1,(i+1)*m+m-1)]
            for j in range(m-1): f+=[(j,k+j,k+j+1,j+1),((n-1)*m+j,(n-1)*m+j+1,k+(n-1)*m+j+1,k+(n-1)*m+j)]
            add(f'cur{sg}',(np.array(v),f),red,l=.006,fr=2); add(f'tie{sg}',mv(rot(ring(.155,.03,seg=26,ts=10,sy=.75),.25*sg,'y'),(wx+sg*(W2+.235),WALL-.17,wz-.42)),gold,l=0)
        add('rod',tube([(wx-1.38,WALL-.18,wz+H2+.22),(wx+1.38,WALL-.18,wz+H2+.22)],.036,14,14),gold,l=0)
        for sg in (-1,1): add(f'rk{sg}',sphere(.075,(wx+sg*1.42,WALL-.18,wz+H2+.22),20,14),gold,l=.002)
        # the painting
        g=s.paint=empty('paint',None,(11.2,WALL-.09,3.0)); PW,PH=.80,1.05; pb=clay('pbg','#7FA58C',.6,bump=.5); add('pc',rbox((PW*2,.05,PH*2),.01,(0,.02,0),18,2),pb,g,l=.006); add('hill1',flat('h1',[[(-.8,-.42),(-.6,-.1),(-.3,.02),(0,-.12),(.3,.06),(.6,-.05),(.8,-.2),(.8,-1.0),(-.8,-1.0)]],.02,.02,2),clay('hill1','#5F8A78',.6),g,(0,-.01,0),l=.004); add('hill2',flat('h2',[[(-.8,-.55),(-.4,-.32),(0,-.5),(.45,-.28),(.8,-.5),(.8,-1.0),(-.8,-1.0)]],.02,.02,2),clay('hill2','#4B7261',.6),g,(0,-.035,0),l=.004)
        for sg in (-1,1):
            add(f'fv{sg}',rbox((.22,.17,PH*2+.42),.06,(sg*(PW+.09),0,0),10,3),gold,g,l=.012,fr=2); add(f'fh{sg}',rbox((PW*2+.42,.18,.22),.06,(0,0,sg*(PH+.09)),12,3),gold,g,l=.012,fr=2)
            for k in range(9): add(f'fb1{sg}{k}',sphere((.062,.05,.062),(sg*(PW+.09),-.095,-PH+k*PH/4),16,10),gold,g,l=.004)
            for k in range(7): add(f'fb2{sg}{k}',sphere((.062,.05,.062),(-PW+k*PW/3,-.10,sg*(PH+.09)),16,10),gold,g,l=.004)
        add('dress',flat('dr',[[(-.66,-1.0),(-.60,-.70),(-.42,-.50),(-.16,-.40),(.16,-.40),(.42,-.50),(.60,-.70),(.66,-1.0)]],.06,.05,3),clay('dress','#6A2F4A',.55,bump=.45),g,(0,-.07,0),l=.008); hr=clay('phair','#3A2018',.5,bump=.5); add('phb',flat('phb',[[(-.40,-.62),(-.47,-.2),(-.44,.22),(-.30,.50),(0,.62),(.30,.50),(.44,.22),(.47,-.2),(.40,-.62),(.2,-.55),(-.2,-.55)]],.05,.05,3),hr,g,(0,-.06,0),l=.012,fr=2)
        psk=clay('pskin','#F2D9BA',.5,bump=.32,var=.05); add('pneck',tube([(0,-.045,-.50),(0,-.055,-.2)],[.13,.105],16,8),psk,g,l=.003); s.phead=empty('phead',g,(0,-.15,.06)); h=s.phead; add('pface',sphere((.315,.12,.37),(0,0,0),36,26),psk,h,l=.006,fr=2); add('pfringe',flat('pf',[[(-.33,-.02),(-.30,.22),(-.16,.37),(0,.41),(.16,.37),(.30,.22),(.33,-.02),(.27,.12),(.14,.25),(0,.29),(-.14,.25),(-.27,.12)]],.04,.035,3),hr,h,(0,-.09,.015),l=.006); add('pnose',sphere((.034,.04,.055),(0,-.125,-.03),14,10),psk,h,l=0)
        ew=clay('eye','#FBF8F0'); bk=clay('black','#0B0A0C'); s.pe=[]; s.pb=[]; s.pl=[]
        for sg in (-1,1): add(f'pch{sg}',sphere((.052,.014,.036),(sg*.19,-.088,-.115),14,10),clay('cheek','#EE9A86'),h,l=0); add(f'pew{sg}',sphere((.066,.03,.056),(sg*.125,-.098,.045),20,14),ew,h,l=0); s.pe.append(add(f'pep{sg}',sphere((.029,.012,.033),(0,0,0),14,10),bk,h,l=0)); s.pl.append(add(f'pel{sg}',sphere((.070,.034,.033),(0,0,0),20,14),psk,h,l=0)); s.pb.append(add(f'peb{sg}',tube([(-.062,0,-.006),(0,-.006,.010),(.062,0,-.006)],[.010,.016,.010],8,8),hr,h,l=0))
        mt=lambda P,r=.0125: tube([(x,-.112+.25*x*x,z) for x,z in P],r,8,14); lip=clay('lip','#A83A40',.45); s.pm=[add('pm0',mt([(-.075,-.175),(0,-.205),(.085,-.160)]),lip,h,l=0),add('pm1',sphere((.052,.016,.070),(0,-.105,-.205),18,12),clay('mouthin','#7E1F22'),h,l=0),add('pm2',mt([(-.080,-.225),(0,-.185),(.080,-.225)]),lip,h,l=0)]
        for sg in (-1,1): add(f'psl{sg}',tube([(sg*.46,-.14,-.62),(sg*.36,-.19,-.80),(sg*.06,-.21,-.84)],[.115,.10,.08],14,14),clay('dress','#6A2F4A'),g,l=.006)
        add('phd',fuse('phd',[sphere((.105,.05,.065),(.03,-.24,-.80),18,12),sphere((.09,.045,.055),(-.06,-.25,-.85),18,12)],.016,3),psk,g,l=0)
        add('plq',rbox((1.06,.05,.225),.03,(0,-.150,-PH-.10)),clay('plaque','#F0C250',.5,bump=.35,var=.06),g,l=.003); cu=bpy.data.curves.new('plt','FONT'); cu.body='PRICELESS'; cu.font=font; cu.size=.188; cu.offset=-.0045; cu.space_character=1.24; cu.extrude=.008; cu.align_x=cu.align_y='CENTER'; ob('plt',cur2mesh('plt',cu,None),clay('signink','#2E1206',.7,bump=0,var=0),g,(0,-.182,-PH-.10),lumps=0)
        # wall clock at two in the morning
        cx,cz=13.05,3.25; g=empty('clock',None,(cx,WALL-.14,cz)); add('ckb',rbox((.70,.26,.86),.05,(0,0,0),10,3),red,g,l=.010); 
        for sg in (-1,1): add(f'ckr{sg}',rot(rbox((.66,.36,.11),.04,(0,0,0),8,3),sg*.70,'y') ,wd2,g,(sg*.235,-.02,.50),l=.008)
        add('ckd',mv(rot(lathe([(.01,0),(.275,0),(.285,.02),(.28,.05),(.01,.05)],40),PI/2,'x'),(0,-.12,-.02)),cream,g,l=.003); add('ckrim',ring(.285,.03,(0,-.17,-.02),'y',seg=40,ts=10),gold,g,l=.002)
        for k in range(12): a=k*PI/6; add(f'ct{k}',sphere((.018,.01,.018) if k%3 else (.026,.012,.026),(.225*math.sin(a),-.178,-.02+.225*math.cos(a)),10,8),dark,g,l=0)
        add('hh',tube([(0,-.19,-.02),(.125*math.sin(PI/3),-.19,-.02+.125*math.cos(PI/3))],.017,8,6),dark,g,l=0); add('mh',tube([(0,-.195,-.02),(0,-.195,.175)],.012,8,6),dark,g,l=0); add('cpin',sphere(.024,(0,-.20,-.02),12,8),gold,g,l=0); s.pend=empty('pend',g,(0,.02,-.40)); add('pdr',tube([(0,0,0),(0,0,-.52)],.014,8,4),gold,s.pend,l=0); add('pdb',sphere((.10,.035,.10),(0,0,-.58),22,14),gold,s.pend,l=.002)
        for x in (-.22,.20): add(f'cw{x}',tube([(x,0,-.42),(x,0,-.72-abs(x)*.5)],.007,6,3),dark,g,l=0); add(f'cwc{x}',lathe([(.01,0),(.035,.02),(.048,.10),(.045,.18),(.02,.21),(.01,.21)],14,c=(x,0,-.94-abs(x)*.5)),wd,g,l=.003)
        # kitchen counter
        blu=clay('kitch','#7FB0B5',.5,bump=.35,var=.08); blu2=clay('kitch2','#A9CDCB',.5,bump=.35,var=.07); cab(14.02,18.7,1.30,.16,1.70,blu,blu2,wd3,5,gold,.11)
        ti=ob('tile',rbox((.300,.05,.300),.022,(0,0,0),4,3),clay('tile','#F3EFE2',.18,bump=.18,var=.05,coat=.4),None,(-9,0,0),lumps=.004); ti2=ob('tile2',rbox((.300,.05,.300),.022,(0,0,0),4,3),clay('tile2','#6FA3BF',.18,bump=.18,var=.08,coat=.4),None,(-9,0,0),lumps=.004)
        for i in range(17):
            for j in range(3): inst(ti2 if (i+j)%4==0 else ti,(14.05+i*.312,WALL-.03+rs.uniform(-.005,.005),1.47+j*.312),(rs.uniform(-.02,.02),rs.uniform(-.015,.015),0))
        t1=1.30
        for x,c,n,q in ((15.92,'#4F86A8','TEA',1.),(16.36,'#C0443A','JAM',.86)):
            jm=clay('jar'+n,c,.42,bump=.4); add('jar'+n,lathe([(.01,0),(.175*q,0),(.19*q,.03),(.19*q,.40*q),(.175*q,.44*q),(.01,.44*q)],32,c=(x,.95,t1)),jm,l=.007); add('jl'+n,lathe([(.01,0),(.20*q,0),(.205*q,.03),(.20*q,.075),(.05,.09),(.045,.13),(.01,.14)],32,c=(x,.95,t1+.44*q)),cream,l=.004); add('jp'+n,rot(rbox((.25*q,.03,.15*q),.02,(0,-.19*q,0)),0),cream,None,(x,.95,t1+.22*q),l=.003); tm=text('jt'+n,n,font,.13*q,.006,.004); ob('jt'+n,tm,dark,None,(x,.95-.212*q,t1+.22*q),lumps=0)
        add('board',rbox((.98,.52,.05),.022,(17.35,.95,t1+.025)),wd2,l=.004); lo=fuse('loaf',[sphere((.36,.19,.17),(0,0,.15),32,20),sphere((.30,.185,.15),(-.10,0,.20),26,18),sphere((.30,.185,.15),(.10,0,.20),26,18)],.022,4); add('loaf',lo,clay('bread','#C98544',.65,bump=.55,var=.22),None,(17.35,.93,t1+.04),l=.012,fr=2)
        for k in (-1,0,1): add(f'cut{k}',tube([(17.35+k*.17-.05,.93-.13,t1+.31),(17.35+k*.17,.93,t1+.375),(17.35+k*.17+.05,.93+.12,t1+.33)],.024,8,10),clay('breadl','#E9C48C',.7),l=.003)
        add('shelf',rbox((2.6,.42,.08),.03,(16.6,WALL-.25,3.02),16,3),wd,l=.007)
        for x in (15.6,17.6): add(f'sb{x}',tube([(x,WALL-.05,2.72),(x,WALL-.10,2.86),(x,WALL-.38,2.97)],.035,10,12),wd2,l=0)
        for i,(x,c) in enumerate(((15.62,'#E0745E'),(16.02,'#F0B92F'),(16.42,'#5E9C4F'))): mm=clay(f'mug{i}',c,.35,bump=.3); add(f'mug{i}',lathe([(.01,0),(.12,0),(.13,.03),(.13,.24),(.115,.245),(.105,.05),(.01,.04)],26,c=(x,WALL-.26,3.06)),mm,l=.004); add(f'mh{i}',mv(ring(.07,.02,axis='y',seg=20,ts=8),(x+.15,WALL-.26,3.18)),mm,l=0)
        add('bowl',lathe([(.01,0),(.09,0),(.10,.03),(.24,.16),(.255,.22),(.235,.22),(.09,.05),(.01,.045)],34,c=(17.05,WALL-.27,3.06)),clay('bowl','#4F86A8',.35,bump=.3),l=.005)
        for i,(x,l_) in enumerate(((16.05,.36),(16.45,.42),(16.9,.38),(17.25,.34))):
            add(f'hk{i}',tube([(x,WALL-.33,3.0),(x,WALL-.33,2.94)],.012,6,3),dark,l=0); add(f'ut{i}',tube([(x,WALL-.33,2.94),(x,WALL-.33,2.94-l_)],.020,8,5),(silver,wd2,silver,wd2)[i],l=0); add(f'uh{i}',(sphere((.085,.05,.085),(x,WALL-.34,2.94-l_-.05),18,12),rbox((.13,.035,.17),.02,(x,WALL-.34,2.94-l_-.06)),mv(rot(ring(.072,.013,axis='y',seg=20,ts=6),0),(x,WALL-.34,2.94-l_-.07)),sphere((.06,.03,.085),(x,WALL-.34,2.94-l_-.05),16,10))[i],(silver,wd2,silver,wd3)[i],l=0)
        # rug, plant, armchair in front of the lens
        for k in range(7): r=1.35-k*.185; add(f'rug{k}',scl(ring(r,.062,seg=90,ts=10,sy=.42),(1,1,.6)),(red,cream,clay('rugb','#4F86A8',.65),cream,yel,cream,red)[k],None,(9.6,-.45,.030),l=.008,fr=2)
        def pot(x,y,q,n,seed):
            r=random.Random(seed); g=empty('pl',None,(x,y,0)); g.scale=(q,)*3; add(f'pp{x}',lathe([(.02,0),(.24,0),(.26,.04),(.33,.46),(.36,.47),(.365,.56),(.33,.57),(.31,.50),(.02,.48)],36),clay('terra','#B9603A',.6,bump=.5),g,l=.012)
            for k in range(n): a=k*2.4+r.uniform(-.2,.2); L=r.uniform(.75,1.25); o=ob(f'lf{x}{k}',leaf(L,r.uniform(.10,.15),r.uniform(.5,.9)),green if k%3 else clay('green2','#6BAA57',.5,bump=.4),g,(.10*math.cos(a),.10*math.sin(a),.48),lumps=.008,fr=3); o.rotation_euler=(r.uniform(.12,.45),0,a)
        pot(1.05,1.18,.86,11,3); pot(-.3,-4.1,1.0,12,5); pot(12.55,1.25,.70,10,9)
        ar=clay('arm','#8C4A6B',.65,bump=.5); g=empty('arm',None,(9.2,-4.3,-.28)); add('ab',rbox((1.5,.34,1.25),.16,(0,0,.62),14,4),ar,g,l=.02,fr=1.1); add('aw',tube([(-.72,.05,1.18),(-.4,0,1.30),(0,0,1.33),(.4,0,1.30),(.72,.05,1.18)],.10,14,24),ar,g,l=.01)
        for sg in (-1,1): add(f'as{sg}',rbox((.30,.95,.80),.13,(sg*.74,.42,.42),10,4),ar,g,l=.015)
    def pose(s,f):
        L=f['lady']; m=L['mood']; t=f['t']; s.pend.rotation_euler=(0,.30*f['pend'],0)
        for i,o in enumerate(s.pe): sg=-1 if i==0 else 1; o.location=(sg*.125+.030*L['ex'],-.126,.045-.016*(1 if m else .5)); o.scale=(1,1,1) if m!=1 else (.72,1,.72)
        for i,o in enumerate(s.pl): sg=-1 if i==0 else 1; o.location=(sg*.125,-.103,.045+(.030-.012*L['smug'] if m==0 else .036)); o.rotation_euler=(0,(0 if m==0 else sg*.30),0); o.hide_render=m==1
        for i,o in enumerate(s.pb): sg=-1 if i==0 else 1; o.location=(sg*.125,-.112,(.150,.195,.118)[m]); o.rotation_euler=(0,(sg*.10,sg*.20,-sg*.40)[m],0)
        for i,o in enumerate(s.pm): o.hide_render=i!=m
        s.phead.rotation_euler=(0,(.05,-.02,.10)[m],0); s.phead.location=(0,-.15,.06+(.02 if m==1 else 0))
