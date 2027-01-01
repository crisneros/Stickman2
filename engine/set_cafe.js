// A 3D cafe set built from primitives + canvas textures. Camera mostly looks towards -z.
import * as T from 'three';
export const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; };
export const rep = (t, x, y) => { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(x, y); return t; };
export const rnd = s => { let a = s; return () => (a = (a * 16807) % 2147483647) / 2147483647; };
export const mat = (color, map, o = {}) => new T.MeshLambertMaterial({ color, map, ...o });
export function buildCafe() {
  const g = new T.Group(), r = rnd(7);
  const box = (w, h, d, x, y, z, m, cast = true) => { const b = new T.Mesh(new T.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = cast; b.receiveShadow = true; g.add(b); return b; };
  const cyl = (a, b, h, x, y, z, m, n = 28) => { const c = new T.Mesh(new T.CylinderGeometry(a, b, h, n), m); c.position.set(x, y, z); c.castShadow = c.receiveShadow = true; g.add(c); return c; };
  const plane = (w, h, x, y, z, m, ry = 0) => { const p = new T.Mesh(new T.PlaneGeometry(w, h), m); p.position.set(x, y, z); p.rotation.y = ry; p.receiveShadow = true; g.add(p); return p; };
  // floor
  const floorT = rep(cv(512, 512, c => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = (i + j) % 2 ? '#e9cfa4' : '#b9764f'; c.fillRect(i * 128, j * 128, 128, 128); c.fillStyle = `rgba(60,20,40,${r() * .07})`; c.fillRect(i * 128, j * 128, 128, 128); c.strokeStyle = 'rgba(70,35,40,.35)'; c.lineWidth = 3; c.strokeRect(i * 128, j * 128, 128, 128); } for (let i = 0; i < 2500; i++) { c.fillStyle = `rgba(80,40,30,${r() * .12})`; c.fillRect(r() * 512, r() * 512, 2, 2); } }), 5, 5);
  const fl = new T.Mesh(new T.PlaneGeometry(12, 12), mat('#fff', floorT)); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; g.add(fl);
  // walls: teal tile below, warm plaster above
  const wallT = n => rep(cv(512, 1024, c => { const gr = c.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#d99b6c'); gr.addColorStop(.5, '#f3c893'); c.fillStyle = gr; c.fillRect(0, 0, 512, 1024);
    for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(150,80,50,${r() * .06})`; c.fillRect(r() * 512, r() * 600, 20 * r() + 4, 3); }
    for (let y = 0; y < 7; y++) for (let x = 0; x < 9; x++) { c.fillStyle = ['#1f7f83', '#23888a', '#1c7479', '#27908f'][Math.floor(r() * 4)]; c.fillRect(x * 64 - (y % 2) * 32, 576 + y * 64, 61, 61); c.fillStyle = 'rgba(255,255,255,.14)'; c.fillRect(x * 64 - (y % 2) * 32 + 6, 581 + y * 64, 46, 6); }
    c.fillStyle = '#7b4630'; c.fillRect(0, 548, 512, 30); c.fillStyle = '#a5623f'; c.fillRect(0, 548, 512, 9); const s = c.createLinearGradient(0, 880, 0, 1024); s.addColorStop(0, 'rgba(20,10,50,0)'); s.addColorStop(1, 'rgba(20,10,50,.5)'); c.fillStyle = s; c.fillRect(0, 880, 512, 144); }), n, 1);
  const wm = n => mat('#fff', wallT(n)), HH = 3.3;
  // back wall with a door hole x -3.4..-2.2
  plane(1.6, HH, -4.2, HH / 2, -3.5, wm(1)); plane(7.2, HH, 1.4, HH / 2, -3.5, wm(4.4)); plane(1.2, .95, -2.8, HH - .475, -3.5, mat('#e0a877'));
  const wood = '#7b4630', wm2 = mat(wood), cream = mat('#fff1d6');
  for (const x of [-3.42, -2.18]) box(.1, 2.4, .16, x, 1.2, -3.46, wm2); box(1.34, .1, .16, -2.8, 2.4, -3.46, wm2);
  const door = new T.Group(); door.position.set(-3.37, 0, -3.44); const dm = mat('#c8452f');
  const db = (w, h, x, y) => { const b = new T.Mesh(new T.BoxGeometry(w, h, .07), dm); b.position.set(x, y, 0); b.castShadow = true; door.add(b); };
  db(.14, 2.33, .07, 1.17); db(.14, 2.33, 1.07, 1.17); db(.9, .7, .57, .35); db(.9, .14, .57, 2.26);
  const gl = new T.Mesh(new T.PlaneGeometry(.88, 1.5), new T.MeshBasicMaterial({ color: '#dff6ff', transparent: true, opacity: .22, depthWrite: false })); gl.position.set(.57, 1.45, 0); door.add(gl);
  const kn = new T.Mesh(new T.SphereGeometry(.045), mat('#ffd25a')); kn.position.set(1.05, 1.05, .08); door.add(kn);
  const sign = new T.Mesh(new T.PlaneGeometry(.42, .2), mat('#fff', cv(256, 128, c => { c.fillStyle = '#20124d'; c.fillRect(0, 0, 256, 128); c.fillStyle = '#ffe07a'; c.font = '700 74px Fredoka'; c.textAlign = 'center'; c.fillText('OPEN', 128, 90); }))); sign.position.set(.57, 1.65, .05); door.add(sign); g.add(door);
  // right wall, ceiling
  plane(8, HH, 5, HH / 2, .5, wm(5), -Math.PI / 2); const ce = new T.Mesh(new T.PlaneGeometry(12, 12), mat('#c98d62')); ce.rotation.x = Math.PI / 2; ce.position.y = HH; g.add(ce);
  // left wall with two big windows (z -2.6..-.7 and -.3..1.6)
  const lw = (z0, z1, y0, y1) => plane(z1 - z0, y1 - y0, -5, (y0 + y1) / 2, (z0 + z1) / 2, mat('#eebf8c'), Math.PI / 2), teal = mat('#1f7f83');
  lw(-3.5, 4.5, 2.7, HH); { const p = plane(8, .8, -5, .4, .5, rep2()); p.rotation.y = Math.PI / 2; } function rep2() { const t = wallT(5); t.repeat.set(5, .25); return mat('#fff', t); }
  for (const [a, b] of [[-3.5, -2.6], [-.7, -.3], [1.6, 4.5]]) lw(a, b, .8, 2.7);
  for (const [a, b] of [[-2.6, -.7], [-.3, 1.6]]) { const m = (a + b) / 2, L = b - a; box(.12, .08, L, -4.97, .8, m, wm2); box(.12, .08, L, -4.97, 2.7, m, wm2); box(.12, 1.9, .08, -4.97, 1.75, a, wm2); box(.12, 1.9, .08, -4.97, 1.75, b, wm2); box(.07, 1.9, .05, -4.97, 1.75, m, wm2); box(.07, .05, L, -4.97, 2.2, m, wm2); box(.34, .06, L + .2, -4.85, .78, m, cream); }
  // street outside
  const fac = (w, seed) => cv(1024, 512, c => { const q = rnd(seed); c.fillStyle = '#86cbf0'; c.fillRect(0, 0, 1024, 512); c.fillStyle = '#fff'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(q() * 1024, 40 + q() * 60, 70, 18, 0, 0, 7); c.fill(); }
    let x = -20; while (x < 1024) { const bw = 120 + q() * 90, bh = 260 + q() * 130; c.fillStyle = ['#e9a06b', '#d9735a', '#f0cf94', '#b98fb0', '#8fb2a4'][Math.floor(q() * 5)]; c.fillRect(x, 470 - bh, bw, bh); c.fillStyle = 'rgba(32,18,77,.35)'; c.fillRect(x, 470 - bh, bw, 12); for (let yy = 490 - bh; yy < 360; yy += 56) for (let xx = x + 16; xx < x + bw - 26; xx += 42) { c.fillStyle = '#41538c'; c.fillRect(xx, yy, 24, 34); c.fillStyle = '#9fd4f2'; c.fillRect(xx + 3, yy + 3, 8, 28); } c.fillStyle = ['#c8452f', '#1f7f83', '#ffc53d'][Math.floor(q() * 3)]; c.fillRect(x + 6, 384, bw - 12, 20); c.fillStyle = '#2f3b66'; c.fillRect(x + 14, 404, bw - 28, 66); x += bw + 3; } c.fillStyle = '#b9b2c4'; c.fillRect(0, 462, 1024, 50); });
  const b1 = new T.Mesh(new T.PlaneGeometry(18, 9), new T.MeshBasicMaterial({ map: fac(1, 11) })); b1.position.set(-3, 3.6, -11); g.add(b1);
  const b2 = new T.Mesh(new T.PlaneGeometry(22, 11), new T.MeshBasicMaterial({ map: fac(1, 23) })); b2.rotation.y = Math.PI / 2; b2.position.set(-13, 4.4, 0); g.add(b2);
  const st = new T.Mesh(new T.PlaneGeometry(40, 40), new T.MeshBasicMaterial({ color: '#8d889e' })); st.rotation.x = -Math.PI / 2; st.position.y = -.05; g.add(st);
  // counter
  const slat = rep(cv(256, 256, c => { c.fillStyle = '#9c5a38'; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 4; i++) { c.fillStyle = i % 2 ? '#a9643f' : '#925232'; c.fillRect(i * 64, 0, 60, 256); c.fillStyle = 'rgba(40,15,40,.45)'; c.fillRect(i * 64 + 60, 0, 4, 256); } const s = c.createLinearGradient(0, 120, 0, 256); s.addColorStop(0, 'rgba(20,10,50,0)'); s.addColorStop(1, 'rgba(20,10,50,.45)'); c.fillStyle = s; c.fillRect(0, 0, 256, 256); }), 8, 1);
  box(5.4, .96, .7, 2.1, .48, -1.75, mat('#fff', slat)); box(5.6, .08, .86, 2.1, 1.0, -1.75, cream);
  // glass pastry case
  const gm = new T.MeshLambertMaterial({ color: '#cfeeff', transparent: true, opacity: .25, depthWrite: false }); const gc = box(1.1, .5, .55, 3.5, 1.3, -1.78, gm, false); gc.renderOrder = 1; box(1.14, .04, .6, 3.5, 1.56, -1.78, wm2);
  for (let i = 0; i < 4; i++) { cyl(.085, .085, .035, 3.12 + i * .26, 1.07, -1.72, mat('#c98345')); cyl(.07, .05, .1, 3.12 + i * .26, 1.3, -1.8, mat(['#f0677c', '#ffe07a', '#8b4f32', '#8fdcb5'][i])); } box(1.05, .02, .4, 3.5, 1.24, -1.8, cream, false);
  // register
  box(.42, .2, .36, 2.35, 1.14, -1.82, mat('#3c4472')); const sc = box(.36, .26, .05, 2.35, 1.36, -1.88, mat('#2a3058')); sc.rotation.x = .25; 
  // espresso machine, shelves, menu
  box(1.1, .62, .5, .9, 1.33, -3.1, mat('#cfd3de')); box(1.14, .08, .54, .9, 1.67, -3.1, mat('#c8452f')); box(1.0, .2, .03, .9, 1.5, -2.84, mat('#c8452f')); box(1.0, .05, .3, .9, 1.05, -2.78, mat('#39415c')); for (const x of [.55, .9, 1.25]) { const d = cyl(.065, .065, .03, x, 1.5, -2.82, mat('#fff1d6')); d.rotation.x = Math.PI / 2; const n = box(.012, .05, .01, x, 1.515, -2.8, mat('#20124d'), false); n.rotation.z = x; } for (let i = 0; i < 3; i++) { cyl(.05, .05, .14, .6 + i * .3, 1.2, -2.82, mat('#39415c')); cyl(.05, .04, .09, .6 + i * .3, 1.07, -2.8, mat('#fff')); } box(5.4, 1.0, .55, 2.1, .5, -3.2, mat('#8b4f32'));
  for (const y of [1.55, 2.0]) { box(2.2, .05, .3, 3.3, y, -3.35, wm2); for (let i = 0; i < 8; i++) { const k = Math.floor(r() * 3), x = 2.4 + i * .26; if (k === 0) cyl(.07, .05, .12, x, y + .085, -3.33, mat(['#fff', '#ffc53d', '#8fdcb5', '#e9773a'][i % 4])); else if (k === 1) cyl(.075, .075, .24, x, y + .145, -3.33, mat(['#c8452f', '#3c8fd8', '#2f8f6b', '#d8b06a'][i % 4])); else box(.14, .2, .12, x, y + .125, -3.33, mat(['#b5573a', '#f0cf94', '#5b6b8c'][i % 3])); } }
  const menu = cv(768, 300, c => { c.fillStyle = '#2b2a45'; c.fillRect(0, 0, 768, 300); c.strokeStyle = '#a5623f'; c.lineWidth = 18; c.strokeRect(0, 0, 768, 300); c.fillStyle = '#ffe07a'; c.font = '700 46px Fredoka'; c.textAlign = 'center'; c.fillText('PENNY CAFÉ', 384, 66); c.font = '600 30px Fredoka'; c.fillStyle = '#fff'; [['Coffee', '2.90'], ['Cocoa', '3.10'], ['Cookie', '1.50'], ['Tea', '2.40'], ['Muffin', '2.80'], ['Toast', '3.00']].forEach(([a, b], i) => { const x = 60 + (i % 2) * 360, y = 128 + Math.floor(i / 2) * 56; c.textAlign = 'left'; c.fillText(a, x, y); c.textAlign = 'right'; c.fillStyle = '#8fdcb5'; c.fillText(b, x + 290, y); c.fillStyle = '#fff'; }); });
  box(2.5, 1.0, .06, .95, 2.45, -3.42, mat('#fff', menu));
  // tables + chairs
  const tbl = (x, z) => { cyl(.48, .48, .05, x, .78, z, mat('#c98345'), 40); cyl(.05, .05, .76, x, .39, z, mat('#39415c')); cyl(.28, .3, .04, x, .02, z, mat('#39415c')); cyl(.06, .045, .1, x + .12, .85, z + .05, mat('#fff')); };
  const chair = (x, z, ry) => { const k = new T.Group(), m = mat('#c8452f'); const a = (w, h, d, X, Y, Z) => { const b = new T.Mesh(new T.BoxGeometry(w, h, d), m); b.position.set(X, Y, Z); b.castShadow = b.receiveShadow = true; k.add(b); }; a(.44, .06, .44, 0, .46, 0); a(.44, .5, .05, 0, .78, -.2); for (const X of [-.18, .18]) for (const Z of [-.18, .18]) a(.05, .46, .05, X, .23, Z); k.position.set(x, 0, z); k.rotation.y = ry; g.add(k); };
  tbl(-4.05, -.9); chair(-4.05, -1.65, 0); tbl(-3.7, 1.3); chair(-3.7, .6, 0); 
  // plants, lamps, pictures
  cyl(.2, .15, .36, -1.5, .18, -3.1, mat('#e9773a')); for (let i = 0; i < 9; i++) { const s = new T.Mesh(new T.SphereGeometry(.19 + r() * .1, 14, 10), mat(['#4f9a54', '#5fae5f', '#3f8450'][i % 3])); s.position.set(-1.5 + (r() - .5) * .44, .58 + r() * .62, -3.1 + (r() - .5) * .3); s.castShadow = true; g.add(s); }
  for (const x of [-1.2, .9, 3]) { cyl(.01, .01, .8, x, 2.9, -1.5, mat('#39415c')); cyl(.06, .24, .2, x, 2.42, -1.5, mat('#ffc53d')); const b = new T.Mesh(new T.SphereGeometry(.075), new T.MeshBasicMaterial({ color: '#fff6cf' })); b.position.set(x, 2.32, -1.5); g.add(b); }
  const pic = (x, y, col) => { box(.5, .62, .04, x, y, -3.46, wm2); plane(.4, .52, x, y, -3.43, mat('#fff', cv(128, 160, c => { c.fillStyle = col; c.fillRect(0, 0, 128, 160); c.fillStyle = '#fff1d6'; c.beginPath(); c.roundRect(34, 70, 54, 46, 8); c.fill(); c.strokeStyle = '#fff1d6'; c.lineWidth = 8; c.beginPath(); c.arc(92, 92, 14, -1.6, 1.6); c.stroke(); }))); }; pic(-1.55, 2.1, '#1f7f83'); pic(-.9, 2.25, '#e9773a');
  // sun patches on the floor
  const patch = (x, z) => { const s = new T.Shape(); s.moveTo(0, 0); s.lineTo(.8, 0); s.lineTo(1.25, 1.5); s.lineTo(.45, 1.5); const m = new T.Mesh(new T.ShapeGeometry(s), new T.MeshBasicMaterial({ color: '#ffe3a0', transparent: true, opacity: .2, blending: T.AdditiveBlending, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.set(x, .006, z); g.add(m); }; patch(-4.4, 1.3); patch(-3.5, 1.3); patch(-4.4, -.7); patch(-3.5, -.7);
  // car parked outside the window
  const car = new T.Group(), red = mat('#e2383d'); const cb = (w, h, d, x, y, z, m) => { const b = new T.Mesh(new T.BoxGeometry(w, h, d), m); b.position.set(x, y, z); car.add(b); }; cb(1.6, .45, 3.6, 0, .5, 0, red); cb(1.4, .4, 1.6, 0, .9, .2, mat('#2f3b66')); for (const x of [-.75, .75]) for (const z of [-1.1, 1.1]) { const w = new T.Mesh(new T.CylinderGeometry(.32, .32, .2, 24), mat('#222')); w.rotation.z = Math.PI / 2; w.position.set(x, .32, z); car.add(w); } car.position.set(-7.6, 0, 1); g.add(car);
  return { group: g, door };
}
