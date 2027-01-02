"""Shared cast, props and render runner. A short does: from studio import *; start(__file__); @shot(a,b) def s01(): ...; main()"""
import sys, os, math, json, random, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('LP_FONT', HERE+'/../shorts/lend20/fonts/ArchivoBlack.ttf')
from lowpoly import *
import numpy as np, soundfile as sf
FPS = 24; SH = {}; ENV = []
def start(f):
    x, sr = sf.read(os.path.dirname(os.path.abspath(f))+'/audio/v.wav'); W = sr//FPS
    e = np.array([np.sqrt((x[i:i+W]**2).mean()) for i in range(0, len(x), W)]); ENV.extend(np.clip(e/np.percentile(e, 92), 0, 1))
def borrow(short, *names):
    """reuse helpers (sets, props, characters) from another Short: borrow('lend20','court') puts them in the caller's module"""
    import ast, inspect
    g = inspect.stack()[1].frame.f_globals; f = f'{HERE}/../shorts/{short}/shots.py'; found = set()
    for n in ast.parse(open(f).read()).body:
        nm = getattr(n,'name',None) or (n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None)
        if nm in names: exec(compile(ast.Module([n], []), f, 'exec'), g); found.add(nm)
    assert found == set(names), set(names)-found
def env(T): i = int(T*FPS); return float(ENV[i]) if 0 <= i < len(ENV) else 0
def tk(T, *iv): return env(T) if any(a <= T <= b for a, b in iv) else 0
def shot(a, b):
    def d(f): SH[f.__name__] = (a, b, f); return f
    return d
def you(**k): 
    a = dict(shirt='#3f9a5c', hair='#c2562a', style='spiky', hood=True, sleeve='long', pants='#4a5575'); a.update(k); return Char(**a)
def you_old(**k):
    c = you(skin='#e2b596', hair='#dcdce0', style='bald', shirt='#7c6a58', hood=False, pants='#57524d', shoes='#3a3230', **k)
    c.beard('#dcdce0', True); return c
def homie(**k):
    a = dict(skin='#8a5a3c', shirt='#7b3fb5', pants='#7b3fb5', hair='#20140f', style='short', sleeve='long', shoes='#ffffff'); a.update(k)
    c = Char(**a); c.hat('#f2c230', '#20140f'); c.chain()
    for d in (-1,1): c.fingers(d)
    return c
def butler(**k):
    c = Char(skin='#f0c8a8', shirt='#23232b', pants='#23232b', hair='#8b8b92', style='short', sleeve='long', shoes='#111116', **k)
    box((.17,.02,.44), '#f5f5f5', c.tor, (0,-.137,.38), top=1.3); box((.12,.03,.05), '#c22f35', c.tor, (0,-.155,.55)); c.stache('#8b8b92'); return c
def judge(**k):
    c = Char(skin='#eab896', shirt='#1d1d26', hair='#e9e6dc', style='judge', sleeve='long', robe=True, **k)
    box((.16,.03,.2), '#f5f5f5', c.tor, (0,-.15,.50), top=.7)
    return c
def lawyer(**k):
    c = Char(skin='#c98d63', shirt='#3b4257', pants='#3b4257', hair='#2b1b14', style='bangs', sleeve='long', shoes='#1a1a1f', **k)
    for d in (-1,1): 
        g = cyl(.082, .02, '#22222a', c.head, (.098*d,-.235,.045), (90,0,13*d), n=8)
        b = g.modifiers.new('w','WIREFRAME'); b.thickness=.02
    box((.14,.02,.4), '#f5f5f5', c.tor, (0,-.138,.40), top=1.4); box((.05,.03,.3), '#2f7fd8', c.tor, (0,-.15,.40), top=.7); return c

def room(wall, floor, w=5, d=5, h=3.2, ceil='#b9b4ab', base='#efe9dc', back=2):
    box((w*2,.1,h), wall, None, (0,back,h/2)); box((w*2,d*2,.1), floor, None, (0,0,-.05)); box((w*2,.14,.16), base, None, (0,back-.03,.08))
    for s in (-1,1): box((.1,d*2,h), wall, None, (w*s*.55,0,h/2))
def phone(par, loc, rot=(0,0,0), sc=1):
    e = empty(par, loc, rot); e.scale = (sc,)*3; box((.11,.016,.2), '#1b1b22', e); box((.098,.004,.18), '#cfe6ff', e, (0,-.01,0), emit=1.4); return e
def sit(c):
    for d in (-1,1): c.l(d, 88, 86, 5)
def phoneui(bg='#eef1f6'):
    reset('#5d6f94', .9); e = empty(); box((1.36,.12,2.6), '#17171d', e, top=1); box((1.26,.02,2.5), bg, e, (0,-.06,0), emit=.25)
    area((1,-3,2), (0,0,0), 60, 2); box((6,.1,8), '#3d5078', None, (0,.8,0)); return e
def sparkles(pts):
    out = []
    for p in pts:
        e = empty(None, p); 
        for r in (0,90): box((.03,.01,.3), '#fffbe0', e, rot=(0,r,0), emit=3)
        out.append(e)
    return out

class Horse:
    """Faces -Y, back about 1.2 high, head about 1.85."""
    def __init__(s, loc=(0,0,0), rz=0, col='#8a4f2b', mane='#2a1710', sock='#f4efe6'):
        s.root = empty(None, loc, (0,0,rz)); s.bod = empty(s.root, (0,0,1.02)); s.leg, s.shin, s.eye, s.pup, s.brow = {}, {}, {}, {}, {}
        box((.50,1.25,.56), col, s.bod, (0,.1,0), top=.86, topy=.96); ico((.27,.24,.30), col, s.bod, (0,-.50,.02), sub=2, jit=.03); ico((.28,.26,.31), col, s.bod, (0,.66,.02), sub=2, jit=.03)
        for i, (x, y) in enumerate(((-.16,-.48),(.16,-.48),(-.16,.62),(.16,.62))):
            s.leg[i] = empty(s.bod, (x,y,-.18)); box((.15,.17,.44), col, s.leg[i], pivot=(0,0,-1), top=1.25)
            s.shin[i] = empty(s.leg[i], (0,0,-.42)); box((.12,.13,.24), col, s.shin[i], pivot=(0,0,-1)); box((.125,.135,.12), sock, s.shin[i], (0,0,-.28)); box((.15,.18,.09), '#2b2320', s.shin[i], (0,-.01,-.375), top=.85)
        s.tail = empty(s.bod, (0,.86,.2)); box((.11,.12,.62), mane, s.tail, (0,.06,0), (12,0,0), pivot=(0,0,-1), top=.6)
        s.neck = empty(s.bod, (0,-.55,.12)); box((.24,.32,.72), col, s.neck, (0,-.02,0), (22,0,0), pivot=(0,0,1), top=.82)
        for i in range(6): box((.07,.13,.17), mane, s.neck, (0,.17-.05*i,.16+.115*i), (22+random.Random(i).uniform(-12,12),0,0), top=.5)
        s.head = empty(s.neck, (0,-.27,.70)); ico((.20,.23,.23), col, s.head, (0,-.02,.03), sub=2, jit=.02)
        box((.25,.42,.24), col, s.head, (0,-.30,-.05), (14,0,0), top=.85); box((.075,.5,.02), sock, s.head, (0,-.25,.095), (14,0,0)); ico((.145,.13,.13), '#c99a7c', s.head, (0,-.50,-.10), sub=2, jit=.03)
        for d in (-1,1): ico((.02,.02,.03), '#2b1710', s.head, (.055*d,-.625,-.06)); mesh([(-.05,0,0),(.05,0,0),(0,.05,0),(0,0,.19)], [(0,1,2),(0,1,3),(1,2,3),(2,0,3)], col, s.head, (.11*d,.03,.20), (0,14*d,0))
        box((.11,.16,.16), mane, s.head, (0,-.10,.24), (28,0,0), top=.5)
        s.jaw = empty(s.head, (0,-.26,-.15)); box((.19,.34,.07), col, s.jaw, (0,-.16,-.02), (14,0,0)); box((.17,.30,.02), '#6e1420', s.jaw, (0,-.16,.02), (14,0,0)); box((.13,.03,.05), '#f4f4f2', s.jaw, (0,-.30,.02), (14,0,0))
        for d in (-1,1):
            e = s.eye[d] = empty(s.head, (.125*d,-.20,.10), (0,0,26*d)); cyl(.075,.05,'#f4f4f2',e,rot=(90,0,0)); p = s.pup[d] = empty(e,(0,-.027,0)); cyl(.035,.012,'#101014',p,rot=(90,0,0))
            b = s.brow[d] = empty(s.head, (.125*d,-.235,.205), (0,0,26*d)); box((.13,.035,.03), mane, b)
    def face(s, t, talk=0, brow=0, look=(0,0), blink=True, yaw=0, nod=0, tilt=0, neck=0, nyaw=0):
        s.jaw.rotation_euler = (R(30*talk),0,0); b = .12 if blink and (t+.7) % 2.6 < .1 else 1
        for d in (-1,1): s.eye[d].scale = (1,1,b); s.pup[d].location = (look[0]*.035,-.027,look[1]*.035); s.brow[d].rotation_euler = (0,R(-brow*d),R(26*d))
        s.head.rotation_euler = (R(nod),R(tilt),R(yaw)); s.neck.rotation_euler = (R(neck),0,R(nyaw)); s.tail.rotation_euler = (R(10),R(18*math.sin(t*5)),0)
    def shades(s):
        g = empty(s.head, (0,-.27,.10))
        for d in (-1,1): box((.20,.03,.13), '#15151b', g, (.115*d,0,0), (0,0,22*d), top=1.12, rough=.25); box((.02,.3,.03), '#15151b', g, (.215*d,.17,.02))
        box((.07,.03,.03), '#15151b', g, (0,-.02,.03)); return g
    def chain(s):
        for i in range(9): a = R(200+i*17.5); box((.055,.04,.055), '#f3b62b', s.bod, (.22*math.cos(a),-.78-.03*math.sin(-a),.32+.24*math.sin(a)), (0,-math.degrees(a),0), **GOLD)
        box((.14,.04,.14), '#f3b62b', s.bod, (0,-.80,.06), (0,45,0), **GOLD); text('$',.14,'#7a4b00',s.bod,(0,-.845,.06))
    def gallop(s, t, sp=15):
        for i in range(4): p = math.sin(t*sp+(0,.7,3.3,4.0)[i]); s.leg[i].rotation_euler = (R(42*p),0,0); s.shin[i].rotation_euler = (R(50*max(0,math.cos(t*sp+(0,.7,3.3,4.0)[i]))),0,0)
        s.bod.location.z = 1.05+.09*math.sin(t*sp); s.bod.rotation_euler = (R(7*math.sin(t*sp+1)),0,0)
    def walk(s, t, sp=8):
        for i in range(4): p = math.sin(t*sp+(0,3.14,3.9,.8)[i]); s.leg[i].rotation_euler = (R(20*p),0,0); s.shin[i].rotation_euler = (R(22*max(0,math.cos(t*sp+(0,3.14,3.9,.8)[i]))),0,0)
        s.bod.location.z = 1.02+.015*math.sin(t*sp*2)

def setup(w, spp):
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; r.resolution_x = w; r.resolution_y = w*16//9; r.use_persistent_data = True
    cy = s.cycles; cy.samples = spp; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = os.environ.get('DQ','FAST'); cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 1; cy.use_adaptive_sampling = False; cy.use_light_tree = False; cy.seed = 3
    s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = float(os.environ.get('EXP', 0)); r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('TH', 4))

def main():
    mode, out, w, spp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); names = sys.argv[5:] or sorted(SH)
    os.makedirs(out, exist_ok=True)
    for n in names:
        a, b, f = SH[n]; fs = list(range(math.ceil(a*FPS-1e-6), math.ceil(b*FPS-1e-6)))
        if mode == 'still': fs = [fs[int(len(fs)*k)] for k in (.2, .85)]
        t0 = time.time(); u = f(); setup(w, spp)
        for i in fs:
            p = f'{out}/{i:05d}.jpg' if mode != 'still' else f'{out}/{n}_{i:05d}.jpg'
            if mode != 'still' and os.path.exists(p): continue
            u(i/FPS-a, i/FPS); bpy.context.scene.render.filepath = p; bpy.ops.render.render(write_still=True)
        print('##', n, len(fs), round(time.time()-t0, 1), flush=True)
