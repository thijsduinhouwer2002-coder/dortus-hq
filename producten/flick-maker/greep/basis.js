// Bouwstenen als afstandsveld: elke functie geeft mm tot de wand, negatief is binnen.
// Stand: kling omhoog. x = breed, y = diep (voorkant is y < 0), z = langs de greep.
export const hyp = Math.hypot, V2 = Math.SQRT2;
export const klem = (x, a = 0, b = 1) => (x < a ? a : x > b ? b : x);
export const zacht = (a, b, x) => { const t = klem((x - a) / (b - a)); return t * t * (3 - 2 * t); };
/** Vloeiend samenvoegen over k mm. */
export const smelt = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - (h * h * k) / 4; };
/** Snijden met een afgeronde rand van k mm. */
export const rond = (a, b, k) => -smelt(-a, -b, k);
export const bol = (x, y, z, r) => hyp(x, y, z) - r;
export const eivorm = (x, y, z, a, b, c) => { const k0 = hyp(x / a, y / b, z / c), k1 = hyp(x / (a * a), y / (b * b), z / (c * c)); return k1 < 1e-9 ? -Math.min(a, b, c) : (k0 * (k0 - 1)) / k1; };
export const blok = (x, y, z, a, b, c, r = 0) => { const u = Math.abs(x) - a + r, v = Math.abs(y) - b + r, w = Math.abs(z) - c + r; return hyp(Math.max(u, 0), Math.max(v, 0), Math.max(w, 0)) + Math.min(Math.max(u, v, w), 0) - r; };
/** Staaf van punt a naar b, dikte r1 naar r2, y platgedrukt met factor f. */
export const staaf = (x, y, z, ax, az, bx, bz, r1, r2 = r1, f = 1) => {
  const u = bx - ax, w = bz - az, t = klem(((x - ax) * u + (z - az) * w) / (u * u + w * w));
  return (hyp(x - ax - u * t, y / f, z - az - w * t) - r1 - (r2 - r1) * t) * Math.min(1, f);
};
/** Afgerond rechthoekige doorsnede, n = 2 is een ovaal, 4 bijna een blok met ronde hoeken. */
export const ovaal = (x, y, a, b, n) => {
  const u = Math.abs(x / a), v = Math.abs(y / b), k = Math.pow(Math.pow(u, n) + Math.pow(v, n), 1 / n);
  if (k < 0.05) return -Math.min(a, b);
  const g = hyp(Math.pow(u / k, n - 1) / a, Math.pow(v / k, n - 1) / b);
  return Math.max(-Math.min(a, b), (k - 1) / g);
};
/** Hart in het vlak, punt in (0, 0), omhoog, 1,2 breed en 1,1 hoog bij maat 1; de flanken staan precies op 45 graden. */
export const hartvlak = (x, z, m) => {
  const u = Math.abs(x) / m, w = z / m;
  if (u + w > 1) return (hyp(u - 0.25, w - 0.75) - V2 / 4) * m;
  const p = Math.max(u + w, 0) / 2, d = Math.sqrt(Math.min(u * u + (w - 1) ** 2, (u - p) ** 2 + (w - p) ** 2));
  return (u - w < 0 ? -d : d) * m;
};
/** Afstand tot een gesloten lijn, vooraf op een roostertje uitgerekend zodat het snel is. */
export function lijnveld(p, stap = 0.125) {
  const echt = (x, y) => {
    let m = Infinity, in_ = false;
    for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
      const ax = p[j][0], ay = p[j][1], vx = p[i][0] - ax, vy = p[i][1] - ay, px = x - ax, py = y - ay, t = klem((px * vx + py * vy) / (vx * vx + vy * vy || 1));
      const d = (px - t * vx) ** 2 + (py - t * vy) ** 2;
      if (d < m) m = d;
      if (p[i][1] > y !== ay > y && x < (vx * py) / vy + ax) in_ = !in_;
    }
    return in_ ? -Math.sqrt(m) : Math.sqrt(m);
  };
  const kx = Math.max(...p.map((q) => Math.abs(q[0]))), ky = Math.max(...p.map((q) => Math.abs(q[1])));
  const nx = Math.ceil((2 * kx + 24) / stap) + 1, ny = Math.ceil((2 * ky + 24) / stap) + 1, X = -((nx - 1) * stap) / 2, Y = -((ny - 1) * stap) / 2, v = new Float32Array(nx * ny);
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) v[j * nx + i] = echt(X + i * stap, Y + j * stap);
  return (x, y) => {
    const u = klem((x - X) / stap, 0, nx - 1.001), w = klem((y - Y) / stap, 0, ny - 1.001), i = u | 0, j = w | 0, a = u - i, b = w - j, o = j * nx + i;
    const d = (v[o] * (1 - a) + v[o + 1] * a) * (1 - b) + (v[o + nx] * (1 - a) + v[o + nx + 1] * a) * b;
    return d + hyp(x - X - u * stap, y - Y - w * stap);
  };
}
