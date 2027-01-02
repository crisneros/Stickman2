// Puts 2D puppets into the 3D set, plays a shot list, draws the 2D overlay.
import * as T from 'three';
import { drawPuppet, W, H, UNIT, FEET, HEAD_Y, R, INK } from './puppet.js';
export const FPS = 30, VW = 1920, VH = 1080;
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const out = x => 1 - Math.pow(1 - clamp(x), 3);
export const spring = x => x <= 0 ? 0 : 1 - Math.exp(-7 * x) * Math.cos(13 * x);
export const lerp = (a, b, t) => a + (b - a) * t;
export const ramp = (t, a, b) => ease((t - a) / (b - a));

export class Stage {
  constructor(set, voice) {
    this.voice = voice; this.sets = set; this.set = set.cafe;
    this.r = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); this.r.setSize(VW, VH, false); this.r.shadowMap.enabled = true; this.r.shadowMap.type = T.PCFSoftShadowMap;
    this.scene = new T.Scene(); for (const k in set) this.scene.add(set[k].group); this.cam = new T.PerspectiveCamera(35, VW / VH, .05, 80);
    this.hemi = new T.HemisphereLight('#fff3df', '#8a6f86', 2.0); this.sun = new T.DirectionalLight('#ffe2b0', 2.3); this.sun.position.set(-4, 7, 6.5); this.sun.castShadow = true;
    const s = this.sun.shadow; s.mapSize.set(2048, 2048); Object.assign(s.camera, { left: -7, right: 7, top: 6, bottom: -6, near: 1, far: 24 }); s.bias = -.0006; s.normalBias = .03; s.radius = 5;
    this.scene.add(this.hemi, this.sun); this.chars = {};
    this.cv = document.createElement('canvas'); this.cv.width = VW; this.cv.height = VH; this.c = this.cv.getContext('2d');
  }
  at(phrase, n = 1) { // time a phrase starts in the narration
    const k = s => s.toLowerCase().replace(/[^a-z']/g, ''), ws = this.voice.words, ph = phrase.split(' ').map(k);
    for (let i = 0; i < ws.length; i++) if (ph.every((p, j) => ws[i + j] && k(ws[i + j].w) === p) && --n === 0) return ws[i].s;
    throw Error('phrase not found: ' + phrase);
  }
  mouth(t) { const e = this.voice.env, i = t * FPS, a = Math.floor(i); let pk = .12; for (let j = a - 24; j <= a + 24; j++) pk = Math.max(pk, e[j] || 0); return clamp(lerp(e[a] || 0, e[a + 1] || 0, i - a) / pk * 1.25 - .15); } // auto-gain, so whispers still move the mouth
  char(name) {
    if (this.chars[name]) return this.chars[name];
    const c = document.createElement('canvas'), q = { c, res: 0 }; q.geo = new T.PlaneGeometry(W * UNIT, H * UNIT); q.geo.translate(0, (FEET - H / 2) * UNIT, 0);
    q.mat = new T.MeshBasicMaterial({ transparent: true, alphaTest: .02 }); q.mesh = new T.Mesh(q.geo, q.mat);
    q.sh = new T.Mesh(q.geo, new T.MeshBasicMaterial({ colorWrite: false, depthWrite: false, side: T.DoubleSide, alphaTest: .5 })); q.sh.castShadow = true; q.sh.customDepthMaterial = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, alphaTest: .5, side: T.DoubleSide });
    const b = document.createElement('canvas'); b.width = b.height = 64; const x = b.getContext('2d'), g = x.createRadialGradient(32, 32, 2, 32, 32, 32); g.addColorStop(0, 'rgba(32,14,60,.6)'); g.addColorStop(1, 'rgba(32,14,60,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64);
    q.blob = new T.Mesh(new T.PlaneGeometry(.75, .42), new T.MeshBasicMaterial({ map: new T.CanvasTexture(b), transparent: true, depthWrite: false })); q.blob.rotation.x = -Math.PI / 2;
    this.scene.add(q.mesh, q.sh, q.blob); return this.chars[name] = q;
  }
  blink(name, t) { const h = name.charCodeAt(0) * .37, per = 2.9, x = (t + h) % per; return x < .14 ? Math.sin(x / .14 * Math.PI) : 0; }
  render(shot, t) {
    const u = (t - shot.s) / (shot.e - shot.s), lt = t - shot.s, f = shot.frame(u, lt, t), c = this.c, cam = this.cam;
    const C = f.cam; cam.fov = C.fov || 35; cam.position.set(...C.p); cam.up.set(Math.sin(C.roll || 0), Math.cos(C.roll || 0), 0); cam.lookAt(...C.t); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const L = f.light ?? 1; this.hemi.intensity = 2.0 * L; this.sun.intensity = 2.3 * L; const sn = f.set || 'cafe'; this.set = this.sets[sn]; if (f.monitor) this.set.monitor?.(f.monitor); for (const k in this.sets) this.sets[k].group.visible = k === sn; if (this.set.door) this.set.door.rotation.y = f.door || 0; this.set.night?.(!!f.night); for (const k in this.set.props || {}) this.set.props[k].visible = !!f.props?.includes(k); if (this.set.swing) this.set.swing.rotation.y = f.swing ?? -1.9;
    for (const k in this.chars) { const q = this.chars[k]; q.mesh.visible = q.sh.visible = q.blob.visible = false; }
    const head = {};
    for (const [name, p] of Object.entries(f.chars)) {
      const q = this.char(name), sc = p.s || 1, pos = new T.Vector3(p.x, p.y || 0, p.z), d = cam.position.distanceTo(pos.clone().setY(1));
      const px = VH / (2 * Math.tan(cam.fov * Math.PI / 360) * d) * UNIT * sc; let res = clamp(Math.ceil(px * 1.2 * 4) / 4, .5, 2.75); if (shot.res?.[name] === undefined) (shot.res ??= {})[name] = res; res = shot.res[name] = Math.max(res, shot.res[name]);
      if (q.res !== res) { q.res = res; q.c.width = W * res; q.c.height = H * res; q.tex?.dispose(); q.tex = new T.CanvasTexture(q.c); q.tex.colorSpace = T.SRGBColorSpace; q.tex.generateMipmaps = false; q.tex.minFilter = T.LinearFilter; q.mat.map = q.tex; q.mat.needsUpdate = true; q.sh.material.map = q.tex; q.sh.material.needsUpdate = true; q.sh.customDepthMaterial.map = q.tex; q.sh.customDepthMaterial.needsUpdate = true; }
      const x = q.c.getContext('2d'); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, q.c.width, q.c.height); x.scale(res, res);
      drawPuppet(x, name, { t, blink: p.noBlink ? 0 : this.blink(name, t), ...p, ...(p.talk ? { open: this.mouth(t) } : {}) }); q.tex.needsUpdate = true;
      q.mesh.visible = q.sh.visible = true; q.blob.visible = !p.noLegs; q.mesh.position.copy(pos); q.mesh.scale.setScalar(sc); q.mesh.rotation.y = Math.atan2(cam.position.x - pos.x, cam.position.z - pos.z);
      q.sh.position.copy(pos); q.sh.scale.setScalar(sc); q.sh.rotation.y = Math.atan2(this.sun.position.x, this.sun.position.z); q.blob.position.set(pos.x, .012 + (p.y || 0), pos.z); q.blob.scale.setScalar(sc);
      q.mat.color.set(p.tint || f.tint || '#ffffff');
      const top = new T.Vector3(pos.x, pos.y + (FEET - HEAD_Y + R + 26) * UNIT * sc, pos.z).project(cam), mid = new T.Vector3(pos.x, pos.y + (FEET - HEAD_Y) * UNIT * sc, pos.z).project(cam);
      head[name] = { x: (top.x + 1) / 2 * VW, y: (1 - top.y) / 2 * VH, r: R * px, cy: (1 - mid.y) / 2 * VH };
    }
    const meshes = Object.values(this.chars).filter(q => q.mesh.visible).map(q => q.mesh);
    c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none'; c.globalAlpha = 1;
    if (f.dof) { // blur the set behind a close-up, keep the puppets crisp
      meshes.forEach(m => m.visible = false); this.r.setClearColor('#86cbf0', 1); this.r.render(this.scene, cam); c.filter = `blur(${f.dof}px)`; c.drawImage(this.r.domElement, -f.dof * 2, -f.dof * 2, VW + f.dof * 4, VH + f.dof * 4); c.filter = 'none';
      meshes.forEach(m => m.visible = true); const s = this.set.group.visible; this.set.group.visible = false; Object.values(this.chars).forEach(q => { q.blob.visible = false; }); this.r.setClearColor(0, 0); this.r.render(this.scene, cam); c.drawImage(this.r.domElement, 0, 0); this.set.group.visible = s;
    } else { this.r.setClearColor('#86cbf0', 1); this.r.render(this.scene, cam); c.drawImage(this.r.domElement, 0, 0); }
    if (f.mood) { c.globalCompositeOperation = 'multiply'; c.fillStyle = f.mood; c.fillRect(0, 0, VW, VH); c.globalCompositeOperation = 'source-over'; }
    const v = c.createRadialGradient(VW / 2, VH / 2, VH * .5, VW / 2, VH / 2, VW * .62); v.addColorStop(0, 'rgba(30,10,60,0)'); v.addColorStop(1, `rgba(30,10,60,${f.vig ?? .28})`); c.fillStyle = v; c.fillRect(0, 0, VW, VH);
    f.over?.(c, head); return this.cv;
  }
}

/* ---------- overlay graphics ---------- */
export function label(c, h, text, { col = '#3ddc68', pop = 1, size, dy = 0, dx = 0, rot = -.04, t = 0, glow = 1 } = {}) {
  if (pop <= 0) return; const s = size || clamp(h.r * .5, 34, 150);
  c.save(); c.translate(h.x + dx, h.y - s * .75 + dy + Math.sin(t * 3.2) * s * .05); c.rotate(rot + Math.sin(t * 2.1) * .012); c.scale(pop, pop);
  c.font = `700 ${s}px Fredoka`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  c.shadowColor = col; c.shadowBlur = s * .5 * glow; c.lineWidth = s * .3; c.strokeStyle = INK; c.strokeText(text, 0, 0); c.shadowBlur = 0; c.fillStyle = INK; c.fillText(text, 0, s * .07);
  c.fillStyle = col; c.fillText(text, 0, 0); c.restore();
}
export const money = n => (n < 0 ? '-$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US');
export function card(c, n, draw) { // the cream, blue-bordered "explainer" page
  c.save(); c.fillStyle = '#f6efdf'; c.fillRect(0, 0, VW, VH); c.fillStyle = 'rgba(47,91,180,.10)'; for (let x = 30; x < VW; x += 40) for (let y = 30; y < VH; y += 40) { c.beginPath(); c.arc(x, y, 2.2, 0, 7); c.fill(); }
  c.strokeStyle = '#2a4d9c'; c.lineWidth = 9; c.beginPath(); c.roundRect(34, 34, VW - 68, VH - 68, 34); c.stroke(); c.lineWidth = 3; c.beginPath(); c.roundRect(50, 50, VW - 100, VH - 100, 24); c.stroke(); draw(c); c.restore();
}
export function stamp(c, text, k, rot = -.16) { if (k <= 0) return; const s = lerp(2.4, 1, out(k * 1.0)); c.save(); c.rotate(rot); c.scale(s, s); c.globalAlpha = clamp(k * 3); c.font = '700 74px Fredoka'; const w = c.measureText(text).width + 52; c.fillStyle = 'rgba(246,239,223,.92)'; c.strokeStyle = '#e2383d'; c.lineWidth = 10; c.beginPath(); c.roundRect(-w / 2, -54, w, 108, 16); c.fill(); c.stroke(); c.fillStyle = '#e2383d'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, 0, 5); c.restore(); }
