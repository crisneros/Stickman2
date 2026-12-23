"""Look 1: clay stop-motion. python clay.py outdir frames(e.g. 0-143 or 12,50) percent samples [sign]   (Blender's Cycles, processor only)
sign = a second pass with only the patch around the PRICELESS sign, sharper and with more samples, plus sign.json with its place in the picture"""
import sys,json,time,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
from claykit import *
out,fr,pct,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); TMP=os.environ['CLAY_TMP']; os.makedirs(out,exist_ok=True)
MAP=TMP+'/print.png'; print_map(MAP); im=bpy.data.images.load(MAP); im.name='clayprint'; im.colorspace_settings.name='Non-Color'
from claywren import *; from clayhouse import *; from bpy_extras.object_utils import world_to_camera_view
J=json.load(open(HERE+'/chor.json')); font=bpy.data.fonts.load(TMP+'/fred.ttf'); t0=time.time(); W=Wren(); H=House(font); s=bpy.context.scene; print('built',round(time.time()-t0,1),flush=True)
def light(kind,e,col,size=1,loc=(0,0,0),tgt=None,**k):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    else: l.shadow_soft_size=size
    for a,b in k.items(): setattr(l,a,b)
    o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=loc
    if tgt: aim(o,tgt)
    return o
def aim(o,tgt): o.rotation_euler=(Vector(tgt)-o.location).to_track_quat('-Z','Y').to_euler()
# night: a big blue moon box from the left, a cool edge light from behind, the moon through the window, and the flashlight doing the talking
moon=light('AREA',225,(.34,.48,1),4.5); fill=light('AREA',62,(.62,.50,1),6); edge=light('AREA',95,(.45,.72,1),1.4); win=light('AREA',120,(.50,.68,1),1.5,(7.30,1.45,3.5),(7.1,-1.6,0)); W.lamp.energy=1500; W.lamp.spot_size=math.radians(40); W.lamp.spot_blend=.42
keyw=light('AREA',92,(1,.90,.78),2.2)  # a soft helper that only touches Wren and the toaster
col=bpy.data.collections.new('wren'); s.collection.children.link(col)
def tree(o): 
    yield o
    for c in o.children: yield from tree(c)
for r in [W.body,W.head,W.toast,W.torch]+[x for a in W.arm for x in a]+[l for l,_ in W.leg]+[b for _,b in W.leg]:
    for o in tree(r):
        if o.type=='MESH' and o.name not in col.objects: col.objects.link(o)
keyw.light_linking.receiver_collection=col; edge.light_linking.receiver_collection=col
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(.13,.18,.52,1); bg.inputs[1].default_value=.34
# dust in the beam: a soft glowing cone
n=48; v=[(0,0,0)]*0; rows=14; V=[]; 
for i in range(rows): z=i/(rows-1); V+=[(math.cos(a)*(.05+.95*z),math.sin(a)*(.05+.95*z),z) for a in np.arange(n)*2*PI/n]
cone=ob('cone',(np.array(V),grid_faces(rows,n,True)),lumps=0); m=bpy.data.materials.new('beam'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; o=N('ShaderNodeOutputMaterial'); ad=N('ShaderNodeAddShader'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeEmission'); em.inputs[0].default_value=(1,.80,.48,1); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0])
def M(op,a,b): x=N('ShaderNodeMath'); x.operation=op; [L(q,x.inputs[i]) if hasattr(q,'links') else setattr(x.inputs[i],'default_value',q) for i,q in enumerate((a,b))]; return x.outputs[0]
fa=M('POWER',M('SUBTRACT',1.,lw.outputs['Facing']),1.5); al=M('POWER',M('SUBTRACT',1.02,sp.outputs[2]),1.5); amp=M('MULTIPLY',M('MULTIPLY',fa,al),.16); L(amp,em.inputs[1]); L(tr.outputs[0],ad.inputs[0]); L(em.outputs[0],ad.inputs[1]); L(ad.outputs[0],o.inputs[0]); cone.data.materials.append(m)
for a in ('visible_shadow','visible_diffuse','visible_glossy','visible_transmission'): setattr(cone,a,False)
s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='BALANCED'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transparent_max_bounces=4; c.use_adaptive_sampling=False; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=3; c.sample_clamp_direct=0; c.blur_glossy=1; c.use_light_tree=False
s.render.use_persistent_data=True; s.render.resolution_x,s.render.resolution_y=1920,1080; s.render.resolution_percentage=pct; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=.25
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co; cam.lens=36*14/10.7; cam.dof.use_dof=True; cam.dof.aperture_fstop=.17; cam.clip_end=80
FR=range(int(fr.split('-')[0]),int(fr.split('-')[1])+1) if '-' in fr else [int(x) for x in fr.split(',')]
for k in FR:
    p=f'{out}/{k:04d}.png'
    if os.path.exists(p) and '-' in fr: continue
    f=J['frames'][k]; t=f['t']; r=random.Random(k*31+5); boil(k//2); W.pose(f,1); H.pose(s_:=f) if 0 else H.pose(f); C=f['cam']; dist=14/C['z']; co.location=(C['x'],Y0-dist,C['y']+.55); co.rotation_euler=(math.radians(90)-math.atan2(.55,dist),0,0); cam.dof.focus_distance=dist-.35
    fl=1+r.uniform(-.012,.012); moon.location=(C['x']-6.5,-6.5,7.5); aim(moon,(C['x'],.6,1.6)); moon.data.energy=225*fl; fill.location=(C['x']+6,-8,3.5); aim(fill,(C['x'],0,1.5)); edge.location=(f['x']+1.9,1.25,4.3); aim(edge,(f['x'],Y0,1.6)); keyw.location=(f['x']-1.2,-4.6,3.4); aim(keyw,(f['x']+.2,Y0,1.35))
    pos,d,tg=W.beam; pk=f['pocket']; dd=(tg-pos).length; sp_=max(24,min(58,math.degrees(2*math.atan(1.08/max(.6,dd)))+9)); W.lamp.spot_size=math.radians(sp_*(1-pk)+44*pk); W.lamp.energy=(205*max(1,dd)**1.9*(1-pk)+1250*pk)*fl; Ln=dd*(1-pk)+3.0*pk; w_=math.tan(W.lamp.spot_size/2*.86)*Ln; cone.matrix_world=Matrix.Translation(pos)@d.to_track_quat('Z','X').to_matrix().to_4x4()@Matrix.Diagonal((w_,w_,Ln*.98,1))
    if len(sys.argv)>5:   # only the patch around the sign
        bpy.context.view_layer.update(); q=[world_to_camera_view(s,co,Vector((11.2+u,WALL-.27,1.85+v))) for u in (-.80,.80) for v in (-.26,.26)]; bx=[min(v.x for v in q),max(v.x for v in q),min(v.y for v in q),max(v.y for v in q)]; bx=[max(0,min(1,v)) for v in bx]
        X0,X1,Y0_,Y1=round(bx[0]*1920),round(bx[1]*1920),round(bx[2]*1080),round(bx[3]*1080)
        if X1-X0<8 or Y1-Y0_<8: print('frame',k,'no sign',flush=True); continue
        c.samples=max(spp,32); cam.dof.aperture_fstop=.8; s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=X0/1920,X1/1920,Y0_/1080,Y1/1080; SG=out+'/sign.json'; j_=json.load(open(SG)) if os.path.exists(SG) else {}; j_[str(k)]=[X0,1080-Y1,X1-X0,Y1-Y0_]; json.dump(j_,open(SG,'w'))
    c.seed=k; s.render.filepath=p; q=time.time(); bpy.ops.render.render(write_still=True); print('frame',k,round(time.time()-q,1),flush=True)
