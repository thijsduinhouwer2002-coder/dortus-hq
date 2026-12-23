// Meetkunde voor de vormen. Alles in mm, omtrekken tegen de klok in, laatste punt niet gelijk aan het eerste.
export const GRAAD = Math.PI / 180;
export const TAU = Math.PI * 2;

export function oppervlak(p) {
  let a = 0;
  for (let i = 0; i < p.length; i++) {
    const q = p[(i + 1) % p.length];
    a += p[i][0] * q[1] - q[0] * p[i][1];
  }
  return a / 2;
}

export function kader(p) {
  const k = { x0: Infinity, x1: -Infinity, y0: Infinity, y1: -Infinity };
  for (const [x, y] of p) {
    k.x0 = Math.min(k.x0, x); k.x1 = Math.max(k.x1, x);
    k.y0 = Math.min(k.y0, y); k.y1 = Math.max(k.y1, y);
  }
  return k;
}

/** Dubbele punten weg en tegen de klok in. */
export function netjes(p, min = 1e-4) {
  let uit = p.filter((a, i) => {
    const b = p[(i + 1) % p.length];
    return Math.hypot(a[0] - b[0], a[1] - b[1]) > min;
  });
  if (oppervlak(uit) < 0) uit = uit.reverse();
  return uit;
}

/** Schaalt tot de grootste maat (breedte of hoogte) precies `maat` mm is.
 *  as: true houdt de oorsprong op zijn plek (nodig bij gedraaide staven), anders komt het midden op 0,0. */
export function opMaat(p, maat, as = false) {
  if (!(maat > 0) || !Number.isFinite(maat)) throw new Error('De maat moet een getal boven 0 zijn.');
  const k = kader(p), f = maat / Math.max(k.x1 - k.x0, k.y1 - k.y0);
  const mx = as ? 0 : (k.x0 + k.x1) / 2, my = as ? 0 : (k.y0 + k.y1) / 2;
  return netjes(p.map(([x, y]) => [(x - mx) * f, (y - my) * f]));
}

export function boog(cx, cy, r, van, tot, stap = 6) {
  const n = Math.max(2, Math.ceil(Math.abs(tot - van) / stap)), uit = [];
  for (let i = 0; i <= n; i++) {
    const a = (van + ((tot - van) * i) / n) * GRAAD;
    uit.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]);
  }
  return uit;
}

/** Hoeken [x, y, straal] naar een omtrek met afgeronde hoeken. */
export function rond(hoeken, stap = 10) {
  const n = hoeken.length, uit = [];
  for (let i = 0; i < n; i++) {
    const [ax, ay] = hoeken[(i + n - 1) % n], [x, y, r = 0] = hoeken[i], [bx, by] = hoeken[(i + 1) % n];
    const la = Math.hypot(ax - x, ay - y), lb = Math.hypot(bx - x, by - y);
    const ua = [(ax - x) / la, (ay - y) / la], ub = [(bx - x) / lb, (by - y) / lb];
    const half = Math.acos(Math.max(-1, Math.min(1, ua[0] * ub[0] + ua[1] * ub[1]))) / 2;
    if (r <= 0 || half > Math.PI / 2 - 0.01) { uit.push([x, y]); continue; }
    const t = Math.min(r / Math.tan(half), la * 0.48, lb * 0.48), s = t * Math.tan(half);
    const h = s / Math.sin(half), m = [ua[0] + ub[0], ua[1] + ub[1]], lm = Math.hypot(m[0], m[1]);
    const c = [x + (m[0] / lm) * h, y + (m[1] / lm) * h];
    const a0 = Math.atan2(y + ua[1] * t - c[1], x + ua[0] * t - c[0]);
    let da = Math.atan2(y + ub[1] * t - c[1], x + ub[0] * t - c[0]) - a0;
    while (da > Math.PI) da -= TAU;
    while (da < -Math.PI) da += TAU;
    const k = Math.max(1, Math.ceil(Math.abs(da) / (stap * GRAAD)));
    for (let j = 0; j <= k; j++) uit.push([c[0] + s * Math.cos(a0 + (da * j) / k), c[1] + s * Math.sin(a0 + (da * j) / k)]);
  }
  return uit;
}

/** Omtrek uit een straal per hoek. Kan nooit over zichzelf heen lopen. */
export function polair(f, n = 144) {
  return Array.from({ length: n }, (_, i) => {
    const a = (TAU * i) / n, r = f(a);
    return [r * Math.cos(a), r * Math.sin(a)];
  });
}

/** Buitenrand van overlappende cirkels [x, y, r], gezien vanuit 0,0. */
export function cirkelrand(c, n = 180) {
  return polair((a) => Math.max(...c.map(([x, y, r]) => {
    const langs = x * Math.cos(a) + y * Math.sin(a), dwars = x * Math.sin(a) - y * Math.cos(a);
    return Math.abs(dwars) < r ? langs + Math.sqrt(r * r - dwars * dwars) : 0;
  })), n);
}

/** Dikke lijn met ronde uiteinden, voor haken, staarten en stelen. */
export function streep(pad, dik) {
  const links = [], rechts = [], n = pad.length;
  const richting = (i) => {
    const a = pad[Math.max(0, i - 1)], b = pad[Math.min(n - 1, i + 1)];
    return Math.atan2(b[1] - a[1], b[0] - a[0]);
  };
  for (let i = 0; i < n; i++) {
    const h = richting(i), d = (typeof dik === 'function' ? dik(i / (n - 1)) : dik) / 2;
    links.push([pad[i][0] - Math.sin(h) * d, pad[i][1] + Math.cos(h) * d]);
    rechts.push([pad[i][0] + Math.sin(h) * d, pad[i][1] - Math.cos(h) * d]);
  }
  const h = richting(n - 1), d = (typeof dik === 'function' ? dik(1) : dik) / 2;
  const kap = [];
  for (let k = 1; k < 9; k++) kap.push([pad[n - 1][0] + d * Math.cos(h - Math.PI / 2 + (Math.PI * k) / 9), pad[n - 1][1] + d * Math.sin(h - Math.PI / 2 + (Math.PI * k) / 9)]);
  return netjes([...rechts, ...kap, ...links.reverse()]);
}

/** Bolle omhulling. */
export function omhulling(p) {
  const s = p.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const helft = (l) => {
    const h = [];
    for (const q of l) {
      while (h.length > 1) {
        const [a, b] = [h[h.length - 2], h[h.length - 1]];
        if ((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) > 1e-9) break;
        h.pop();
      }
      h.push(q);
    }
    h.pop();
    return h;
  };
  return [...helft(s), ...helft(s.slice().reverse())];
}

/** Bolle omhulling die overal minstens `m` mm groter is. */
export function ruimeOmhulling(p, m) {
  const n = 48, r = m / Math.cos(Math.PI / n), alle = [];
  for (const [x, y] of omhulling(p)) for (let k = 0; k < n; k++) alle.push([x + r * Math.cos((TAU * k) / n), y + r * Math.sin((TAU * k) / n)]);
  return netjes(omhulling(alle), 0.01);
}

/** Afstand tot de rand: boven 0 is binnen, onder 0 is buiten. */
export function diepte(p, x, y) {
  let d2 = Infinity, binnen = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
    const [ax, ay] = p[j], [bx, by] = p[i], ex = bx - ax, ey = by - ay;
    const t = Math.max(0, Math.min(1, ((x - ax) * ex + (y - ay) * ey) / (ex * ex + ey * ey)));
    const dx = x - ax - t * ex, dy = y - ay - t * ey;
    d2 = Math.min(d2, dx * dx + dy * dy);
    if (ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax) binnen = !binnen;
  }
  return binnen ? Math.sqrt(d2) : -Math.sqrt(d2);
}

/** Geeft [i, j] van de eerste twee zijden die elkaar raken of kruisen, anders null. */
export function kruising(p) {
  const n = p.length, o = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const op = (a, b, c) => Math.min(a[0], b[0]) <= c[0] && c[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= c[1] && c[1] <= Math.max(a[1], b[1]);
  for (let i = 0; i < n; i++) for (let j = i + 2; j < n; j++) {
    if (i === 0 && j === n - 1) continue;
    const a = p[i], b = p[i + 1], c = p[j], d = p[(j + 1) % n];
    const s1 = Math.sign(o(a, b, c)), s2 = Math.sign(o(a, b, d)), s3 = Math.sign(o(c, d, a)), s4 = Math.sign(o(c, d, b));
    if (s1 !== s2 && s3 !== s4) return [i, j];
    if ((s1 === 0 && op(a, b, c)) || (s2 === 0 && op(a, b, d)) || (s3 === 0 && op(c, d, a)) || (s4 === 0 && op(c, d, b))) return [i, j];
  }
  return null;
}

/** Raster met dieptes. Hiermee is krimpen exact, ook als een vorm in stukken valt. */
export function raster(p, stap = 0.25) {
  const k = kader(p), x0 = k.x0 - 2 * stap, y0 = k.y0 - 2 * stap;
  const nx = Math.ceil((k.x1 - x0) / stap) + 3, ny = Math.ceil((k.y1 - y0) / stap) + 3;
  const v = new Float64Array(nx * ny);
  let diepst = -Infinity, pool = [0, 0];
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const d = diepte(p, x0 + i * stap, y0 + j * stap);
    v[j * nx + i] = d;
    if (d > diepst) { diepst = d; pool = [x0 + i * stap, y0 + j * stap]; }
  }
  return { v, nx, ny, x0, y0, stap, diepst, pool };
}

/** Losse stukken (in mm2, grootste eerst) die overblijven na krimp t. */
export function stukken(r, t) {
  const gezien = new Uint8Array(r.v.length), uit = [];
  for (let s = 0; s < r.v.length; s++) {
    if (gezien[s] || r.v[s] < t) continue;
    let n = 0;
    const rij = [s];
    gezien[s] = 1;
    while (rij.length) {
      const c = rij.pop();
      n++;
      for (const q of [c - 1, c + 1, c - r.nx, c + r.nx]) if (q >= 0 && q < r.v.length && !gezien[q] && r.v[q] >= t) { gezien[q] = 1; rij.push(q); }
    }
    uit.push(n * r.stap * r.stap);
  }
  return uit.sort((a, b) => b - a);
}

/** Gesloten lijn op krimp t (grootste stuk), nauwkeurig tot ongeveer 0,05 mm. */
export function krimplijn(r, t) {
  const { v, nx, ny, x0, y0, stap } = r, volgende = new Map();
  const kant = (a, b) => {
    const f = (t - v[a]) / (v[b] - v[a]);
    const p = (c) => [x0 + (c % nx) * stap, y0 + Math.floor(c / nx) * stap], [ax, ay] = p(a), [bx, by] = p(b);
    return { k: a < b ? `${a}_${b}` : `${b}_${a}`, p: [ax + (bx - ax) * f, ay + (by - ay) * f] };
  };
  for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const c = [j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i], in_ = c.map((q) => v[q] >= t);
    const uitgang = [], ingang = [];
    for (let e = 0; e < 4; e++) {
      const f = (e + 1) % 4;
      if (in_[e] && !in_[f]) uitgang.push(kant(c[e], c[f]));
      if (!in_[e] && in_[f]) ingang.push(kant(c[e], c[f]));
    }
    // binnen ligt links van de lijn: van waar de rand het binnengebied verlaat naar waar hij binnenkomt
    uitgang.forEach((u, q) => volgende.set(u.k, { p: u.p, naar: ingang[q].k }));
  }
  let beste = null, groot = 0;
  while (volgende.size) {
    const lijn = [];
    let k = volgende.keys().next().value;
    while (volgende.has(k)) { const s = volgende.get(k); volgende.delete(k); lijn.push(s.p); k = s.naar; }
    const a = Math.abs(oppervlak(lijn));
    if (a > groot) { groot = a; beste = lijn; }
  }
  return beste && netjes(beste);
}

export function svgPad(p, f = ([x, y]) => [x, y]) {
  return 'M' + p.map((q) => f(q).map((g) => +g.toFixed(2)).join(' ')).join('L') + 'Z';
}

/** Snijdt alles boven z = 0 weg, zodat een knop vlak tegen de greep zit. */
export function onder(p) {
  const uit = [];
  p.forEach((a, i) => {
    const b = p[(i + 1) % p.length];
    if (a[1] <= 0) uit.push(a);
    if (a[1] <= 0 !== b[1] <= 0) uit.push([a[0] + ((b[0] - a[0]) * a[1]) / (a[1] - b[1]), 0]);
  });
  // punten midden op de snijlijn zijn overbodig en zouden elkaar kunnen raken
  const op0 = uit.filter((q) => q[1] > -1e-6).map((q) => q[0]), x0 = Math.min(...op0), x1 = Math.max(...op0);
  return netjes(uit.filter((q) => q[1] <= -1e-6 || q[0] === x0 || q[0] === x1), 0.01);
}
