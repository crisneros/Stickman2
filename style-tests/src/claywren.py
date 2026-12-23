"""Wren, sculpted in clay, plus the flashlight and the toaster. Built facing the camera (-y); poses come from chor.json."""
from claykit import *
Y0=-.35
def lerp(a,b,t): return a+(b-a)*t
class Wren:
    def __init__(s):
        S=clay('skin','#F0D3B4',.5,sss=.12,boil=1,bump=.38,var=.07); H=clay('hair','#4B2B1E',.5,boil=1,bump=.6); C=clay('coat','#D2922B',.55,boil=1,bump=.55); C2=clay('coat2','#B3741D',.55,boil=1); N=clay('navy','#2B3A66',.5,boil=1); Wh=clay('cream','#F4EAD6',.5,boil=1,var=.06)
        B=clay('boot','#8E3F22',.42,boil=1,bump=.5); D=clay('dark','#2A2019',.5); G=clay('pack','#5E9C4F',.55,boil=1); G2=clay('pack2','#3F7A3B',.55,boil=1); Br=clay('brass','#D9A63E',.32,metal=.55,bump=.25); T=clay('trouser','#33406B',.6,boil=1); Le=clay('leather','#7A4524',.5); Pk=clay('cheek','#EE9A86',.55,var=.05); Bk=clay('black','#0B0A0C',.16,bump=.05,var=0,spec=.6,coat=.6); EW=clay('eye','#FBF8F0',.18,bump=.06,var=0,coat=.6); Gl=clay('glass','#8FD3E8',.08,bump=.05,var=0,coat=1); Mo=clay('mouthin','#7E1F22',.5); To=clay('tongue','#E07A72',.45)
        s.body=empty('body'); s.head=empty('head'); b,h=s.body,s.head
        # coat: a bell, open in front over a striped shirt
        prof=[(.10,.40),(.44,.385),(.505,.41),(.515,.47),(.495,.60),(.46,.76),(.415,.92),(.365,1.06),(.31,1.17),(.24,1.25),(.15,1.285),(.05,1.29)]
        P=np.array(prof); z=np.linspace(0,1,40); k=np.linspace(0,1,len(P)); prof=np.stack([np.interp(z,k,P[:,0]),np.interp(z,k,P[:,1])],1)
        ob('coat',lathe(prof,72,1,.86),C,b,lumps=.016,fr=1.3)
        rad=lambda zz:np.interp(zz,P[1:,1],P[1:,0])
        def patch(z0,z1,a0,a1,off,n=10,m=14):  # a strip that follows the coat's front
            v=[];f=[]
            for lay,(o,sg) in enumerate(((off,1),(off-.05,-1))):
                for i in range(n):
                    zz=lerp(z0,z1,i/(n-1))
                    for j in range(m): a=lerp(a0,a1,j/(m-1))-PI/2; e=1-(abs(2*j/(m-1)-1)**8+abs(2*i/(n-1)-1)**6)*.35; r=rad(zz)+(o if lay else o-.02+.02*e); v.append((r*math.cos(a),r*.86*math.sin(a),zz))
            f=grid_faces(n,m)+[x[::-1] for x in grid_faces(n,m,False,n*m)]; o=n*m
            for i in range(n-1): f+=[(i*m,(i+1)*m,o+(i+1)*m,o+i*m),(i*m+m-1,o+i*m+m-1,o+(i+1)*m+m-1,(i+1)*m+m-1)]
            for j in range(m-1): f+=[(j,o+j,o+j+1,j+1),((n-1)*m+j,(n-1)*m+j+1,o+(n-1)*m+j+1,o+(n-1)*m+j)]
            return np.array(v),f
        nz=9
        for i in range(nz): z0=.42+i*.088; ob(f'str{i}',patch(z0,z0+.092,-.36+i*.008,.36-i*.008,.022+(i%2)*.008),N if i%2 else Wh,b,lumps=.005,fr=3)
        for sg in (-1,1):
            q=[]; 
            for zz in np.linspace(.40,1.22,9): a=sg*(.40-(zz-.4)*.10)-PI/2; r=rad(zz)+.022; q.append((r*math.cos(a),r*.86*math.sin(a),zz))
            ob(f'lapel{sg}',tube(q,[.05,.045,.04,.05],14,26),C2,b,lumps=.008,fr=2.5)
            pk=rbox((.26,.07,.21),.035); a=sg*.86; ob(f'pocket{sg}',rot(mv(pk,(0,-.455*.93,.66)),a),C2,b,lumps=.008,fr=3); fl=rbox((.28,.085,.075),.03); ob(f'flap{sg}',rot(mv(fl,(0,-.455*.95,.755)),a),C,b,lumps=.006,fr=3)
            bt=sphere((.026,.02,.026),(0,-.52*.95,.75)); ob(f'btn{sg}',rot(bt,a),Br,b,lumps=0)
        for i,zz in enumerate((.60,.80,1.0)): a=.50-PI/2; r=rad(zz)+.03; ob(f'cb{i}',sphere((.036,.028,.036),(r*math.cos(a),r*.86*math.sin(a),zz)),Le,b,lumps=.002)
        ob('hem',ring(.505,.034,(0,0,.405),seg=60,sy=.86),C2,b,lumps=.008); ob('collar',ring(.225,.075,(0,-.01,1.235),seg=44,sy=.92),C2,b,lumps=.012,fr=2)
        # backpack with things sticking out
        ob('pack',rbox((.62,.32,.62),.13,(0,.50,.86)),G,b,lumps=.018,fr=1.5); ob('pflap',rbox((.64,.36,.24),.1,(0,.515,1.10)),G2,b,lumps=.012); ob('ppock',rbox((.40,.12,.24),.055,(0,.69,.74)),G2,b,lumps=.01); ob('roll',tube([(-.36,.50,1.28),(0,.51,1.30),(.36,.50,1.28)],.105,18,12),clay('blanket','#B8463C',.6,boil=1),b,lumps=.014,fr=2)
        for sg in (-1,1): ob(f'rb{sg}',ring(.112,.02,(sg*.2,.505,1.29),'x',seg=28,ts=8),Le,b,lumps=0); ob(f'strap{sg}',tube([(sg*.24,.36,1.16),(sg*.25,.10,1.27),(sg*.255,-.16,1.19),(sg*.30,-.30,1.0),(sg*.40,-.20,.80),(sg*.36,.24,.72)],.036,10,30,flat=1),G2,b,lumps=.004)
        wr=fuse('wrench',[tube([(0,0,0),(0,0,.42)],.034,10,8),mv(rot(ring(.062,.03,axis='y',seg=20,ts=8),.3),(0,0,.47))],.014,3); ob('wrench',wr,clay('steel','#C9CDD6',.32,metal=.6,bump=.25),b,(-.17,.56,1.16),lumps=.003).rotation_euler=(.1,-.42,0)
        ob('pencil',tube([(0,0,0),(0,0,.36)],.034,8,6),clay('yellow','#F0B92F',.45),b,(.14,.58,1.18),lumps=.003).rotation_euler=(0,.32,0)
        # head
        R=(.585,.55,.545); ob('skull',sphere(R,(0,0,0),56,36),S,h,lumps=.012,fr=1.2); ob('nose',sphere((.062,.06,.055),(0,-.555,-.055),20,14),clay('nose','#E7AE8C',.45,sss=.1,boil=1),h,lumps=.003)
        def face(x,z,out=0): y=-math.sqrt(max(0,1-(x/R[0])**2-(z/R[2])**2))*R[1]-out; return (x,y,z)
        s.fp=face
        for sg in (-1,1): c=face(sg*.355,-.155); o=ob(f'cheek{sg}',sphere((.085,.022,.062),(0,0,0),20,12),Pk,h,c,lumps=.002); o.rotation_euler=(0,0,sg*.66)
        # hair: cap, fringe and spikes pressed together
        def cone(p,d,L,r,bend=(0,0,0)): p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d); q=[p-d*.06,p+d*L*.35+np.array(bend)*.15,p+d*L*.7+np.array(bend)*.55,p+d*L+np.array(bend)]; return tube(q,[r,r*.86,r*.5,r*.09],14,12)
        cap=sphere((.63,.60,.60),(0,.035,.04),44,30); v,f=cap; v=v.copy(); fr_=(v[:,1]<.02)&(v[:,2]<.29); v[fr_]*=[.88,.80,.9]; ms=[(v,f)]
        for a,l,r in ((-1.02,.30,.15),(-.62,.27,.15),(-.22,.33,.15),(.16,.24,.14),(.52,.34,.15),(.92,.28,.15)): x=math.sin(a)*.54; ms.append(cone((x,-math.cos(a)*.52-.015,.33),(math.sin(a)*.18+.10,-.10,-1),l,r))
        for sg in (-1,1):
            for y,l in ((-.18,.44),(.10,.52),(.34,.46)): ms.append(cone((sg*.565,y,.12),(sg*.14,-.05,-1),l,.15,(sg*.07,0,.03)))
        for x,y,dx,dz,l in ((-.42,.0,-.9,.75,.30),(-.27,-.12,-.5,1,.34),(-.06,-.16,-.12,1,.40),(.16,-.12,.25,1,.36),(.34,-.02,.7,.9,.33),(.05,.16,.1,1,.34),(-.2,.2,-.4,1,.3),(.25,.22,.5,1,.3),(.48,.12,1,.5,.26),(-.5,.16,-1,.45,.26)): ms.append(cone((x,y,.52-.5*(x*x+y*y)),(dx,-.12 if y<0 else .25,dz),l,.155,(.05,0,0)))
        for a in np.linspace(.25,PI-.25,6): ms.append(cone((math.cos(a)*.5,math.sin(a)*.5,-.12),(math.cos(a)*.35,math.sin(a)*.35,-1),.36,.16))
        hm=fuse('hair',ms,.024,5,.5); n=len(hm.vertices); hv=np.zeros(n*3); hm.vertices.foreach_get('co',hv); hv=hv.reshape(-1,3)
        # a groove where the strap and the goggles press the hair down
        zz=hv[:,2]-(.265-.10*(-hv[:,1])*-1*0); rr=np.hypot(hv[:,0],(hv[:,1]-.02)/.965); band=np.exp(-((hv[:,2]-(.265+.1*(-hv[:,1])))/.10)**2); lim=.655; k=np.where(rr>lim,(lim/rr)*band+(1-band),1); hv[:,0]*=k; hv[:,1]=.02+(hv[:,1]-.02)*k
        fz=(hv[:,1]<-.35)&(abs(hv[:,0])<.36)&(hv[:,2]>.16)&(hv[:,2]<.52); hv[fz,1]=np.maximum(hv[fz,1],-.60+.35*np.abs(hv[fz,2]-.33)); hm.vertices.foreach_set('co',hv.ravel()); hm.update(); ob('hair',hm,H,h,lumps=.010,fr=2.4)
        # goggles on the forehead
        st=ring(.672,.05,(0,.02,.0),seg=60,ts=10,sy=.965); v,f=st; v=v.copy(); v[:,2]*=1.5; o=ob('gstrap',(v,f),Le,h,(0,0,.265),lumps=.004); o.rotation_euler=(-.10,0,0)
        for sg in (-1,1):
            g=empty(f'gog{sg}',h,(sg*.195,-.655,.335)); g.rotation_euler=(-.40,0,sg*.30); ob(f'gr{sg}',ring(.135,.042,(0,0,0),'y',seg=36,ts=12),Br,g,lumps=.004); ob(f'gb{sg}',mv(rot(lathe([(.02,0),(.15,0),(.155,.05),(.14,.10),(.02,.10)],30),PI/2,'x'),(0,.10,0)),Le,g,lumps=0); ob(f'gl{sg}',sphere((.118,.045,.118),(0,-.008,0),26,16),Gl,g,lumps=0)
        ob('gbr',tube([(-.07,-.705,.345),(0,-.72,.352),(.07,-.705,.345)],.03,10,8),Br,h,lumps=0)
        # eyes: ball, pupil, and swap-in lids
        s.eyes=[]; s.lids=[]; s.joys=[]; s.brows=[]
        for sg in (-1,1):
            c=face(sg*.205,.015,-.035); e=empty(f'eye{sg}',h,c); e.rotation_euler=(0,0,sg*.36); w=ob(f'ew{sg}',sphere((.118,.075,.138),(0,0,0),32,22),EW,e,lumps=0); p=ob(f'ep{sg}',sphere((.062,.024,.072),(0,0,0),24,16),Bk,e,lumps=0); hl=ob(f'eh{sg}',sphere((.019,.01,.021),(0,0,0),12,8),clay('spark','#FFFFFF',.2,bump=0,var=0,emit=.9),p,(.022,-.02,.028),lumps=0); s.eyes.append((e,w,p,hl))
            l=ob(f'lid{sg}',sphere((.124,.082,.142),(0,0,0),32,22),S,e,lumps=.003,fr=3); a=np.linspace(-1,1,9); k=[(x_*.10,-.082*math.sqrt(max(0,1-(x_*.8)**2))-.008,-.055-.035*(1-x_*x_)) for x_ in a]; lc=ob(f'lc{sg}',tube(k,.013,8,14),D,e,lumps=0); s.lids.append((l,lc))
            k=[(x_*.105,-.072*math.sqrt(max(0,1-(x_*.85)**2))-.012,-.04+.075*(1-x_*x_)) for x_ in a]; s.joys.append((ob(f'joy{sg}',tube(k,.021,10,16),D,e,lumps=0),))
            br=ob(f'brow{sg}',tube([(-.085,0,-.012),(0,-.012,.014),(.085,0,-.006)],[.022,.032,.022],10,10),H,h,face(sg*.21,.205,.015),lumps=.002); br.rotation_euler=(0,0,sg*.38); s.brows.append(br)
        # mouths to swap
        f_=lambda pts,out=.004:[face(x,z,out) for x,z in pts]; s.m={}
        s.m['flat']=[ob('mflat',tube(f_([(-.045,-.262),(0,-.258),(.05,-.264)]),.0135,8,10),D,h,lumps=0)]; s.m['smile']=[ob('msm',tube(f_([(-.115,-.225),(-.06,-.275),(0,-.29),(.06,-.275),(.115,-.225)]),.0145,8,18),D,h,lumps=0)]
        pl=flat('mo',[[(-.13,.03),(.13,.03)]+[(.13*math.cos(a),.03-.125*math.sin(a)) for a in np.linspace(.12,PI-.12,16)]],.012,.012,2); s.m['open']=[ob('mop',pl,Mo,h,face(0,-.235,.004),lumps=0),ob('mot',sphere((.07,.014,.04),(0,0,0),18,10),To,h,face(0,-.305,.012),lumps=0)]; 
        s.m['o']=[ob('moo',sphere((.045,.016,.055),(0,0,0),18,12),Mo,h,face(0,-.27,.002),lumps=0)]
        # arms, legs, hands, boots
        s.arm=[]; s.leg=[]
        for i in (0,1):
            a=ob(f'arm{i}',tube([(0,0,0),(0,0,.1),(0,0,.2)],[.125,.12,.135],18,16),C,lumps=0); cu=ob(f'cuff{i}',ring(.115,.042,(0,0,0),seg=30,ts=10),C2,lumps=.004); hd=fuse(f'hand{i}',[sphere((.105,.10,.125),(0,0,.05),24,16),tube([(.05,-.05,.02),(.10,-.09,.07),(.095,-.10,.13)],[.04,.042,.036],10,8)],.02,3); hd=ob(f'hand{i}',hd,S,lumps=.004,fr=3); s.arm.append((a,cu,hd))
            l=ob(f'leg{i}',tube([(0,0,0),(0,0,.1),(0,0,.2)],[.10,.095,.09],14,14),T,lumps=0)
            bo=fuse(f'boot{i}',[sphere((.245,.155,.125),(.13,0,.135),30,20),sphere((.135,.145,.13),(.27,0,.125),24,16),lathe([(.02,.1),(.135,.1),(.13,.24),(.14,.36),(.12,.39),(.02,.39)],28)],.024,5); bo=ob(f'boot{i}',bo,B,lumps=.008,fr=2.2); so=ob(f'sole{i}',scl(rbox((.60,.31,.07),.034),(1,1,1)),D,bo,(.125,0,.035),lumps=.004); ob(f'bt{i}',ring(.135,.034,(0,0,.375),seg=26,ts=10),Le,bo,lumps=.004)
            for k in range(3): ob(f'lace{i}{k}',tube([(.115+k*.05,-.075,.275-k*.045),(.125+k*.05,0,.30-k*.045),(.115+k*.05,.075,.275-k*.045)],.0145,8,8),clay('lace','#E9C46A',.5),bo,lumps=0)
            s.leg.append((l,bo))
        # flashlight: lens at the origin, shining along +z
        s.torch=empty('torch'); Rd=clay('torchred','#C23B2E',.35,bump=.3); ob('tb',lathe([(.02,-.56),(.072,-.55),(.078,-.5),(.072,-.2),(.075,-.17),(.125,-.05),(.135,0),(.12,.012),(.115,-.012),(.02,-.012)],30),Rd,s.torch,lumps=.003); ob('tr1',ring(.077,.02,(0,0,-.2),seg=24,ts=8),Br,s.torch,lumps=0); ob('tr2',ring(.132,.018,(0,0,-.005),seg=28,ts=8),Br,s.torch,lumps=0); ob('tsw',rbox((.04,.05,.09),.018,(0,-.08,-.32)),clay('yellow','#F0B92F'),s.torch,lumps=0); s.lens=ob('tl',lathe([(.01,-.008),(.112,-.008),(.108,.006),(.01,.012)],26),clay('bulb','#FFE7B0',.3,bump=0,var=0,emit=14),s.torch,lumps=0)
        # toaster (centre of the body at the origin)
        Ch=clay('chrome','#CDD3DC',.24,metal=.82,bump=.22,var=.05); s.toast=empty('toaster'); t=s.toast
        pr_=[(-.44,-.22),(.44,-.22)]+[(.44-.15+.15*math.cos(a),.13+.15*math.sin(a)) for a in np.linspace(0,PI/2,8)]+[(-.44+.15-.15*math.sin(a),.13+.15*math.cos(a)) for a in np.linspace(0,PI/2,8)]; bd=flat('tbody',[pr_],.28,.055,4); ob('tbody',bd,Ch,t,lumps=.004,fr=1.4); ob('tbase',rbox((.98,.46,.10),.045,(0,0,-.265)),clay('bake','#1E1A1C',.35,bump=.3),t,lumps=.004)
        for x_ in (-.36,.36): ob(f'tf{x_}',sphere((.06,.06,.04),(x_,-.12,-.325),14,10),D,t,lumps=0)
        for y in (-.075,.075): ob(f'slot{y}',rbox((.66,.065,.03),.012,(0,y,.327)),clay('black2','#070607',.7,bump=0,var=0),t,lumps=0); 
        ob('tlev',rbox((.07,.13,.06),.025,(.545,0,.06)),clay('bake','#1E1A1C'),t,lumps=0); ob('tlevs',rbox((.02,.03,.32),.008,(.497,0,0)),D,t,lumps=0); ob('dial',sphere((.05,.03,.05),(.30,-.215,-.10),18,12),clay('bake','#1E1A1C'),t,lumps=0)
        ta=clay('tape','#F3DDA8',.6,bump=.4)
        for a in (.62,-.62): o=ob(f'tape{a}',rbox((.36,.03,.105),.014,(0,0,0)),ta,t,(-.10,-.208+(.012 if a<0 else 0),.03),lumps=.003); o.rotation_euler=(0,a,0)
        for a,(x_,z_) in enumerate(((.14,.20),(.21,.13),(.17,.05))): pass
        cr=[(.05,.22),(.10,.13),(.16,.16),(.21,.04),(.28,.07)]; ob('crack',tube([(x_,-.200,z_) for x_,z_ in cr],.0085,6),clay('black2','#070607'),t,lumps=0)
        s.cord=ob('cord',tube([(-.47,0,-.2),(-.62,-.04,-.22),(-.70,-.06,-.42),(-.60,-.08,-.62),(-.66,-.08,-.80)],.022,10,30),D,t,lumps=0); ob('plug',rbox((.10,.08,.13),.03,(-.665,-.08,-.86)),D,t,lumps=0)
        s.spr=empty('spr',t,(.10,-.075,.30)); a=np.linspace(0,2*PI*5.5,110); ob('coil',tube(np.stack([np.cos(a)*.10,np.sin(a)*.10,a/(2*PI*5.5)*.86],1),.020,8),clay('steel','#C9CDD6'),s.spr,lumps=0); ob('coilb',sphere(.072,(.10,0,.92),18,12),clay('torchred','#C23B2E'),s.spr,lumps=0)
        s.lamp=bpy.data.lights.new('torch','SPOT'); s.lampo=bpy.data.objects.new('torch',s.lamp); bpy.context.scene.collection.objects.link(s.lampo); s.lamp.color=(1,.80,.50); s.lamp.shadow_soft_size=.07; s.lamp.spot_size=math.radians(33); s.lamp.spot_blend=.30
        s.lens.visible_shadow=False; s.show={}
    def vis(s,os,on):
        for o in os: o.hide_render=not on
    def limb(s,o,P,R,seg,n): v,_=tube(P,R,seg,n); o.data.vertices.foreach_set('co',v.ravel()); o.data.update()
    def pose(s,f,jit=0):
        r=random.Random(int(f['t']*1000)); J=lambda a:r.uniform(-a,a)*jit
        x,bb,le=f['x'],f['bob'],f['lean']; F=f['face']; rh=f['reach']; pk=f['pocket']; T=f['toaster']; hold=T['held']; t=f['t']; run=f['run']
        yaw=lerp(lerp(58,82,rh),lerp(34,20,F['turn']),hold) if not run else lerp(20,66,min(1,(t-10.5)/.25)); hy=lerp(56,2,F['turn']); hy=lerp(hy,60,rh*(1-hold)); 
        piv=Matrix.Translation((x+J(.006),Y0,bb))@Matrix.Translation((0,0,.45))@Matrix.Rotation(le,4,'Y')@Matrix.Translation((0,0,-.45)); s.body.matrix_world=piv@Matrix.Rotation(math.radians(yaw)+J(.012),4,'Z')
        n=piv@Vector((0,0,1.25)); walk=0 if run or t>6.4 else 1; nod=-.06+(.07*math.sin(2*PI*(t-.25)/.5) if walk else 0)-.18*hold*(1-F['turn'])*0
        s.head.matrix_world=Matrix.Translation(n)@Matrix.Rotation(le*.35+J(.01),4,'Y')@Matrix.Rotation(math.radians(hy)+J(.012),4,'Z')@Matrix.Rotation(nod+(.16 if rh and not hold else 0),4,'X')@Matrix.Translation((0,-.03,.47))
        # eyes
        for i,(e,w,p,hl) in enumerate(s.eyes):
            shut=F['lid']>.5; joy=F['joy']; s.vis([w,p,hl],not shut and not joy); s.vis(s.lids[i],shut and not joy); s.vis(s.joys[i],joy)
            wd=F['wide']; sg=-1 if i==0 else 1; w.scale=(1+.10*wd,1,1+.16*wd); ex=lerp(F['ex'],F['ex'],0); k=.060*max(-1,min(1,ex)); kz=.055*F['ey']; px,pz=k,kz; py=-.075*math.sqrt(max(.05,1-(px/.118)**2-(pz/.138)**2)); p.location=(px,py-.004,pz); p.rotation_euler=(0,0,px*6); ps=1-.16*wd; p.scale=(ps,1,ps)
            b=s.brows[i]; c=s.fp(sg*.21,.215+.055*wd+(.035 if joy else 0),.018); b.location=c; b.rotation_euler=(0,sg*(.20*wd-.03),sg*.38)
        mo='open' if joy or (F['smile']>.75 and t<7.4 and t>6.4) else 'smile' if F['smile']>.42 else 'o' if F['wide']>.65 else 'flat'
        for k,v in s.m.items(): s.vis(v,k==mo)
        # feet and legs
        for i,ft in enumerate((f['f0'],f['f1'])):
            y=Y0+(-.17,.17)[i]; l,bo=s.leg[i]; M=Matrix.Translation((ft['x']-.10,y,ft['y']))@Matrix.Rotation(-ft['r'],4,'Y')@Matrix.Rotation(-.12 if i==0 else -.05,4,'Z'); bo.matrix_world=M; an=M@Vector((0,0,.36)); hp=s.body.matrix_world@Matrix.Rotation(-math.radians(yaw),4,'Z')@Vector((0,(-.14,.14)[i],.56)); mid=(hp+an)/2+Vector((.10+.10*ft['u']*(1-ft['u'])*4,0,.02)); s.limb(l,[hp,mid,an],[.10,.095,.09],14,14)
        # toaster
        ty=lerp(.46,Y0-.36,hold); ry=lerp(0,.10,hold); s.toast.matrix_world=Matrix.Translation((T['x'],ty,T['y']+.03))@Matrix.Rotation(T['r']+(le*.6 if hold else 0),4,'Y')@Matrix.Rotation(ry,4,'Z'); sp=f['spring']; s.vis(s.spr.children,sp>.02); s.spr.scale=(1,1,max(.05,sp)); s.spr.rotation_euler=(0,.22*math.sin((t-9.5)*17)*math.exp(-max(0,t-9.5)*1.6)+.12,0)
        # flashlight: in the near hand, or tucked in the strap shining up
        sw=.05*math.sin(2*PI*(t-.25)/1.0) if walk else 0; hand=Vector((x+.70+sw,Y0-.40,1.00+bb*1.1+J(.004))); bx,by=f['beam']; by-=.27*(1-pk); aim=Vector((bx,lerp(.95,1.7,min(1,max(0,(by-1.5)/1.5))),by)); chest=piv@Vector((.05,-.44,1.08)); lens=hand+(aim-hand).normalized()*.40; pk_=s.body.matrix_world@Vector((-.23,.52,1.62)); pos=lens.lerp(pk_,pk); d=((aim-hand).normalized()).lerp(Vector((-.10,.50,1)).normalized(),pk).normalized(); q=d.to_track_quat('Z','X'); s.torch.matrix_world=Matrix.Translation(pos)@q.to_matrix().to_4x4()
        s.lampo.matrix_world=Matrix.Translation(pos+d*.03)@(-d).to_track_quat('Z','X').to_matrix().to_4x4(); s.beam=(pos,d,aim); grip=pos-d*.36
        # hands
        tl=s.toast.matrix_world; near=grip.lerp(tl@Vector((-.42,-.26,-.10)),rh); far=(Vector((x+.36+.10*math.sin(2*PI*(t-.25)/.5),Y0+.36,1.18+bb+.08*math.cos(2*PI*(t-.25)/.5)))).lerp(tl@Vector((.46,-.10,-.16)),rh)
        if run: near=tl@Vector((-.42,-.26,-.12)); far=tl@Vector((.46,-.12,-.16))
        Bm=s.body.matrix_world
        for i,(hd,sx) in enumerate(((near,-.27),(far,.27))):
            a,cu,ho=s.arm[i]; sh=Bm@Vector((sx,-.02,1.10)); v=hd-sh; el=(sh+hd)/2+Vector((-.05,-.05 if i==0 else .05,-.16 if v.length<1.0 else -.05)); wr=hd-(hd-el).normalized()*.06; s.limb(a,[sh,el,wr],[.115,.12,.132],18,16); dd=(hd-el).normalized(); Q=dd.to_track_quat('Z','Y').to_matrix().to_4x4(); cu.matrix_world=Matrix.Translation(wr)@Q; ho.matrix_world=Matrix.Translation(hd-dd*.02)@Q@Matrix.Rotation(PI if i else 0,4,'Z')
