import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, continueRender, delayRender, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/fredoka/600.css';
import '@fontsource/fredoka/700.css';
import {Character, CharProps} from './Character';
import {Book, Card, Demon, DemonFace, Pile, Steam, Whisper, Zzz} from './Props';
import {INK, clamp, lerp, lin, pop, seg, showWin, smooth, track} from './lib';

export const FPS = 30;
export const DURATION = 62 * FPS;

// ---------- timeline constants (seconds) ----------
const T_WALL = 25.4; // cut to the wall of books
const T_GRAB = 33.0; // back to bedroom, grab the shadow
const T_BLACK = 51.6; // smash to black
const T_END = 52.2; // wake up on Monday again

const DAY_FLIPS: [number, string][] = [
  [-1, 'MON'],
  [14.8, 'TUE'],
  [18.4, 'WED'],
  [21.6, 'THU'],
  [24.4, 'SUN'],
];
const PILE_TIMES = [-1, 15.5, 19.0, 19.15, 19.3, 22.0, 22.15, 22.3, 22.45];

// bedroom layout (world = 1920x1080)
const FLOOR = 840;
const BED_X0 = 420;
const BED_X1 = 1190;
const NIGHT_X = 1320; // nightstand centre
const NIGHT_TOP = 660;
const SIT: [number, number] = [990, 735];
const LIE: [number, number] = [860, 748];
const CS = 0.62; // character scale in the bedroom

const Defs: React.FC = () => (
  <defs>
    <filter id="glowL" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="14" />
    </filter>
    <filter id="glowS" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <filter id="silhouette" x="-30%" y="-30%" width="160%" height="160%">
      <feColorMatrix type="matrix" values="0 0 0 0 0.04  0 0 0 0 0.03  0 0 0 0 0.06  0 0 0 1 0" result="dark" />
      <feMorphology in="SourceAlpha" operator="dilate" radius="5" result="fat" />
      <feFlood floodColor="#FF3D8B" />
      <feComposite in2="fat" operator="in" result="pink" />
      <feGaussianBlur in="pink" stdDeviation="9" result="pinkGlow" />
      <feMerge>
        <feMergeNode in="pinkGlow" />
        <feMergeNode in="pink" />
        <feMergeNode in="dark" />
      </feMerge>
    </filter>
    <clipPath id="aboveBed">
      <rect x={-600} y={-600} width={3120} height={1320} />
    </clipPath>
    <radialGradient id="lampPool" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor="#FFD98A" stopOpacity="0.75" />
      <stop offset="100%" stopColor="#FFD98A" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="lampHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor="#FFE9B0" stopOpacity="0.9" />
      <stop offset="100%" stopColor="#FFE9B0" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="pinkHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor="#FF3D8B" stopOpacity="0.55" />
      <stop offset="100%" stopColor="#FF3D8B" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="goldHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor="#FFE9A0" stopOpacity="0.95" />
      <stop offset="100%" stopColor="#FFC53D" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="nightSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#0A1230" />
      <stop offset="100%" stopColor="#1B2C5C" />
    </linearGradient>
    <radialGradient id="vig" cx="50%" cy="50%" r="75%">
      <stop offset="55%" stopColor="#000" stopOpacity="0" />
      <stop offset="100%" stopColor="#000" stopOpacity="0.6" />
    </radialGradient>
  </defs>
);

// ---------- bedroom background ----------
const dayAt = (t: number) => {
  let cur = 'MON';
  let prev = 'MON';
  let flipT = -10;
  for (const [ft, d] of DAY_FLIPS) {
    if (t >= ft) {
      prev = cur;
      cur = d;
      flipT = ft;
    }
  }
  return {cur, prev, k: clamp((t - flipT) / 0.4)};
};

const Calendar: React.FC<{t: number; ending: boolean}> = ({t, ending}) => {
  const x = 1500;
  const y = 150;
  const w = 210;
  const h = 240;
  const d = ending ? {cur: 'MON', prev: 'MON', k: 1} : dayAt(t);
  const page = (txt: string) => (
    <g>
      <rect x={x} y={y} width={w} height={h} rx={14} fill="#FBFDFF" stroke={INK} strokeWidth={6} />
      <rect x={x} y={y} width={w} height={62} rx={14} fill="#E2483D" stroke={INK} strokeWidth={6} />
      <rect x={x + 3} y={y + 40} width={w - 6} height={20} fill="#E2483D" />
      <text x={x + w / 2} y={y + 172} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={84} fill="#222">
        {txt}
      </text>
    </g>
  );
  return (
    <g>
      <line x1={x + w / 2} y1={y - 40} x2={x + w / 2} y2={y} stroke={INK} strokeWidth={4} />
      <circle cx={x + w / 2} cy={y - 42} r={7} fill="#9C7F70" stroke={INK} strokeWidth={4} />
      {page(d.cur)}
      {d.k < 1 && (
        <g transform={`translate(0,${y}) scale(1,${1 - 2 * d.k}) translate(0,${-y})`} opacity={1 - d.k * 0.3}>
          {page(d.prev)}
        </g>
      )}
      {[0, 1, 2].map((i) => (
        <circle key={i} cx={x + 50 + i * 55} cy={y + 8} r={8} fill="#222" />
      ))}
    </g>
  );
};

const Bedroom: React.FC<{t: number; lamp: number; ending: boolean}> = ({t, lamp, ending}) => {
  const stars = [
    [210, 210],
    [330, 180],
    [390, 300],
    [250, 360],
    [300, 420],
    [400, 240],
  ];
  return (
    <g>
      <rect x={-600} y={-600} width={3120} height={FLOOR + 600} fill="#1F2B52" />
      {/* wallpaper stripes */}
      {Array.from({length: 26}).map((_, i) => (
        <rect key={i} x={-600 + i * 130} y={-600} width={60} height={FLOOR + 600} fill="#22305A" />
      ))}
      <rect x={-600} y={FLOOR} width={3120} height={900} fill="#2C2338" />
      {Array.from({length: 8}).map((_, i) => (
        <line key={i} x1={-600} y1={FLOOR + 30 + i * i * 9} x2={2520} y2={FLOOR + 30 + i * i * 9} stroke="#251D30" strokeWidth={4} />
      ))}
      <rect x={-600} y={FLOOR - 18} width={3120} height={22} fill="#3A2E48" stroke={INK} strokeWidth={4} />
      {/* window */}
      <rect x={160} y={130} width={280} height={340} rx={10} fill="url(#nightSky)" stroke={INK} strokeWidth={8} />
      <circle cx={360} cy={220} r={44} fill="#FFF3C4" />
      <circle cx={378} cy={206} r={40} fill="#13204A" />
      {stars.map(([sx, sy], i) => (
        <circle key={i} cx={sx} cy={sy} r={3 + (i % 2)} fill="#FFF3C4" opacity={0.6 + 0.4 * Math.sin(t * 2 + i)} />
      ))}
      <line x1={300} y1={130} x2={300} y2={470} stroke="#C2925F" strokeWidth={10} />
      <line x1={160} y1={300} x2={440} y2={300} stroke="#C2925F" strokeWidth={10} />
      <rect x={160} y={130} width={280} height={340} rx={10} fill="none" stroke="#C2925F" strokeWidth={14} />
      <rect x={160} y={130} width={280} height={340} rx={10} fill="none" stroke={INK} strokeWidth={5} />
      <rect x={140} y={466} width={320} height={22} rx={6} fill="#AD7E58" stroke={INK} strokeWidth={5} />
      {/* moonlight on wall */}
      <polygon points="160,470 440,470 620,840 260,840" fill="#9FC3FF" opacity={0.05} />
      <Calendar t={t} ending={ending} />
      {/* poster */}
      <rect x={640} y={190} width={170} height={220} rx={8} fill="#2F7FD8" stroke={INK} strokeWidth={6} transform="rotate(-3 725 300)" />
      <polygon points="680,370 725,250 770,370" fill="#FFE07A" stroke={INK} strokeWidth={5} transform="rotate(-3 725 300)" />
    </g>
  );
};

const Bed: React.FC<{under: React.ReactNode}> = ({under}) => (
  <g>
    {/* under-bed darkness */}
    <rect x={BED_X0 + 10} y={770} width={BED_X1 - BED_X0 - 20} height={FLOOR - 770} fill="#07050C" />
    {under}
    {/* legs */}
    <rect x={BED_X0 + 6} y={760} width={26} height={FLOOR - 760 + 4} fill="#7A5638" stroke={INK} strokeWidth={5} />
    <rect x={BED_X1 - 60} y={760} width={26} height={FLOOR - 760 + 4} fill="#7A5638" stroke={INK} strokeWidth={5} />
    {/* base */}
    <rect x={BED_X0} y={700} width={BED_X1 - BED_X0 - 30} height={72} rx={10} fill="#AD7E58" stroke={INK} strokeWidth={6} />
    {/* mattress */}
    <rect x={BED_X0 + 10} y={655} width={BED_X1 - BED_X0 - 50} height={55} rx={18} fill="#E2F3FC" stroke={INK} strokeWidth={6} />
    {/* headboard (right) */}
    <rect x={BED_X1 - 50} y={470} width={56} height={370} rx={22} fill="#9C6B46" stroke={INK} strokeWidth={6} />
    {/* foot board (left) */}
    <rect x={BED_X0 - 26} y={590} width={46} height={250} rx={18} fill="#9C6B46" stroke={INK} strokeWidth={6} />
    {/* pillow */}
    <ellipse cx={1068} cy={628} rx={82} ry={44} fill="#FBFDFF" stroke={INK} strokeWidth={6} />
  </g>
);

const Blanket: React.FC<{lift: number}> = ({lift}) => (
  <g>
    <path
      d={`M${BED_X0 + 8},${716} L${BED_X0 + 8},${668 - lift * 0.2} Q${780},${652 - lift * 0.5} ${1000},${664 - lift} Q${1060},${666 - lift} ${1100},${676 - lift * 0.6} L${1110},${742} Q${760},${760} ${BED_X0 + 8},${716} Z`}
      fill="#2F7FD8"
      stroke={INK}
      strokeWidth={6}
    />
    <path d={`M${BED_X0 + 20},${680} Q${780},${668 - lift * 0.4} ${1090},${688 - lift * 0.6}`} stroke="#5E9FE6" strokeWidth={10} fill="none" strokeLinecap="round" />
    {[560, 700, 840, 980].map((x) => (
      <circle key={x} cx={x} cy={712} r={8} fill="#FFE07A" opacity={0.8} />
    ))}
  </g>
);

const Nightstand: React.FC<{t: number; lamp: number; pile: React.ReactNode}> = ({lamp, pile}) => (
  <g>
    <rect x={NIGHT_X - 110} y={NIGHT_TOP} width={220} height={FLOOR - NIGHT_TOP} rx={10} fill="#C2925F" stroke={INK} strokeWidth={6} />
    <rect x={NIGHT_X - 90} y={NIGHT_TOP + 40} width={180} height={60} rx={6} fill="#AD7E58" stroke={INK} strokeWidth={5} />
    <circle cx={NIGHT_X} cy={NIGHT_TOP + 70} r={8} fill="#FFE07A" stroke={INK} strokeWidth={4} />
    <rect x={NIGHT_X - 124} y={NIGHT_TOP - 8} width={248} height={20} rx={6} fill="#D4A36F" stroke={INK} strokeWidth={6} />
    {/* lamp */}
    {lamp > 0 && <ellipse cx={NIGHT_X + 75} cy={NIGHT_TOP - 120} rx={180} ry={180} fill="url(#lampHalo)" opacity={lamp} />}
    <rect x={NIGHT_X + 66} y={NIGHT_TOP - 100} width={14} height={92} fill="#E9773A" stroke={INK} strokeWidth={5} />
    <ellipse cx={NIGHT_X + 73} cy={NIGHT_TOP - 8} rx={34} ry={10} fill="#E9773A" stroke={INK} strokeWidth={5} />
    <path
      d={`M${NIGHT_X + 30},${NIGHT_TOP - 92} L${NIGHT_X + 46},${NIGHT_TOP - 160} L${NIGHT_X + 100},${NIGHT_TOP - 160} L${NIGHT_X + 116},${NIGHT_TOP - 92} Z`}
      fill={lamp > 0.5 ? '#FFE07A' : '#C7A85A'}
      stroke={INK}
      strokeWidth={6}
      strokeLinejoin="round"
    />
    {pile}
  </g>
);

// ---------- character state in bed ----------
const lieAt = (t: number) => {
  // [start, end, from, to]
  const moves: [number, number, number, number][] = [
    [13.0, 13.8, 0, 1],
    [15.2, 15.45, 1, 0],
    [17.6, 18.0, 0, 1],
    [18.8, 19.0, 1, 0],
    [21.0, 21.35, 0, 1],
    [21.9, 22.1, 1, 0],
    [23.4, 24.0, 0, 1.15],
  ];
  let v = 0;
  for (const [a, b, f, to] of moves) {
    if (t >= a) v = t >= b ? to : lerp(f, to, smooth((t - a) / (b - a)));
  }
  return v;
};

const blinkAt = (t: number, seed = 0) => {
  const period = 3.1 + seed;
  const ph = (t + seed * 1.7) % period;
  return ph < 0.12 ? Math.sin((ph / 0.12) * Math.PI) : 0;
};

// ---------- main scenes ----------
const BedScene: React.FC<{t: number}> = ({t}) => {
  // ---- states for the first act (0 .. 25.4) ----
  const lie = lieAt(t);
  const sit = 1 - Math.min(1, lie);
  const ox = lerp(LIE[0], SIT[0], sit);
  const oy = lerp(LIE[1], SIT[1], sit) + Math.max(0, lie - 1) * 120;
  const rot = 70 * Math.min(1, lie);

  // look / lids / brows
  let look: [number, number] = [0.6, 0];
  let lid = blinkAt(t);
  let brow = 0;
  let mouth: CharProps['mouth'] = 'flat';
  let open = 0.5;
  let sweat = 0;
  let pinkRim = 0;
  if (t < 3.5) {
    look = [0.9, 0.1];
    lid = Math.max(lid, 0.15);
  }
  if (t >= 3.5 && t < 8) {
    look = [1, -0.1];
    brow = seg(t, 4.4, 4.8) * 0.8;
    mouth = t > 4.6 ? 'smile' : 'flat';
  }
  // reach to the book
  const reach = seg(t, 6.0, 6.6) * (1 - seg(t, 10.6, 11.4));
  let handR: [number, number] = [lerp(92, 330, reach), lerp(-120, -170, reach)];
  let handL: [number, number] = [-92, -120];
  if (t >= 8 && t < 14.5) {
    const hyp = seg(t, 10.3, 12.0);
    look = [lerp(0.6, -0.8, seg(t, 8.0, 8.4)), lerp(0.2, 0, hyp)];
    lid = Math.max(blinkAt(t) * (1 - hyp), hyp * 0.7);
    brow = lerp(-0.6, 0, hyp) * seg(t, 8.0, 8.3);
    mouth = t < 10.3 ? 'o' : 'flat';
    open = 0.3;
    sweat = seg(t, 8.1, 8.4) * (1 - hyp);
    pinkRim = seg(t, 9.0, 10.0) * (1 - seg(t, 13.6, 14.3));
    if (t > 12.3 && t < 13.2) {
      mouth = 'yawn';
      open = Math.sin(((t - 12.3) / 0.9) * Math.PI);
      lid = 0.9;
    }
    if (t >= 13.2) lid = 1;
  }
  if (t >= 14.5 && t < 24.4) {
    // montage: wakes, sees pile, slumps
    look = [1, -0.3];
    lid = blinkAt(t, 0.5);
    mouth = 'frown';
    const wakes = [15.2, 18.8, 21.9];
    const w = wakes.filter((x) => t >= x).length;
    sweat = w >= 2 ? 1 : 0;
    brow = -0.5 * Math.min(1, w / 2);
    if (t >= 22.7) {
      look = [-1, 0.2];
      mouth = 'wobbly';
      brow = -1;
    }
    if (t > 16.6 && t < 17.6) lid = Math.max(lid, seg(t, 16.8, 17.5) * 0.8);
    if (lie > 0.5) lid = 1;
  }
  if (t >= 24.4) {
    lid = 1;
  }

  // lamp: on at start, clicks off when he lies down
  const lamp = t < 13.6 ? 1 : 0;

  // demon (temptation)
  const rise = seg(t, 8.6, 9.8) * (1 - seg(t, 13.8, 14.5));
  const demonArm =
    t > 9.9 && t < 13.7
      ? ([lerp(760, SIT[0] - 40, seg(t, 9.9, 10.4)), lerp(560, SIT[1] - 150, seg(t, 9.9, 10.4))] as [number, number])
      : null;

  // under-bed eyes
  let eyesOpen = t < 8.0 ? 0.55 + 0.25 * Math.sin(t * 1.3) : t < 14.5 ? 0 : 0.6;
  if (t < 8.0 && t > 2.4 && t < 2.6) eyesOpen *= 0.1;
  if (t >= 7.6 && t < 8.6) eyesOpen = 1.1 * (1 - seg(t, 8.4, 8.6));
  let grin = t >= 16.4 && t < 18.0 ? seg(t, 16.4, 16.8) : t >= 22.6 && t < 24.4 ? seg(t, 22.6, 23.0) : 0;
  if (t >= 7.6 && t < 8.6) grin = 0.6;

  const charEl = (
    <Character
      uid="hero"
      x={ox}
      y={oy}
      s={CS}
      rot={rot}
      look={look}
      lid={lid}
      brow={brow}
      mouth={mouth}
      open={open}
      sweat={sweat}
      handR={handR}
      handL={handL}
      legs={false}
      pinkRim={pinkRim}
    />
  );
  const pile = <Pile t={t} x={NIGHT_X - 20} y={NIGHT_TOP} times={PILE_TIMES} />;
  const blanketLift = Math.max(0, lie - 1) * 120;
  return (
    <g>
      <Bedroom t={t} lamp={lamp} ending={false} />
      {rise > 0 && <g clipPath="url(#aboveBed)"><Demon x={700} y={720 + (1 - rise) * 640} s={0.95} t={t} open={seg(t, 9.4, 9.9)} grin={seg(t, 10.0, 10.6)} armTo={demonArm} /></g>}
      {rise > 0 && <ellipse cx={700} cy={420} rx={420} ry={420} fill="url(#pinkHalo)" opacity={rise * 0.6} />}
      <Bed under={<DemonFace x={760} y={808} s={0.45} open={eyesOpen} grin={grin} t={t} />} />
      {charEl}
      <Blanket lift={blanketLift} />
      <Nightstand t={t} lamp={lamp} pile={pile} />
      {/* cards */}
      <Card x={NIGHT_X - 20} y={NIGHT_TOP - 110} text="10 PAGES." k={showWin(t, 5.2, 7.8)} />
      <Card x={NIGHT_X - 20} y={NIGHT_TOP - 150} text="20 PAGES." k={showWin(t, 15.8, 17.2)} />
      <Card x={NIGHT_X - 20} y={NIGHT_TOP - 240} text="1 CHAPTER." k={showWin(t, 19.6, 20.9)} color="#FFC53D" />
      <Whisper x={1190} y={330} text="you deserve a rest..." t={t} a={10.2} b={12.2} />
      <Whisper x={1200} y={390} text="...start tomorrow." t={t} a={12.2} b={13.9} />
      <Whisper x={760} y={720} text="tomorrow..." t={t} a={16.7} b={18.0} size={38} />
      <Whisper x={760} y={720} text="tomorrow..." t={t} a={20.2} b={21.4} size={38} />
      <Whisper x={760} y={700} text="tomorrow..." t={t} a={23.0} b={24.6} size={38} />
      <Zzz x={1110} y={560} t={t} on={t > 13.9 && t < 14.9 ? 1 : 0} />
      {/* darkness when the lamp is off */}
      <rect x={-600} y={-600} width={3120} height={2400} fill="#05030C" opacity={lamp > 0 ? 0 : 0.28} />
    </g>
  );
};

// wall of books
const WALL_X = 640;
const WALL_FLOOR = 900;
const WALL_TOP = -2700;
const BookWall: React.FC<{t: number}> = ({t}) => {
  const rise = 1 - Math.pow(1 - lin(t, T_WALL + 0.1, T_WALL + 1.5), 3);
  const off = (1 - rise) * (WALL_FLOOR - WALL_TOP + 100);
  const rows: React.ReactNode[] = [];
  const colors = ['#E2483D', '#2F7FD8', '#F7A83A', '#86A55C', '#9C7F70', '#E9773A', '#7A5BC7', '#3C8FD8', '#B5573A'];
  let i = 0;
  for (let y = WALL_FLOOR; y > WALL_TOP; y -= 46) {
    let x = WALL_X + ((i * 37) % 60) - 30;
    let j = 0;
    while (x < 2800) {
      const w = 140 + ((i * 7 + j * 13) % 9) * 14;
      rows.push(
        <rect key={`${i}-${j}`} x={x} y={y - 46} width={w} height={46} rx={4} fill={colors[(i * 3 + j * 5) % colors.length]} stroke={INK} strokeWidth={5} />,
      );
      rows.push(<line key={`l${i}-${j}`} x1={x + 16} y1={y - 23} x2={x + w - 16} y2={y - 23} stroke="#FFF8E6" strokeWidth={4} opacity={0.6} />);
      x += w;
      j++;
    }
    i++;
  }
  return (
    <g>
      <rect x={-2000} y={-4000} width={6000} height={4000 + WALL_FLOOR} fill="#1A2447" />
      {Array.from({length: 40}).map((_, k) => (
        <rect key={k} x={-2000 + k * 150} y={-4000} width={70} height={4000 + WALL_FLOOR} fill="#1D294F" />
      ))}
      <rect x={-2000} y={WALL_FLOOR} width={6000} height={800} fill="#2C2338" />
      <g clipPath="url(#wallClip)">
        <g transform={`translate(0,${off})`}>{rows}</g>
      </g>
      <defs>
        <clipPath id="wallClip">
          <rect x={-2000} y={-5000} width={6000} height={5000 + WALL_FLOOR} />
        </clipPath>
      </defs>
      {/* dust burst at the base */}
      {t < T_WALL + 2.2 &&
        Array.from({length: 10}).map((_, k) => {
          const ph = clamp((t - T_WALL - 0.2) / 1.8);
          return (
            <circle
              key={k}
              cx={WALL_X + k * 130 - 80 * ph * (k % 2 ? 1 : -1)}
              cy={WALL_FLOOR - 20 - ph * 80 * ((k % 3) + 1) * 0.5}
              r={30 + ph * 50}
              fill="#C9C1D6"
              stroke={INK}
              strokeWidth={4}
              opacity={(1 - ph) * 0.8 * (ph > 0 ? 1 : 0)}
            />
          );
        })}
    </g>
  );
};

const WallScene: React.FC<{t: number}> = ({t}) => {
  const angry = seg(t, 30.5, 30.9);
  const shake = angry * (t < 32.6 ? 1 : 0) * Math.sin(t * 70) * 5;
  const up = seg(t, 26.6, 27.4) * (1 - seg(t, 29.4, 30.0));
  return (
    <g>
      <BookWall t={t} />
      <Character
        uid="hero"
        x={380 + shake}
        y={WALL_FLOOR}
        s={CS}
        look={[0.7 * (1 - angry), lerp(-1, 0, angry) * (t > T_WALL + 0.3 ? 1 : 0)]}
        lid={blinkAt(t) * (1 - angry)}
        brow={angry > 0 ? angry : -0.8}
        mouth={angry > 0.5 ? 'grit' : t > 29.6 ? 'wobbly' : 'o'}
        open={0.4 + up * 0.5}
        sweat={(1 - angry) * seg(t, 27.0, 27.4)}
        bigEyes={up * 0.8 * (1 - angry)}
        red={angry}
        handL={angry > 0.5 ? [-80, -210] : [-92, -120]}
        handR={angry > 0.5 ? [80, -210] : [92, -120]}
        squash={1 - angry * 0.04 * Math.abs(Math.sin(t * 20))}
      />
      <Steam x={380 + 14 * CS} y={WALL_FLOOR - 470 * CS} t={t} a={30.8} on={angry} />
      <Card x={420} y={360} text="SUNDAY." k={showWin(t, T_WALL + 0.3, T_WALL + 1.9)} color="#FFE07A" size={56} />
    </g>
  );
};

// --- grab + reveal in the bedroom ---
const GRAB_Y = 1010;
const GrabScene: React.FC<{t: number}> = ({t}) => {
  const lamp = t > 37.4 ? (t < 38.6 ? (Math.sin(t * 60) > -0.3 ? 1 : 0.3) : 1) : 0;
  const flash = t > 39.9 ? Math.max(0, 1 - (t - 39.9) / 0.6) : 0;
  // hero path
  const walkIn = seg(t, T_GRAB, T_GRAB + 1.0);
  const drag = seg(t, 35.4, 37.4);
  const recoil = seg(t, 40.2, 40.5);
  let hx = lerp(1300, 900, walkIn);
  hx = lerp(hx, 1560, drag);
  hx = lerp(hx, 1650, recoil);
  const hop = recoil > 0 && recoil < 1 ? -Math.sin(recoil * Math.PI) * 60 : 0;
  const walking = (t > T_GRAB && t < T_GRAB + 1) || (t > 35.4 && t < 37.4);
  const bob = walking ? -Math.abs(Math.sin(t * 12)) * 12 : 0;
  const crouch = seg(t, 34.0, 34.4) * (1 - seg(t, 35.2, 35.5));
  // shadow figure path (emerges from under the bed)
  const sx = lerp(760, 1180, drag);
  const sy = lerp(905, GRAB_Y, seg(t, 35.4, 36.2));
  const sScale = lerp(0.35, CS, seg(t, 35.4, 36.4));
  const sVisible = t > 34.7;
  const reveal = seg(t, 39.95, 40.9); // shadow dissolves
  const redFade = 1 - seg(t, 34.5, 36.0);

  // hero hands
  let handL: [number, number] = [-92, -120 + bob];
  let handR: [number, number] = [92, -120];
  if (crouch > 0) {
    handL = [lerp(-92, (760 - hx) / CS, crouch), lerp(-120, (825 - GRAB_Y) / CS + 80, crouch)];
  }
  if (t > 35.2 && t < 37.9) {
    const hand: [number, number] = [(sx + 70 * sScale / CS * CS - hx) / CS, (sy - 240 * sScale - GRAB_Y) / CS];
    handL = hand;
  }
  // hero face
  let look: [number, number] = [-1, 0.2];
  let lid = blinkAt(t);
  let brow = 1;
  let mouth: CharProps['mouth'] = 'grit';
  let bigEyes = 0;
  let sweat = 0;
  if (t > 37.6) {
    brow = -0.3;
    mouth = 'flat';
  }
  if (t > 40.0) {
    brow = -1;
    mouth = 'o';
    bigEyes = 1;
    sweat = 1;
    lid = 0;
  }
  if (t > 49.0) {
    mouth = 'wobbly';
    bigEyes = 1.2;
  }
  // old man
  const oldLid = t < 43.8 ? 0.45 : lerp(0.45, 0.72, seg(t, 43.8, 44.6));
  const oldMouth: CharProps['mouth'] = t > 47.2 ? (t > 48.6 && t < 50.4 ? 'o' : 'tired') : 'flat';
  const sway = Math.sin(t * 1.8) * 3;
  const bookY = -150;

  const oldMan = (
    <g>
      <Character
        uid="old"
        x={1180}
        y={GRAB_Y}
        s={CS}
        rot={sway}
        old={1}
        look={t > 46.8 ? [0.9, 0] : [0.3, 0.4]}
        lid={Math.max(oldLid, blinkAt(t, 0.9) * 0.9)}
        brow={-0.6}
        mouth={oldMouth}
        open={0.25}
        handL={[-30, bookY + 10]}
        handR={[60, bookY + 10]}
        glowEyes={t > 49.4 && t < 50.4 ? Math.sin(((t - 49.4) / 1.0) * Math.PI) : 0}
        goldLight={lamp * 0.5}
      />
      <g transform={`translate(1180,${GRAB_Y}) rotate(${sway}) scale(${CS})`}>
        <g transform={`translate(15,${bookY + 34}) rotate(-8)`}>
          <Book x={0} y={0} w={150} h={34} color="#E2483D" dust={1} web={1} />
        </g>
      </g>
    </g>
  );

  // the dragged shadow (same shape as the old man, as a silhouette)
  const shadowFig = sVisible && reveal < 1 && (
    <g opacity={1 - reveal} transform={`translate(${sx},${sy}) scale(${sScale / CS}) translate(${-1180},${-GRAB_Y})`}>
      <g filter="url(#silhouette)" transform={`translate(${Math.sin(t * 40) * (t > 37.6 && t < 39.9 ? 3 : 0)},0)`}>
        <Character uid="sil" x={1180} y={GRAB_Y} s={CS} rot={sway} old={1} legs handL={[-30, bookY + 10]} handR={[60, bookY + 10]} />
        <g transform={`translate(1180,${GRAB_Y}) rotate(${sway}) scale(${CS})`}>
          <g transform={`translate(15,${bookY + 34}) rotate(-8)`}>
            <Book x={0} y={0} w={150} h={34} />
          </g>
        </g>
      </g>
      {/* demon eyes on the silhouette until the reveal */}
      <DemonFace x={1180 + 10} y={GRAB_Y - 240} s={0.42} open={1 - reveal} grin={t > 36.5 ? 0.7 : 0.2} t={t} />
    </g>
  );

  // particles of darkness flying up at the reveal
  const particles =
    t > 39.9 && t < 42.5
      ? Array.from({length: 26}).map((_, k) => {
          const ph = clamp((t - 39.95 - (k % 5) * 0.04) / 1.6);
          const ang = (k / 26) * Math.PI * 2;
          const px = 1180 + Math.cos(ang) * (40 + ph * 260);
          const py = GRAB_Y - 160 + Math.sin(ang) * 120 - ph * 320;
          return (
            <rect
              key={k}
              x={px}
              y={py}
              width={18 * (1 - ph) + 4}
              height={18 * (1 - ph) + 4}
              fill="#0B0710"
              stroke="#FF3D8B"
              strokeWidth={3}
              transform={`rotate(${k * 37 + ph * 200} ${px} ${py})`}
              opacity={1 - ph}
            />
          );
        })
      : null;

  return (
    <g>
      <Bedroom t={t} lamp={lamp} ending={false} />
      <Bed under={<DemonFace x={760} y={808} s={0.45} open={t < 34.6 ? 0.7 : t < 35.3 ? 1.2 : 0} grin={0} t={t} />} />
      <Blanket lift={0} />
      <Nightstand t={t} lamp={lamp} pile={<Pile t={99} x={NIGHT_X - 20} y={NIGHT_TOP} times={PILE_TIMES} />} />
      {/* lamp light on the floor */}
      {lamp > 0 && (
        <g opacity={lamp}>
          <polygon points={`${NIGHT_X + 40},${NIGHT_TOP - 95} ${NIGHT_X + 105},${NIGHT_TOP - 95} 1500,${GRAB_Y + 40} 880,${GRAB_Y + 40}`} fill="#FFE29A" opacity={0.16} />
          <ellipse cx={1190} cy={GRAB_Y} rx={330} ry={70} fill="url(#lampPool)" />
        </g>
      )}
      {reveal > 0 && oldMan}
      {shadowFig}
      {particles}
      <Character
        uid="hero"
        x={hx}
        y={GRAB_Y + bob + hop}
        s={CS}
        flip={false}
        look={look}
        lid={lid}
        brow={brow}
        mouth={mouth}
        bigEyes={bigEyes}
        sweat={sweat}
        red={0.9 * redFade}
        handL={handL}
        handR={handR}
        squash={1 - crouch * 0.12}
        goldLight={lamp * 0.25}
      />
      <Whisper x={1180} y={GRAB_Y - 470} text="...tomorrow." t={t} a={48.6} b={50.6} size={40} />
      <Card x={1250} y={GRAB_Y - 30} text="STILL UNOPENED." k={showWin(t, 45.0, 46.7)} color="#FBFDFF" size={36} />
      {/* darkness outside the lamp */}
      <rect x={-600} y={-600} width={3120} height={2400} fill="#05030C" opacity={lamp > 0 ? 0.18 : 0.32} />
      {flash > 0 && <rect x={-600} y={-600} width={3120} height={2400} fill="#FFFFFF" opacity={flash} />}
    </g>
  );
};

// --- ending: Monday again, he opens the book ---
const EndScene: React.FC<{t: number}> = ({t}) => {
  const lt = t - T_END;
  const lie = 1 - seg(t, T_END + 0.1, T_END + 0.35);
  const ox = lerp(SIT[0], LIE[0], lie);
  const oy = lerp(SIT[1], LIE[1], lie);
  const opened = seg(t, 57.3, 57.8);
  const grabbed = seg(t, 56.6, 57.1);
  const gold = opened;
  let look: [number, number] = [0, 0];
  let brow = -1;
  let mouth: CharProps['mouth'] = 'o';
  let sweat = 1;
  let lid = 0;
  if (lt > 1.2) {
    look = [1, -0.1];
    mouth = 'flat';
  }
  if (t > 54.3 && t < 56.0) {
    look = [-0.9, 0.6];
    brow = -0.4;
  }
  if (t >= 56.0) {
    look = [0.2, 0];
    brow = seg(t, 56.0, 56.3);
    sweat = 1 - seg(t, 56.0, 56.6);
    mouth = 'grit';
    lid = blinkAt(t, 1.3);
  }
  if (t >= 57.4) {
    brow = 0;
    mouth = 'smile';
    look = [0.1, 0.8];
  }
  const shakeNo = t > 56.0 && t < 56.6 ? Math.sin((t - 56.0) * 30) * 10 : 0;
  // hands bring the book in front of the chest
  const bookStart: [number, number] = [NIGHT_X - 20, NIGHT_TOP];
  const bookEnd: [number, number] = [SIT[0], SIT[1] - 115];
  const bx = lerp(bookStart[0], bookEnd[0], grabbed);
  const by = lerp(bookStart[1], bookEnd[1], grabbed) - Math.sin(grabbed * Math.PI) * 60;
  const handR: [number, number] =
    t < 56.6 ? [92, -120] : t < 57.1 ? [(bx + 60 - ox) / CS, (by - 20 - oy) / CS] : [(bx + 90 - ox) / CS, (by - 10 - oy) / CS];
  const handL: [number, number] = t < 57.1 ? [-92, -120] : [(bx - 90 - ox) / CS, (by - 10 - oy) / CS];
  const eyesOpen = t < 54.2 ? 0 : t < 56.0 ? seg(t, 54.2, 54.6) : 1 - seg(t, 57.5, 58.4);
  const grin = t > 54.4 && t < 56.0 ? 0.7 : 0;
  const eyesScale = 0.45 * (1 - seg(t, 57.5, 58.4) * 0.6);
  return (
    <g>
      <Bedroom t={t} lamp={1} ending />
      <Bed under={<DemonFace x={760} y={808} s={eyesScale} open={eyesOpen} grin={grin} t={t} />} />
      <Character
        uid="hero"
        x={ox + shakeNo}
        y={oy}
        s={CS}
        rot={70 * lie}
        look={look}
        lid={lid}
        brow={brow}
        mouth={mouth}
        sweat={sweat}
        legs={false}
        handL={handL}
        handR={handR}
        goldLight={gold}
      />
      <Blanket lift={0} />
      <Nightstand t={t} lamp={1} pile={t < 56.6 ? <Book x={NIGHT_X - 20} y={NIGHT_TOP} w={150} h={30} /> : null} />
      {t >= 56.6 &&
        (opened < 0.05 ? (
          <Book x={bx} y={by + 15} w={150} h={30} />
        ) : (
          <g transform={`translate(${bx},${by + 10})`}>
            <ellipse cx={0} cy={-70} rx={220 * opened} ry={200 * opened} fill="url(#goldHalo)" />
            {Array.from({length: 7}).map((_, k) => {
              const a = -Math.PI / 2 + (k - 3) * 0.32 + Math.sin(t * 1.5 + k) * 0.03;
              return (
                <line
                  key={k}
                  x1={Math.cos(a) * 40}
                  y1={-20 + Math.sin(a) * 40}
                  x2={Math.cos(a) * 240 * opened}
                  y2={-20 + Math.sin(a) * 240 * opened}
                  stroke="#FFE9A0"
                  strokeWidth={10}
                  strokeLinecap="round"
                  opacity={0.35}
                />
              );
            })}
            <path d={`M0,0 L${-95 * opened - 5},-14 L${-95 * opened - 5},-${14 + 70 * opened} L0,-${70 * opened} Z`} fill="#FFF8E6" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <path d={`M0,0 L${95 * opened + 5},-14 L${95 * opened + 5},-${14 + 70 * opened} L0,-${70 * opened} Z`} fill="#FFF8E6" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            {[1, 2, 3].map((k) => (
              <g key={k} opacity={opened}>
                <line x1={-80} y1={-14 - k * 16} x2={-16} y2={-8 - k * 16} stroke="#C9B98F" strokeWidth={4} />
                <line x1={16} y1={-8 - k * 16} x2={80} y2={-14 - k * 16} stroke="#C9B98F" strokeWidth={4} />
              </g>
            ))}
          </g>
        ))}
      <Whisper x={760} y={720} text="tomorrow..." t={t} a={54.6} b={56.0} size={38} />
    </g>
  );
};

// ---------- camera ----------
const camKeys = (t: number) => {
  if (t < T_WALL) {
    return track(
      t,
      [
        {t: 0, v: [960, 560, 1.12]},
        {t: 3.4, v: [1010, 560, 1.22]},
        {t: 4.2, v: [1140, 560, 1.7]},
        {t: 7.6, v: [1160, 570, 1.8]},
        {t: 8.3, v: [930, 560, 1.2]},
        {t: 10.0, v: [880, 470, 1.15]},
        {t: 12.0, v: [900, 480, 1.2]},
        {t: 13.0, v: [960, 560, 1.45]},
        {t: 14.3, v: [980, 560, 1.15]},
        {t: 23.6, v: [1020, 560, 1.25]},
        {t: 24.25, v: [1020, 560, 1.25]},
        {t: 24.45, v: [1605, 280, 3.2]},
        {t: 25.4, v: [1605, 280, 3.6]},
      ],
      [2],
    );
  }
  if (t < T_GRAB) {
    return track(
      t,
      [
        {t: T_WALL, v: [960, 560, 1.0]},
        {t: 26.8, v: [960, 520, 1.0]},
        {t: 28.0, v: [1300, -1600, 0.75]},
        {t: 29.3, v: [1300, -1750, 0.75]},
        {t: 30.1, v: [470, 720, 1.6]},
        {t: 30.6, v: [420, 690, 1.7]},
        {t: 31.0, v: [390, 680, 2.6]},
        {t: 33.0, v: [390, 670, 2.8]},
      ],
      [2],
    );
  }
  if (t < T_BLACK) {
    return track(
      t,
      [
        {t: T_GRAB, v: [1050, 760, 1.35]},
        {t: 34.2, v: [880, 820, 1.6]},
        {t: 35.3, v: [840, 840, 1.75]},
        {t: 37.4, v: [1300, 800, 1.45]},
        {t: 39.8, v: [1250, 820, 1.75]},
        {t: 40.4, v: [1350, 800, 1.35]},
        {t: 41.5, v: [1350, 800, 1.35]},
        {t: 43.0, v: [1190, 790, 3.0]},
        {t: 44.4, v: [1190, 790, 3.15]},
        {t: 45.2, v: [1190, 920, 3.4]},
        {t: 46.6, v: [1190, 925, 3.5]},
        {t: 47.3, v: [1380, 820, 1.6]},
        {t: 48.4, v: [1300, 810, 1.9]},
        {t: 50.0, v: [1195, 790, 3.4]},
        {t: 50.5, v: [1640, 790, 3.0]},
        {t: 51.6, v: [1650, 790, 3.6]},
      ],
      [2],
    );
  }
  return track(
    t,
    [
      {t: T_END, v: [1000, 560, 1.9]},
      {t: 53.5, v: [1020, 560, 1.6]},
      {t: 54.4, v: [900, 650, 1.45]},
      {t: 55.9, v: [900, 650, 1.55]},
      {t: 56.4, v: [1080, 560, 1.8]},
      {t: 58.0, v: [1080, 560, 1.9]},
      {t: 62.0, v: [960, 540, 1.1]},
    ],
    [2],
  );
};

const shakeAt = (t: number) => {
  let a = 0;
  if (t > T_WALL && t < T_WALL + 1.6) a = 9 * (1 - (t - T_WALL) / 1.6);
  if (t > 31.0 && t < 32.4) a = Math.max(a, 7);
  if (t > 39.9 && t < 40.6) a = Math.max(a, 14 * (1 - (t - 39.9) / 0.7));
  if (t > 24.4 && t < 24.7) a = Math.max(a, 6);
  if (t > T_END && t < T_END + 0.4) a = Math.max(a, 8);
  return [Math.sin(t * 53) * a, Math.cos(t * 47) * a];
};

// ---------- overlay text ----------
const BigWord: React.FC<{text: string; o: number; scale: number; top?: boolean; color?: string}> = ({text, o, scale, top, color = '#fff'}) => {
  if (o <= 0) return null;
  return (
    <div
      style={{
        position: 'absolute',
        left: top ? 90 : 0,
        right: top ? undefined : 0,
        top: top ? 70 : 380,
        textAlign: top ? 'left' : 'center',
        fontFamily: 'Fredoka',
        fontWeight: 700,
        fontSize: 150,
        color,
        WebkitTextStroke: '22px #111',
        paintOrder: 'stroke fill',
        letterSpacing: 2,
        opacity: o,
        transform: `scale(${scale}) rotate(${top ? -3 : 0}deg)`,
        transformOrigin: top ? 'left top' : 'center',
        textShadow: '0 10px 0 rgba(0,0,0,0.35)',
      }}
    >
      {text}
    </div>
  );
};

export const Video: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const [handle] = useState(() => delayRender('fonts'));
  useEffect(() => {
    document.fonts.ready.then(() => continueRender(handle));
  }, [handle]);

  let scene: React.ReactNode;
  if (t < T_WALL) scene = <BedScene t={t} />;
  else if (t < T_GRAB) scene = <WallScene t={t} />;
  else if (t < T_BLACK) scene = <GrabScene t={t} />;
  else if (t < T_END) scene = null;
  else scene = <EndScene t={t} />;

  const [cx, cy, z] = camKeys(t);
  const [sx, sy] = shakeAt(t);
  const fadeIn = clamp(t / 0.6);
  const fadeOut = clamp((62 - t) / 0.8);
  const titleO = t < 3.4 ? Math.min(clamp((t - 0.3) / 0.3), clamp((3.4 - t) / 0.4)) : 0;
  const titleS = pop(t, 0.3, 0.4);
  const todayO = t > 59.0 ? clamp((t - 59.0) / 0.3) : 0;
  const todayS = pop(t, 59.0, 0.45);

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <Audio src={staticFile('soundtrack.wav')} />
      <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{position: 'absolute'}}>
        <Defs />
        <g transform={`translate(${960 + sx},${540 + sy}) scale(${z}) translate(${-cx},${-cy})`}>{scene}</g>
        <rect x={0} y={0} width={1920} height={1080} fill="url(#vig)" />
      </svg>
      <BigWord text="TOMORROW." o={titleO} scale={titleS} top />
      <BigWord text="TODAY." o={todayO} scale={todayS} color="#FFE07A" />
      <AbsoluteFill style={{backgroundColor: '#000', opacity: 1 - Math.min(fadeIn, fadeOut)}} />
    </AbsoluteFill>
  );
};
