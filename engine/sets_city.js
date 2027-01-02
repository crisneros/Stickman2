// Street, bank lobby and vault. Same toolkit as the cafe.
import * as T from 'three';
import { cv, rep, rnd, mat } from './set_cafe.js';
function kit() {
  const g = new T.Group();
  const add = (geo, m, x, y, z, cast = true, p = g) => { const b = new T.Mesh(geo, m); b.position.set(x, y, z); b.castShadow = cast; b.receiveShadow = true; p.add(b); return b; };
  return { g, add, box: (w, h, d, x, y, z, m, c, p) => add(new T.BoxGeometry(w, h, d), m, x, y, z, c, p), cyl: (a, b, h, x, y, z, m, n = 28, p) => add(new T.CylinderGeometry(a, b, h, n), m, x, y, z, true, p),
    plane: (w, h, x, y, z, m, ry = 0) => { const p = add(new T.PlaneGeometry(w, h), m, x, y, z, false); p.rotation.y = ry; return p; }, floor: (w, d, m, x = 0, y = 0, z = 0) => { const p = add(new T.PlaneGeometry(w, d), m, x, y, z, false); p.rotation.x = -Math.PI / 2; return p; } };
}
const text = (w, h, bg, fg, s, px) => cv(w, h, c => { c.fillStyle = bg; c.fillRect(0, 0, w, h); c.fillStyle = fg; c.font = `700 ${px}px Fredoka`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, w / 2, h / 2 + px * .04); });
const basic = (color, map) => new T.MeshBasicMaterial({ color, map });
const brick = (a, b) => cv(512, 512, c => { c.fillStyle = b; c.fillRect(0, 0, 512, 512); const r = rnd(5); for (let y = 0; y < 16; y++) for (let x = -1; x < 8; x++) { c.fillStyle = a[Math.floor(r() * a.length)]; c.fillRect(x * 70 + (y % 2) * 35, y * 32, 66, 28); } });

export function buildStreet() {
  const { g, box, cyl, plane, floor, add } = kit(), r = rnd(31);
  floor(60, 9, mat('#5d5a70'), 0, -.02, -2.6);
  for (let i = 0; i < 7; i++) floor(.62, 6.2, mat('#f4efe6'), -3 + i * 1.0, -.005, -2.3);              // crossing
  const slab = rep(cv(256, 256, c => { c.fillStyle = '#cdbfae'; c.fillRect(0, 0, 256, 256); c.strokeStyle = 'rgba(80,50,70,.35)'; c.lineWidth = 5; c.strokeRect(0, 0, 256, 256); for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(80,50,70,${r() * .1})`; c.fillRect(r() * 256, r() * 256, 3, 3); } }), 34, 3);
  const s1 = floor(60, 4.4, mat('#fff', slab), 0, .1, 3.2); box(60, .12, .14, 0, .04, 1.02, mat('#a39a98')); const s2 = floor(60, 6, mat('#fff', slab), 0, .1, -8.8); box(60, .12, .14, 0, .04, -5.8, mat('#a39a98'));
  // sky + far city
  for (const [z, ry] of [[-26, 0], [26, Math.PI]]) plane(90, 40, 0, 14, z, basic('#fff', cv(64, 256, c => { const q = c.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, '#5fb0ea'); q.addColorStop(1, '#dff3fd'); c.fillStyle = q; c.fillRect(0, 0, 64, 256); })), ry);
  // the bank, far side
  const stone = mat('#f1e4cc'), st2 = mat('#d8c6a8'), gold = mat('#ffc53d'); box(9, 6, 3, 0, 3.3, -11.4, stone); box(9.6, .5, 3.4, 0, 6.2, -11.3, st2);
  for (let i = 0; i < 3; i++) box(7.4 - i * .5, .14, 1.5 - i * .35, 0, .17 + i * .14, -9.3 - i * .17, st2);
  for (const x of [-2.9, -1.5, 1.5, 2.9]) { cyl(.24, .27, 3.7, x, 2.4, -9.6, mat('#fff7e6')); box(.7, .18, .7, x, 4.3, -9.6, st2); box(.7, .18, .7, x, .6, -9.6, st2); }
  const ped = new T.Shape(); ped.moveTo(-3.8, 0); ped.lineTo(3.8, 0); ped.lineTo(0, 1.35); add(new T.ExtrudeGeometry(ped, { depth: .5, bevelEnabled: false }), stone, 0, 5.05, -9.9); box(7.6, .7, .6, 0, 4.72, -9.65, st2);
  plane(4.6, .56, 0, 4.72, -9.34, mat('#fff', text(1024, 128, '#20386e', '#ffe07a', 'CITY BANK', 104))); const em = cyl(.42, .42, .1, 0, 5.55, -9.36, gold); em.rotation.x = Math.PI / 2; plane(.5, .5, 0, 5.55, -9.3, new T.MeshBasicMaterial({ transparent: true, map: cv(128, 128, c => { c.fillStyle = '#8a5a1c'; c.font = '700 120px Fredoka'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$', 64, 70); }) }));
  box(1.5, 2.3, .1, 0, 1.75, -9.87, mat('#27406f')); for (const q of [-.37, .37]) plane(.6, 2, q, 1.75, -9.8, mat('#9fd4f2'));
  for (const x of [-3.7, 3.7]) plane(.9, 1.6, x, 2.3, -9.88, mat('#5d84b8'));
  const bcol = [['#d9735a', '#cf6950'], ['#8fb2a4', '#86a99b'], ['#e9a06b', '#df9661'], ['#b98fb0', '#b086a7']];
  const house = (x, z, ry, k, w = 5, h = 7) => { const t = cv(512, 720, c => { c.fillStyle = bcol[k % 4][0]; c.fillRect(0, 0, 512, 720); for (let y = 0; y < 4; y++) for (let i = 0; i < 4; i++) { c.fillStyle = '#fff1d6'; c.fillRect(38 + i * 118, 50 + y * 128, 82, 96); c.fillStyle = '#41538c'; c.fillRect(46 + i * 118, 58 + y * 128, 66, 80); c.fillStyle = '#9fd4f2'; c.fillRect(52 + i * 118, 64 + y * 128, 20, 68); } c.fillStyle = '#2f3b66'; c.fillRect(20, 590, 472, 130); c.fillStyle = ['#c8452f', '#ffc53d', '#1f7f83', '#e98fb0'][k % 4]; c.fillRect(8, 556, 496, 44); }); const m = mat('#fff', t), b = box(w, h, 2, x, h / 2, z, mat(bcol[k % 4][1])); plane(w, h, x, h / 2, z + (ry ? -1.01 : 1.01), m, ry); };
  [-13, -7.4, 7.4, 13].forEach((x, i) => house(x, -11.2, 0, i)); [-15, -9.6, 9.6, 15].forEach((x, i) => house(x, 6.6, Math.PI, i + 1));
  // the cafe, near side (faces -z)
  const bt = rep(brick(['#c96b4a', '#bf6243', '#d07553'], '#8c4430'), 3, 2); const cafe = box(12.6, 6, 2, 0, 3, 6.6, mat('#fff', bt)); void cafe;
  for (const x of [-3.4, 3.4]) { box(3.6, 2, .12, x, 1.6, 5.56, mat('#7b4630')); plane(3.3, 1.7, x, 1.6, 5.48, mat('#ffe3a0', cv(512, 256, c => { const q = c.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, '#ffcf7a'); q.addColorStop(1, '#d98a4a'); c.fillStyle = q; c.fillRect(0, 0, 512, 256); c.fillStyle = 'rgba(60,20,60,.5)'; for (const X of [90, 250, 420]) { c.beginPath(); c.arc(X, 150, 26, 0, 7); c.fill(); c.fillRect(X - 24, 176, 48, 90); } c.fillStyle = 'rgba(255,255,255,.25)'; c.beginPath(); c.moveTo(40, 0); c.lineTo(120, 0); c.lineTo(20, 256); c.lineTo(-60, 256); c.fill(); })), Math.PI); }
  box(1.3, 2.4, .12, 0, 1.25, 5.56, mat('#c8452f')); plane(.8, 1.4, 0, 1.55, 5.48, mat('#9fd4f2'), Math.PI); plane(4.6, .7, 0, 3.35, 5.5, mat('#fff', text(1024, 156, '#1f7f83', '#ffe07a', 'PENNY CAFÉ', 112)), Math.PI);
  for (let i = 0; i < 12; i++) { const a = box(.98, .07, 1.0, -5.4 + i * .98, 2.92, 5.1, mat(i % 2 ? '#fff1d6' : '#c8452f')); a.rotation.x = .38; }
  const tree = (x, z) => { cyl(.1, .13, 1.7, x, .9, z, mat('#7b4630')); for (let i = 0; i < 7; i++) add(new T.SphereGeometry(.5 + r() * .25, 16, 12), mat(['#4f9a54', '#5fae5f', '#3f8450'][i % 3]), x + (r() - .5) * 1.1, 2.1 + r() * .9, z + (r() - .5) * .8); }; tree(-5.2, 2.2); tree(5.6, 2.2); tree(-5.6, -7.2); tree(5.6, -7.2);
  // traffic light, next to the cafe kerb
  cyl(.05, .06, 2.5, -1.75, 1.3, 1.5, mat('#39415c')); box(.34, .78, .26, -1.75, 2.5, 1.5, mat('#2a3058')); const lamp = (y, c) => { const s = add(new T.SphereGeometry(.11, 20, 14), basic(c), -1.75, y, 1.37, false); s.scale.z = .5; return s; }; lamp(2.68, '#ff4a50'); lamp(2.34, '#244d38');
  // lie booth on the cafe pavement, only shown when a frame asks for it
  const booth = new T.Group(); g.add(booth); const bb = (w, h, d, x, y, z, m) => box(w, h, d, x, y, z, m, true, booth), wd = mat('#c98345'); bb(1.5, .8, .5, .7, .5, 1.3, mat('#fff', rep(cv(256, 64, c => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#c98345' : '#b9713a'; c.fillRect(i * 32, 0, 32, 64); } }), 1, 1))); bb(1.66, .07, .62, .7, .93, 1.3, mat('#8b4f32')); for (const q of [-.72, .72]) bb(.08, 2.3, .08, .7 + q, 1.25, 1.5, mat('#8b4f32')); bb(1.7, .5, .07, .7, 2.28, 1.44, mat('#8b4f32'));
  const bs = plane(1.6, .42, .7, 2.28, 1.395, mat('#fff', text(768, 200, '#fff1d6', '#20124d', 'HOW ARE YOU?', 104)), Math.PI); g.remove(bs); booth.add(bs); booth.visible = false;
  return { group: g, props: { booth } };
}

export function buildBank() {
  const { g, box, cyl, plane, floor } = kit(), r = rnd(9);
  const marble = rep(cv(512, 512, c => { for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { c.fillStyle = (i + j) % 2 ? '#f3ead9' : '#b9c3d8'; c.fillRect(i * 256, j * 256, 256, 256); c.strokeStyle = 'rgba(60,50,90,.1)'; c.lineWidth = 4; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(i * 256 + r() * 256, j * 256 + r() * 256); c.lineTo(i * 256 + r() * 256, j * 256 + r() * 256); c.stroke(); } c.strokeStyle = 'rgba(60,40,80,.3)'; c.strokeRect(i * 256, j * 256, 256, 256); } }), 6, 6); floor(14, 14, mat('#fff', marble));
  const wall = n => mat('#fff', rep(cv(256, 1024, c => { const q = c.createLinearGradient(0, 0, 0, 1024); q.addColorStop(0, '#d8cdb6'); q.addColorStop(.6, '#f6ecd6'); c.fillStyle = q; c.fillRect(0, 0, 256, 1024); c.fillStyle = '#2b4a86'; c.fillRect(0, 660, 256, 364); c.fillStyle = '#365a9e'; c.fillRect(22, 720, 212, 230); c.fillStyle = '#ffc53d'; c.fillRect(0, 644, 256, 18); const s = c.createLinearGradient(0, 900, 0, 1024); s.addColorStop(0, 'rgba(20,10,50,0)'); s.addColorStop(1, 'rgba(20,10,50,.45)'); c.fillStyle = s; c.fillRect(0, 900, 256, 124); }), n, 1));
  plane(14, 4.4, 0, 2.2, -4, wall(9)); plane(10, 4.4, -6, 2.2, 0, wall(6), Math.PI / 2); plane(10, 4.4, 6, 2.2, 0, wall(6), -Math.PI / 2); const ce = floor(14, 14, mat('#cbbfa8'), 0, 4.4, 0); ce.rotation.x = Math.PI / 2;
  const gold = mat('#ffc53d'), cream = mat('#fff7e6'), navy = mat('#2b4a86'), wood = mat('#8b4f32');
  for (const x of [-4.4, -1.9, 4.6]) { cyl(.24, .26, 3.9, x, 2.1, -3.4, cream); box(.66, .2, .66, x, 4.1, -3.4, gold); box(.66, .24, .66, x, .12, -3.4, gold); }
  box(5.6, 1.05, .7, 1.4, .52, -2.6, wood); box(5.8, .09, .9, 1.4, 1.09, -2.6, cream); for (let i = 0; i < 5; i++) box(.9, .7, .04, -.9 + i * 1.15, .52, -2.24, mat('#a9643f'));
  const glass = new T.MeshLambertMaterial({ color: '#cfeeff', transparent: true, opacity: .2, depthWrite: false }); for (const x of [-.4, 3.2]) { box(1.5, .9, .03, x, 1.62, -2.5, glass, false); box(1.6, .06, .08, x, 2.1, -2.5, gold); }
  plane(3.6, .6, 1.4, 3.35, -3.96, mat('#fff', text(1024, 170, '#20386e', '#ffe07a', 'CITY BANK', 124))); const ck = cyl(.3, .3, .06, 4.0, 3.2, -3.94, cream); ck.rotation.x = Math.PI / 2; box(.03, .2, .02, 4.0, 3.28, -3.9, mat('#20124d')); box(.14, .03, .02, 4.06, 3.2, -3.9, mat('#20124d'));
  box(.3, .26, .24, .9, 1.26, -2.7, mat('#3c4472')); cyl(.07, .05, .16, 2.3, 1.22, -2.5, mat('#e9773a'));
  // cash machine
  box(1.0, 2.1, .5, -3.15, 1.05, -3.7, mat('#3a63b8')); box(1.1, .34, .56, -3.15, 2.2, -3.7, gold); plane(.9, .24, -3.15, 2.2, -3.41, mat('#fff', text(256, 68, '#ffc53d', '#20124d', 'CASH', 58))); plane(.62, .46, -3.15, 1.5, -3.44, basic('#bff3ff')); box(.6, .05, .22, -3.15, 1.14, -3.4, mat('#27406f')); for (let i = 0; i < 9; i++) box(.07, .03, .05, -3.25 + (i % 3) * .1, 1.18, -3.45 + Math.floor(i / 3) * .06, cream, false); box(.5, .05, .05, -3.15, .9, -3.43, mat('#1b1533'));
  // plants, rope posts, rug
  for (const x of [-5.3, 5.3]) { cyl(.26, .2, .5, x, .25, -3.3, mat('#e9773a')); for (let i = 0; i < 7; i++) { const s = cyl(.02, .2, 1.1, x + (r() - .5) * .4, .95 + r() * .2, -3.3, mat(['#4f9a54', '#3f8450'][i % 2]), 6); s.rotation.z = (r() - .5) * .9; } }
  for (const x of [-.6, .8, 2.2, 3.6]) { cyl(.03, .03, .9, x, .45, -1.5, gold); cyl(.14, .16, .05, x, .03, -1.5, gold); cyl(.06, .03, .06, x, .93, -1.5, gold); if (x < 3) { const s = cyl(.03, .03, 1.4, x + .7, .8, -1.5, mat('#c8452f')); s.rotation.z = Math.PI / 2; } }
  floor(3, 4.4, mat('#c8452f'), -1.6, .008, .4); floor(2.7, 4.1, mat('#d9573f'), -1.6, .012, .4);
  return { group: g };
}

export function buildVault() {
  const { g, box, cyl, plane, floor, add } = kit(), r = rnd(17);
  floor(14, 12, mat('#fff', rep(cv(256, 256, c => { c.fillStyle = '#6d7896'; c.fillRect(0, 0, 256, 256); c.strokeStyle = '#56607c'; c.lineWidth = 8; c.strokeRect(0, 0, 256, 256); c.fillStyle = '#7d89a8'; for (const [x, y] of [[20, 20], [236, 20], [20, 236], [236, 236]]) { c.beginPath(); c.arc(x, y, 8, 0, 7); c.fill(); } }), 9, 8)));
  const steel = rep(cv(512, 512, c => { c.fillStyle = '#8e9ab8'; c.fillRect(0, 0, 512, 512); c.strokeStyle = '#717d9c'; c.lineWidth = 8; for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) { c.strokeRect(i * 256 + 4, j * 256 + 4, 248, 248); c.fillStyle = '#aab5cf'; for (const [x, y] of [[26, 26], [230, 26], [26, 230], [230, 230]]) { c.beginPath(); c.arc(i * 256 + x, j * 256 + y, 9, 0, 7); c.fill(); } } const q = c.createLinearGradient(0, 300, 0, 512); q.addColorStop(0, 'rgba(20,10,50,0)'); q.addColorStop(1, 'rgba(20,10,50,.35)'); c.fillStyle = q; c.fillRect(0, 300, 512, 212); }), 5, 1.4);
  plane(14, 4, 0, 2, -4, mat('#fff', steel)); plane(12, 4, -5.4, 2, 0, mat('#dfe5f2', steel), Math.PI / 2); plane(12, 4, 5.4, 2, 0, mat('#dfe5f2', steel), -Math.PI / 2); const ce = floor(14, 12, mat('#5d6784'), 0, 4, 0); ce.rotation.x = Math.PI / 2;
  // round opening on the left of the back wall, door swung open beside it
  const disc = (R, h, x, y, z, m, p) => { const c = cyl(R, R, h, x, y, z, m, 48, p); c.rotation.x = Math.PI / 2; return c; };
  disc(1.55, .12, -2.9, 1.6, -3.95, mat('#c9d1e4')); disc(1.28, .14, -2.9, 1.6, -3.93, basic('#2a2140')); add(new T.CircleGeometry(1.24, 48), basic('#fff', cv(512, 512, c => { const q = c.createLinearGradient(0, 0, 0, 512); q.addColorStop(0, '#2c2350'); q.addColorStop(1, '#4b3c78'); c.fillStyle = q; c.fillRect(0, 0, 512, 512); c.fillStyle = '#ffd98a'; c.beginPath(); c.roundRect(186, 130, 140, 190, [70, 70, 0, 0]); c.fill(); c.fillStyle = '#fff3c9'; c.beginPath(); c.roundRect(206, 152, 100, 168, [50, 50, 0, 0]); c.fill(); for (let i = 0; i < 7; i++) { const w = 150 + i * 52, y = 318 + i * 28; c.fillStyle = i % 2 ? '#8a78b8' : '#a594cf'; c.fillRect(256 - w / 2, y, w, 30); c.fillStyle = '#5b4a8a'; c.fillRect(256 - w / 2, y + 24, w, 6); } })), -2.9, 1.6, -3.84, false);
  const sw = new T.Group(); sw.position.set(-4.35, 1.6, -3.7); g.add(sw); disc(1.35, .28, 1.4, 0, 0, mat('#5f78b8'), sw); disc(1.05, .32, 1.4, 0, .02, mat('#7f97d2'), sw); for (let i = 0; i < 4; i++) { const b = box(1.0, .09, .08, 1.4, 0, .26, mat('#ffc53d'), true, sw); b.rotation.z = i * Math.PI / 4; } disc(.2, .2, 1.4, 0, .26, mat('#ffc53d'), sw);
  // shelves of cash and gold
  const cash = mat('#fff', cv(128, 64, c => { c.fillStyle = '#7cc68a'; c.fillRect(0, 0, 128, 64); c.fillStyle = '#4f9a63'; for (let i = 0; i < 6; i++) c.fillRect(0, 9 + i * 10, 128, 2); c.fillStyle = '#fff1d6'; c.fillRect(48, 0, 32, 64); })), gold = mat('#ffc53d', null, { emissive: '#6b4300' });
  for (const [X, w] of [[1.0, 2.5], [3.9, 2.5]]) { for (const y of [.5, 1.15, 1.8, 2.45]) { box(w, .06, .7, X, y, -3.6, mat('#5d6784')); const n = Math.floor(w / .36); for (let i = 0; i < n; i++) { const x = X - w / 2 + .24 + i * .36; if ((i + Math.round(y * 3)) % 3 === 0) for (let k = 0; k < 3; k++) box(.28, .08, .34, x, y + .075 + k * .085, -3.5, gold); else for (let k = 0; k < 2 + Math.floor(r() * 3); k++) box(.3, .09, .34, x + (r() - .5) * .03, y + .08 + k * .095, -3.5, cash); } } for (const q of [-1, 1]) box(.07, 2.9, .7, X + q * w / 2, 1.45, -3.6, mat('#4a5470')); }
  for (let i = 0; i < 5; i++) for (let k = 0; k < 4 - Math.floor(i / 2); k++) box(.34, .1, .2, 4.3 + (i % 3) * .05, .06 + k * .105, -2.6 + i * .24, gold);
  // desk with the computer
  box(1.9, .07, .8, .35, .86, -2.3, mat('#8b4f32')); for (const x of [-.5, 1.2]) box(.08, .85, .7, x, .43, -2.3, mat('#6b3a26')); box(.5, .03, .22, .35, .91, -2.05, mat('#3c4472')); box(.1, .2, .1, .35, .98, -2.4, mat('#2a3058')); box(.95, .62, .07, .35, 1.38, -2.4, mat('#2a3058')); plane(.86, .53, .35, 1.38, -2.36, basic('#3a0b1e')); const mon = document.createElement('canvas'); mon.width = 512; mon.height = 128; const mt = new T.CanvasTexture(mon); mt.colorSpace = T.SRGBColorSpace; plane(.8, .2, .35, 1.4, -2.355, basic('#fff', mt)); let shown; const monitor = s => { if (s === shown) return; shown = s; const c = mon.getContext('2d'); c.fillStyle = '#3a0b1e'; c.fillRect(0, 0, 512, 128); c.fillStyle = '#ff4a50'; c.font = '700 104px Fredoka'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 256, 70); mt.needsUpdate = true; }; monitor('--:--:--');
  box(.34, .4, .3, 1.05, 1.1, -2.45, mat('#c8452f')); cyl(.06, .05, .1, 1.05, .95, -2.2, mat('#fff')); box(.36, .06, .32, 1.05, 1.32, -2.45, mat('#39415c'));   // coffee machine
  for (const x of [-1.6, 2.2]) { box(1.6, .05, .25, x, 3.9, -1.5, basic('#eaf3ff'), false); }
  return { group: g, swing: sw, monitor };
}
