"""Clay in code: build lumpy hand-made shapes for Blender. Everything is a plain mesh, sized in scene units (z up, camera looks along +y)."""
import bpy,math,random,numpy as np,os
from mathutils import Vector,Matrix,Quaternion
PI=math.pi
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
# ---------------------------------------------------------------- numpy mesh pieces: (verts, faces)
def grid_faces(n,m,close=False,off=0):
    f=[]; 
    for i in range(n-1):
        for j in range(m if close else m-1): a,b=i*m+j,i*m+(j+1)%m; f.append((off+a,off+b,off+b+m,off+a+m))
    return f
def sphere(r,c=(0,0,0),seg=40,ring=26):
    rx,ry,rz=(r,)*3 if np.isscalar(r) else r; v=[(0,0,-1)]
    for i in range(1,ring): a=PI*i/ring; v+= [(math.sin(a)*math.cos(2*PI*j/seg),math.sin(a)*math.sin(2*PI*j/seg),-math.cos(a)) for j in range(seg)]
    v.append((0,0,1)); f=[(0,1+(j+1)%seg,1+j) for j in range(seg)]+grid_faces(ring-1,seg,True,1); o=1+(ring-2)*seg; f+=[(o+j,o+(j+1)%seg,len(v)-1) for j in range(seg)]
    return np.array(v)*(rx,ry,rz)+np.array(c),f
def lathe(prof,seg=48,sx=1,sy=1,c=(0,0,0)):
    v=[]; 
    for r,z in prof: v+=[(r*sx*math.cos(2*PI*j/seg),r*sy*math.sin(2*PI*j/seg),z) for j in range(seg)]
    n=len(prof); f=grid_faces(n,seg,True); v+=[(0,0,prof[0][1]),(0,0,prof[-1][1])]; a,b=n*seg,n*seg+1
    f+=[(a,(j+1)%seg,j) for j in range(seg)]+[(b,(n-1)*seg+j,(n-1)*seg+(j+1)%seg) for j in range(seg)]; return np.array(v)+np.array(c),f
def smooth_path(P,n=20):  # Catmull-Rom through the points
    P=np.array(P,float); 
    if len(P)==2: return P[0]+(P[1]-P[0])*np.linspace(0,1,n)[:,None]
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]; S=len(P)-1
    for k in range(n):
        u=k/(n-1)*S; i=min(int(u),S-1); t=u-i; a,b,c,d=Q[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def tube(P,R,seg=16,n=None,cap=True,flat=1,closed=False):
    P=np.array(P,float) if n is None else smooth_path(P,n); m=len(P); R=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(R)),R) if not np.isscalar(R) else np.full(m,R)
    T=np.gradient(P,axis=0) if not closed else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    u=np.cross(T[0],(0,0,1.)); 
    if np.linalg.norm(u)<.05: u=np.cross(T[0],(0,1.,0))
    u/=np.linalg.norm(u); rows=[]; Pn=list(P); Rn=list(R); Tn=list(T)
    if cap and not closed:  # round ends
        for a in (.35,.7,.94): Pn.insert(0,P[0]-T[0]*R[0]*a*.9); Rn.insert(0,R[0]*math.sqrt(1-a*a)); Tn.insert(0,T[0]); Pn.append(P[-1]+T[-1]*R[-1]*a*.9); Rn.append(R[-1]*math.sqrt(1-a*a)); Tn.append(T[-1])
    for p,r,t in zip(Pn,Rn,Tn):
        u=u-t*np.dot(u,t); u/=np.linalg.norm(u)+1e-9; w=np.cross(t,u); a=np.arange(seg)*2*PI/seg; rows.append(p+r*(np.cos(a)[:,None]*u*flat+np.sin(a)[:,None]*w))
    v=np.vstack(rows); k=len(rows); f=grid_faces(k,seg,True)
    if closed: f+=[((k-1)*seg+j,(k-1)*seg+(j+1)%seg,(j+1)%seg,j) for j in range(seg)]
    else: v=np.vstack([v,Pn[0],Pn[-1]]); a,b=k*seg,k*seg+1; f+=[(a,(j+1)%seg,j) for j in range(seg)]+[(b,(k-1)*seg+j,(k-1)*seg+(j+1)%seg) for j in range(seg)]
    return v,f
def ring(R,r,c=(0,0,0),axis='z',seg=48,ts=12,sx=1,sy=1):
    a=np.arange(seg)*2*PI/seg; P=np.stack([np.cos(a)*R*sx,np.sin(a)*R*sy,a*0],1)
    if axis=='y': P=P[:,[0,2,1]]
    if axis=='x': P=P[:,[2,0,1]]
    return tube(P+np.array(c),r,ts,closed=True)
def rbox(s,r=.05,c=(0,0,0),m=6,k=4):  # box with rounded edges, size s
    h=np.array(s)/2; r=min(r,*(h*.98)); V=[];F=[]
    def ax(H): return np.unique(np.round(np.concatenate([-H+r*(1-np.tan(np.linspace(PI/4,0,k+1))),np.linspace(-H+r,H-r,max(2,m)),H-r*(1-np.tan(np.linspace(0,PI/4,k+1)))]),6))
    A=[ax(q) for q in h]
    for d in range(3):
        e,g=(d+1)%3,(d+2)%3
        for sg in (-1,1):
            u,w=np.meshgrid(A[e],A[g],indexing='ij'); p=np.zeros((*u.shape,3)); p[...,e]=u; p[...,g]=w; p[...,d]=sg*h[d]; q=np.clip(p,-(h-r),h-r); dd=p-q; dd/=np.linalg.norm(dd,axis=-1)[...,None]+1e-12; o=sum(len(x) for x in V); V.append((q+dd*r).reshape(-1,3))
            ff=grid_faces(u.shape[0],u.shape[1],False,o); F+=[x if sg<0 else x[::-1] for x in ff] if True else ff
    v=np.vstack(V); key,inv=np.unique(np.round(v,5),axis=0,return_inverse=True); inv=inv.ravel(); F=[tuple(dict.fromkeys(int(inv[i]) for i in f)) for f in F]; F=[f[::-1] for f in F if len(f)>2]; return key+np.array(c),F
def rot(m,ang,axis='z',c=(0,0,0)): v,f=m; R=np.array(Matrix.Rotation(ang,3,axis.upper())); c=np.array(c); return (v-c)@R.T+c,f
def mv(m,d): return m[0]+np.array(d),m[1]
def scl(m,s): return m[0]*np.array(s),m[1]
def join(*ms):
    V=[];F=[];o=0
    for v,f in ms: V.append(v); F+=[tuple(i+o for i in x) for x in f]; o+=len(v)
    return np.vstack(V),F
# ---------------------------------------------------------------- noise, objects
_rs=np.random.RandomState(5); _K=_rs.normal(size=(24,3)); _K/=np.linalg.norm(_K,axis=1)[:,None]; _K*=_rs.uniform(.6,1.6,(24,1)); _PH=_rs.uniform(0,7,(24,))
def wob(p,fr=1.,seed=0): 
    i=(np.arange(12)+seed*5)%24; return np.sin(p@(_K[i]*fr*2*PI).T+_PH[i]+seed*1.7).sum(1)/4.2
def mesh(name,m):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in m[0]],[],m[1]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update(); return me
def normals(me): n=np.zeros(len(me.vertices)*3); me.vertex_normals.foreach_get('vector',n); return n.reshape(-1,3)
def lump(me,amp=.012,fr=1.6,seed=0,fine=.35):
    n=len(me.vertices); v=np.zeros(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); N=normals(me); d=wob(v,fr,seed)*amp+wob(v,fr*3.1,seed+1)*amp*fine; me.vertices.foreach_set('co',(v+N*d[:,None]).ravel()); me.update()
def ob(name,m,mat=None,parent=None,loc=None,lumps=.012,fr=1.6,seed=None,col=None):
    me=m if isinstance(m,bpy.types.Mesh) else mesh(name,m); seed=seed if seed is not None else sum(map(ord,name))%19
    if lumps: lump(me,lumps,fr,seed)
    o=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(o)
    if mat: me.materials.clear(); me.materials.append(mat)
    if parent: o.parent=parent
    if loc is not None: o.location=loc
    return o
def fuse(name,ms,vox=.03,smooth=6,fac=.5):  # press the pieces together into one lump of clay
    me=mesh('t',join(*ms)); o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    if smooth: s=o.modifiers.new('s','SMOOTH'); s.factor=fac; s.iterations=smooth
    dg=bpy.context.evaluated_depsgraph_get(); out=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); out.name=name; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return out
def flat(name,polys,depth=.06,bev=.03,res=3,vox=None):  # a cut-out sheet of clay from 2D outlines (x,z), front towards the camera
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2; cu.bevel_depth=bev; cu.bevel_resolution=res
    for P in polys:
        s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=(p[0],p[1],0,1)
    return cur2mesh(name,cu,vox)
def cur2mesh(name,cu,vox=None,rotx=True):
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o)
    if vox: r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=3
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.name=name
    if rotx: me.transform(Matrix.Rotation(PI/2,4,'X'))
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
def text(name,s,font,size=1,ext=.05,bev=.02,vox=None,align='CENTER'):
    cu=bpy.data.curves.new(name,'FONT'); cu.body=s; cu.font=font; cu.size=size; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=3; cu.align_x=align; cu.align_y='CENTER'; return cur2mesh(name,cu,vox)
def empty(name,parent=None,loc=(0,0,0)): o=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(o); o.parent=parent; o.location=loc; return o
# ---------------------------------------------------------------- clay surface: fingerprints, dents and grain in one tileable picture
def print_map(path,N=1024,seed=3):
    if os.path.exists(path): return
    rs=np.random.RandomState(seed)
    def tn(f,s):  # tileable noise with energy near f cycles per tile
        r=np.random.RandomState(s); F=np.fft.fft2(r.normal(size=(N,N))); k=np.hypot(np.fft.fftfreq(N)[:,None]*N,np.fft.fftfreq(N)*N); x=np.fft.ifft2(F*np.exp(-((k-f)/(f*.55))**2)).real; return x/x.std()
    H=tn(5,1)*.36+tn(16,2)*.14+tn(60,3)*.045+tn(200,4)*.035; y,x=np.mgrid[0:N,0:N].astype(float); w1,w2=tn(4,5),tn(9,6)
    for i in range(34):
        cx,cy=rs.uniform(0,N,2); a=rs.uniform(0,PI); u=(x-cx+N/2)%N-N/2; v=(y-cy+N/2)%N-N/2; U=u*math.cos(a)+v*math.sin(a); V=-u*math.sin(a)+v*math.cos(a); rx,ry=rs.uniform(74,112),rs.uniform(100,150); q=(U/rx)**2+(V/ry)**2; m=np.clip(1-q,0,1)**.6
        if not m.any(): continue
        kind=i%3; per=rs.uniform(12.5,16.5); ph=np.hypot(U,V*.72+(0 if kind else 30))+7*w2 if kind<2 else np.abs(U)*.55+np.hypot(U*.6,V+60)*.8+6*w2
        H+=m*(np.sin(2*PI*ph/per)*.17-.20*(1-q.clip(0,1)))*rs.uniform(.5,1.05)
    for i in range(40):  # tool scratches
        cx,cy=rs.uniform(0,N,2); a=rs.uniform(0,PI); u=(x-cx+N/2)%N-N/2; v=(y-cy+N/2)%N-N/2; U=u*math.cos(a)+v*math.sin(a)+2*w1; V=-u*math.sin(a)+v*math.cos(a); H-=.22*np.exp(-(U/2.4)**2-(V/rs.uniform(24,70))**2)
    g=lambda z:np.clip((z-z.mean())/(z.std()*6)+.5,0,1); G=g(tn(3,8)*.7+tn(11,9)*.4+tn(40,10)*.12)
    im=bpy.data.images.new('p',N,N,alpha=False,float_buffer=False); im.colorspace_settings.name='Non-Color'; px=np.stack([g(H),G,G*0,G*0+1],-1).astype(np.float32); im.pixels.foreach_set(px.ravel()); im.filepath_raw=path; im.file_format='PNG'; im.save(); bpy.data.images.remove(im)
MATS={}
def clay(name,col,rough=.5,metal=0,bump=.5,scale=.5,emit=0,boil=0,var=.16,spec=.45,sss=0,coat=0):
    if name in MATS: return MATS[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; c=srgb(col) if isinstance(col,str) else col
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.12,.05,.03); b.inputs['Subsurface Scale'].default_value=.6
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; mp.inputs['Location'].default_value=[(sum(map(ord,name))*k)%7*.37 for k in (1,3,5)]
    im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images['clayprint']; im.projection='BOX'; im.projection_blend=.3; sp=nt.nodes.new('ShaderNodeSeparateColor'); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.05*(.5/scale)
    L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],im.inputs[0]); L(im.outputs[0],sp.inputs[0]); L(sp.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; A,B=[i for i in mx.inputs if i.type=='RGBA'][:2]; A.default_value=(*[x*(1-var*1.6) for x in c],1); B.default_value=(*[min(1,x*(1+var)+var*.02) for x in c],1); L(sp.outputs[1],mx.inputs[0]); L([o for o in mx.outputs if o.type=='RGBA'][0],b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    m['boil']=boil; MATS[name]=m; return m
def boil(seed):  # the animator's fingers touched it again
    r=random.Random(seed)
    for m in MATS.values():
        if m.get('boil'): n=[x for x in m.node_tree.nodes if x.type=='MAPPING'][0]; n.inputs['Location'].default_value=[r.random()*3 for _ in range(3)]
