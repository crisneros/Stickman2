"""Low-poly 3D cartoon kit for Blender (bpy): flat-shaded parts, a hinged character rig, snappy animation helpers."""
import bpy, bmesh, math, random, os
from mathutils import Vector
R = math.radians
FONT = None

def hexc(h):
    h = h.lstrip('#'); h = h if len(h) == 6 else ''.join(a+a for a in h); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)

_m = {}
def mat(col, emit=0, rough=.9, metal=0):
    k = (col, emit, rough, metal)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(col); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = .15 if not metal else .5
    if emit:
        b.inputs['Emission Color'].default_value = hexc(col); b.inputs['Emission Strength'].default_value = emit
    _m[k] = m; return m
GOLD = dict(rough=.35, metal=.55, emit=.12)

def reset(world='#9fb4c8', amb=.55):
    global FONT
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
    s = bpy.context.scene
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    out = w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(bg.outputs[0], out.inputs[0])
    bg.inputs[0].default_value = hexc(world); bg.inputs[1].default_value = amb
    FONT = bpy.data.fonts.load(os.environ['LP_FONT'])
    return s

def link(o, par=None, loc=(0,0,0), rot=(0,0,0)):
    bpy.context.scene.collection.objects.link(o)
    if par is not None: o.parent = par
    o.location = loc; o.rotation_euler = [R(a) for a in rot]; return o

def empty(par=None, loc=(0,0,0), rot=(0,0,0)):
    return link(bpy.data.objects.new('e', None), par, loc, rot)

def mesh(verts, faces, col, par=None, loc=(0,0,0), rot=(0,0,0), **k):
    me = bpy.data.meshes.new('m'); me.from_pydata(verts, [], faces)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    me.materials.append(col if not isinstance(col, str) else mat(col, **k))
    return link(bpy.data.objects.new('o', me), par, loc, rot)

def box(size, col, par=None, loc=(0,0,0), rot=(0,0,0), top=1., pivot=(0,0,0), topy=None, **k):
    """size x,y,z; top = taper of the upper face; pivot in half sizes (0,0,1) puts the origin on the bottom face"""
    x, y, z = [s/2 for s in size]; ty = top if topy is None else topy
    v = [(sx*x*(top if sz > 0 else 1)+pivot[0]*x, sy*y*(ty if sz > 0 else 1)+pivot[1]*y, sz*z+pivot[2]*z)
         for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]
    return mesh(v, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], col, par, loc, rot, **k)

def cyl(r, h, col, par=None, loc=(0,0,0), rot=(0,0,0), n=8, r2=None, **k):
    r2 = r if r2 is None else r2
    v = [(rr*math.cos(2*math.pi*(i+.5)/n), rr*math.sin(2*math.pi*(i+.5)/n), z) for rr, z in ((r, -h/2), (r2, h/2)) for i in range(n)]
    f = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2*n))]
    return mesh(v, f, col, par, loc, rot, **k)

def ico(size, col, par=None, loc=(0,0,0), rot=(0,0,0), sub=1, jit=0, seed=1, cut=None, warp=None, **k):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    rn = random.Random(seed)
    if cut: bmesh.ops.delete(bm, geom=[v for v in bm.verts if cut(v.co)], context='VERTS')
    sz = (size,)*3 if not hasattr(size, '__len__') else size
    for v in bm.verts:
        if jit: v.co *= 1+rn.uniform(-jit, jit)
        if warp: v.co = Vector(warp(v.co))
        v.co = Vector((v.co.x*sz[0], v.co.y*sz[1], v.co.z*sz[2]))
    me = bpy.data.meshes.new('i'); bm.to_mesh(me); bm.free()
    me.materials.append(mat(col, **k))
    return link(bpy.data.objects.new('i', me), par, loc, rot)

def text(s, size, col, par=None, loc=(0,0,0), rot=(90,0,0), align='CENTER', **k):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.font = FONT
    c.align_x = align; c.align_y = 'CENTER'; c.extrude = .002; c.materials.append(mat(col, **k))
    return link(bpy.data.objects.new('t', c), par, loc, rot)

def area(loc, tgt, power, size=2, col='#fff1dc'):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power; l.size = size; l.color = hexc(col)[:3]
    o = link(bpy.data.objects.new('a', l), None, loc); look(o, tgt); return o
def sun(rot, power, col='#fff3df', ang=6):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = power; l.angle = R(ang); l.color = hexc(col)[:3]
    return link(bpy.data.objects.new('s', l), None, (0, 0, 10), rot)
def point(loc, power, col='#ffd9a0', r=.15, par=None):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = power; l.shadow_soft_size = r; l.color = hexc(col)[:3]
    return link(bpy.data.objects.new('p', l), par, loc)
def look(o, tgt):
    o.rotation_euler = (Vector(tgt)-Vector(o.location)).to_track_quat('-Z', 'Y').to_euler()

class Cam:
    def __init__(s, lens=40, fstop=None):
        d = bpy.data.cameras.new('c'); d.sensor_fit = 'VERTICAL'; d.sensor_height = 36; d.lens = lens
        s.o = link(bpy.data.objects.new('c', d)); s.d = d; bpy.context.scene.camera = s.o
        if fstop: d.dof.use_dof = True; d.dof.aperture_fstop = fstop
    def at(s, loc, tgt, roll=0, lens=None):
        s.o.location = loc; look(s.o, tgt); s.o.rotation_euler.rotate_axis('Z', R(roll))
        if lens: s.d.lens = lens
        s.d.dof.focus_distance = (Vector(tgt)-Vector(loc)).length

    def go(s, t, D, a, b, tgt, roll=0): s.at(lerp(t, a, b, 0, D), tgt, roll)

def clamp(x): return max(0, min(1, x))
def snap(t, keys, d=.16):
    """piecewise hold values with a fast, slightly overshooting move at each key: [(t0,v0),(t1,v1)...]"""
    v = keys[0][1]
    for t1, v1 in keys[1:]:
        if t <= t1: break
        p = clamp((t-t1)/d); e = 1+2.2*(p-1)**3+1.2*(p-1)**2
        v = tuple(a+(b-a)*e for a, b in zip(v, v1)) if hasattr(v, '__len__') else v+(v1-v)*e
    return v
def lerp(t, a, b, t0, t1):
    p = clamp((t-t0)/(t1-t0)); p = p*p*(3-2*p)
    return tuple(x+(y-x)*p for x, y in zip(a, b)) if hasattr(a, '__len__') else a+(b-a)*p

class Char:
    """Faces -Y, feet at z=0, about 1.85 tall. side +1 = screen right when seen from the front."""
    def __init__(s, skin='#e8b48f', shirt='#3f9a5c', pants='#4a5068', shoes='#f2efe8', hair='#b5502a', style='spiky',
                 loc=(0,0,0), rz=0, sleeve='short', robe=False, hood=False, iris='#101014', brow=None):
        s.skin = skin; s.hairc = hair; brow = brow or hair
        s.root = empty(None, loc, (0,0,rz)); s.base = Vector(loc); s.rz = rz
        s.hip = empty(s.root, (0,0,.86))
        s.leg, s.shin, s.arm, s.fore, s.hand = {}, {}, {}, {}, {}
        for d in (-1, 1):
            if not robe:
                s.leg[d] = empty(s.hip, (.105*d, 0, 0))
                box((.16,.17,.44), pants, s.leg[d], pivot=(0,0,-1), top=1.08)
                s.shin[d] = empty(s.leg[d], (0,0,-.43))
                box((.14,.15,.40), pants, s.shin[d], pivot=(0,0,-1), top=1.1)
                box((.14,.27,.08), shoes, s.shin[d], (0,-.05,-.39), top=.85)
        s.tor = empty(s.hip, (0,0,-.04))
        if robe:
            box((.74,.5,.86), shirt, s.hip, (0,0,-.43), top=.72)
        else: box((.40,.25,.12), pants, s.hip, (0,0,.0))
        box((.44,.27,.60), shirt, s.tor, pivot=(0,0,1), top=1.16, topy=1.)
        if hood:
            box((.40,.16,.12), shirt, s.tor, (0,.12,.61), (12,0,0), top=.8)
            for d in (-1,1): box((.014,.012,.15), '#f4f1ea', s.tor, (.055*d,-.142,.50))
            box((.27,.03,.15), shirt, s.tor, (0,-.145,.15), top=.75)
        for d in (-1, 1):
            s.arm[d] = empty(s.tor, (.275*d, 0, .54))
            ico((.105,.11,.11), shirt, s.arm[d], (0,0,-.01), sub=1)
            box((.135,.145,.21 if sleeve == 'short' else .31), shirt, s.arm[d], pivot=(0,0,-1), top=.95)
            box((.095,.1,.31), skin, s.arm[d], pivot=(0,0,-1))
            s.fore[d] = empty(s.arm[d], (0,0,-.30))
            box((.09,.095,.27), skin, s.fore[d], pivot=(0,0,-1), top=1.1)
            if sleeve == 'long': box((.125,.13,.24), shirt, s.fore[d], pivot=(0,0,-1))
            s.hand[d] = empty(s.fore[d], (0,0,-.27))
            box((.10,.065,.12), skin, s.hand[d], (0,0,-.05), top=.85)
            box((.035,.05,.085), skin, s.hand[d], (-.06*d,-.02,-.03), (0,18*d,0))
        cyl(.075, .16, skin, s.tor, (0,0,.66), n=6)
        s.neck = empty(s.tor, (0,0,.70)); H = s.head = empty(s.neck, (0,0,.22))
        ico((.235,.225,.265), skin, H, sub=2, jit=.018, seed=4,
            warp=lambda c: (c.x*(1-.20*max(0,-c.z)), c.y*(1-.10*max(0,-c.z)), c.z))
        for d in (-1, 1): box((.05,.07,.12), skin, H, (.235*d,.02,-.01), (0,14*d,0), top=1.2)
        mesh([(-.045,0,0),(.045,0,0),(0,-.085,-.005),(0,.0,.085)], [(0,1,2),(0,2,3),(1,3,2),(0,3,1)], skin, H, (0,-.215,-.055))
        s.eye, s.pup, s.brow = {}, {}, {}
        for d in (-1, 1):
            e = s.eye[d] = empty(H, (.098*d,-.208,.045), (0,0,13*d))
            cyl(.066, .05, '#f4f4f2', e, rot=(90,0,0))
            p = s.pup[d] = empty(e, (0,-.027,0)); cyl(.031, .012, iris, p, rot=(90,0,0))
            b = s.brow[d] = empty(H, (.098*d,-.235,.145)); box((.115,.035,.028), brow, b)
        s.mouth = empty(H, (0,-.212,-.125), (-8,0,0)); box((.12,.05,.07), '#6e1420', s.mouth)
        if style: s.hair(style, hair)
        s.t_blink = random.Random(hash(skin+shirt) % 99).uniform(0, 2)

    def hair(s, style, col, par=None):
        H = par or s.head; out = []
        def cutf(c): return c.z < (.52 if c.y < -.25 else (.05 if c.y < .35 else -.45))
        if style in ('spiky', 'short', 'afro', 'bald'):
            j, k = {'spiky': (.05,1.1), 'short': (.03,1.08), 'afro': (.07,1.42), 'bald': (.03,1.07)}[style]
            cf = cutf if style != 'bald' else (lambda c: c.z > .35 or c.z < -.35 or c.y < .0)
            o = ico((.235*k,.235*k,.265*k), col, H, (0,.008,.012), sub=2, jit=j, seed=7, cut=cf); out.append(o)
            sm = o.modifiers.new('s', 'SOLIDIFY'); sm.thickness = .03; sm.offset = -1
        if style == 'spiky':
            for i, (x, y, a, b) in enumerate([(-.13,-.15,-25,-28),(-.03,-.18,-32,-6),(.08,-.17,-28,14),(.16,-.08,-8,34),(-.17,-.02,0,-36),(0,0,-6,4),(.07,.1,14,16),(-.08,.1,14,-16)]):
                out.append(cyl(.075, .17, col, H, (x, y, .235-.5*(abs(x)*.35)), (a*-1, b, 0), n=5, r2=.008))
        if style == 'bangs':
            o = ico((.265,.265,.30), col, H, (0,.02,.01), sub=2, jit=.02, seed=3, cut=lambda c: c.y < -.45 and c.z < .5); out.append(o)
            o.modifiers.new('s', 'SOLIDIFY').thickness = .03
            out.append(box((.50,.12,.42), col, H, (0,.15,-.2), top=1.05))
        if style == 'judge':
            for z in range(4):
                for d in (-1, 1): out.append(cyl(.06, .15, col, H, (.25*d,-.02+.02*z,.10-.11*z), (0,90,90), n=8))
            o = ico((.27,.27,.30), col, H, (0,.01,.02), sub=2, jit=.04, seed=3, cut=cutf); out.append(o)
            o.modifiers.new('s', 'SOLIDIFY').thickness = .035
            for z in range(3): out.append(cyl(.055, .22-.03*z, col, H, (0,-.10+.08*z,.28+.02*z), (0,90,0), n=8))
        return out
    def beard(s, col, big=False):
        o = ico((.215,.2,.26 if big else .2), col, s.head, (0,-.045,-.13), sub=2, jit=.05, seed=5,
                cut=lambda c: c.z > .12 or (c.y > .35), warp=lambda c: (c.x*(1+.35*c.z), c.y, c.z))
        b = box((.17,.05,.045), col, s.head, (0,-.235,-.075), top=.7); return [o, b]
    def stache(s, col):
        for d in (-1,1): box((.11,.045,.035), col, s.head, (.05*d,-.235,-.085), (0,-16*-d,0), top=.9)
    def hat(s, col, band):
        o = cyl(.33, .11, col, s.head, (0,.0,.125), n=10, r2=.25); c = cyl(.255, .17, col, s.head, (0,0,.25), n=10, r2=.225)
        b = cyl(.262, .05, band, s.head, (0,0,.19), n=10); return [o, c, b]
    def shades(s, col='#15151b'):
        g = empty(s.head, (0,-.262,.045))
        for d in (-1,1):
            box((.155,.03,.10), col, g, (.092*d,0,0), (0,0,10*d), top=1.15, rough=.25)
            box((.02,.27,.025), col, g, (.205*d,.14,.02))
        box((.06,.025,.025), col, g, (0,-.01,.025)); return g
    def fingers(s, d):  # open hand: never one raised finger, it reads as a rude gesture
        for i in range(4): box((.024,.034,(.085,.10,.095,.075)[i]), s.skin, s.hand[d], (-.045*d+.03*i*d,-.01,-.135), (0,(8-5*i)*d,0), top=1.05)
    def finger(s, d): box((.034,.034,.11), s.skin, s.hand[d], (.0,-.01,-.15), top=1.1)
    def chain(s):
        for i in range(9):
            a = R(200+i*17.5); box((.045,.03,.045), '#f3b62b', s.tor, (.155*math.cos(a), -.158, .60+.21*math.sin(a)), (0,-math.degrees(a),0), **GOLD)
        box((.10,.03,.10), '#f3b62b', s.tor, (0,-.165,.36), (0,45,0), **GOLD); text('$', .1, '#7a4b00', s.tor, (0,-.185,.36))

    # ---- posing
    def a(s, d, fwd=0, out=6, elbow=10, tw=0, hand=0, inn=0):
        s.arm[d].rotation_euler = (R(-fwd), R(-out*d), R(tw*d)); s.fore[d].rotation_euler = (R(-elbow), R(inn*d), 0); s.hand[d].rotation_euler = (R(-hand), 0, 0)
    def l(s, d, fwd=0, knee=0, out=0):
        s.leg[d].rotation_euler = (R(-fwd), R(-out*d), 0); s.shin[d].rotation_euler = (R(knee), 0, 0)
    def face(s, t, talk=0, brow=0, by=0, look=(0,0), blink=True, eye=1, tilt=0, yaw=0, nod=0):
        """brow>0 angry, <0 worried"""
        m = talk; s.mouth.scale = (1-.18*m, 1, .35+1.75*m); s.mouth.location.z = -.125-.03*m
        s.mouth.rotation_euler = (R(-8), R(5*math.sin(t*9)*m), 0)
        b = 1
        if blink:
            q = (t+s.t_blink) % 2.3
            if q < .1: b = .12
        for d in (-1, 1):
            s.eye[d].scale = (eye, 1, eye*b); s.pup[d].location = (look[0]*.03, -.027, look[1]*.03)
            s.brow[d].rotation_euler = (0, R(-brow*d), 0); s.brow[d].location.z = .145+by-.012*(brow > 0)
        s.head.rotation_euler = (R(nod+3*m), R(tilt+1.5*math.sin(t*5)), R(yaw))
    def idle(s, t, amp=1):
        s.tor.rotation_euler = (0, R(amp*1.2*math.sin(t*3.1)), 0); s.hip.location.z = .86+amp*.006*math.sin(t*6.2)
    def walk(s, t, sp=7.5, am=28):
        p = math.sin(t*sp)
        for d in (-1, 1): s.l(d, am*p*d, 22*max(0, -math.cos(t*sp)*d)); s.a(d, -am*p*d, 5, 16)
        s.hip.location.z = .86-.03*abs(p); s.tor.rotation_euler = (R(4), R(3*p), 0)

def bill(n, par, loc=(0,0,0), rot=(0,0,0), sc=1):
    e = empty(par, loc, rot); e.scale = (sc,)*3
    box((.34,.008,.16), '#8fc78a', e); box((.30,.012,.125), '#b9e0b0', e); cyl(.045, .014, '#6fae6c', e, rot=(90,0,0), n=10)
    for x, z in ((-.115,.035), (.115,-.035)): text(n, .055, '#24592c', e, (x,-.009,z))
    text(n, .075, '#1d4a25', e, (0,-.011,0)); return e
