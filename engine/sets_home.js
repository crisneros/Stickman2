// Bedroom, mom's kitchen and the TV stage. Every set: back wall looking -z, characters around z -1.
import * as T from 'three';
import { cv, rep, rnd, mat } from './set_cafe.js';
const basic = (color, map) => new T.MeshBasicMaterial({ color, map });
function kit() {
  const g = new T.Group();
  const add = (geo, m, x, y, z, cast = true) => { const b = new T.Mesh(geo, m); b.position.set(x, y, z); b.castShadow = cast; b.receiveShadow = true; g.add(b); return b; };
  return { g, add, box: (w, h, d, x, y, z, m, c) => add(new T.BoxGeometry(w, h, d), m, x, y, z, c), cyl: (a, b, h, x, y, z, m, n = 28) => add(new T.CylinderGeometry(a, b, h, n), m, x, y, z), ball: (r, x, y, z, m) => add(new T.SphereGeometry(r, 24, 18), m, x, y, z),
    plane: (w, h, x, y, z, m, ry = 0) => { const p = add(new T.PlaneGeometry(w, h), m, x, y, z, false); p.rotation.y = ry; return p; }, floor: (w, d, m, x = 0, y = 0, z = 0) => { const p = add(new T.PlaneGeometry(w, d), m, x, y, z, false); p.rotation.x = -Math.PI / 2; return p; } };
}
const planks = (a, b) => cv(512, 512, c => { const r = rnd(9); for (let y = 0; y < 8; y++) { const o = r() * 300; for (let x = -1; x < 3; x++) { c.fillStyle = [a, b][Math.floor(r() * 2)]; c.fillRect(x * 300 + o - 150, y * 64, 297, 61); c.fillStyle = 'rgba(50,20,40,.08)'; for (let i = 0; i < 4; i++) c.fillRect(x * 300 + o - 150, y * 64 + r() * 56, 297, 2); } } });
const stripes = (a, b, skirt) => cv(512, 512, c => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? a : b; c.fillRect(i * 64, 0, 64, 512); } const g = c.createLinearGradient(0, 300, 0, 512); g.addColorStop(0, 'rgba(30,10,50,0)'); g.addColorStop(1, 'rgba(30,10,50,.28)'); c.fillStyle = g; c.fillRect(0, 0, 512, 512); c.fillStyle = skirt; c.fillRect(0, 484, 512, 28); });
function room(k, wall, n, fl) { const H = 3.2; k.floor(12, 10, mat('#fff', rep(fl, 4, 3.4)), 0, 0, 1); k.plane(12, H, 0, H / 2, -3, mat('#fff', rep(wall, n, 1))); k.plane(10, H, -5, H / 2, 2, mat('#ece4f2', wall), Math.PI / 2); k.plane(10, H, 5, H / 2, 2, mat('#ece4f2', wall), -Math.PI / 2); const c = k.floor(12, 10, mat('#efe6f5'), 0, H, 1); c.rotation.x = Math.PI / 2; }
// a window whose sky can be day or night: sky(m) recolours it
function windowAt(k, x, y, w, h, frame) { const day = cv(256, 256, c => { c.fillStyle = '#8fd0f2'; c.fillRect(0, 0, 256, 256); c.fillStyle = '#fff'; for (const [a, b, r] of [[70, 80, 26], [100, 70, 34], [136, 82, 26]]) { c.beginPath(); c.arc(a, b, r, 0, 7); c.fill(); } c.fillStyle = '#d98a6a'; c.fillRect(20, 160, 70, 96); c.fillStyle = '#e8b06d'; c.fillRect(90, 130, 80, 126); c.fillStyle = '#b98fb0'; c.fillRect(170, 175, 70, 81); });
  const night = cv(256, 256, c => { c.fillStyle = '#1c1848'; c.fillRect(0, 0, 256, 256); c.fillStyle = '#fff3c4'; c.beginPath(); c.arc(190, 58, 26, 0, 7); c.fill(); for (const [a, b] of [[40, 40], [90, 70], [130, 30], [60, 110], [226, 120]]) c.fillRect(a, b, 4, 4); c.fillStyle = '#120f30'; c.fillRect(20, 160, 70, 96); c.fillRect(90, 130, 80, 126); c.fillRect(170, 175, 70, 81); c.fillStyle = '#ffd25a'; c.fillRect(110, 150, 14, 18); c.fillRect(190, 196, 14, 18); });
  const p = k.plane(w, h, x, y, -2.985, basic('#fff', day)), f = mat(frame); for (const q of [-1, 1]) { k.box(.09, h + .16, .1, x + q * w / 2, y, -2.95, f); k.box(w + .16, .09, .1, x, y + q * h / 2, -2.95, f); } k.box(.05, h, .06, x, y, -2.95, f); k.box(w, .05, .06, x, y, -2.95, f); k.box(w + .3, .06, .22, x, y - h / 2 - .05, -2.88, f); return n => { p.material.map = n ? night : day; }; }

export function buildBedroom() {
  const k = kit(), { g, box, cyl, plane, floor, ball } = k; room(k, stripes('#8c9fd6', '#98aae0', '#f4efe6'), 5, planks('#b9764f', '#c6845a'));
  const night = windowAt(k, 1.9, 1.75, 1.3, 1.3, '#f4efe6');
  for (const q of [-1, 1]) box(.34, 1.75, .08, 1.9 + q * .85, 1.72, -2.86, mat('#e9773a'));
  // bed seen from its foot: the sleeper (no legs) sits at z -2.45 behind the blanket
  const B = -1.0, soft = (w, h, d, x, y, z, m) => k.add(new T.BoxGeometry(w, h, d, 12, 1, 14), m, x, y, z);   // finely split: the camera hangs right over the foot end, and big triangles there clip badly
   box(2.0, 1.55, .12, B, .78, -2.9, mat('#7b4630')); box(1.8, 1.3, .05, B, .8, -2.82, mat('#8f5638')); soft(1.9, .34, 2.2, B, .2, -1.72, mat('#8b4f32')); const pl = ball(.5, B, .98, -2.72, mat('#fff')); pl.scale.set(1.25, .62, .25); soft(1.86, .44, 1.75, B, .54, -1.46, mat('#4f9ad0')); const roll = cyl(.1, .1, 1.86, B, .76, -2.3, mat('#fff1d6')); roll.rotation.z = Math.PI / 2; box(1.88, .03, .34, B, .775, -2.12, mat('#fff1d6')); for (let i = 0; i < 3; i++) soft(1.88, .012, .1, B, .768, -1.75 + i * .42, mat('#ffe07a'));
  // night table + clock + lamp
  box(.62, .6, .6, .5, .3, -2.5, mat('#8b4f32')); box(.66, .05, .64, .5, .62, -2.5, mat('#a5623f')); cyl(.03, .03, .34, .7, .8, -2.65, mat('#39415c')); cyl(.1, .2, .22, .7, 1.02, -2.65, mat('#ffc53d'));
  floor(2.6, 1.3, mat('#e2604f'), .6, .008, -.3);
  box(1.0, 1.9, .5, 3.6, .95, -2.65, mat('#a5623f')); box(.03, 1.8, .02, 3.6, .95, -2.39, mat('#5a3324')); for (const q of [-.07, .07]) ball(.035, 3.6 + q, .95, -2.37, mat('#ffd25a'));
  box(.9, .62, .05, -1.0, 2.2, -2.96, mat('#7b4630')); plane(.8, .52, -1.0, 2.2, -2.92, mat('#fff', cv(200, 130, c => { c.fillStyle = '#ffe07a'; c.fillRect(0, 0, 200, 130); c.fillStyle = '#e9773a'; c.beginPath(); c.arc(100, 130, 62, 0, 7); c.fill(); })));
  return { group: g, night };
}
export function buildKitchen() {
  const k = kit(), { g, box, cyl, plane, floor, ball } = k; room(k, stripes('#f0d9a0', '#f5e2b2', '#8fb2a4'), 5, cv(256, 256, c => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = (i + j) % 2 ? '#e8e0d0' : '#8fb2a4'; c.fillRect(i * 64, j * 64, 64, 64); } }));
  const night = windowAt(k, .2, 1.95, 1.3, 1.0, '#fff1d6');
  const green = mat('#5f9a86'), cream = mat('#fff1d6'), dark = mat('#39415c');
  box(3.2, .86, .6, .2, .43, -2.68, green); box(3.3, .07, .68, .2, .89, -2.66, mat('#c98345')); for (let i = 0; i < 4; i++) { box(.7, .66, .03, -1.0 + i * .8, .44, -2.37, mat('#76b09b')); ball(.03, -.74 + i * .8, .5, -2.34, mat('#ffd25a')); }
  // stove with a pot
  box(.8, .9, .64, 2.3, .45, -2.66, mat('#fff')); box(.8, .06, .64, 2.3, .92, -2.66, dark); box(.6, .4, .03, 2.3, .42, -2.33, mat('#2a3058')); cyl(.22, .2, .28, 2.2, 1.09, -2.6, mat('#c8452f')); cyl(.235, .235, .04, 2.2, 1.25, -2.6, mat('#e2604f')); ball(.04, 2.2, 1.3, -2.6, dark);
  // fridge: open box with a light and no food, door swung to the side
  const fx = 3.5; box(.9, 1.9, .06, fx, .95, -2.95, mat('#dff3fb')); for (const q of [-1, 1]) box(.06, 1.9, .6, fx + q * .45, .95, -2.65, mat('#fff')); box(.96, .06, .6, fx, 1.9, -2.65, mat('#fff')); box(.96, .1, .6, fx, .05, -2.65, mat('#fff')); for (const y of [.55, 1.0, 1.45]) box(.84, .025, .5, fx, y, -2.67, mat('#bfe3f2')); plane(.84, 1.8, fx, .97, -2.9, basic('#eafaff')); cyl(.06, .06, .14, fx - .15, 1.09, -2.6, mat('#ffd25a'), 20);
  const door = new T.Group(); door.position.set(fx + .47, .95, -2.35); const d = new T.Mesh(new T.BoxGeometry(.92, 1.9, .09), mat('#fff')); d.position.set(-.46, 0, .02); d.castShadow = true; door.add(d); const hd = new T.Mesh(new T.BoxGeometry(.05, .5, .06), dark); hd.position.set(-.84, .15, .09); door.add(hd); g.add(door);
  // table + chairs (in front)
  cyl(.85, .85, .06, .2, .76, -.75, mat('#c98345'), 48); cyl(.07, .09, .74, .2, .37, -.75, mat('#7b4630')); cyl(.4, .44, .05, .2, .025, -.75, mat('#7b4630'));
  cyl(.19, .11, .1, .62, .85, -.5, mat('#3c8fd8')); cyl(.17, .17, .01, .62, .896, -.5, mat('#9aa35a')); cyl(.19, .11, .1, -.2, .85, -.5, mat('#3c8fd8')); cyl(.17, .17, .01, -.2, .896, -.5, mat('#9aa35a'));
  // front door on the left, hinged; night street behind it
  box(1.2, 2.34, .05, -3.2, 1.17, -2.97, mat('#7b4630')); plane(1.0, 2.14, -3.2, 1.08, -2.93, basic('#fff', cv(128, 256, c => { const q = c.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, '#1c1848'); q.addColorStop(1, '#3b3370'); c.fillStyle = q; c.fillRect(0, 0, 128, 256); c.fillStyle = '#120f30'; c.fillRect(0, 130, 60, 126); c.fillRect(60, 160, 68, 96); c.fillStyle = '#ffd25a'; c.fillRect(20, 150, 12, 16); c.fillRect(90, 180, 12, 16); })));
  const front = new T.Group(); front.position.set(-3.7, 1.08, -2.88); const fb = (w, h, dd, x, y, z, m) => { const o = new T.Mesh(new T.BoxGeometry(w, h, dd), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; front.add(o); }; fb(1.0, 2.14, .06, .5, 0, 0, mat('#c8452f')); for (const y of [-.5, .48]) fb(.7, .7, .03, .5, y, .04, mat('#d9604a')); fb(.08, .08, .08, .9, 0, .07, mat('#ffd25a')); g.add(front);
  box(.14, .012, .24, .2, .797, -.42, mat('#20243a')); const scr = floor(.11, .2, basic('#9fd4f2'), .2, .805, -.42);
  for (const [x, y, c1] of [[-1.55, 2.0, '#8fd0f2'], [-1.05, 2.15, '#ffc9a8']]) { box(.4, .5, .04, x, y, -2.96, mat('#7b4630')); plane(.32, .42, x, y, -2.93, mat('#fff', cv(96, 128, c => { c.fillStyle = c1; c.fillRect(0, 0, 96, 128); c.fillStyle = '#fff'; c.beginPath(); c.arc(48, 56, 26, 0, 7); c.fill(); c.fillStyle = '#ee6d2d'; c.fillRect(20, 84, 56, 44); c.fillStyle = '#20124d'; c.fillRect(38, 50, 6, 10); c.fillRect(54, 50, 6, 10); }))); }
  cyl(.01, .01, .7, .2, 2.85, -.75, dark); cyl(.07, .34, .24, .2, 2.42, -.75, mat('#e9773a'));
  return { group: g, door: front, swing: door, night };
}
export function buildStage() {
  const k = kit(), { g, box, cyl, plane, floor, add } = k;
  floor(14, 10, mat('#fff', rep(planks('#8b4f32', '#96583a'), 5, 4)), 0, 0, 1);
  const cur = rep(cv(512, 256, c => { for (let i = 0; i < 16; i++) { const q = c.createLinearGradient(i * 32, 0, i * 32 + 32, 0); q.addColorStop(0, '#21386f'); q.addColorStop(.5, '#3f63b4'); q.addColorStop(1, '#21386f'); c.fillStyle = q; c.fillRect(i * 32, 0, 32, 256); } }), 3, 1); plane(14, 5, 0, 2.5, -3, mat('#fff', cur));
  box(3.4, 1.0, .06, 0, 2.55, -2.9, mat('#fff', cv(1024, 300, c => { c.fillStyle = '#f6efdf'; c.fillRect(0, 0, 1024, 300); c.strokeStyle = '#d8343f'; c.lineWidth = 24; c.strokeRect(12, 12, 1000, 276); c.fillStyle = '#20124d'; c.font = '700 150px Fredoka'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('TRUST ME', 512, 160); })));
  for (const q of [-1, 1]) for (let i = 0; i < 3; i++) { const x = q * (2.5 + i * .55); cyl(.02, .02, 2.2, x, 1.1, -2.5, mat('#ffd25a')); const f = plane(.5, .75, x + .2, 1.75, -2.47, mat('#fff', cv(96, 128, c => { for (let j = 0; j < 4; j++) { c.fillStyle = j % 2 ? '#fff' : '#d8343f'; c.fillRect(0, j * 32, 96, 32); } }))); f.rotation.z = -.1; }
  // podium + microphone in front of the speaker (speaker stands at z -1.3)
  box(1.1, .82, .5, 0, .41, -.85, mat('#8b4f32')); box(1.26, .07, .62, 0, .85, -.85, mat('#a5623f')); plane(.8, .5, 0, .44, -.595, mat('#fff', cv(256, 160, c => { c.fillStyle = '#2f5bb4'; c.fillRect(0, 0, 256, 160); c.fillStyle = '#ffe07a'; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 26 : 60; c[i ? 'lineTo' : 'moveTo'](128 + Math.cos(a) * r, 84 + Math.sin(a) * r); } c.fill(); })));
  return { group: g };
}
