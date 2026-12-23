"""Clay lettering for look 1.  python claytext.py cap|card outdir percent samples [frames]   (same clay as clay.py; needs CLAY_TMP)
cap  = every caption word once in white and once in yellow clay, on transparent sheets, plus cap.json with their places
card = the title card: balls of clay that get squashed into '1 CLAY', 12 drawings a second"""
import sys,json,time,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
from claykit import *
mode,out,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); only=[int(q) for q in sys.argv[5].split(',')] if len(sys.argv)>5 else None; TMP=os.environ['CLAY_TMP']; os.makedirs(out,exist_ok=True)
MAP=TMP+'/print.png'; print_map(MAP); im=bpy.data.images.load(MAP); im.name='clayprint'; im.colorspace_settings.name='Non-Color'; font=bpy.data.fonts.load(TMP+'/fred.ttf'); s=bpy.context.scene
def light(kind,e,col,size,loc,tgt):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col; l.size=size; o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler(); return o
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.62,.9,1); bg.inputs[1].default_value=.35
s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='BALANCED'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=2; c.use_adaptive_sampling=False; s.render.use_persistent_data=True; s.render.resolution_percentage=pct; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=.25
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co; co.rotation_euler=(math.radians(90),0,0); cam.clip_end=80
def ext(me): v=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); return v.min(0),v.max(0)
def shot(p): s.render.filepath=p; q=time.time(); bpy.ops.render.render(write_still=True); print(os.path.basename(p),round(time.time()-q,1),flush=True)
H0=ext(text('h','H',font,1,.0,.0)); CAPH=H0[1][2]-H0[0][2]
if mode=='cap':
    L=json.load(open(HERE+'/chor.json'))['LINES']; words=sorted({w[0] for l in L for w in l['w']}); SZ=.56/CAPH; W=19.2; LS=ext(text('l','ll',font,SZ,0,0,align='LEFT')); l1=LS[1][0]-LS[0][0]; R=random.Random(4); TR=.052   # TR: a little air between the letters
    def adv(q): a=ext(text('q','l'+q+'l',font,SZ,0,0,align='LEFT')); return a[1][0]-a[0][0]-l1+TR*len(q)
    def glyph(q):   # slimmer outline first, so that the soft edge brings it back to the right weight
        cu=bpy.data.curves.new('g','FONT'); cu.body=q; cu.font=font; cu.size=SZ; cu.offset=-.020; cu.extrude=.055; cu.bevel_depth=.034; cu.bevel_resolution=3; cu.align_x='LEFT'; cu.align_y='CENTER'; return cur2mesh('g',cu,None)
    white=clay('cap_white','#FBF3E4',.5,bump=.55,scale=.9,boil=1,var=.07); yel=clay('cap_yel','#FFB81C',.46,bump=.55,scale=.9,boil=1,var=.10); x=.35; y=-.62; J={}; obs=[]
    base=text('b','x',font,SZ,0,0); BL=ext(base)[0][2]
    for w in words:
        wd_=adv(w); 
        if x+wd_>W-.35: x=.35; y-=1.12
        for j,ch_ in enumerate(w):
            if ch_==' ': continue
            a=adv(w[:j]) if j else 0; me=glyph(ch_)
            # put the letter where typesetting wants it, then tilt it like something laid down by hand
            o=ob('cap'+w+str(j),me,white,lumps=.007,fr=2.2,seed=(j*3+len(w))%19); o.location=(x+a,0,y+R.uniform(-.018,.018)); o.rotation_euler=(R.uniform(-.10,.10),R.uniform(-.045,.045),R.uniform(-.08,.08)); obs.append(o)
        J[w]=[round((x-.10)*100,1),round((-y-.62)*100,1),round((wd_+.2)*100,1),104]; x+=wd_+.42
    Hh=int((-y+.62)*100); s.render.resolution_x,s.render.resolution_y=1920,Hh; s.render.film_transparent=True; cam.type='ORTHO'; cam.ortho_scale=max(W,Hh/100) if Hh>1920 else W; co.location=(W/2,-12,-Hh/200)
    M_=(W/2,0,-Hh/200); light('AREA',11500,(1,.95,.86),7,(-4,-24,20),M_); light('AREA',5200,(1,.95,.88),7,(W+2,-26,14),M_); light('AREA',2400,(.5,.68,1),8,(W+6,-16,-22),M_)   # far away, so that every row is lit the same
    json.dump({'words':J,'size':[1920,Hh],'baseline':62},open(out+'/cap.json','w')); print(len(words),'words, sheet 1920 x',Hh,'cap height',CAPH,flush=True)
    for v in range(2):
        boil(50+v)
        for nm_,mt in (('w',white),('y',yel)):
            for o in obs: o.data.materials.clear(); o.data.materials.append(mt)
            shot(f'{out}/{nm_}{v}.png')
else:
    s.render.resolution_x,s.render.resolution_y=1920,1080; cam.lens=36*16/19.2; co.location=(0,-16,.15); co.rotation_euler=(math.radians(90-.5),0,0)
    wall=clay('wall','#2C4A94',.62,bump=.8,scale=.20,boil=0,var=.22); P=rbox((30,.5,18),.05,(0,1.05,0),40); ob('wall',P,wall,lumps=.10,fr=.22,seed=3)
    COL=[('#E2543E','C'),('#F4B52E','L'),('#6FB24C','A'),('#F39AA0','Y')]; ms=[clay('m'+q,h,.48,bump=.6,scale=.36,boil=1,var=.12) for h,q in COL]; red=clay('disc','#DB4A38',.5,bump=.6,scale=.36,boil=1); cream=clay('cream','#FBF1DD',.5,bump=.55,scale=.45,boil=1,var=.08)
    z1=1.68; disc=ob('disc',lathe([(1.28*q,-.0) for q in (0.001,)]+[(1.30*math.sin(a),.30-.30*math.cos(a)) for a in np.linspace(.2,PI-.25,16)],64),red,lumps=.035,fr=.7); disc.rotation_euler=(PI/2,0,0)
    dball=ob('dball',sphere(.78),red,lumps=.03,fr=.9); me=text('one','1',font,1.75/CAPH,.12,.08,.035); lo,hi=ext(me); one=ob('one',me,cream,lumps=.02,fr=1.3); one_c=(lo+hi)/2
    SZ=2.75/CAPH; LT=[];BA=[];X=[]; ws=[]
    for (h,q),m in zip(COL,ms): me=text('L'+q,q,font,SZ,.20,.13,.045); lo,hi=ext(me); me.transform(Matrix.Translation((-(lo[0]+hi[0])/2,0,-lo[2]))); LT.append(ob('L'+q,me,m,lumps=.035,fr=.8)); ws.append(hi[0]-lo[0]); BA.append(ob('B'+q,sphere(.95),m,lumps=.05,fr=.7))
    gap=.42; x=-(sum(ws)+gap*3)/2
    for w in ws: X.append(x+w/2); x+=w+gap
    zb=-3.42; rs=random.Random(8); bits=[]
    for i in range(15):   # leftovers from the clay box
        a=rs.uniform(0,2*PI); px=rs.choice([-1,1])*rs.uniform(6.9,9.1); pz=rs.uniform(-4.9,4.9); m=rs.choice(ms+[cream,red]); 
        o=ob('bit%d'%i,sphere(rs.uniform(.13,.34)) if i%3 else tube([(-.45,0,-.1),(-.1,0,.12),(.2,0,-.05),(.5,0,.1)],.11,12,14),m,lumps=.02,fr=1.5); o.location=(px,.62,pz); o.rotation_euler=(0,a,0); bits.append(o)
    light('AREA',1500,(1,.92,.80),4,(-6.5,-9,8.5),(0,0,0)); light('AREA',420,(.62,.76,1),7,(9,-9,1),(0,0,-.5)); light('AREA',260,(1,.86,.7),3,(2,-6,-7),(0,0,-1))
    def put(o,show,loc=(0,0,0),sx=1,sz=1,sy=1,ry=0): o.hide_render=not show; o.location=loc; o.scale=(sx,sy,sz); o.rotation_euler=(o.rotation_euler[0] if o is disc else 0,ry,0)
    # what the animator does to each lump: ball, squashed ball, tall letter, squashed letter, letter
    def state(k):
        a=k; put(dball,a<2,(0,.35,z1),*(((1,1,1) if a==0 else (1.42,.5,1.35)[:3]) if a<2 else (1,1,1))); 
        if a==1: dball.scale=(1.5,.42,1.5)
        disc.hide_render=a<2; q=1.10 if a==2 else .97 if a==3 else 1; disc.location=(0,.62,z1); disc.scale=(q,q,1); one.hide_render=a<2; one.location=(-one_c[0]*q,-.08,z1-one_c[2]*q); one.scale=(q,1,q)
        for i,o in enumerate(LT):
            u=a-(1+i*2-(i>1)*1); b=BA[i]; b.hide_render=not 0<=u<2; o.hide_render=u<2; b.location=(X[i],.3,zb+(1.9 if u==0 else .78)); b.scale=(1,1,1) if u==0 else (1.32,1,.78)
            sx,sz={2:(.84,1.20),3:(1.12,.88),4:(.97,1.04)}.get(u,(1,1)); r=random.Random(i*7+(k//2)*13); hop=0
            if u>4: d={15:(1.06,.93),16:(.97,1.05),21:(1.06,.93),22:(.97,1.05)}.get(k,(1,1)); sx*=d[0]; sz*=d[1]
            o.location=(X[i],.12,zb); o.scale=(sx,1,sz); o.rotation_euler=(0,(-.05,.03,-.02,.06)[i]+r.uniform(-.008,.008),0)
    for k in only or range(24):
        p=f'{out}/{k:04d}.png'
        if os.path.exists(p) and not only: continue
        state(k); boil(k//2); c.seed=k; shot(p)
