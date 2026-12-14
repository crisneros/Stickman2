import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import '@fontsource/fredoka/600.css';
import '@fontsource/fredoka/700.css';
import TL from './timeline.json';
import WORDS from './words.json';

const OL = '#151515';
const SW = 5;
const L = TL.lines;
const E = TL.events;

// ---------- helpers ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => Easing.inOut(Easing.cubic)(clamp(x));
const easeOut = (x) => Easing.out(Easing.cubic)(clamp(x));
// piecewise linear with smooth ease between points: pts=[[t,v],...]
const kf = (t, pts) => {
	if (t <= pts[0][0]) return pts[0][1];
	for (let i = 0; i < pts.length - 1; i++) {
		const [t0, v0] = pts[i];
		const [t1, v1] = pts[i + 1];
		if (t <= t1) return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0 || 1));
	}
	return pts[pts.length - 1][1];
};
const win = (t, a, b, fi = 0.25, fo = 0.25) => clamp((t - a) / fi) * clamp((b - t) / fo);
const noise = (t, s = 1) => Math.sin(t * 13.1 * s) * 0.5 + Math.sin(t * 7.3 * s + 1.7) * 0.3 + Math.sin(t * 23.7 * s + 0.4) * 0.2;
const mixC = (a, b, x) => {
	const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
	const A = p(a), B = p(b);
	return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * clamp(x)).toString(16).padStart(2, '0')).join('');
};

const noteTimes = (start, n, dur) => Array.from({length: n}, (_, i) => start + i * (dur + 0.04));
const HUM5 = noteTimes(E.hum5, 5, 0.42);
const HUM4A = noteTimes(E.hum4a, 4, 0.62);
const HUM4B = noteTimes(E.hum4b, 4, 0.55);

// ---------- camera: segments [t0,t1,[s,x,y],[s,x,y]] ----------
const CAM = [
	[0, 4.6, [1.12, 560, 1060], [1.22, 600, 1060]],
	[4.9, 12.8, [1.12, 560, 1010], [1.22, 600, 1000]],
	[12.85, 20.6, [1.35, 700, 1180], [1.55, 760, 1250]],
	[20.65, 24.8, [2.0, 290, 1110], [2.25, 290, 1095]],
	[24.82, 26.3, [1.4, 700, 1200], [2.6, 1045, 1330]],
	[26.3, 30.1, [2.6, 1045, 1330], [2.75, 1045, 1330]],
	[30.12, 34.6, [1.25, 680, 1040], [1.6, 800, 1000]],
	[34.62, 37.3, [2.3, 860, 960], [2.5, 860, 960]],
	[37.35, 40.3, [1.55, 330, 1190], [1.65, 330, 1190]],
	[40.35, 42.1, [2.4, 1090, 1330], [2.7, 1090, 1330]],
	[42.15, 45.2, [1.08, 600, 1000], [1.35, 760, 960]],
	[45.2, 47.3, [1.35, 760, 960], [1.8, 800, 860]],
	[47.3, 60, [1.8, 800, 860], [2.6, 800, 820]],
];
const camAt = (t) => {
	let seg = CAM[0];
	for (const s of CAM) if (t >= s[0]) seg = s;
	const x = clamp((t - seg[0]) / (seg[1] - seg[0]));
	const e = x < 1 ? Easing.inOut(Easing.sin)(x) : 1;
	const [a, b] = [seg[2], seg[3]];
	const s = Math.exp(Math.log(a[0]) + (Math.log(b[0]) - Math.log(a[0])) * e);
	return {s, x: a[1] + (b[1] - a[1]) * e, y: a[2] + (b[2] - a[2]) * e};
};

// ---------- story state ----------
const state = (t) => {
	const memory = t >= 4.9 && t < 12.85;
	// door opening 0..1 and hallway light
	const door = kf(t, [[0, 0.45], [4.85, 0.45], [4.9, 0.55], [12.8, 0.55], [12.85, 0], [34.5, 0], [34.9, 0.3], [37.3, 0.3], [37.35, 0.05], [40.3, 0.05], [42.2, 0], [42.5, 0.72]]);
	const hallLit = t >= 4.9 && t < 12.85 ? 1 : t >= 42.4 ? kf(t, [[42.4, 0], [42.8, 1], [48.1, 1], [48.4, 0]]) : 0;
	const strip = t >= 12.85 && t < 30.3 ? kf(t, [[12.85, 0.8], [30.0, 0.8], [30.3, 0]]) : 0;
	const tint = memory ? '#f1d6b4' : t < 4.9 ? '#46548f' : t >= 42.2 ? mixC('#5d5f8f', '#2a2f5c', clamp((t - 47.6) / 0.8)) : t >= 34.6 && t < 37.3 ? '#323b70' : '#46548f';
	const hide = kf(t, [[37.3, 0], [37.45, 1], [40.3, 1], [40.35, 0.72], [44.0, 0.72], [44.3, 0.55]]);
	return {door, hallLit, strip, tint, hide, memory};
};

// ---------- drawing pieces ----------
const Room = ({t, st}) => (
	<g>
		<rect x={-600} y={-600} width={2400} height={2000} fill="#7f8fc0" />
		{/* wallpaper stripes */}
		{Array.from({length: 22}, (_, i) => (
			<rect key={i} x={-600 + i * 110} y={-600} width={50} height={1950} fill="#8a9acb" />
		))}
		<rect x={-600} y={1350} width={2400} height={900} fill="#8a6f8f" />
		<rect x={-600} y={1350} width={2400} height={16} fill="#6f5878" />
		{/* floor boards */}
		{[1420, 1500, 1600, 1720].map((y) => (
			<line key={y} x1={-600} x2={1800} y1={y} y2={y} stroke="#7a6180" strokeWidth={4} />
		))}
		{/* window */}
		<g>
			<rect x={90} y={330} width={310} height={380} rx={14} fill="#0A1230" stroke={OL} strokeWidth={SW} />
			<circle cx={300} cy={430} r={52} fill="#FFF3C4" />
			<circle cx={322} cy={415} r={46} fill="#0A1230" />
			{[[150, 400], [200, 560], [350, 600], [140, 640], [260, 360]].map(([x, y], i) => (
				<circle key={i} cx={x} cy={y} r={4 + (i % 2) * 2} fill="#FFF3C4" opacity={0.6 + 0.4 * Math.sin(t * 2 + i)} />
			))}
			<line x1={245} x2={245} y1={330} y2={710} stroke={OL} strokeWidth={SW} />
			<line x1={90} x2={400} y1={520} y2={520} stroke={OL} strokeWidth={SW} />
			<path d="M60 300 Q120 520 80 740 L150 740 Q190 520 140 300 Z" fill="#2F4A8a" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
			<path d="M430 300 Q370 520 410 740 L340 740 Q300 520 350 300 Z" fill="#2F4A8a" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
			<rect x={40} y={285} width={420} height={22} rx={11} fill="#5b4a6e" stroke={OL} strokeWidth={SW} />
		</g>
		{/* picture frame */}
		<rect x={470} y={430} width={120} height={150} rx={8} fill="#E9773A" stroke={OL} strokeWidth={SW} />
		<circle cx={530} cy={495} r={30} fill="#FBFBFB" stroke={OL} strokeWidth={4} />
		<path d="M495 580 Q530 530 565 580" fill="#FBFBFB" stroke={OL} strokeWidth={4} />
	</g>
);

// door frame inner: x 650..950, y 630..1360
const DX0 = 650, DX1 = 950, DY0 = 630, DY1 = 1360;
const freeX = (o) => DX0 + (DX1 - DX0) * (1 - o * 0.92);

const Hallway = ({st}) => {
	const fx = freeX(st.door);
	const lit = st.hallLit;
	return (
		<g>
			<polygon points={`${fx},${DY0} ${DX1},${DY0} ${DX1},${DY1} ${fx},${DY1}`} fill={mixC('#05060c', '#FFD98A', lit)} />
		</g>
	);
};

const DoorPanel = ({st}) => {
	const o = st.door;
	const fx = freeX(o);
	const ex = 38 * o;
	const pts = `${DX0},${DY0} ${fx},${DY0 - ex} ${fx},${DY1 + ex * 0.6} ${DX0},${DY1}`;
	const w = fx - DX0;
	return (
		<g>
			<polygon points={pts} fill="#a68a6f" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
			{w > 30 && (
				<>
					<rect x={DX0 + w * 0.15} y={DY0 + 60} width={w * 0.7} height={260} rx={8} fill="#957a61" stroke={OL} strokeWidth={4} />
					<rect x={DX0 + w * 0.15} y={DY0 + 380} width={w * 0.7} height={280} rx={8} fill="#957a61" stroke={OL} strokeWidth={4} />
					<circle cx={DX0 + w * 0.86} cy={DY0 + 360} r={14} fill="#FFC53D" stroke={OL} strokeWidth={4} />
				</>
			)}
		</g>
	);
};

const DoorFrame = () => (
	<path d={`M${DX0 - 30} ${DY1} L${DX0 - 30} ${DY0 - 30} L${DX1 + 30} ${DY0 - 30} L${DX1 + 30} ${DY1} L${DX1} ${DY1} L${DX1} ${DY0} L${DX0} ${DY0} L${DX0} ${DY1} Z`} fill="#5b4a6e" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
);

const Eye = ({x, y, rx = 11, ry = 16, open = 1}) => (
	<g>
		<ellipse cx={x} cy={y} rx={rx} ry={Math.max(1.5, ry * open)} fill="#111" />
		{open > 0.5 && <circle cx={x + rx * 0.35} cy={y - ry * 0.35} r={rx * 0.32} fill="#fff" />}
	</g>
);

const blink = (t, seed = 0) => {
	const p = (((t + seed) % 3.7) + 3.7) % 3.7;
	return p < 0.12 ? Math.abs(p - 0.06) / 0.06 : 1;
};

// the white round-head kid (head only, in bed)
const Kid = ({t, mood, look = 0, mouth = 'none', shake = 0}) => {
	const r = 120;
	const sx = shake * noise(t, 3) * 4;
	const happy = mood === 'happy';
	const scared = mood === 'scared';
	const es = scared ? 1.35 : 1;
	const o = blink(t, 1.3);
	return (
		<g transform={`translate(${sx},0)`}>
			<circle cx={0} cy={0} r={r} fill="#FBFBFB" stroke={OL} strokeWidth={SW} />
			<path d={`M${-r * 0.75} ${r * 0.45} A ${r} ${r} 0 0 0 ${r * 0.2} ${r * 0.98}`} fill="none" stroke="#e4e6ee" strokeWidth={22} opacity={0.6} />
			<ellipse cx={-62} cy={28} rx={20} ry={11} fill="#F7A8B4" opacity={0.8} />
			<ellipse cx={62} cy={28} rx={20} ry={11} fill="#F7A8B4" opacity={0.8} />
			{happy ? (
				<>
					<path d={`M${-50 + look} -8 Q${-38 + look} -26 ${-26 + look} -8`} fill="none" stroke="#111" strokeWidth={7} strokeLinecap="round" />
					<path d={`M${26 + look} -8 Q${38 + look} -26 ${50 + look} -8`} fill="none" stroke="#111" strokeWidth={7} strokeLinecap="round" />
					<path d="M-18 32 Q0 48 18 32" fill="none" stroke="#111" strokeWidth={6} strokeLinecap="round" />
				</>
			) : (
				<>
					<Eye x={-38 + look} y={-10} rx={11 * es} ry={16 * es} open={scared ? 1 : o} />
					<Eye x={38 + look} y={-10} rx={11 * es} ry={16 * es} open={scared ? 1 : o} />
					{scared && (
						<>
							<path d="M-62 -48 L-22 -38" stroke="#111" strokeWidth={6} strokeLinecap="round" />
							<path d="M62 -48 L22 -38" stroke="#111" strokeWidth={6} strokeLinecap="round" />
						</>
					)}
					{mouth === 'wobble' && <path d="M-20 42 q5 -7 10 0 q5 7 10 0 q5 -7 10 0 q5 7 10 0" fill="none" stroke="#111" strokeWidth={5} strokeLinecap="round" />}
					{mouth === 'o' && <ellipse cx={0} cy={44} rx={9} ry={11} fill="#111" />}
					{mouth === 'flat' && <path d="M-12 42 L12 42" stroke="#111" strokeWidth={5} strokeLinecap="round" />}
				</>
			)}
			{scared && <path d="M88 -70 q12 20 0 30 q-12 -10 0 -30" fill="#9BCFFD" stroke={OL} strokeWidth={3} />}
		</g>
	);
};

const Bed = ({t, st, kid}) => {
	const hide = st.hide;
	const hx = 300, hy = 1130 + 150 * hide;
	const sh = hide > 0.9 ? noise(t, 2.5) * 5 : 0;
	const lump = 150 * hide;
	const top = 1185;
	return (
		<g>
			{/* headboard */}
			<rect x={40} y={960} width={70} height={520} rx={22} fill="#6b4f7a" stroke={OL} strokeWidth={SW} />
			<rect x={60} y={1350} width={640} height={130} rx={18} fill="#5b4a6e" stroke={OL} strokeWidth={SW} />
			{/* pillow */}
			<rect x={130} y={1090} width={330} height={130} rx={60} fill="#FBFBFB" stroke={OL} strokeWidth={SW} />
			{/* kid head */}
			<g transform={`translate(${hx},${hy})`}>{kid}</g>
			{/* blanket */}
			<path
				d={`M95 ${top + 40} Q100 ${top} 150 ${top} L${hx - 170} ${top} C ${hx - 150} ${top - lump * 1.25 + sh} ${hx + 150} ${top - lump * 1.25 - sh} ${hx + 170} ${top} L700 ${top} Q735 ${top} 735 ${top + 40} L735 1420 L95 1420 Z`}
				fill="#2F7FD8"
				stroke={OL}
				strokeWidth={SW}
				strokeLinejoin="round"
			/>
			<path d={`M95 ${top + 60} L735 ${top + 60}`} stroke="#FBFBFB" strokeWidth={26} opacity={0.9} />
			{[220, 400, 580].map((x) => (
				<circle key={x} cx={x} cy={top + 150} r={18} fill="#FFE07A" stroke={OL} strokeWidth={3} />
			))}
			{hide > 0.4 && hide < 0.9 && (
				<g transform={`translate(${hx + 10},${top - 30})`}>
					<Eye x={-34} y={-14} rx={13} ry={18} />
					<Eye x={34} y={-14} rx={13} ry={18} />
				</g>
			)}
		</g>
	);
};

const Nightstand = () => (
	<g transform="translate(285,0)">
		<rect x={705} y={1395} width={190} height={210} rx={14} fill="#a68a6f" stroke={OL} strokeWidth={SW} />
		<rect x={725} y={1440} width={150} height={60} rx={8} fill="#957a61" stroke={OL} strokeWidth={4} />
		<circle cx={800} cy={1470} r={8} fill="#FFC53D" stroke={OL} strokeWidth={3} />
	</g>
);

const Phone = ({lit}) => (
	<g transform="translate(285,0)">
		<rect x={722} y={1272} width={66} height={124} rx={12} fill="#222" stroke={OL} strokeWidth={4} />
		<rect x={728} y={1280} width={54} height={106} rx={7} fill={mixC('#1b2340', '#cfe9ff', lit)} />
	</g>
);
const ClockBox = ({lit, label}) => (
	<g transform="translate(285,0)">
		<rect x={800} y={1335} width={86} height={60} rx={10} fill="#333" stroke={OL} strokeWidth={4} />
		<text x={843} y={1376} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={30} fill={mixC('#6a2020', '#ff4a3d', lit)}>
			{label}
		</text>
	</g>
);

const Mom = ({t, glow}) => {
	// stands in the doorway: feet at DY1, centre x 810
	const g = clamp(glow);
	const grin = 18 + 26 * g;
	return (
		<g transform="translate(815,0)">
			<path d={`M-95 ${DY1} Q-110 1060 -60 960 L60 960 Q110 1060 95 ${DY1} Z`} fill="#FBFBFB" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
			<path d="M-62 990 Q-120 1100 -100 1180" fill="none" stroke={OL} strokeWidth={6} strokeLinecap="round" />
			<path d="M62 990 Q120 1100 100 1180" fill="none" stroke={OL} strokeWidth={6} strokeLinecap="round" />
			<circle cx={0} cy={705} r={40} fill="#FBFBFB" stroke={OL} strokeWidth={SW} />
			<circle cx={0} cy={830} r={112} fill="#FBFBFB" stroke={OL} strokeWidth={SW} />
			<ellipse cx={-58} cy={858} rx={18} ry={10} fill="#F7A8B4" opacity={0.8 * (1 - g)} />
			<ellipse cx={58} cy={858} rx={18} ry={10} fill="#F7A8B4" opacity={0.8 * (1 - g)} />
			{g < 0.5 ? (
				<>
					<path d="M-50 818 Q-38 800 -26 818" fill="none" stroke="#111" strokeWidth={7} strokeLinecap="round" />
					<path d="M26 818 Q38 800 50 818" fill="none" stroke="#111" strokeWidth={7} strokeLinecap="round" />
				</>
			) : (
				<>
					<ellipse cx={-38} cy={815} rx={18} ry={22} fill="#111" />
					<ellipse cx={38} cy={815} rx={18} ry={22} fill="#111" />
				</>
			)}
			<path d={`M${-grin} 865 Q0 ${880 + grin * 0.9} ${grin} 865`} fill={g > 0.3 ? '#111' : 'none'} stroke="#111" strokeWidth={6} strokeLinecap="round" />
			{g > 0.3 &&
				Array.from({length: 7}, (_, i) => {
					const x = -grin + ((i + 0.5) * (2 * grin)) / 7;
					return <path key={i} d={`M${x - 5} 866 L${x} 880 L${x + 5} 866`} fill="#FBFBFB" opacity={clamp((g - 0.3) * 3)} />;
				})}
		</g>
	);
};
const MomGlowEyes = ({glow}) =>
	glow > 0.05 && (
		<g transform="translate(815,0)" opacity={clamp(glow)}>
			{[-38, 38].map((x) => (
				<g key={x}>
					<ellipse cx={x} cy={815} rx={44} ry={44} fill="url(#eyeGlow)" />
					<ellipse cx={x} cy={815} rx={14} ry={18} fill="#FFE07A" />
					<ellipse cx={x} cy={815} rx={4} ry={10} fill="#fff" />
				</g>
			))}
		</g>
	);

// glowing entity in the dark door gap
const Entity = ({t, op, cx, cy = 900, scale = 1, grinOp = 1}) =>
	op > 0.01 && (
		<g opacity={op} transform={`translate(${cx},${cy}) scale(${scale})`}>
			{[-42, 42].map((x) => (
				<g key={x}>
					<ellipse cx={x} cy={0} rx={48} ry={42} fill="url(#eyeGlow)" />
					<ellipse cx={x} cy={0} rx={20} ry={17 * blink(t, x)} fill="#FFE07A" />
					<ellipse cx={x} cy={0} rx={5} ry={10 * blink(t, x)} fill="#fff" />
				</g>
			))}
			<g opacity={grinOp}>
				<path d="M-70 60 Q0 125 70 60 Q0 95 -70 60 Z" fill="#FBFBFB" />
				{Array.from({length: 7}, (_, i) => (
					<line key={i} x1={-50 + i * 17} x2={-50 + i * 17} y1={66} y2={96 - Math.abs(i - 3) * 6} stroke="#05060c" strokeWidth={3} />
				))}
			</g>
		</g>
	);

const NoteGlyph = ({x, y, s = 1, color = '#FBFBFB', rot = 0, op = 1}) => (
	<g transform={`translate(${x},${y}) rotate(${rot}) scale(${s})`} opacity={op}>
		<ellipse cx={0} cy={0} rx={17} ry={12} transform="rotate(-20)" fill={color} stroke={OL} strokeWidth={4} />
		<path d="M14 -4 L14 -66 Q34 -56 38 -36" fill="none" stroke={OL} strokeWidth={9} strokeLinecap="round" />
		<path d="M14 -4 L14 -66 Q34 -56 38 -36" fill="none" stroke={color} strokeWidth={4} strokeLinecap="round" />
	</g>
);

// notes floating out of a source
const FloatNotes = ({t, times, from, to, color, wobble = 1}) =>
	times.map((t0, i) => {
		const p = (t - t0) / 2.6;
		if (p < 0 || p > 1) return null;
		const x = from[0] + (to[0] - from[0]) * p + Math.sin(p * 6 + i) * 30 * wobble;
		const y = from[1] + (to[1] - from[1]) * p - Math.sin(p * Math.PI) * 60;
		const op = clamp(p / 0.1) * clamp((1 - p) / 0.3);
		return <NoteGlyph key={i} x={x} y={y} s={0.9 + 0.3 * easeOut(p / 0.15)} color={color} rot={Math.sin(p * 8 + i) * 15} op={op} />;
	});

// ---------- screen-space UI ----------
const NoteSlots = ({t, times, n, show, missing}) => {
	if (show <= 0.01) return null;
	return (
		<g opacity={show} transform="translate(540,330)">
			<rect x={-330} y={-80} width={660} height={160} rx={80} fill="#0A1230" opacity={0.7} />
			{Array.from({length: 5}, (_, i) => {
				const x = -240 + i * 120;
				const on = i < n ? clamp((t - times[i]) / 0.12) : 0;
				const pop = i < n ? 1 + 0.35 * Math.exp(-Math.max(0, t - times[i]) * 8) * (t > times[i] ? 1 : 0) : 1;
				if (i >= n && missing > 0)
					return (
						<g key={i} transform={`translate(${x},0) scale(${1 + 0.08 * Math.sin(t * 9) * missing})`}>
							<circle r={44} fill="none" stroke="#E2483D" strokeWidth={6} strokeDasharray="14 10" opacity={missing} />
							<text y={22} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={64} fill="#E2483D" opacity={missing}>
								?
							</text>
						</g>
					);
				return (
					<g key={i} transform={`translate(${x},0) scale(${pop})`}>
						<circle r={44} fill={on > 0.5 ? '#FFE07A' : '#2a3560'} stroke={OL} strokeWidth={5} />
						<g transform="translate(-8,22) scale(0.75)">
							<NoteGlyph x={0} y={0} color={on > 0.5 ? '#FBFBFB' : '#55618f'} />
						</g>
					</g>
				);
			})}
		</g>
	);
};

const Outline = ({children, size, fill = '#fff', stroke = 14, ...p}) => (
	<text fontFamily="Fredoka" fontWeight={700} fontSize={size} textAnchor="middle" paintOrder="stroke" stroke="#000" strokeWidth={stroke} strokeLinejoin="round" fill={fill} {...p}>
		{children}
	</text>
);

const PhoneCard = ({t}) => {
	const a = L[9].start - 0.15;
	const inP = easeOut((t - a) / 0.35);
	const out = clamp((L[9].end + 0.35 - t) / 0.25);
	const op = inP * out;
	if (op <= 0) return null;
	const y = 140 * (1 - inP);
	const msg = ['Stuck at work', 'until 2.', 'Sleep tight ♥'];
	const words = WORDS.filter((w) => w.line === 9);
	const typed = (i) => {
		const idx = [3, 6, 8][i];
		const w = words[Math.min(idx, words.length - 1)];
		return clamp((t - (words[[3, 6, 8][i] - (i === 0 ? 0 : 0)] ? words[idx].s : a) + 0.3) / 0.2);
	};
	return (
		<g opacity={op} transform={`translate(540,${880 + y})`}>
			<rect x={-270} y={-430} width={540} height={860} rx={70} fill="#1d1d24" stroke={OL} strokeWidth={8} />
			<rect x={-245} y={-405} width={490} height={810} rx={52} fill="#0e1a3a" />
			<text y={-290} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={96} fill="#e8f0ff">
				11:47
			</text>
			<text y={-230} textAnchor="middle" fontFamily="Fredoka" fontWeight={600} fontSize={32} fill="#9fb0d8">
				Tuesday night
			</text>
			<g transform={`translate(0,${-120 + 20 * (1 - easeOut((t - a - 0.15) / 0.3))})`}>
				<rect x={-215} y={-20} width={430} height={300} rx={34} fill="#f3f5fb" />
				<circle cx={-160} cy={40} r={34} fill="#E2483D" />
				<path d="M-160 56 l-20 -20 a12 12 0 0 1 20 -14 a12 12 0 0 1 20 14 z" fill="#fff" />
				<text x={-110} y={36} fontFamily="Fredoka" fontWeight={700} fontSize={40} fill="#222">
					Mom
				</text>
				<text x={-110} y={72} fontFamily="Fredoka" fontWeight={600} fontSize={26} fill="#7a8199">
					now
				</text>
				{msg.map((m, i) => (
					<text key={i} x={-185} y={140 + i * 50} fontFamily="Fredoka" fontWeight={600} fontSize={40} fill="#222" opacity={typed(i)}>
						{m}
					</text>
				))}
			</g>
		</g>
	);
};

const ClockCard = ({t}) => {
	const a = L[14].start - 0.1;
	const op = easeOut((t - a) / 0.3) * clamp((L[14].end + 0.25 - t) / 0.2);
	if (op <= 0) return null;
	const blinkC = Math.floor((t - a) * 2) % 2 === 0 ? 1 : 0.25;
	return (
		<g opacity={op} transform={`translate(540,900) scale(${0.9 + 0.1 * easeOut((t - a) / 0.4)})`}>
			<rect x={-360} y={-170} width={720} height={340} rx={50} fill="#262630" stroke={OL} strokeWidth={8} />
			<rect x={-320} y={-130} width={640} height={260} rx={30} fill="#120808" />
			<text y={75} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={210} fill="#ff4a3d" filter="url(#glow2)">
				2<tspan opacity={blinkC}>:</tspan>00
			</text>
			<text x={250} y={-80} fontFamily="Fredoka" fontWeight={700} fontSize={38} fill="#ff4a3d">
				AM
			</text>
		</g>
	);
};

// captions: 2-3 word chunks, active word yellow
const CHUNKS = (() => {
	const out = [];
	let cur = [];
	WORDS.forEach((w, i) => {
		if (w.line === 12) return; // "Your turn" gets its own big text
		cur.push(w);
		const nx = WORDS[i + 1];
		const txt = L[w.line].text;
		const punct = new RegExp(w.w.replace(/'/g, "'") + '[.,]').test(txt);
		if (cur.length >= 3 || !nx || nx.line !== w.line || (punct && cur.length >= 1) || nx.s - w.e > 0.35) {
			out.push(cur);
			cur = [];
		}
	});
	return out.map((c, i) => ({words: c, s: c[0].s - 0.05, e: Math.min(c[c.length - 1].e + 0.35, out[i + 1] ? out[i + 1][0].s - 0.05 : 99)}));
})();

const Captions = ({t}) => {
	const c = CHUNKS.find((c) => t >= c.s && t < c.e);
	if (!c) return null;
	const pop = 1 + 0.08 * Math.exp(-(t - c.s) * 14);
	return (
		<g transform={`translate(540,1565) scale(${pop})`}>
			<Outline size={78} stroke={14}>
				{c.words.map((w, i) => (
					<tspan key={i} fill={t >= w.s && t < (c.words[i + 1]?.s ?? c.e) ? '#FFE07A' : '#fff'}>
						{(i ? ' ' : '') + w.w.toUpperCase()}
					</tspan>
				))}
			</Outline>
		</g>
	);
};

// ---------- main ----------
export const Lullaby = () => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const t = frame / fps;
	const st = state(t);
	const cam = camAt(t);

	// shake: "your turn" + subtle heartbeat
	const yt = L[12].start;
	const shakeAmt = 18 * Math.exp(-Math.max(0, t - yt) * 3) * (t > yt ? 1 : 0);
	const hb = t > L[13].start && t < L[13].end + 0.3 ? 0.012 * Math.max(0, Math.sin(((t - L[13].start - 0.1) / 0.72) * Math.PI * 2)) ** 8 : 0;
	const sx = shakeAmt * noise(t, 4);
	const sy = shakeAmt * noise(t + 9, 4);
	const s = cam.s * (1 + hb);

	// kid expression per time
	let mood = 'calm', mouth = 'flat', look = 0, kshake = 0;
	if (t < 4.9) { mood = 'scared'; mouth = 'wobble'; look = 14; kshake = 1; }
	else if (t < 12.85) { mood = 'happy'; }
	else if (t < 15.8) { mood = 'calm'; look = 14; }
	else if (t < 23.5) { mood = 'scared'; mouth = 'wobble'; look = 14; }
	else if (t < 24.9) { mood = 'calm'; mouth = 'o'; look = 10; }
	else if (t < 37.3) { mood = 'scared'; mouth = 'wobble'; look = t < 30 ? -4 : 14; kshake = t > 34.6 ? 1 : 0; }
	else { mood = 'scared'; look = 14; }

	const entityOp = t < 4.9 ? 1 : t >= 34.6 && t < 40.3 ? kf(t, [[34.6, 0], [34.75, 1], [37.3, 1], [39.5, 0.5], [40.3, 0]]) : 0;
	const momOn = (t >= 4.9 && t < 12.85) || t >= 42.4;
	const momGlow = t >= 42.4 ? kf(t, [[44.2, 0], [44.6, 1]]) : 0;
	const phoneLit = kf(t, [[25.3, 0], [25.45, 1], [30.0, 1], [30.6, 0]]);
	const clockLit = 1;

	// note slot UI
	let slots = null;
	if (t >= 10.3 && t < 12.85) slots = {times: HUM5, n: 5, show: win(t, 10.3, 12.85, 0.2, 0.15), missing: 0};
	else if (t >= 17.0 && t < 24.8) slots = {times: HUM4A, n: 4, show: win(t, 17.0, 24.8, 0.2, 0.2), missing: clamp((t - (HUM4A[3] + 0.7)) / 0.3)};
	else if (t >= E.hum4b - 0.2) slots = {times: HUM4B, n: 4, show: win(t, E.hum4b - 0.2, 99, 0.2), missing: clamp((t - (HUM4B[3] + 0.7)) / 0.3)};

	// "almost hum" note from kid's mouth
	const almost = win(t, L[7].start - 0.2, L[8].start + 0.45, 0.3, 0.15);

	const fx = freeX(st.door);
	const gapClip = `${fx},${DY0} ${DX1},${DY0} ${DX1},${DY1} ${fx},${DY1}`;

	return (
		<AbsoluteFill style={{background: '#05060c'}}>
			<Audio src={staticFile('mix.wav')} />
			<svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute'}}>
				<defs>
					<filter id="glow" x="-100%" y="-100%" width="300%" height="300%">
						<feGaussianBlur stdDeviation="12" />
					</filter>
					<filter id="glow2" x="-20%" y="-50%" width="140%" height="200%">
						<feGaussianBlur stdDeviation="6" result="b" />
						<feMerge>
							<feMergeNode in="b" />
							<feMergeNode in="SourceGraphic" />
						</feMerge>
					</filter>
					<clipPath id="gap">
						<polygon points={gapClip} />
					</clipPath>
					<radialGradient id="eyeGlow"><stop offset="0" stopColor="#FFE07A" stopOpacity="0.6" /><stop offset="1" stopColor="#FFE07A" stopOpacity="0" /></radialGradient>
					<radialGradient id="vig" cx="50%" cy="50%" r="75%">
						<stop offset="55%" stopColor="#000" stopOpacity="0" />
						<stop offset="100%" stopColor="#000" stopOpacity="0.75" />
					</radialGradient>
					<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
						<stop offset="0" stopColor="#FFD98A" stopOpacity="0.5" />
						<stop offset="1" stopColor="#FFD98A" stopOpacity="0" />
					</linearGradient>
				</defs>
				<g transform={`translate(${540 + sx},${960 + sy}) scale(${s}) translate(${-cam.x},${-cam.y})`}>
					{/* ---- lit-by-tint layer ---- */}
					<Room t={t} st={st} />
					<DoorFrame />
					<Hallway st={st} />
					{momOn && (
						<g clipPath="url(#gap)">
							<Mom t={t} glow={momGlow} />
						</g>
					)}
					<DoorPanel st={st} />
					<Nightstand />
					<Phone lit={0} />
					<ClockBox lit={0.4} label={t < 40.3 ? '11:47' : '2:00'} />
					<Bed t={t} st={st} kid={<Kid t={t} mood={mood} mouth={mouth} look={look} shake={kshake} />} />
					<rect x={-600} y={-600} width={2400} height={3000} fill={st.tint} style={{mixBlendMode: 'multiply'}} />
					{/* ---- emissive layer ---- */}
					{st.hallLit > 0.01 && (
						<g opacity={st.hallLit}>
							<polygon points={`${fx},${DY1} ${DX1},${DY1} ${DX1 + 260},1750 ${fx - 380},1750`} fill="url(#cone)" style={{mixBlendMode: 'screen'}} />
							<polygon points={gapClip} fill="#FFD98A" opacity={0.25} filter="url(#glow)" />
						</g>
					)}
					{st.hallLit > 0.01 && momOn && (
						<g clipPath="url(#gap)" opacity={st.hallLit}>
							<Mom t={t} glow={momGlow} />
						</g>
					)}
					{momOn && (
						<g clipPath="url(#gap)">
							<MomGlowEyes glow={momGlow} />
						</g>
					)}
					{st.strip > 0.01 && (
						<g opacity={st.strip}>
							<rect x={DX0} y={DY1 - 6} width={DX1 - DX0} height={10} fill="#FFD98A" />
							<rect x={DX0 - 40} y={DY1 - 30} width={DX1 - DX0 + 80} height={60} fill="#FFD98A" opacity={0.35} filter="url(#glow)" />
							{/* two feet shadows */}
							<rect x={760} y={DY1 - 6} width={44} height={10} fill="#1a1208" opacity={t > 12.85 ? 1 : 0} />
							<rect x={835} y={DY1 - 6} width={44} height={10} fill="#1a1208" opacity={t > 12.85 ? 1 : 0} />
						</g>
					)}
					<g clipPath="url(#gap)">
						<Entity t={t} op={entityOp} cx={t < 4.9 ? 880 : 930} cy={t < 4.9 ? 900 : 880} scale={t < 4.9 ? 1 : 1.05} grinOp={t < 4.9 ? 1 : clamp((t - yt) / 0.2)} />
					</g>
					{/* phone + clock glow */}
					{phoneLit > 0.01 && (
						<g opacity={phoneLit}>
							<rect x={1013} y={1280} width={54} height={106} rx={7} fill="#cfe9ff" />
							<rect x={975} y={1240} width={130} height={190} rx={40} fill="#9fd0ff" opacity={0.45} filter="url(#glow)" />
						</g>
					)}
					<text x={1128} y={1376} textAnchor="middle" fontFamily="Fredoka" fontWeight={700} fontSize={30} fill="#ff4a3d" filter="url(#glow2)">
						{t < 40.3 ? '11:47' : '2:00'}
					</text>
					{/* hum notes */}
					<FloatNotes t={t} times={HUM5} from={[800, 980]} to={[330, 900]} color="#FFE07A" />
					<FloatNotes t={t} times={HUM4A} from={[830, 1355]} to={[420, 1060]} color="#b9c6ff" wobble={1.6} />
					<FloatNotes t={t} times={HUM4B} from={[815, 900]} to={[380, 880]} color="#FFE07A" wobble={1.6} />
					{almost > 0.01 && (
						<g transform={`translate(${300 + noise(t, 5) * 3},${1175 - 40 * almost})`}>
							<NoteGlyph x={0} y={0} s={0.6 + 0.3 * almost} color="#FBFBFB" op={almost} rot={noise(t, 3) * 8} />
						</g>
					)}
				</g>

				{/* screen-space vignette + UI */}
				<rect width={1080} height={1920} fill="url(#vig)" />
				{slots && <NoteSlots t={t} {...slots} />}
				{t < 4.9 && (
					<g opacity={clamp((4.7 - t) / 0.2)}>
						<Outline x={540} y={300} size={150} stroke={22}>
							DON'T
						</Outline>
						<Outline x={540} y={450} size={150} stroke={22}>
							HUM <tspan fill="#E2483D">BACK</tspan>
						</Outline>
					</g>
				)}
				<PhoneCard t={t} />
				<ClockCard t={t} />
				{t >= yt && t < yt + 2.4 && (
					<g transform={`translate(${540 + sx * 0.5},360) scale(${1 + 0.5 * Math.exp(-(t - yt) * 9)})`} opacity={clamp((yt + 2.4 - t) / 0.3)}>
						<Outline size={170} stroke={24} fill="#E2483D">
							YOUR TURN
						</Outline>
					</g>
				)}
				{t >= yt && t < yt + 0.12 && <rect width={1080} height={1920} fill="#fff" opacity={0.5 * (1 - (t - yt) / 0.12)} />}
				<Captions t={t} />
			</svg>
		</AbsoluteFill>
	);
};
