import React from 'react';
import {INK, clamp, mix} from './lib';

const BOOK_COLORS = ['#E2483D', '#2F7FD8', '#F7A83A', '#86A55C', '#9C7F70', '#E9773A', '#7A5BC7', '#3C8FD8', '#B5573A'];

export const Book: React.FC<{x: number; y: number; w?: number; h?: number; color?: string; dust?: number; web?: number}> = ({
  x,
  y,
  w = 170,
  h = 30,
  color = '#E2483D',
  dust = 0,
  web = 0,
}) => (
  <g>
    <rect x={x - w / 2} y={y - h} width={w} height={h} rx={5} fill={color} stroke={INK} strokeWidth={5} />
    <rect x={x - w / 2 + 10} y={y - h + 6} width={w - 22} height={h - 12} rx={2} fill="#FFF8E6" stroke={INK} strokeWidth={3} />
    <line x1={x - w / 2 + 10} y1={y - h / 2} x2={x + w / 2 - 12} y2={y - h / 2} stroke="#D9CBA8" strokeWidth={2} />
    <rect x={x + w / 2 - 14} y={y - h} width={14} height={h} rx={4} fill={mix(color, '#000000', 0.25)} stroke={INK} strokeWidth={4} />
    {dust > 0 && <rect x={x - w / 2} y={y - h - 3} width={w} height={6} rx={3} fill="#BDB6A6" opacity={dust} />}
    {web > 0 && (
      <g opacity={web} stroke="#E8E8E8" strokeWidth={1.5} fill="none">
        <path d={`M${x - w / 2},${y - h - 40} L${x - w / 2 + 40},${y - h}`} />
        <path d={`M${x - w / 2},${y - h - 26} Q${x - w / 2 + 14},${y - h - 18} ${x - w / 2 + 26},${y - h}`} />
        <path d={`M${x - w / 2},${y - h - 14} Q${x - w / 2 + 8},${y - h - 8} ${x - w / 2 + 12},${y - h}`} />
        <path d={`M${x - w / 2},${y - h - 40} L${x - w / 2},${y - h}`} />
      </g>
    )}
  </g>
);

/** stack of books; times[i] = drop time of book i (book 0 may be <0 = already there) */
export const Pile: React.FC<{t: number; x: number; y: number; times: number[]}> = ({t, x, y, times}) => {
  const out: React.ReactNode[] = [];
  let top = y;
  times.forEach((ti, i) => {
    if (t < ti) return;
    const k = clamp((t - ti) / 0.28);
    // drop with bounce
    const fall = k < 1 ? -260 * (1 - k) * (1 - k) : 0;
    const bounce = t - ti < 0.45 && k >= 1 ? -Math.sin(((t - ti - 0.28) / 0.17) * Math.PI) * 10 : 0;
    const w = 150 + ((i * 37) % 40);
    const off = ((i * 53) % 30) - 15;
    out.push(<Book key={i} x={x + off} y={top + fall + bounce} w={w} h={30} color={BOOK_COLORS[i % BOOK_COLORS.length]} />);
    top -= 30;
  });
  return <g>{out}</g>;
};

export const Card: React.FC<{x: number; y: number; text: string; k: number; color?: string; size?: number; rot?: number}> = ({
  x,
  y,
  text,
  k,
  color = '#FFE07A',
  size = 44,
  rot = -4,
}) => {
  if (k <= 0) return null;
  const w = text.length * size * 0.62 + 50;
  const h = size * 1.6;
  return (
    <g transform={`translate(${x},${y}) rotate(${rot}) scale(${k})`}>
      <rect x={-w / 2} y={-h / 2 + 6} width={w} height={h} rx={18} fill="#000" opacity={0.35} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={18} fill={color} stroke={INK} strokeWidth={6} />
      <text x={0} y={size * 0.36} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={size} fill="#222">
        {text}
      </text>
    </g>
  );
};

export const Whisper: React.FC<{x: number; y: number; text: string; t: number; a: number; b: number; size?: number}> = ({
  x,
  y,
  text,
  t,
  a,
  b,
  size = 46,
}) => {
  if (t < a || t > b) return null;
  const fadeIn = clamp((t - a) / 0.4);
  const fadeOut = clamp((b - t) / 0.4);
  const o = Math.min(fadeIn, fadeOut);
  const drift = (t - a) * 14;
  const chars = text.split('');
  return (
    <g opacity={o} transform={`translate(${x},${y - drift})`}>
      <text
        x={0}
        y={0}
        textAnchor="middle"
        fontFamily="Fredoka"
        fontWeight={600}
        fontSize={size}
        fill="#FF3D8B"
        opacity={0.6}
        filter="url(#glowS)"
        fontStyle="italic"
      >
        {text}
      </text>
      <text x={0} y={0} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={size} fill="#FFD1E6" fontStyle="italic">
        {chars.map((c, i) => (
          <tspan key={i} dy={i === 0 ? Math.sin(t * 5 + i * 0.6) * 3 : Math.sin(t * 5 + i * 0.6) * 3 - Math.sin(t * 5 + (i - 1) * 0.6) * 3}>
            {c}
          </tspan>
        ))}
      </text>
    </g>
  );
};

/** glowing slanted eyes + grin, used under the bed and on the big demon */
export const DemonFace: React.FC<{x: number; y: number; s: number; open: number; grin: number; t: number}> = ({x, y, s, open, grin, t}) => {
  if (open <= 0.01 && grin <= 0.01) return null;
  const eyeH = 16 * open;
  const eye = (d: number) => (
    <path
      d={`M${d * 18},${-eyeH * 0.6} L${d * 62},${-eyeH * 1.4 - 6} Q${d * 70},${eyeH * 0.8} ${d * 30},${eyeH * 0.9} Q${d * 14},${eyeH * 0.5} ${d * 18},${-eyeH * 0.6} Z`}
      fill="#FF3D8B"
    />
  );
  const flick = 0.85 + 0.15 * Math.sin(t * 9);
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <g filter="url(#glowL)" opacity={flick}>
        {eye(-1)}
        {eye(1)}
        {grin > 0 && <path d={`M-70,40 Q0,${40 + 50 * grin} 70,40 Q0,${40 + 22 * grin} -70,40 Z`} fill="#FF3D8B" />}
      </g>
      {eye(-1)}
      {eye(1)}
      <ellipse cx={-38} cy={eyeH * 0.1} rx={7} ry={Math.max(1, eyeH * 0.55)} fill="#2A0012" />
      <ellipse cx={38} cy={eyeH * 0.1} rx={7} ry={Math.max(1, eyeH * 0.55)} fill="#2A0012" />
      {grin > 0 && (
        <g opacity={grin}>
          <path d={`M-70,40 Q0,${40 + 50 * grin} 70,40 Q0,${40 + 22 * grin} -70,40 Z`} fill="#FFD1E6" />
          {[-44, -22, 0, 22, 44].map((d) => (
            <line key={d} x1={d} y1={42 + 16 * grin} x2={d} y2={40 + (40 - Math.abs(d) * 0.5) * grin} stroke="#2A0012" strokeWidth={4} />
          ))}
        </g>
      )}
    </g>
  );
};

/** tall hooded shadow demon with a neon-pink rim */
export const Demon: React.FC<{x: number; y: number; s: number; t: number; open: number; grin: number; armTo?: [number, number] | null}> = ({
  x,
  y,
  s,
  t,
  open,
  grin,
  armTo,
}) => {
  const pts: string[] = [];
  const N = 64;
  for (let i = 0; i <= N; i++) {
    const a = (i / N) * Math.PI * 2;
    // hood head + cloak silhouette, origin at bottom centre, height ~620
    let px = Math.sin(a);
    let py = -Math.cos(a);
    const top = py < 0;
    const w = top ? 150 : 210;
    const hgt = top ? 380 : 280;
    px *= w + 10 * Math.sin(a * 6 + t * 3);
    py = py * hgt - 300;
    if (!top) py = Math.min(py, -10 + 18 * Math.sin(a * 9 + t * 4));
    pts.push(`${px.toFixed(1)},${py.toFixed(1)}`);
  }
  const d = `M${pts.join(' L')} Z`;
  let arm: React.ReactNode = null;
  if (armTo) {
    const sx = 110;
    const sy = -380;
    const ax = (armTo[0] - x) / s;
    const ay = (armTo[1] - y) / s;
    const p = `M${sx},${sy} Q${(sx + ax) / 2},${Math.max(sy, ay) + 90} ${ax},${ay}`;
    arm = (
      <g>
        <path d={p} stroke="#FF3D8B" strokeWidth={34} fill="none" strokeLinecap="round" filter="url(#glowL)" opacity={0.7} />
        <path d={p} stroke="#0B0710" strokeWidth={26} fill="none" strokeLinecap="round" />
        <path d={p} stroke="#FF3D8B" strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.9} />
        <circle cx={ax} cy={ay} r={26} fill="#0B0710" stroke="#FF3D8B" strokeWidth={4} />
      </g>
    );
  }
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <path d={d} fill="none" stroke="#FF3D8B" strokeWidth={26} filter="url(#glowL)" opacity={0.75} />
      <path d={d} fill="#0B0710" />
      <path d={d} fill="none" stroke="#FF3D8B" strokeWidth={5} opacity={0.95} />
      <DemonFace x={0} y={-520} s={1.1} open={open} grin={grin} t={t} />
      {arm}
    </g>
  );
};

export const Steam: React.FC<{x: number; y: number; t: number; a: number; on: number}> = ({x, y, t, a, on}) => {
  if (on <= 0 || t < a) return null;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < 6; i++) {
    const ph = ((t - a) * 1.6 + i / 6) % 1;
    const side = i % 2 ? 1 : -1;
    out.push(
      <circle
        key={i}
        cx={x + side * (60 + ph * 70)}
        cy={y - ph * 160}
        r={16 + ph * 30}
        fill="#F2F2F2"
        stroke={INK}
        strokeWidth={5}
        opacity={on * (1 - ph)}
      />,
    );
  }
  return <g>{out}</g>;
};

export const Zzz: React.FC<{x: number; y: number; t: number; on: number}> = ({x, y, t, on}) => {
  if (on <= 0) return null;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < 3; i++) {
    const ph = (t * 0.6 + i / 3) % 1;
    out.push(
      <text
        key={i}
        x={x + ph * 60 + Math.sin(ph * 6) * 10}
        y={y - ph * 140}
        fontFamily="Fredoka"
        fontWeight={700}
        fontSize={30 + ph * 26}
        fill="#E2F3FC"
        stroke={INK}
        strokeWidth={5}
        paintOrder="stroke"
        opacity={on * Math.sin(ph * Math.PI)}
      >
        z
      </text>,
    );
  }
  return <g>{out}</g>;
};
