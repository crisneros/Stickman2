export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (x: number) => {
  const c = clamp(x);
  return c * c * (3 - 2 * c);
};
export const seg = (t: number, a: number, b: number) => smooth((t - a) / (b - a));
export const lin = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const easeOutBack = (x: number) => {
  const c1 = 1.9;
  const c3 = c1 + 1;
  const k = clamp(x);
  return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2);
};
/** 0 before a, pops to 1 with overshoot over d seconds */
export const pop = (t: number, a: number, d = 0.32) => (t < a ? 0 : easeOutBack((t - a) / d));
/** visible window with pop-in and fade-out */
export const showWin = (t: number, a: number, b: number, d = 0.3) =>
  t < a || t > b + 0.2 ? 0 : t > b ? 1 - (t - b) / 0.2 : pop(t, a, d);

export const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
export const mix = (a: string, b: string, k: number) => {
  const A = hex(a);
  const B = hex(b);
  const c = A.map((v, i) => Math.round(lerp(v, B[i], clamp(k))));
  return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('');
};

export type Key = {t: number; v: number[]};
/** keyframe track with smoothstep between keys; values: [cx, cy, z] with zoom in log space */
export const track = (t: number, keys: Key[], logIdx: number[] = []) => {
  if (t <= keys[0].t) return keys[0].v.slice();
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i];
    const b = keys[i + 1];
    if (t <= b.t) {
      const k = smooth((t - a.t) / (b.t - a.t));
      return a.v.map((x, j) =>
        logIdx.includes(j) ? Math.exp(lerp(Math.log(x), Math.log(b.v[j]), k)) : lerp(x, b.v[j], k),
      );
    }
  }
  return keys[keys.length - 1].v.slice();
};

export const INK = '#151515';
