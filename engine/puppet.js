// 2D puppet rig. Logical canvas 900x1000, feet at y=960, head centre (450,280) r=150.
export const W = 900, H = 1000, UNIT = 0.00205, HEAD_Y = 280, R = 150, FEET = 960;
export const INK = '#20124d';
const LW = 8, TAU = Math.PI * 2;
const lerp = (a, b, t) => a + (b - a) * t;

function shape(c, fill, path, lw = LW, ink = INK) {
  c.beginPath(); path(c); if (fill) { c.fillStyle = fill; c.fill(); }
  if (lw) { c.lineWidth = lw; c.strokeStyle = ink; c.lineJoin = c.lineCap = 'round'; c.stroke(); }
}
function line(c, pts, w, col) {
  c.beginPath(); c.moveTo(...pts[0]);
  if (pts.length === 3) c.quadraticCurveTo(...pts[1], ...pts[2]); else pts.slice(1).forEach(p => c.lineTo(...p));
  c.lineWidth = w; c.strokeStyle = col; c.lineCap = c.lineJoin = 'round'; c.stroke();
}
function limb(c, pts, w, fill, hi) {           // thick tube with an even outline
  const d = k => { c.beginPath(); c.moveTo(...pts[0]); c.lineTo(...pts[1]); c.lineTo(...pts[2]); c.lineWidth = k; c.lineJoin = 'round'; c.lineCap = 'round'; };
  d(w + LW * 2); c.strokeStyle = INK; c.stroke(); d(w); c.strokeStyle = fill; c.stroke();
  if (hi) { c.save(); c.translate(-w * .2, -w * .08); d(w * .2); c.globalAlpha = .55; c.strokeStyle = hi; c.stroke(); c.restore(); }
}
function ik(ax, ay, bx, by, l1, l2, q) {     // two-bone IK, returns [shoulder, elbow, wrist]
  let dx = bx - ax, dy = by - ay, d = Math.hypot(dx, dy) || 1; const m = l1 + l2 - 2;
  if (d > m) { bx = ax + dx / d * m; by = ay + dy / d * m; dx = bx - ax; dy = by - ay; d = m; }
  const a = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))), e = [1, -1].map(k => Math.atan2(dy, dx) + a * k).map(b => [ax + Math.cos(b) * l1, ay + Math.sin(b) * l1]), sc = v => v[0] * q + v[1] * .8;
  return [[ax, ay], sc(e[0]) > sc(e[1]) ? e[0] : e[1], [bx, by]];
}
function hand(c, x, y, ang, pose, side, item) { // drawn pointing down (+y)
  c.save(); c.translate(x, y); c.rotate(ang - Math.PI / 2); c.scale(side, 1);
  const f = (x0, y0, x1, y1, w = 17) => { line(c, [[x0, y0], [x1, y1]], w + 11, INK); line(c, [[x0, y0], [x1, y1]], w, '#fff'); };
  const palm = () => { shape(c, '#fff', k => k.ellipse(0, 20, 25, 24, 0, 0, TAU), 7); };
  if (item && item.behind) item.draw(c);
  if (pose === 'open') { palm(); f(-17, 32, -36, 62); f(-5, 38, -10, 74); f(9, 38, 15, 72); f(20, 20, 46, 32); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(0, 21, 21, 20, 0, 0, TAU); c.fill(); }
  else if (pose === 'point') { palm(); f(-9, 34, -11, 88); f(5, 36, 6, 46); f(17, 30, 18, 40); f(20, 14, 32, 30, 15); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(-1, 20, 20, 19, 0, 0, TAU); c.fill(); }
  else if (pose === 'fist') { shape(c, '#fff', k => k.ellipse(0, 24, 29, 27, 0, 0, TAU), 7); line(c, [[-9, 34], [-9, 48]], 5, INK); line(c, [[5, 35], [5, 49]], 5, INK); f(22, 14, 8, 27, 14); }
  else if (pose === 'pinch') { palm(); f(14, 30, 18, 46); f(4, 34, 6, 54); if (item && !item.behind) item.draw(c); f(-9, 34, -9, 60); f(-22, 20, -23, 50, 15); }
  else { palm(); f(-14, 34, -15, 56); f(1, 38, 1, 62); f(15, 34, 15, 56); f(22, 16, 29, 36, 14); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(0, 20, 20, 19, 0, 0, TAU); c.fill(); }
  if (item && !item.behind && pose !== 'pinch') item.draw(c);
  c.restore();
}

/* ---------- outfits: torso between shoulders (y 460) and hem (y 745) ---------- */
const torso = (top = 84, hem = 108, hy = 745) => k => {
  k.moveTo(-top + 20, 440); k.quadraticCurveTo(-top - 14, 448, -top - 14, 500); k.lineTo(-hem, hy - 14); k.quadraticCurveTo(-hem, hy, -hem + 14, hy);
  k.lineTo(hem - 14, hy); k.quadraticCurveTo(hem, hy, hem, hy - 14); k.lineTo(top + 14, 500); k.quadraticCurveTo(top + 14, 448, top - 20, 440); k.closePath();
};
function shadeTorso(c, path, col) { c.save(); c.beginPath(); path(c); c.clip(); c.fillStyle = col; c.globalAlpha = .55; c.beginPath(); c.moveTo(60, 430); c.quadraticCurveTo(40, 620, 74, 760); c.lineTo(160, 760); c.lineTo(160, 430); c.fill(); c.globalAlpha = .28; c.beginPath(); c.ellipse(0, 440, 120, 40, 0, 0, TAU); c.fillStyle = INK; c.fill(); c.restore(); }

export const LOOKS = {
  you: { sleeve: '#ee6d2d', hi: '#ffa36b', leg: '#33406f', shoe: ['#f6efe2', '#f6efe2'], blush: '#ffb3b0',
    back(c) { shape(c, '#c94f18', k => k.ellipse(0, 432, 112, 46, 0, 0, TAU)); },
    body(c, p) { const t = torso(); shape(c, '#ee6d2d', t); shadeTorso(c, t, '#c94f18'); shape(c, null, t);
      shape(c, '#dd5e20', k => { k.moveTo(-52, 745); k.lineTo(-66, 690); k.quadraticCurveTo(-46, 640, -40, 636); k.lineTo(40, 636); k.quadraticCurveTo(46, 640, 66, 690); k.lineTo(52, 745); }, 6);
      shape(c, '#c94f18', k => { k.moveTo(-82, 446); k.quadraticCurveTo(0, 548, 82, 446); k.quadraticCurveTo(0, 490, -82, 446); }, 6);
      const s = (p.sway || 0) * 10; for (const q of [-1, 1]) { const pts = [[q * 30, 500], [q * 44 + s, 545], [q * 32 + s * 1.5, 590]]; line(c, pts, 17, INK); line(c, pts, 8, '#fff1d6'); line(c, [[q * 32 + s * 1.5, 588], [q * 32 + s * 1.5, 602]], 19, INK); line(c, [[q * 32 + s * 1.5, 588], [q * 32 + s * 1.5, 602]], 10, '#ffe2ae'); } } },
  brad: { sleeve: '#6a7594', hi: '#9aa6c6', leg: '#525c7a', shoe: ['#3b2430', '#3b2430'], cuff: '#fff', watch: true,
    body(c, p) { const t = torso(90, 106, 750); shape(c, '#6a7594', t); shadeTorso(c, t, '#4c5674'); shape(c, null, t);
      shape(c, '#fff', k => { k.moveTo(-40, 440); k.lineTo(0, 610); k.lineTo(40, 440); k.closePath(); }, 6);
      if (!p.noTie) shape(c, '#d8343f', k => { k.moveTo(-13, 462); k.lineTo(13, 462); k.lineTo(8, 480); k.lineTo(17, 570); k.lineTo(0, 600); k.lineTo(-17, 570); k.lineTo(-8, 480); k.closePath(); }, 5);
      for (const q of [-1, 1]) shape(c, '#7d89aa', k => { k.moveTo(q * 40, 438); k.lineTo(q * 78, 500); k.lineTo(q * 56, 512); k.lineTo(q * 66, 530); k.lineTo(q * 2, 622); k.closePath(); }, 6);
      line(c, [[0, 622], [0, 750]], 6, INK); for (const y of [650, 695]) shape(c, '#39415c', k => k.arc(13, y, 6, 0, TAU), 3); },
    tag(c, t) { c.save(); c.translate(98, 690); c.rotate(Math.sin(t * 3) * .12 - .1); line(c, [[0, 0], [10, 26]], 4, INK); shape(c, '#fff6d8', k => { k.moveTo(10, 22); k.lineTo(32, 40); k.lineTo(32, 92); k.lineTo(-12, 92); k.lineTo(-12, 40); k.closePath(); }, 6); c.fillStyle = '#d8343f'; c.font = '700 19px Fredoka'; c.textAlign = 'center'; c.fillText('SALE', 10, 72); c.restore(); },
    badge(c) { line(c, [[-62, 690], [-62, 712]], 5, INK); shape(c, '#2f7fd8', k => k.roundRect(-84, 708, 44, 58, 7), 6); c.fillStyle = '#fff'; c.fillRect(-76, 717, 28, 22); c.fillStyle = '#ffe07a'; c.fillRect(-76, 745, 28, 8); c.fillStyle = INK; c.beginPath(); c.arc(-62, 726, 6, 0, TAU); c.fill(); },
    hairBack() {}, hair(c, y) { shape(c, '#1d1838', k => { k.moveTo(-149, 2); k.bezierCurveTo(-178, -110, -120, -182, 0, -182); k.bezierCurveTo(120, -182, 178, -110, 149, 2); k.quadraticCurveTo(136, -50, 112 + y * 8, -70); k.quadraticCurveTo(70 + y * 20, -112, y * 40, -74); k.quadraticCurveTo(-70 + y * 20, -112, -112 + y * 8, -70); k.quadraticCurveTo(-136, -50, -149, 2); });
      for (const q of [-70, -25, 25, 70]) line(c, [[q + y * 12, -118], [q * 1.1, -150], [q * .9, -168]], 6, '#565083'); } },
  barista: { sleeve: '#fdf7ea', hi: '#fff', leg: '#4a3a55', shoe: ['#fff', '#fff'], blush: '#ffb9b4', lash: true,
    body(c) { const t = torso(80, 98); shape(c, '#fdf7ea', t); shadeTorso(c, t, '#d9cdb8'); shape(c, null, t);
      shape(c, '#2f8f6b', k => { k.moveTo(-46, 530); k.lineTo(46, 530); k.lineTo(58, 600); k.lineTo(92, 612); k.lineTo(98, 760); k.lineTo(-98, 760); k.lineTo(-92, 612); k.lineTo(-58, 600); k.closePath(); }, 7);
      line(c, [[-44, 530], [-56, 446]], 14, INK); line(c, [[44, 530], [56, 446]], 14, INK); line(c, [[-44, 530], [-56, 446]], 6, '#2f8f6b'); line(c, [[44, 530], [56, 446]], 6, '#2f8f6b');
      shape(c, '#fff', k => k.roundRect(-36, 548, 50, 24, 6), 4); },
    hairBack(c) { shape(c, '#a5502c', k => k.arc(0, -186, 56, 0, TAU)); line(c, [[-26, -196], [0, -222], [28, -196]], 6, '#d27a4c'); shape(c, '#8c4022', k => k.ellipse(0, -10, 158, 156, 0, 0, TAU)); },
    hair(c, y) { shape(c, '#a5502c', k => { k.moveTo(-152, 20); k.bezierCurveTo(-182, -100, -110, -176, 0, -176); k.bezierCurveTo(110, -176, 182, -100, 152, 20); k.quadraticCurveTo(138, -40, 96 + y * 20, -78); k.quadraticCurveTo(20 + y * 30, -84, -30 + y * 30, -118); k.quadraticCurveTo(-80, -60, -152, 20); });
      line(c, [[-20 + y * 20, -122], [40, -140], [90, -108]], 6, '#d27a4c'); line(c, [[-60, -96], [-90, -80], [-118, -42]], 6, '#d27a4c'); } },
  kid: { sleeve: '#ffc93c', hi: '#ffe694', leg: '#3f7fc4', shoe: ['#e2483d', '#e2483d'], blush: '#ffb9b4',
    body(c) { const t = torso(80, 104, 740); shape(c, '#ffc93c', t); shadeTorso(c, t, '#e09d1b'); shape(c, null, t); shape(c, '#e2483d', k => { for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 18 : 40; k[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, 600 + Math.sin(a) * r); } k.closePath(); }, 5); },
    hairBack(c) { for (let i = 0; i < 11; i++) { const a = Math.PI * (1 + (i - .5) / 9.5); shape(c, '#3a2433', k => k.arc(Math.cos(a) * 138, Math.sin(a) * 138 - 8, 46, 0, TAU)); } },
    hair(c, y) { c.fillStyle = '#3a2433'; c.beginPath(); c.ellipse(0, -112, 118, 56, 0, 0, TAU); c.fill(); for (let i = 0; i < 6; i++) shape(c, '#3a2433', k => k.arc(-105 + i * 42 + y * 14, -98 - Math.sin(i / 5 * Math.PI) * 18, 31, .1, Math.PI - .1), 6); for (let i = 0; i < 5; i++) line(c, [[-90 + i * 42, -140], [-76 + i * 42, -156], [-62 + i * 42, -142]], 5, '#6d4a5e'); } },
  old: { sleeve: '#8a6242', hi: '#b98d65', leg: '#5d5a4c', shoe: ['#7a3b2a', '#3d6ea8'], brow: '#d5d0e0', beard: true,
    body(c) { const t = torso(86, 122, 800); shape(c, '#8a6242', t); shadeTorso(c, t, '#654428'); shape(c, null, t);
      shape(c, '#cdbf9a', k => { k.moveTo(-34, 440); k.lineTo(-20, 800); k.lineTo(24, 800); k.lineTo(34, 440); k.closePath(); }, 6);
      for (const q of [-1, 1]) shape(c, '#9b7350', k => { k.moveTo(q * 34, 440); k.lineTo(q * 76, 498); k.lineTo(q * 30, 590); k.closePath(); }, 6);
      const patch = (x, y, w, h, r, col) => { c.save(); c.translate(x, y); c.rotate(r); shape(c, col, k => k.roundRect(-w / 2, -h / 2, w, h, 6), 5); for (let i = -1; i <= 1; i++) { line(c, [[i * w * .3, -h / 2 - 7], [i * w * .3, -h / 2 + 7]], 4, INK); line(c, [[i * w * .3, h / 2 - 7], [i * w * .3, h / 2 + 7]], 4, INK); } c.restore(); };
      patch(-74, 690, 50, 46, .15, '#5f86a8'); patch(76, 640, 40, 52, -.12, '#b5573a');
      shape(c, '#654428', k => { k.moveTo(62, 740); k.lineTo(74, 764); k.lineTo(84, 748); k.lineTo(94, 800); k.lineTo(58, 800); k.closePath(); }, 5); },
    hairBack(c) { for (const q of [-1, 1]) for (let i = 0; i < 3; i++) shape(c, '#c6c1d4', k => k.arc(q * (142 - i * 3), -10 + i * 34, 30, 0, TAU)); },
    hair(c, y) { c.translate(0, -34); shape(c, '#6f6350', k => { k.moveTo(-158, -60); k.bezierCurveTo(-176, -170, -80, -206, 10, -200); k.bezierCurveTo(120, -198, 180, -140, 160, -60); k.closePath(); });
      shape(c, '#857762', k => { k.moveTo(-150 + y * 26, -62); k.quadraticCurveTo(y * 60, -128, 150 + y * 26, -62); k.quadraticCurveTo(y * 90, -26, -150 + y * 26, -62); }); line(c, [[-60, -176], [-20, -140], [-30 + y * 20, -108]], 5, '#4f4537'); line(c, [[70, -172], [50, -140], [60 + y * 20, -106]], 5, '#4f4537'); } },
  guard: { sleeve: '#3a63b8', hi: '#7f9fe0', leg: '#27406f', shoe: ['#1b1533', '#1b1533'],
    body(c) { const t = torso(96, 122, 750); shape(c, '#3a63b8', t); shadeTorso(c, t, '#284a91'); shape(c, null, t); shape(c, '#1b1533', k => { k.moveTo(-14, 446); k.lineTo(14, 446); k.lineTo(10, 620); k.lineTo(0, 640); k.lineTo(-10, 620); k.closePath(); }, 5); shape(c, '#ffd25a', k => { for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 12 : 26; k[i ? 'lineTo' : 'moveTo'](62 + Math.cos(a) * r, 540 + Math.sin(a) * r); } k.closePath(); }, 5); shape(c, '#1b1533', k => k.rect(-120, 704, 240, 26), 5); shape(c, '#ffd25a', k => k.roundRect(-20, 700, 40, 34, 6), 5); },
    hair(c, y, p) { const x = y * 68; for (const q of [-1, 1]) shape(c, '#6b3f24', k => { k.moveTo(x, 58); k.quadraticCurveTo(x + q * 36, 40, x + q * 66, 76); k.quadraticCurveTo(x + q * 30, 90, x, 76); k.closePath(); }, 6);
      if (p.hat === 'off') { for (const q of [-.5, 0, .5]) line(c, [[q * 30, -148], [q * 60, -178], [q * 90 + 8, -184]], 7, INK); return; }
      const h = p.hat || {}; c.save(); c.translate((h.x || 0), (h.y || 0) - 6); c.rotate(h.r || 0); shape(c, '#284a91', k => { k.moveTo(-148, -78); k.bezierCurveTo(-210, -190, -90, -214, 0, -206); k.bezierCurveTo(90, -214, 210, -190, 148, -78); k.closePath(); }); shape(c, '#1b1533', k => { k.moveTo(-148, -80); k.quadraticCurveTo(0, -112, 148, -80); k.lineTo(146, -52); k.quadraticCurveTo(0, -86, -146, -52); k.closePath(); }, 6); shape(c, '#ffd25a', k => k.arc(y * 40, -142, 20, 0, TAU), 6); shape(c, '#1b1533', k => { k.moveTo(-96 + y * 40, -66); k.quadraticCurveTo(y * 60, -96, 96 + y * 40, -66); k.quadraticCurveTo(y * 70, -34, -96 + y * 40, -66); }, 6); c.restore(); } },
  manager: { sleeve: '#3f6b57', hi: '#7fae96', leg: '#2f5142', shoe: ['#3b2430', '#3b2430'], cuff: '#fff', blush: '#ffc4b8',
    body(c) { const t = torso(88, 122, 745); shape(c, '#3f6b57', t); shadeTorso(c, t, '#2c5041'); shape(c, null, t); shape(c, '#fff', k => { k.moveTo(-44, 440); k.lineTo(0, 600); k.lineTo(44, 440); k.closePath(); }, 6); for (const q of [-1, 1]) { shape(c, '#548570', k => { k.moveTo(q * 44, 438); k.lineTo(q * 80, 505); k.lineTo(q * 2, 612); k.closePath(); }, 6); shape(c, '#d8343f', k => { k.moveTo(0, 466); k.lineTo(q * 34, 448); k.lineTo(q * 34, 486); k.closePath(); }, 5); } for (const y of [650, 695]) shape(c, '#ffd25a', k => k.arc(0, y, 7, 0, TAU), 4); },
    hairBack(c) { for (const q of [-1, 1]) for (let i = 0; i < 3; i++) shape(c, '#8e7f8f', k => k.arc(q * (140 - i * 2), -44 + i * 30, 32, 0, TAU)); },
    hair(c, y) { const x = y * 62; for (const q of [-1, 1]) { c.beginPath(); c.arc(x + q * 54 * (1 - .12 * q * y), 12, 46, 0, TAU); c.fillStyle = 'rgba(170,220,255,.18)'; c.fill(); c.lineWidth = 8; c.strokeStyle = '#8a5a1c'; c.stroke(); } line(c, [[x - 10, 8], [x + 10, 8]], 8, '#8a5a1c'); line(c, [[-20, -148], [0, -176], [34, -168]], 7, '#8e7f8f'); } },
  teller: { sleeve: '#e98fb0', hi: '#ffc4d8', leg: '#4a3a55', shoe: ['#fff', '#fff'], blush: '#ffb9b4', lash: true,
    body(c) { const t = torso(80, 100); shape(c, '#e98fb0', t); shadeTorso(c, t, '#c96a8f'); shape(c, null, t); for (const q of [-1, 1]) shape(c, '#fff', k => { k.moveTo(0, 470); k.lineTo(q * 60, 442); k.lineTo(q * 50, 500); k.closePath(); }, 6); shape(c, '#fff', k => k.roundRect(20, 556, 54, 24, 6), 4); },
    hairBack(c) { shape(c, '#d9a43a', k => { k.moveTo(-158, 0); k.bezierCurveTo(-180, -130, -100, -178, 0, -178); k.bezierCurveTo(100, -178, 180, -130, 158, 0); k.quadraticCurveTo(190, 120, 130, 130); k.lineTo(-130, 130); k.quadraticCurveTo(-190, 120, -158, 0); }); },
    hair(c, y) { shape(c, '#f0c04e', k => { k.moveTo(-152, 30); k.bezierCurveTo(-182, -100, -110, -176, 0, -176); k.bezierCurveTo(110, -176, 182, -100, 152, 30); k.quadraticCurveTo(140, -50, 60 + y * 20, -104); k.quadraticCurveTo(-70 + y * 20, -40, -152, 30); }); line(c, [[40, -144], [90, -116], [120, -70]], 6, '#ffe39a'); } },
  woman: { sleeve: '#2c2744', hi: '#5a5283', leg: '#2c2744', shoe: ['#111', '#111'], lash: true, lips: '#b3203a',
    body(c) { const t = torso(82, 112, 800); shape(c, '#2c2744', t); shadeTorso(c, t, '#17132a'); shape(c, null, t); line(c, [[0, 500], [0, 800]], 6, INK); for (const y of [560, 620, 680]) shape(c, '#d3a94a', k => k.arc(-20, y, 8, 0, TAU), 4); },
    collar(c) { shape(c, '#3a3459', k => { k.moveTo(-98, 500); k.lineTo(-116, 404); k.quadraticCurveTo(-60, 440, 0, 500); k.quadraticCurveTo(60, 440, 116, 404); k.lineTo(98, 500); k.lineTo(0, 560); k.closePath(); }); },
    hairBack(c) { shape(c, '#120d26', k => { k.moveTo(-164, 0); k.bezierCurveTo(-186, -130, -100, -184, 0, -184); k.bezierCurveTo(100, -184, 186, -130, 164, 0); k.lineTo(178, 168); k.quadraticCurveTo(0, 206, -178, 168); k.closePath(); }); },
    hair(c, y) { shape(c, '#1b1533', k => { k.moveTo(-154, 110); k.quadraticCurveTo(-182, -50, -140, -106); k.bezierCurveTo(-100, -180, 100, -180, 140, -106); k.quadraticCurveTo(182, -50, 154, 110); k.quadraticCurveTo(132, 20, 124 + y * 8, -44); k.lineTo(-124 + y * 8, -44); k.quadraticCurveTo(-132, 20, -154, 110); }); line(c, [[-70, -128], [0, -152], [74, -126]], 9, '#4b4276'); } },
  mom: { sleeve: '#b06a9c', hi: '#d99cc6', leg: '#5a5283', shoe: ['#f0c9a0', '#f0c9a0'], blush: '#ffb3b0', lash: true, brow: '#d5d0e0',
    body(c, p) { const t = torso(88, 112, 770); shape(c, '#b06a9c', t); shadeTorso(c, t, '#8a4a7a'); shape(c, null, t);
      if (p.coat) { shape(c, '#7d8f6a', t); shadeTorso(c, t, '#5f7050'); shape(c, null, t); shape(c, '#c98345', k => { k.moveTo(-40, 440); k.lineTo(-26, 770); k.lineTo(26, 770); k.lineTo(40, 440); k.closePath(); }, 6); shape(c, '#b06a9c', k => { k.moveTo(-18, 440); k.lineTo(-10, 770); k.lineTo(10, 770); k.lineTo(18, 440); k.closePath(); }, 5); for (const q of [-1, 1]) shape(c, '#a86a34', k => { k.moveTo(q * 38, 440); k.lineTo(q * 84, 500); k.lineTo(q * 30, 580); k.closePath(); }, 6); return; }
      shape(c, '#fff1d6', k => { k.moveTo(-40, 440); k.quadraticCurveTo(0, 520, 40, 440); k.lineTo(30, 770); k.lineTo(-30, 770); k.closePath(); }, 6); for (const y of [590, 650, 710]) shape(c, '#ffd25a', k => k.arc(42, y, 8, 0, TAU), 4); },
    hairBack(c) { shape(c, '#aaa3bd', k => k.arc(10, -182, 50, 0, TAU)); line(c, [[-14, -190], [10, -212], [34, -188]], 6, '#d5d0e0'); shape(c, '#98909f', k => k.ellipse(0, -8, 160, 156, 0, 0, TAU)); },
    hair(c, y) { shape(c, '#b9b3c9', k => { k.moveTo(-152, 24); k.bezierCurveTo(-184, -100, -110, -176, 0, -176); k.bezierCurveTo(110, -176, 184, -100, 152, 24); k.quadraticCurveTo(140, -50, 70 + y * 20, -96); k.quadraticCurveTo(0 + y * 30, -116, -70 + y * 20, -96); k.quadraticCurveTo(-140, -50, -152, 24); }); line(c, [[-60, -126], [0, -148], [64, -124]], 6, '#e4e0ee');
      const x = y * 62; for (const q of [-1, 1]) { c.beginPath(); c.arc(x + q * 54 * (1 - .12 * q * y), 14, 48, 0, TAU); c.fillStyle = 'rgba(170,220,255,.14)'; c.fill(); c.lineWidth = 7; c.strokeStyle = '#b5573a'; c.stroke(); } line(c, [[x - 8, 8], [x + 8, 8]], 7, '#b5573a'); } },
  politician: { sleeve: '#27406f', hi: '#5f7fc0', leg: '#1f3359', shoe: ['#1b1533', '#1b1533'], cuff: '#fff', blush: '#ffb9a0',
    body(c, p) { const t = torso(94, 116, 750); shape(c, '#27406f', t); shadeTorso(c, t, '#1a2c52'); shape(c, null, t); shape(c, '#fff', k => { k.moveTo(-42, 440); k.lineTo(0, 620); k.lineTo(42, 440); k.closePath(); }, 6); shape(c, '#3ddc68', k => { k.moveTo(-14, 462); k.lineTo(14, 462); k.lineTo(8, 482); k.lineTo(18, 578); k.lineTo(0, 606); k.lineTo(-18, 578); k.lineTo(-8, 482); k.closePath(); }, 5); for (const q of [-1, 1]) shape(c, '#35558f', k => { k.moveTo(q * 42, 438); k.lineTo(q * 82, 500); k.lineTo(q * 2, 630); k.closePath(); }, 6); shape(c, '#ffe07a', k => k.arc(66, 560, 13, 0, TAU), 5); },
    hair(c, y) { shape(c, '#e8b84a', k => { k.moveTo(-150, 0); k.bezierCurveTo(-200, -90, -150, -210, -20, -206); k.bezierCurveTo(60, -240, 200, -170, 150, 0); k.quadraticCurveTo(140, -60, 104 + y * 10, -84); k.quadraticCurveTo(10 + y * 30, -60, -90 + y * 20, -104); k.quadraticCurveTo(-138, -60, -150, 0); }); line(c, [[-80, -150], [0, -176], [90, -150]], 7, '#ffe39a'); line(c, [[-50, -124], [20, -140], [100, -112]], 6, '#c8922a'); } },
  gym: { sleeve: '#fdf2ee', hi: '#fff', leg: '#2f5142', shoe: ['#e2483d', '#e2483d'], blush: '#ff9a94',
    body(c) { const t = torso(92, 100, 745); shape(c, '#e2483d', t); shadeTorso(c, t, '#a82c2c'); shape(c, null, t); shape(c, '#fff', k => { k.moveTo(-50, 440); k.quadraticCurveTo(0, 540, 50, 440); k.closePath(); }, 6); c.fillStyle = '#fff'; c.font = '700 50px Fredoka'; c.textAlign = 'center'; c.fillText('BEAST', 0, 640); },
    hair(c, y) { shape(c, '#6b3f24', k => { k.moveTo(-140, -62); k.bezierCurveTo(-120, -190, 120, -190, 140, -62); k.quadraticCurveTo(y * 20, -130, -140, -62); }); shape(c, '#ffc93c', k => { k.moveTo(-148, -40); k.quadraticCurveTo(0 + y * 20, -100, 148, -40); k.lineTo(142, -72); k.quadraticCurveTo(0 + y * 20, -136, -142, -72); k.closePath(); }, 6); } },
  clown: { sleeve: '#3ddc9a', hi: '#a8ffd8', leg: '#ffc93c', shoe: ['#e2483d', '#2f7fd8'], blush: '#ff6a6a',
    body(c) { const t = torso(92, 124, 760); shape(c, '#3ddc9a', t); shadeTorso(c, t, '#23a870'); for (const [x, y, q] of [[-56, 540, '#ffe07a'], [50, 600, '#ff7aa8'], [-40, 680, '#2f7fd8'], [60, 710, '#ffe07a']]) { c.fillStyle = q; c.beginPath(); c.arc(x, y, 20, 0, TAU); c.fill(); } shape(c, null, t); for (const y of [560, 640]) shape(c, '#e2483d', k => k.arc(0, y, 15, 0, TAU), 5); },
    collar(c) { for (let i = 0; i < 7; i++) shape(c, i % 2 ? '#fff' : '#ffe07a', k => k.ellipse(-105 + i * 35, 448 + Math.sin(i / 6 * 3.14) * 22, 30, 24, 0, 0, TAU), 6); },
    hairBack(c) { for (const q of [-1, 1]) for (const [a, b, r] of [[150, -70, 54], [176, -10, 54], [148, 44, 44]]) shape(c, '#ff6a2d', k => k.arc(q * a, b, r, 0, TAU)); },
    hair(c, y) { shape(c, '#2f7fd8', k => { k.moveTo(-52, -140); k.lineTo(12, -262); k.lineTo(62, -140); k.quadraticCurveTo(4, -116, -52, -140); }); shape(c, '#fff', k => k.arc(12, -262, 17, 0, TAU), 6); shape(c, '#e2483d', k => k.arc(y * 68, 50, 27, 0, TAU), 7); c.fillStyle = '#fff'; c.beginPath(); c.arc(y * 68 - 9, 41, 7, 0, TAU); c.fill(); } },
  grump: { sleeve: '#7a7f92', hi: '#a9aec2', leg: '#4a4256', shoe: ['#3b2430', '#3b2430'], blush: '#ffc4b8', brow: '#6b5a50',
    body(c) { const t = torso(90, 116, 750); shape(c, '#7a7f92', t); shadeTorso(c, t, '#5a5f72'); shape(c, null, t); for (const y of [540, 610, 680]) line(c, [[-98, y], [98, y]], 9, '#5a5f72'); shape(c, null, t); },
    hair(c, y) { const x = y * 30; shape(c, '#9ad14a', k => k.ellipse(x, -104, 196, 36, 0, 0, TAU)); shape(c, '#b6ea5e', k => { k.moveTo(x - 104, -108); k.lineTo(x - 90, -236); k.quadraticCurveTo(x, -262, x + 90, -236); k.lineTo(x + 104, -108); k.quadraticCurveTo(x, -84, x - 104, -108); }); shape(c, '#e2483d', k => { k.moveTo(x - 100, -138); k.quadraticCurveTo(x, -114, x + 100, -138); k.lineTo(x + 104, -108); k.quadraticCurveTo(x, -84, x - 104, -108); k.closePath(); }, 6); line(c, [[x + 60, -130], [x + 120, -230], [x + 96, -300]], 20, INK); line(c, [[x + 60, -130], [x + 120, -230], [x + 96, -300]], 9, '#ff7aa8'); } },
};

function face(c, p, L) {
  const y = p.yaw || 0, v = p.pitch || 0, ex = 54, fx = y * 62, fy = v * 30;
  if (L.blush && !p.noBlush) { c.fillStyle = L.blush; c.globalAlpha = .85; for (const q of [-1, 1]) { c.beginPath(); c.ellipse(fx + q * 88 * (1 - .22 * q * y), fy + 62, 22, 13, 0, 0, TAU); c.fill(); } c.globalAlpha = 1; }
  const wide = p.wide || 0, lid = Math.min(1, Math.max(p.lid ?? .12, p.blink || 0)), lx = p.lx || 0, ly = p.ly || 0;
  for (const q of [-1, 1]) {
    const x = fx + q * ex * (1 - .12 * q * y), sq = 1 - .25 * Math.max(0, q * y), rx = (wide ? 41 : 27) * sq, ry = wide ? 47 : 36, yy = fy + 12;
    if (lid > .9) { line(c, [[x - 30 * sq, yy + 6], [x, yy + 20], [x + 30 * sq, yy + 6]], 9, INK); }
    else {
      c.save(); c.beginPath(); c.rect(x - 70, yy - ry - 8 - (lid < .06 ? 20 : 0) + lid * (ry * 2 + 8), 140, 220); c.clip();
      if (wide) { shape(c, '#fff', k => k.ellipse(x, yy, rx, ry, 0, 0, TAU), 7); c.fillStyle = INK; c.beginPath(); c.ellipse(x + lx * 18, yy + ly * 20, 13, 16, 0, 0, TAU); c.fill(); }
      else { const X = x + lx * 11, Y = yy + ly * 11; const g = c.createLinearGradient(0, Y - ry, 0, Y + ry); g.addColorStop(0, '#1a0d45'); g.addColorStop(.6, '#2a1763'); g.addColorStop(1, '#5a3fa0'); c.fillStyle = g; c.beginPath(); c.ellipse(X, Y, rx, ry, 0, 0, TAU); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(X - 8 * sq + lx * 4, Y - 11, 7.5, 9, 0, 0, TAU); c.fill(); c.globalAlpha = .7; c.beginPath(); c.arc(X + 8 * sq, Y + 13, 4, 0, TAU); c.fill(); c.globalAlpha = 1; }
      c.restore();
      const ly0 = yy - ry - 4 + lid * (ry * 2 + 8);
      if (lid > .05 && !wide) line(c, [[x - 35 * sq, ly0 + 3 + (q < 0 ? 2 : 0)], [x, ly0 - 5 * (1 - lid)], [x + 35 * sq, ly0 + 3 + (q > 0 ? 2 : 0)]], 9, INK);
    }
    if (L.lash) { const o = q * 33 * sq; line(c, [[x + o, yy - 16], [x + o + q * 15, yy - 27]], 7, INK); line(c, [[x + o * 1.03, yy - 4], [x + o + q * 17, yy - 9]], 7, INK); }
    const b = p.brow || 0, bh = (p.browUp || 0) * 20 + (p.browSkew || 0) * q * 12, by = fy - 50 - (wide ? 14 : 0) - bh;   // brow>0 angry, <0 sad
    const bp = [[x - 36 * sq, by + (q < 0 ? -b : b) * 15 + 3], [x, by - 9], [x + 36 * sq, by + (q < 0 ? b : -b) * 15 + 3]];
    if (L.brow) line(c, bp, 24, INK); line(c, bp, L.brow ? 12 : 11, L.brow || INK);
  }
  const mx = fx * 1.1, my = fy + 88;
  if (L.beard) {
    shape(c, '#c6c1d4', k => { k.moveTo(-152, -6); k.quadraticCurveTo(-118, 20, -112, 56); k.quadraticCurveTo(-86, 40, mx - 62, my - 22); k.quadraticCurveTo(mx, my - 52, mx + 62, my - 22); k.quadraticCurveTo(86, 40, 112, 56); k.quadraticCurveTo(118, 20, 152, -6); k.quadraticCurveTo(168, 90, 122, 128); k.quadraticCurveTo(120, 176, 76, 172); k.quadraticCurveTo(58, 214, 16, 198); k.quadraticCurveTo(-26, 222, -54, 180); k.quadraticCurveTo(-104, 186, -112, 136); k.quadraticCurveTo(-166, 100, -152, -6); });
    for (const [a, b] of [[-62, 140], [-20, 168], [30, 164], [68, 134]]) line(c, [[a, b - 22], [a + 3, b - 6], [a + 1, b + 8]], 5, '#9a93b0');
  }
  const o = p.open || 0, s = p.smile ?? .2, w = (p.mw || 1) * 30;
  if (o > .1) {
    const h = 10 + o * 40, W2 = w * (1.02 + .22 * s - .2 * (o > .7 ? 1 : 0) * (s < .1 ? 1 : 0));
    shape(c, '#3a1240', k => { k.moveTo(mx - W2, my - s * 10); k.quadraticCurveTo(mx, my - 6 + s * 8, mx + W2, my - s * 10); k.quadraticCurveTo(mx + W2 * .9, my + h, mx, my + h); k.quadraticCurveTo(mx - W2 * .9, my + h, mx - W2, my - s * 10); }, 7, L.lips || INK);
    if (o > .3) { c.save(); c.beginPath(); c.ellipse(mx, my + h * .5, W2 * .85, h * .46, 0, 0, TAU); c.clip(); c.fillStyle = '#f0677c'; c.beginPath(); c.ellipse(mx, my + h, W2 * .7, h * .42, 0, 0, TAU); c.fill(); c.restore(); }
  } else if (L.lips) shape(c, L.lips, k => { k.moveTo(mx - w * .7, my); k.quadraticCurveTo(mx, my - 12, mx + w * .7, my); k.quadraticCurveTo(mx, my + 16, mx - w * .7, my); }, 5);
  else line(c, [[mx - w * (1 - (p.smirk || 0) * .3), my - s * 9 + (p.smirk || 0) * 5], [mx, my + s * 15], [mx + w, my - s * 9 - (p.smirk || 0) * 9]], 9, INK);
  if (L.beard) for (const q of [-1, 1]) shape(c, '#e4e0ee', k => { k.moveTo(mx, my - 32); k.quadraticCurveTo(mx + q * 40, my - 46, mx + q * 72, my - 2); k.quadraticCurveTo(mx + q * 30, my - 2, mx, my - 14); k.closePath(); }, 5);
  if (p.sweat) { c.save(); c.translate(fx + 118, -70 + p.sweat * 46); shape(c, '#8fdcff', k => { k.moveTo(0, -26); k.quadraticCurveTo(20, 6, 0, 14); k.quadraticCurveTo(-20, 6, 0, -26); }, 5); c.restore(); }
}

export function drawPuppet(c, name, p) {
  const L = LOOKS[name], legs = p.walk;
  c.save(); c.translate(450, 0);
  // legs
  if (!p.noLegs) for (const q of [-1, 1]) {
    const ph = legs != null ? legs * TAU + (q > 0 ? Math.PI : 0) : 0, sx = legs != null ? Math.sin(ph) * 46 : 0, up = legs != null ? Math.max(0, Math.cos(ph)) * 34 : 0;
    const fx = q * 44 + sx, fy = FEET - 20 - up, hip = [q * 42, 735];
    limb(c, [hip, [(hip[0] + fx) / 2 + (p.yaw || 0) * (legs != null ? 10 : 0), (735 + fy) / 2], [fx, fy - 12]], 62, L.leg, null);
    const t = (p.yaw || 0) * 14; shape(c, L.shoe[q < 0 ? 0 : 1], k => { k.moveTo(fx - 38 + t, fy + 18); k.quadraticCurveTo(fx - 42 + t, fy - 22, fx + t, fy - 22); k.quadraticCurveTo(fx + 42 + t, fy - 22, fx + 38 + t, fy + 18); k.closePath(); }, 7); line(c, [[fx - 34 + t, fy + 10], [fx + 34 + t, fy + 10]], 4, INK);
  }
  // upper body leans around the hips
  const breath = Math.sin((p.t || 0) * 2.6 + name.length) * 3;
  c.translate(0, 735); c.rotate(p.lean || 0); c.translate(0, -735 + (p.bob || 0));
  if (L.back) L.back(c);
  const hx = (p.headX || 0), hy = HEAD_Y + breath + (p.headY || 0), tilt = p.tilt || 0;
  const head = fn => { c.save(); c.translate(hx, hy + R); c.rotate(tilt); c.scale(1 + (p.sq || 0), 1 - (p.sq || 0)); c.translate(0, -R); fn(); c.restore(); };
  if (L.hairBack) head(() => L.hairBack(c));
  const arm = (q, a) => { a = a || {}; const sh = [q * 86, 496], tx = q * (a.x ?? 124), ty = a.y ?? (716 + breath), P = ik(...sh, tx, ty, 124, 122, q);
    limb(c, P, 54, L.sleeve, L.hi); const an = Math.atan2(P[2][1] - P[1][1], P[2][0] - P[1][0]), e = [P[2][0] + Math.cos(an) * 20, P[2][1] + Math.sin(an) * 20];
    if (L.cuff) { line(c, [P[2], [P[2][0] + Math.cos(an) * 14, P[2][1] + Math.sin(an) * 14]], 62, INK); line(c, [P[2], [P[2][0] + Math.cos(an) * 14, P[2][1] + Math.sin(an) * 14]], 46, '#fff'); }
    hand(c, ...e, an + (a.rot || 0), a.hand, q, a.item);
    if (L.watch && q > 0) { c.save(); c.translate(e[0], e[1]); c.rotate(an); shape(c, '#f2b61f', k => k.roundRect(-14, -34, 24, 68, 8), 6); shape(c, '#ffe27a', k => k.arc(-2, 0, 24, 0, TAU), 6); shape(c, '#fff', k => k.arc(-2, 0, 14, 0, TAU), 4); line(c, [[-2, 0], [-2, -8]], 4, INK); line(c, [[-2, 0], [5, 0]], 4, INK); c.restore(); } };
  if (p.backArm) arm(p.backArm, p.backArm < 0 ? p.armL : p.armR);
  L.body(c, p); if (L.tag && p.tag) L.tag(c, p.t || 0); if (p.badge && L.badge) L.badge(c);
  const front = []; for (const q of [-1, 1]) if (p.backArm !== q) front.push(q);
  const low = front.filter(q => !((q < 0 ? p.armL : p.armR) || {}).over); low.forEach(q => arm(q, q < 0 ? p.armL : p.armR));
  if (L.collar) L.collar(c);
  head(() => {
    const g = c.createRadialGradient(-40, -46, 40, 0, 0, R * 1.05); g.addColorStop(0, '#fff'); g.addColorStop(.72, '#fdfbff'); g.addColorStop(1, '#d9d2ee');
    shape(c, g, k => k.arc(0, 0, R, 0, TAU)); c.save(); c.beginPath(); c.arc(0, 0, R - 4, 0, TAU); c.clip(); face(c, p, L.beard ? { ...L } : L); c.restore();
    if (L.beard) face(c, p, L); if (L.hair) L.hair(c, p.yaw || 0, p);
  });
  front.filter(q => !low.includes(q)).forEach(q => arm(q, q < 0 ? p.armL : p.armR));
  c.restore();
}
