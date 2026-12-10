import React from 'react';
import {INK, mix, clamp} from './lib';

export type CharProps = {
  uid: string;
  x: number;
  y: number;
  s?: number;
  rot?: number;
  flip?: boolean;
  look?: [number, number];
  lid?: number; // 0 open .. 1 closed
  brow?: number; // -1 worried, 0 none, +1 angry
  mouth?: 'smile' | 'flat' | 'frown' | 'o' | 'grin' | 'yawn' | 'tired' | 'grit' | 'wobbly';
  open?: number; // mouth openness for o / yawn
  handL?: [number, number];
  handR?: [number, number];
  old?: number; // 0 young .. 1 old
  red?: number; // anger tint
  sweat?: number;
  legs?: boolean;
  squash?: number; // vertical squash (1 = none)
  bigEyes?: number; // 0..1 shocked eyes
  pinkRim?: number; // pink rim light from a demon
  glowEyes?: number; // pink glint in eyes
  goldLight?: number; // warm glow on face
};

const SH_L: [number, number] = [-58, -238];
const SH_R: [number, number] = [58, -238];

const Arm: React.FC<{sh: [number, number]; h: [number, number]; side: number; sw: number; fill: string}> = ({
  sh,
  h,
  side,
  sw,
  fill,
}) => {
  const mx = (sh[0] + h[0]) / 2;
  const my = (sh[1] + h[1]) / 2;
  const dx = h[0] - sh[0];
  const dy = h[1] - sh[1];
  const len = Math.hypot(dx, dy) || 1;
  // bend outward/downward
  const bend = Math.max(0, 140 - len) * 0.35 + 18;
  const nx = (-dy / len) * bend * side;
  const ny = (dx / len) * bend * side;
  return (
    <g>
      <path
        d={`M${sh[0]},${sh[1]} Q${mx + nx},${my + Math.abs(ny) + 10} ${h[0]},${h[1]}`}
        fill="none"
        stroke={INK}
        strokeWidth={sw + 1}
        strokeLinecap="round"
      />
      <circle cx={h[0]} cy={h[1]} r={17} fill={fill} stroke={INK} strokeWidth={sw * 0.8} />
    </g>
  );
};

export const Character: React.FC<CharProps> = (p) => {
  const s = p.s ?? 1;
  const old = p.old ?? 0;
  const red = p.red ?? 0;
  const lid = clamp(p.lid ?? 0);
  const look = p.look ?? [0, 0];
  const sq = p.squash ?? 1;
  const sw = 8;
  let face = mix('#FBFBFB', '#E4DFD3', old);
  face = mix(face, '#F28B7A', red * 0.75);
  if (p.goldLight) face = mix(face, '#FFE3A6', p.goldLight * 0.55);
  const shade = mix(mix('#E3E5EA', '#CFC8BA', old), '#D9604F', red * 0.6);
  // old man stoops: head forward/down
  const hx = old * 14;
  const hy = -372 + old * 22;
  const hr = 120;
  const eyeY = hy - 12;
  const eyeR = 13 * (1 + (p.bigEyes ?? 0) * 0.5);
  const eyeRy = 20 * (1 + (p.bigEyes ?? 0) * 0.35);
  const lx = look[0] * 9;
  const ly = look[1] * 8;
  const handL = p.handL ?? [-92, -120];
  const handR = p.handR ?? [92, -120];
  const id = p.uid;
  const mouthY = hy + 52;
  const mouth = p.mouth ?? 'flat';
  const open = p.open ?? 0.5;

  const eye = (ex: number) => {
    const cx = hx + ex + lx;
    const cy = eyeY + ly;
    const visible = 1 - lid;
    if (visible < 0.12) {
      return (
        <path
          key={ex}
          d={`M${cx - 17},${cy + 6} Q${cx},${cy + 14} ${cx + 17},${cy + 6}`}
          stroke={INK}
          strokeWidth={6}
          fill="none"
          strokeLinecap="round"
        />
      );
    }
    const ry = eyeRy * visible;
    const ecy = cy + eyeRy * (1 - visible);
    return (
      <g key={ex}>
        <ellipse cx={cx} cy={ecy} rx={eyeR} ry={ry} fill={INK} />
        {(p.glowEyes ?? 0) > 0 && (
          <ellipse cx={cx} cy={ecy} rx={eyeR * 0.7} ry={ry * 0.7} fill="#FF3D8B" opacity={p.glowEyes} />
        )}
        <circle cx={cx + 4} cy={ecy - ry * 0.4} r={4} fill="#fff" opacity={0.9} />
        {lid > 0.05 && (
          <line
            x1={cx - eyeR - 6}
            y1={ecy - ry}
            x2={cx + eyeR + 6}
            y2={ecy - ry + (ex < 0 ? -1 : 1) * 2}
            stroke={INK}
            strokeWidth={6}
            strokeLinecap="round"
          />
        )}
        {old > 0.2 && (
          <path
            d={`M${cx - 18},${cy + eyeRy + 8} Q${cx},${cy + eyeRy + 20} ${cx + 18},${cy + eyeRy + 8}`}
            stroke={INK}
            strokeWidth={4}
            fill="none"
            opacity={old * 0.7}
            strokeLinecap="round"
          />
        )}
      </g>
    );
  };

  const brow = (ex: number) => {
    const b = p.brow ?? 0;
    if (Math.abs(b) < 0.02 && old < 0.2) return null;
    const cx = hx + ex + lx * 0.5;
    const cy = eyeY - eyeRy - 20 + ly * 0.5;
    const inner = ex < 0 ? 1 : -1; // direction toward center
    const tilt = b * 13; // angry: inner end down
    const x1 = cx - 20;
    const x2 = cx + 20;
    const yIn = cy + tilt;
    const yOut = cy - tilt * 0.6;
    const y1 = inner < 0 ? yIn : yOut;
    const y2 = inner < 0 ? yOut : yIn;
    // x1 is left end. For left eye (ex<0) inner is right end (x2).
    const ya = ex < 0 ? yOut : yIn;
    const yb = ex < 0 ? yIn : yOut;
    void y1;
    void y2;
    return (
      <line
        key={'b' + ex}
        x1={x1}
        y1={ya}
        x2={x2}
        y2={yb}
        stroke={old > 0.5 ? '#8C8C8C' : INK}
        strokeWidth={old > 0.5 ? 12 : 8}
        strokeLinecap="round"
      />
    );
  };

  const mouthEl = () => {
    const y = mouthY;
    const x = hx;
    switch (mouth) {
      case 'smile':
        return <path d={`M${x - 22},${y - 4} Q${x},${y + 16} ${x + 22},${y - 4}`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
      case 'tired':
        return <path d={`M${x - 18},${y} Q${x + 2},${y + 9} ${x + 20},${y - 5}`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
      case 'frown':
        return <path d={`M${x - 20},${y + 8} Q${x},${y - 8} ${x + 20},${y + 8}`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
      case 'wobbly':
        return <path d={`M${x - 24},${y + 4} q6,-8 12,0 q6,8 12,0 q6,-8 12,0 q6,8 12,0`} stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />;
      case 'o':
        return <ellipse cx={x} cy={y + 4} rx={9 + open * 6} ry={10 + open * 12} fill="#3A1618" stroke={INK} strokeWidth={5} />;
      case 'yawn':
        return <ellipse cx={x} cy={y + 6} rx={14 + open * 8} ry={12 + open * 22} fill="#3A1618" stroke={INK} strokeWidth={5} />;
      case 'grin':
        return (
          <g>
            <path d={`M${x - 30},${y - 6} Q${x},${y + 34} ${x + 30},${y - 6} Z`} fill="#3A1618" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <path d={`M${x - 26},${y - 4} L${x + 26},${y - 4} L${x + 20},${y + 6} L${x - 20},${y + 6} Z`} fill="#fff" />
          </g>
        );
      case 'grit':
        return (
          <g>
            <rect x={x - 28} y={y - 8} width={56} height={22} rx={8} fill="#fff" stroke={INK} strokeWidth={5} />
            <line x1={x - 26} y1={y + 3} x2={x + 26} y2={y + 3} stroke={INK} strokeWidth={3} />
            {[-14, 0, 14].map((d) => (
              <line key={d} x1={x + d} y1={y - 8} x2={x + d} y2={y + 14} stroke={INK} strokeWidth={3} />
            ))}
          </g>
        );
      default:
        return <line x1={x - 16} y1={y + 2} x2={x + 16} y2={y + 2} stroke={INK} strokeWidth={6} strokeLinecap="round" />;
    }
  };

  const beard = () => {
    if (old < 0.05) return null;
    const pts: [number, number, number][] = [
      [-38, 68, 30],
      [0, 84, 38],
      [38, 68, 30],
      [0, 108, 26],
    ];
    const bc = '#F4F2EE';
    return (
      <g opacity={old}>
        {pts.map(([bx, by, r], i) => (
          <circle key={'o' + i} cx={hx + bx} cy={hy + by} r={r} fill={bc} stroke={INK} strokeWidth={sw} />
        ))}
        {pts.map(([bx, by, r], i) => (
          <circle key={'f' + i} cx={hx + bx} cy={hy + by} r={r - sw / 2} fill={bc} />
        ))}
        <path d={`M${hx - 40},${hy + 66} Q${hx - 30},${hy + 90} ${hx - 14},${hy + 100}`} stroke="#D8D4CC" strokeWidth={6} fill="none" />
        <path d={`M${hx + 30},${hy + 70} Q${hx + 26},${hy + 92} ${hx + 12},${hy + 104}`} stroke="#D8D4CC" strokeWidth={6} fill="none" />
        {/* moustache */}
        <path
          d={`M${hx - 44},${hy + 44} Q${hx - 20},${hy + 26} ${hx},${hy + 40} Q${hx + 20},${hy + 26} ${hx + 44},${hy + 44} Q${hx + 20},${hy + 56} ${hx},${hy + 46} Q${hx - 20},${hy + 56} ${hx - 44},${hy + 44} Z`}
          fill={bc}
          stroke={INK}
          strokeWidth={5}
        />
      </g>
    );
  };

  return (
    <g transform={`translate(${p.x},${p.y}) rotate(${p.rot ?? 0}) scale(${(p.flip ? -1 : 1) * s},${s * sq})`}>
      <defs>
        <clipPath id={`hc-${id}`}>
          <circle cx={hx} cy={hy} r={hr} />
        </clipPath>
        <clipPath id={`bc-${id}`}>
          <ellipse cx={0} cy={-160} rx={82} ry={100} />
        </clipPath>
      </defs>
      {/* contact shadow */}
      {p.legs !== false && <ellipse cx={0} cy={0} rx={95} ry={14} fill="#000" opacity={0.28} />}
      {p.legs !== false && (
        <g>
          {[-1, 1].map((d) => (
            <g key={d}>
              <rect x={d * 34 - 20} y={-95} width={40} height={78} rx={14} fill={face} stroke={INK} strokeWidth={sw} />
              <ellipse cx={d * 42} cy={-16} rx={38} ry={19} fill={face} stroke={INK} strokeWidth={sw} />
            </g>
          ))}
        </g>
      )}
      {/* body */}
      <ellipse cx={0} cy={-160} rx={82} ry={100} fill={shade} stroke={INK} strokeWidth={sw} />
      <ellipse cx={-14} cy={-166} rx={76} ry={96} fill={face} clipPath={`url(#bc-${id})`} />
      <ellipse cx={0} cy={-160} rx={82} ry={100} fill="none" stroke={INK} strokeWidth={sw} />
      {/* arms */}
      <Arm sh={SH_L} h={handL} side={-1} sw={sw} fill={face} />
      <Arm sh={SH_R} h={handR} side={1} sw={sw} fill={face} />
      {/* head */}
      <circle cx={hx} cy={hy} r={hr} fill={shade} />
      <circle cx={hx - 18} cy={hy - 8} r={hr} fill={face} clipPath={`url(#hc-${id})`} />
      {(p.pinkRim ?? 0) > 0 && (
        <circle cx={hx - 175} cy={hy} r={hr + 20} fill="#FF3D8B" opacity={(p.pinkRim ?? 0) * 0.35} clipPath={`url(#hc-${id})`} />
      )}
      <circle cx={hx} cy={hy} r={hr} fill="none" stroke={INK} strokeWidth={sw} />
      {/* wrinkles */}
      {old > 0.2 && (
        <g opacity={old} stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round">
          <path d={`M${hx - 38},${hy - 70} Q${hx},${hy - 80} ${hx + 38},${hy - 70}`} />
          <path d={`M${hx - 28},${hy - 56} Q${hx},${hy - 64} ${hx + 28},${hy - 56}`} />
        </g>
      )}
      {/* blush */}
      <ellipse cx={hx - 72} cy={hy + 26} rx={17} ry={10} fill="#F7A6B4" opacity={0.75 * (1 - old * 0.6)} />
      <ellipse cx={hx + 72} cy={hy + 26} rx={17} ry={10} fill="#F7A6B4" opacity={0.75 * (1 - old * 0.6)} />
      {beard()}
      {eye(-42)}
      {eye(42)}
      {brow(-42)}
      {brow(42)}
      {mouthEl()}
      {(p.sweat ?? 0) > 0 && (
        <path
          d={`M${hx + 100},${hy - 70} q-14,26 0,34 q14,-8 0,-34 Z`}
          fill="#9BD8FF"
          stroke={INK}
          strokeWidth={4}
          opacity={p.sweat}
        />
      )}
    </g>
  );
};
