// Keurt alleen het STL-bestand zelf. Gebruikt geen enkele tussenuitkomst van ontwerp.js.
import { leesSTL } from './stl.js';

export const GRENS = { wand: 0.8, overhang: 50, meet: 0.001, laagUitloop: 0.2, punt: 4.5, puntEigen: 3.4, uitsteek: 0.8, steun: 8, veer: 0.8 }; // punt: zo'n cirkel (mm) past overal in de kop; eigen: bij een zelfgekozen maat. steun (mm2) en veer (mm): alleen met gelijkDicht

// ---------- meetgereedschap ----------
const plat = (p) => { let a = 0; for (let i = 0; i < p.length; i++) { const q = p[(i + 1) % p.length]; a += p[i][0] * q[1] - q[0] * p[i][1]; } return a / 2; };

/** Doorsnede van een deel op hoogte z: gesloten lussen, grootste eerst. */
export function doorsnede(deel, z) {
  const { p, t } = deel, buur = new Map(), xy = new Map();
  const snij = (a, b) => {
    const s = a < b ? a * p.length + b : b * p.length + a;
    if (!xy.has(s)) {
      const [u, v] = a < b ? [p[a], p[b]] : [p[b], p[a]], f = (z - u[2]) / (v[2] - u[2]);
      xy.set(s, [u[0] + (v[0] - u[0]) * f, u[1] + (v[1] - u[1]) * f]);
    }
    return s;
  };
  for (const [a, b, c] of t) {
    const A = p[a][2] > z, B = p[b][2] > z, C = p[c][2] > z;
    if (A === B && B === C) continue;
    const s = [];
    if (A !== B) s.push(snij(a, b));
    if (B !== C) s.push(snij(b, c));
    if (C !== A) s.push(snij(c, a));
    const q0 = buur.get(s[0]), q1 = buur.get(s[1]);
    q0 ? q0.push(s[1]) : buur.set(s[0], [s[1]]);
    q1 ? q1.push(s[0]) : buur.set(s[1], [s[0]]);
  }
  const lussen = [], gehad = new Set();
  for (const begin of buur.keys()) {
    if (gehad.has(begin)) continue;
    const l = [];
    let nu = begin;
    while (nu !== undefined && !gehad.has(nu)) {
      gehad.add(nu); l.push(xy.get(nu));
      if (buur.get(nu).length !== 2) return { lussen: [], open: true };
      nu = buur.get(nu).find((q) => !gehad.has(q));
    }
    const dun = l.filter((q, i) => { const r = l[(i + 1) % l.length]; return Math.hypot(q[0] - r[0], q[1] - r[1]) > 1e-7; });
    // punten midden op een rechte lijn weglaten (afwijking onder 0,00001 mm)
    const uit = [];
    dun.forEach((q, i) => {
      const o = uit[uit.length - 1] ?? dun[dun.length - 1], r = i + 1 < dun.length ? dun[i + 1] : uit[0], vx = r[0] - o[0], vy = r[1] - o[1];
      const langs = (q[0] - o[0]) * vx + (q[1] - o[1]) * vy, l2 = vx * vx + vy * vy;
      if (langs > 0 && langs < l2 && Math.abs((q[0] - o[0]) * vy - (q[1] - o[1]) * vx) < 1e-5 * Math.sqrt(l2)) return;
      uit.push(q);
    });
    if (plat(uit) < 0) uit.reverse();
    lussen.push(uit);
  }
  lussen.sort((a, b) => plat(b) - plat(a));
  return { lussen, open: false };
}

const VAK = 1; // lijntjes liggen in vakken van 1 mm hoog, dan hoeft niet elk punt langs elke lijn
function vakken(l) {
  const y0 = Math.min(...l.map((p) => p[1])), y1 = Math.max(...l.map((p) => p[1])), v = Array.from({ length: Math.floor((y1 - y0) / VAK) + 1 }, () => []);
  l.forEach((b, i) => {
    const a = l[(i + l.length - 1) % l.length];
    for (let k = Math.floor((Math.min(a[1], b[1]) - y0) / VAK); k <= Math.floor((Math.max(a[1], b[1]) - y0) / VAK); k++) v[k].push(a[0], a[1], b[0], b[1]);
  });
  return { y0, v: v.map((x) => Float64Array.from(x)) };
}
/** Afstand van een punt tot een lus: positief binnen, negatief buiten. */
function diepte(l, x, y) {
  const { y0, v } = l.vakken ?? (l.vakken = vakken(l)), thuis = Math.floor((y - y0) / VAK);
  let m = Infinity, in_ = false;
  const kijk = (c, kant) => {
    for (let i = 0; i < c.length; i += 4) {
      const ax = c[i], ay = c[i + 1], vx = c[i + 2] - ax, vy = c[i + 3] - ay, px = x - ax, py = y - ay;
      let t = (px * vx + py * vy) / (vx * vx + vy * vy);
      t = t < 0 ? 0 : t > 1 ? 1 : t;
      const dx = px - t * vx, dy = py - t * vy, d = dx * dx + dy * dy;
      if (d < m) m = d;
      if (kant && c[i + 3] > y !== ay > y && x < (vx * py) / vy + ax) in_ = !in_;
    }
  };
  if (v[thuis]) kijk(v[thuis], true);
  const ver = Math.max(Math.abs(thuis), Math.abs(v.length - thuis));
  for (let k = 1; k <= ver; k++) {
    const op = y0 + (thuis + k) * VAK - y, neer = y - (y0 + (thuis - k + 1) * VAK);
    if (Math.min(op, neer) ** 2 > m) break;
    if (v[thuis + k]) kijk(v[thuis + k], false);
    if (v[thuis - k]) kijk(v[thuis - k], false);
  }
  m = Math.sqrt(m);
  return in_ ? m : -m;
}
const binnen = (l, x, y) => diepte(l, x, y) > 0;
const totLus = (l, x, y) => Math.abs(diepte(l, x, y));
/** Ruimte tussen een holte en wat erin zit. Negatief = steekt zo diep in de wand. */
export function ruimte(holte, inhoud) {
  let m = Infinity;
  for (const [x, y] of inhoud) m = Math.min(m, diepte(holte, x, y));
  for (const [x, y] of holte) m = Math.min(m, -diepte(inhoud, x, y));
  return m;
}

// kleinste afstand tussen twee driehoeken in de ruimte, 0 als ze elkaar doorsnijden
const min = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const kruis = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const klem01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
function lijnLijn(p, q, r, s) {
  const u = min(q, p), v = min(s, r), w = min(p, r), a = dot(u, u), e = dot(v, v), f = dot(v, w), c = dot(u, w), b = dot(u, v), n = a * e - b * b;
  let x = n > 1e-12 * a * e ? klem01((b * f - c * e) / n) : 0, y = (b * x + f) / e;
  if (y < 0) { y = 0; x = klem01(-c / a); } else if (y > 1) { y = 1; x = klem01((b - c) / a); }
  return Math.hypot(w[0] + u[0] * x - v[0] * y, w[1] + u[1] * x - v[1] * y, w[2] + u[2] * x - v[2] * y);
}
function boven(p, a, b, c, n) { // ligt de voet van p binnen de driehoek?
  return dot(kruis(min(b, a), min(p, a)), n) >= 0 && dot(kruis(min(c, b), min(p, b)), n) >= 0 && dot(kruis(min(a, c), min(p, c)), n) >= 0;
}
function driehoekAfstand(A, B) {
  let m = Infinity;
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) m = Math.min(m, lijnLijn(A[i], A[(i + 1) % 3], B[j], B[(j + 1) % 3]));
  for (const [P, Q] of [[A, B], [B, A]]) {
    const n = kruis(min(Q[1], Q[0]), min(Q[2], Q[0])), l = Math.hypot(...n);
    if (l < 1e-12) continue;
    const h = P.map((p) => dot(min(p, Q[0]), n) / l);
    P.forEach((p, i) => { if (Math.abs(h[i]) < m && boven(p, ...Q, n)) m = Math.abs(h[i]); });
    for (let i = 0; i < 3; i++) {
      const j = (i + 1) % 3;
      if (h[i] * h[j] < 0) {
        const f = h[i] / (h[i] - h[j]), d = min(P[j], P[i]), x = [P[i][0] + d[0] * f, P[i][1] + d[1] * f, P[i][2] + d[2] * f];
        if (boven(x, ...Q, n)) return 0;
      }
    }
  }
  return m;
}
/** Ligt er van bovenaf gezien al een strook van minstens m tussen twee driehoeken? Dan zijn ze in de ruimte ook zo ver uit elkaar. */
function strookTussen(P, Q, m) {
  for (const [A, B] of [[P, Q], [Q, P]]) for (let i = 0; i < 3; i++) {
    const p = A[i], q = A[(i + 1) % 3], r = A[(i + 2) % 3];
    let nx = q[1] - p[1], ny = p[0] - q[0];
    const l = Math.hypot(nx, ny);
    if (l < 1e-6) continue;
    nx /= l; ny /= l;
    const c = (r[0] - p[0]) * nx + (r[1] - p[1]) * ny, lo = Math.min(0, c), hi = Math.max(0, c);
    let a = Infinity, b = -Infinity;
    for (const x of B) { const d = (x[0] - p[0]) * nx + (x[1] - p[1]) * ny; if (d < a) a = d; if (d > b) b = d; }
    if (a - hi >= m || lo - b >= m) return true;
  }
  return false;
}
const ZOEK = 1.5; // verder dan dit hoeven we niet te meten
/** Kleinste afstand in de ruimte tussen twee delen (hooguit ZOEK), 0 als ze elkaar doorsnijden. */
export function afstand3D(a, b) {
  const hoeken = (d) => d.t.map((t) => t.map((i) => d.p[i]));
  const doos = (d) => { const u = new Float64Array(d.length * 6); d.forEach((q, i) => { for (let c = 0; c < 3; c++) { u[i * 6 + c] = Math.min(q[0][c], q[1][c], q[2][c]); u[i * 6 + 3 + c] = Math.max(q[0][c], q[1][c], q[2][c]); } }); return u; };
  const A = hoeken(a), B = hoeken(b), da = doos(A), db = doos(B), V = 2;
  const vak = new Map(), sleutel = (x, y) => x * 100003 + y;
  for (let j = 0; j < B.length; j++) for (let x = Math.floor(db[j * 6] / V); x <= Math.floor(db[j * 6 + 3] / V); x++) for (let y = Math.floor(db[j * 6 + 1] / V); y <= Math.floor(db[j * 6 + 4] / V); y++) {
    const s = sleutel(x, y); vak.has(s) ? vak.get(s).push(j) : vak.set(s, [j]);
  }
  const gezien = new Int32Array(B.length).fill(-1);
  let m = ZOEK;
  for (let i = 0; i < A.length; i++) {
    const p = i * 6;
    for (let x = Math.floor((da[p] - m) / V); x <= Math.floor((da[p + 3] + m) / V); x++) for (let y = Math.floor((da[p + 1] - m) / V); y <= Math.floor((da[p + 4] + m) / V); y++) {
      const lijst = vak.get(sleutel(x, y));
      if (!lijst) continue;
      for (const j of lijst) {
        if (gezien[j] === i) continue;
        gezien[j] = i;
        const q = j * 6;
        let ver = 0;
        for (let c = 0; c < 3; c++) { const g = Math.max(0, da[p + c] - db[q + 3 + c], db[q + c] - da[p + 3 + c]); ver += g * g; }
        if (ver >= m * m || strookTussen(A[i], B[j], m - 1e-4)) continue; // meetfout hooguit 0,0001 mm
        m = Math.min(m, driehoekAfstand(A[i], B[j]));
        if (m === 0) return 0;
      }
    }
  }
  return m;
}

/** Loopt het oppervlak van een deel ergens door zichzelf heen? Geeft het aantal echte doorsnijdingen, stopt bij 20. */
export function doorZichzelf(deel) {
  const T = deel.t.map((t) => t.map((i) => deel.p[i])), V = 1.5, vak = new Map();
  const doos = T.map((q) => [0, 1, 2].flatMap((c) => [Math.min(q[0][c], q[1][c], q[2][c]), Math.max(q[0][c], q[1][c], q[2][c])]));
  const vlak = T.map((q) => { const n = kruis(min(q[1], q[0]), min(q[2], q[0])), l = Math.hypot(...n); return n.map((x) => x / l); });
  const door = (P, i, j) => { // prikt een ribbe van P[i] echt door het midden van driehoek j?
    const A = P[i], Q = P[j], n = vlak[j], h = A.map((p) => dot(min(p, Q[0]), n));
    return [0, 1, 2].some((k) => {
      const a = h[k], b = h[(k + 1) % 3];
      if (!(a * b < 0) || Math.min(Math.abs(a), Math.abs(b)) < 1e-4) return false;
      const f = a / (a - b), d = min(A[(k + 1) % 3], A[k]), x = [0, 1, 2].map((c) => A[k][c] + d[c] * f);
      return [0, 1, 2].every((e) => { const u = min(Q[(e + 1) % 3], Q[e]); return dot(kruis(u, min(x, Q[e])), n) / Math.hypot(...u) > 1e-4; });
    });
  };
  let aantal = 0;
  const gezien = new Int32Array(T.length).fill(-1);
  for (let i = 0; i < T.length && aantal < 20; i++) {
    const b = doos[i];
    for (let x = Math.floor(b[0] / V); x <= Math.floor(b[1] / V); x++) for (let y = Math.floor(b[2] / V); y <= Math.floor(b[3] / V); y++) {
      const s = x * 100003 + y, l = vak.get(s);
      if (!l) { vak.set(s, [i]); continue; }
      for (const j of l) {
        if (gezien[j] === i) continue;
        gezien[j] = i;
        const c = doos[j];
        if (b[0] > c[1] || c[0] > b[1] || b[2] > c[3] || c[2] > b[3] || b[4] > c[5] || c[4] > b[5]) continue;
        if (door(T, i, j) || door(T, j, i)) aantal++;
      }
      l.push(i);
    }
  }
  return aantal;
}

/** Middellijn van de grootste cirkel die in een lus past. */
export function grootsteCirkel(l) {
  const X = l.map((p) => p[0]), Y = l.map((p) => p[1]), x0 = Math.min(...X), y0 = Math.min(...Y), N = 40;
  let sx = (Math.max(...X) - x0) / N, sy = (Math.max(...Y) - y0) / N, b = [-Infinity, 0, 0];
  const kijk = (x, y) => { const d = diepte(l, x, y); if (d > b[0]) b = [d, x, y]; };
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) kijk(x0 + (i + 0.5) * sx, y0 + (j + 0.5) * sy);
  for (let k = 0; k < 8; k++, sx /= 2, sy /= 2) { const [, x, y] = b; for (const i of [-1, 0, 1]) for (const j of [-1, 0, 1]) kijk(x + (i * sx) / 2, y + (j * sy) / 2); }
  return 2 * b[0];
}
/** Scherpste uitsteeksel van een lus: hoe ver steekt een hoek voorbij de dichtste cirkel van 1,5 mm die er nog in past. 60 graden geeft 0,75 mm. */
export function uitsteeksel(l) {
  let ver = 0;
  l.forEach((b, i) => {
    const a = l.at(i - 1), c = l[(i + 1) % l.length], u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - b[0], c[1] - b[1]];
    if (Math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]) < 0.3) return;
    for (let r = 0.75; ; r += 0.02) {
      let past = r > 6;
      for (let k = 0; k < 90 && !past; k++) past = diepte(l, b[0] + r * Math.cos((k * Math.PI) / 45), b[1] + r * Math.sin((k * Math.PI) / 45)) >= 0.745;
      if (past) { ver = Math.max(ver, r - 0.75); return; }
    }
  });
  return ver;
}
/** Alle toppen van een deel: vlakjes waar niets naast hoger ligt. Per top de hoogte en de kleinste kant van bovenaf gezien. */
export function toppen(deel) {
  const { p, t } = deel, buur = p.map(() => new Set()), gehad = new Uint8Array(p.length), uit = [];
  for (const q of t) for (const a of q) for (const b of q) if (a !== b) buur[a].add(b);
  p.forEach((_, i) => {
    if (gehad[i]) return;
    const z = p[i][2], vlak = [i]; let top = true; gehad[i] = 1;
    for (let k = 0; k < vlak.length; k++) for (const b of buur[vlak[k]]) { if (p[b][2] > z) top = false; else if (p[b][2] === z && !gehad[b]) { gehad[b] = 1; vlak.push(b); } }
    if (top) uit.push({ z, smal: Math.min(...[0, 1].map((c) => { const q = vlak.map((k) => p[k][c]); return Math.max(...q) - Math.min(...q); })) });
  });
  return uit;
}

const zBereik = (d) => { let a = Infinity, b = -Infinity; for (const p of d.p) { if (p[2] < a) a = p[2]; if (p[2] > b) b = p[2]; } return [a, b]; };
const geheugen = (f) => { const m = new Map(); return (d, z) => { const k = z.toFixed(6); if (!m.has(d)) m.set(d, new Map()); const q = m.get(d); if (!q.has(k)) q.set(k, f(d, z)); return q.get(k); }; };

/** Delen op volgorde: greep eerst, kern laatst, dop apart. */
export function sorteer(bytes) {
  const alle = leesSTL(bytes), hoogte = Math.max(...alle.map((d) => zBereik(d)[1]));
  const schalen = alle.filter((d) => zBereik(d)[1] > hoogte / 2), rest = alle.filter((d) => !schalen.includes(d));
  const maat = new Map(schalen.map((d) => [d, plat(doorsnede(d, 4.137).lussen[0] ?? [])]));
  return { schalen: schalen.sort((a, b) => maat.get(b) - maat.get(a)), rest, alle };
}

/** Schuift deel b omhoog in deel a en meet waar het vastloopt en of het daarna nog kan ontsnappen. */
export function uitschuiven(a, b, snee = geheugen(doorsnede)) {
  const [, L] = zBereik(a), [, Lb] = zBereik(b), rand = 0.37;
  const holte = (z) => snee(a, z).lussen[1], buiten = (z) => snee(b, z).lussen[0];
  const gat = (h, z) => (z - h < Lb ? ruimte(holte(z), buiten(z - h)) : Infinity); // boven het binnendeel zit niets
  const minste = (h) => Math.min(gat(h, Math.min(L, h + Lb) - 0.05), gat(h, h + rand), gat(h, (h + rand + Math.min(L, h + Lb)) / 2));
  let vrij = 0, vast = null;
  const einde = L - rand - 0.1;
  for (let h = 0; h <= einde; h += 5) { if (minste(h) <= 0) { vast = h; break; } vrij = h; }
  if (vast === null) return { slag: null, overlap: 0, valt: true };
  for (let k = 0; k < 14; k++) { const h = (vrij + vast) / 2; if (minste(h) <= 0) vast = h; else vrij = h; }
  const slag = (vrij + vast) / 2;
  // vanaf daar tot helemaal eruit moet hij op elke stand in de weg zitten
  let valt = false, bijna = Infinity;
  for (let h = slag + 0.5; h <= einde; h += 2) { const g = minste(h); bijna = Math.min(bijna, -g); if (g >= 0) valt = true; }
  const laatste = minste(einde);
  if (laatste >= 0) valt = true;
  // raakt hij over de hele overlap, en rondom?
  let grootste = 0, rondom = 1;
  for (let k = 0; k <= 6; k++) {
    const z = slag + rand + ((L - 0.05 - slag - rand) * k) / 6;
    grootste = Math.max(grootste, gat(slag, z));
    const H = holte(z), B = buiten(z - slag);
    let raak = 0, som = 0;
    B.forEach((p, i) => { const q = B[(i + 1) % B.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); som += l; if (totLus(H, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2) < 0.01) raak += l; });
    rondom = Math.min(rondom, raak / som);
  }
  return { slag, overlap: L - slag, valt, gelijkmatig: grootste, rondom, haak: -laatste };
}

/** Alle toetsen op één bestand. nodig: {schalen, speling, overlap, dop, wand, bed, maxHoogte} */
export function toets(bytes, nodig) {
  const fouten = [], meet = {}, snee = geheugen(doorsnede);
  const eis = (ok, t) => { if (!ok) fouten.push(t); };
  const { schalen, rest, alle } = sorteer(bytes);

  // 1. elk deel dicht, juiste aantal
  eis(schalen.length === nodig.schalen && rest.length === (nodig.dop ? 1 : 0), `aantal delen: ${schalen.length} + ${rest.length}`);
  alle.forEach((d, n) => {
    const r = new Map();
    let vol = 0, fout = 0;
    for (const t of d.t) {
      const [a, b, c] = t.map((i) => d.p[i]);
      vol += dot(a, kruis(b, c)) / 6;
      if (new Set(t).size < 3 || Math.hypot(...kruis(min(b, a), min(c, a))) < 1e-9) fout++;
      for (let k = 0; k < 3; k++) { const s = `${t[k]},${t[(k + 1) % 3]}`; r.set(s, (r.get(s) ?? 0) + 1); }
    }
    for (const [s, x] of r) { const [a, b] = s.split(','); if (x !== 1 || r.get(`${b},${a}`) !== 1) fout++; }
    eis(fout === 0 && vol > 0, `deel ${n + 1} niet dicht: ${fout} foute randen of platte driehoeken, inhoud ${vol.toFixed(1)}`);
    meet.inhoud = (meet.inhoud ?? 0) + vol;
  });
  // geen enkel deel loopt door zichzelf heen (naam op een holle hoek, lip door de wand)
  if (!fouten.length) alle.forEach((d, n) => { const x = doorZichzelf(d); eis(x === 0, `deel ${n + 1} loopt door zichzelf heen: ${x} plekken`); });
  // alles staat op het bed
  eis(alle.every((d) => Math.abs(zBereik(d)[0]) < 1e-6), 'een deel zweeft boven het bed');
  // geen enkel deel heeft een smalle top (stekel)
  const punt = nodig.maat === undefined || nodig.maat === 'auto' ? GRENS.punt : GRENS.puntEigen;
  meet.top = Math.min(...schalen.flatMap((d) => toppen(d).map((q) => q.smal)));
  eis(meet.top >= punt, `punt te spits: ${meet.top.toFixed(1)} mm, minstens ${punt}`);
  if (fouten.length) return { ok: false, fouten, meet };

  // alle delen even hoog; met gelijkDicht mag alleen het buitenste hoger zijn, zoveel als de rest dicht op de dop rust
  const H = schalen.map((d) => zBereik(d)[1]), L = H[0];
  meet.hoogte = L;
  const rust = rest[0] ? zBereik(rest[0])[1] - 3 : 0; // de voet van de dop is 3 mm
  eis(H.slice(1).every((h) => Math.abs(h - H[1]) < 1e-3), 'de binnenste delen zijn niet even hoog');
  if (!nodig.gelijkDicht) eis(Math.abs(L - H[1]) < 1e-3, `buitenste deel is ${(L - H[1]).toFixed(2)} mm hoger`);
  const grenzen = new Set();
  schalen.forEach((d) => d.p.forEach((p) => grenzen.add(p[2])));
  const hoeken = [...grenzen].sort((a, b) => a - b);
  // hoogtes: vlak naast elke knik (hooguit 40 verspreid) plus een vaste reeks
  const keus = hoeken.length > 20 ? hoeken.filter((_, i) => i < 4 || i > hoeken.length - 4 || i % Math.ceil(hoeken.length / 20) === 0) : hoeken;
  const zs = [...new Set([...keus.flatMap((z) => [z - 0.0007, z + 0.0007]), ...Array.from({ length: 12 }, (_, k) => ((k + 0.513) * L) / 12)])].filter((z) => z > 0 && z < L);

  // doorsneden kloppen: een holle schaal heeft 2 randen, de kern 1
  const zsVan = H.map((h) => zs.filter((z) => z < h));
  schalen.forEach((d, k) => zsVan[k].forEach((z) => { const s = snee(d, z); eis(!s.open && s.lussen.length === (k === schalen.length - 1 ? 1 : 2), `deel ${k + 1} heeft op ${z.toFixed(2)} mm ${s.lussen.length} randen`); }));
  if (fouten.length) return { ok: false, fouten: fouten.slice(0, 5), meet };

  // 2 en 3. los in geprinte stand, met overal minstens de ingestelde speling (in de ruimte gemeten)
  meet.speling = Infinity; meet.eersteLaag = Infinity;
  for (let k = 0; k + 1 < schalen.length; k++) {
    const d = afstand3D(schalen[k], schalen[k + 1]);
    const inElkaar = Math.min(...zsVan[k + 1].map((z) => ruimte(snee(schalen[k], z).lussen[1], snee(schalen[k + 1], z).lussen[0])));
    meet.speling = Math.min(meet.speling, d, inElkaar);
    meet.eersteLaag = Math.min(meet.eersteLaag, ruimte(snee(schalen[k], 0.0007).lussen[1], snee(schalen[k + 1], 0.0007).lussen[0]) - 2 * GRENS.laagUitloop);
  }
  eis(meet.speling > 0, 'delen raken elkaar in geprinte stand');
  eis(meet.speling >= nodig.speling - GRENS.meet, `speling ${meet.speling.toFixed(4)} mm, gevraagd ${nodig.speling}`);
  if (rest[0]) { meet.dopLos = afstand3D(schalen[0], rest[0]); eis(meet.dopLos > 1, `dop ligt ${meet.dopLos.toFixed(2)} mm van de greep`); }

  // 4 en 5. uitschuiven, klemmen, niet eruit kunnen
  const s = schalen.slice(0, -1).map((d, k) => uitschuiven(d, schalen[k + 1], snee));
  eis(!s.some((x) => x.valt), 'een deel kan aan de bovenkant uit het vorige');
  meet.overlap = Math.min(...s.map((x) => x.overlap));
  eis(meet.overlap >= nodig.overlap - 0.05, `klemt over ${meet.overlap.toFixed(1)} mm, gevraagd ${nodig.overlap}`);
  meet.gelijkmatig = Math.max(...s.map((x) => x.gelijkmatig ?? Infinity));
  eis(meet.gelijkmatig < 0.01, `klemvlak ligt niet overal aan: ${meet.gelijkmatig.toFixed(3)} mm`);
  meet.rondom = Math.min(...s.map((x) => x.rondom ?? 0));
  meet.haak = Math.min(...s.map((x) => x.haak ?? 0));
  meet.lengte = H.at(-1) + s.reduce((a, x) => a + (x.slag ?? 0), 0);

  // 6. wanddikte: holle delen buitenrand tot holte; volle delen moeten na 0,4 mm afpellen één geheel blijven
  meet.wand = Infinity;
  schalen.slice(0, -1).forEach((d, k) => zsVan[k].forEach((z) => { const [b, h] = snee(d, z).lussen; meet.wand = Math.min(meet.wand, ruimte(b, h)); }));
  eis(meet.wand >= GRENS.wand - GRENS.meet, `wand ${meet.wand.toFixed(3)} mm`);
  const kern = schalen[schalen.length - 1], Lk = H.at(-1);
  for (const z of [0.0007, Lk / 2, Lk - 0.0007]) {
    const st = eilanden(snee(kern, z).lussen[0], GRENS.wand / 2);
    eis(st === 1, `kern heeft op ${z.toFixed(1)} mm ${st} stukken dikker dan 0,8 mm`);
  }

  // 6b. nergens een scherpe punt: in de kop past overal een ruime cirkel
  meet.punt = Infinity;
  for (let z = Lk - 0.0007; z > Math.max(0, Lk - 45); z -= z > Lk - 13 ? 0.5 : 4) meet.punt = Math.min(meet.punt, grootsteCirkel(snee(kern, z).lussen[0]));
  eis(meet.punt >= punt, `punt te spits: ${meet.punt.toFixed(1)} mm, minstens ${punt}`);

  meet.uitsteek = uitsteeksel(snee(kern, Lk - 0.0007).lussen[0]);
  eis(meet.uitsteek <= GRENS.uitsteek, `punt te spits: een hoek van de top steekt ${meet.uitsteek.toFixed(1)} mm uit, hooguit ${GRENS.uitsteek}`);

  // 7. overhang, 0 = rechtop, 90 = plat plafond; vlakken op het bed tellen niet mee
  meet.overhang = 0;
  for (const d of alle) for (const t of d.t) {
    const [a, b, c] = t.map((i) => d.p[i]);
    if (a[2] < 1e-6 && b[2] < 1e-6 && c[2] < 1e-6) continue;
    const n = kruis(min(b, a), min(c, a)), h = (Math.asin(Math.max(-1, Math.min(1, -n[2] / Math.hypot(...n)))) * 180) / Math.PI;
    if (h > meet.overhang) meet.overhang = h;
  }
  eis(meet.overhang <= GRENS.overhang, `overhang ${meet.overhang.toFixed(1)} graden`);

  // 8. past op de printer
  const om = [0, 1].map((c) => { let a = Infinity, b = -Infinity; for (const d of alle) for (const p of d.p) { a = Math.min(a, p[c]); b = Math.max(b, p[c]); } return b - a; });
  meet.bed = om;
  eis(om.every((x) => x <= nodig.bed) && L <= nodig.maxHoogte + 0.001, `past niet: ${om.map((x) => x.toFixed(0)).join(' x ')} x ${L.toFixed(0)}`);

  // 9. dop past in de greep, zonder te raken
  if (rest[0]) meet.dop = dopRuimte(schalen[0], rest[0], nodig.gelijkDicht);
  if (rest[0]) eis(meet.dop > 0.05 && meet.dop < 0.3, `dop heeft ${meet.dop.toFixed(3)} mm ruimte in de greep`);
  if (rest[0]) {
    const k = dopKlik(schalen[0], rest[0], nodig.gelijkDicht);
    Object.assign(meet, { klik: k.houdt, klikRust: k.rust, lippen: k.lippen });
    eis(k.lippen >= 3 && k.rust > -0.12, `dop zit klem voor hij klikt: ${k.rust.toFixed(2)} mm, ${k.lippen} lippen`);
    eis(k.houdt >= 0.1, `dop houdt niet: neus grijpt ${k.houdt.toFixed(2)} mm`);
  }
  // 10. dicht: elk binnendeel staat echt op de lippen of het blokje, en steekt dan boven niet uit
  if (nodig.gelijkDicht) {
    eis(!!rest[0], 'gelijk dicht zonder dop');
    if (rest[0]) {
      const g = dichtOpDop(schalen, rest[0]);
      Object.assign(meet, { steun: g.steun, veer: g.veer, verzonken: L - H[1] - rust });
      eis(g.steun >= GRENS.steun, `een deel staat dicht maar op ${g.steun.toFixed(1)} mm2 van de dop, minstens ${GRENS.steun}`);
      eis(g.veer >= GRENS.veer, `lippen hebben ${g.veer.toFixed(2)} mm om te veren, minstens ${GRENS.veer}`);
      eis(meet.verzonken >= 0 && meet.verzonken <= 0.3, `dicht liggen de delen ${meet.verzonken.toFixed(2)} mm onder de rand, gevraagd 0 tot 0,3`);
      eis(Math.min(...schalen.slice(0, -1).map((d, k) => dichtRuimte(d, schalen[k + 1], k ? 0 : rust, snee))) > 0.05, 'delen klemmen al in dichte stand');
    }
  }
  return { ok: fouten.length === 0, fouten, meet, schuif: s };
}

function eilanden(l, d) {
  const x0 = Math.min(...l.map((p) => p[0])), x1 = Math.max(...l.map((p) => p[0])), y0 = Math.min(...l.map((p) => p[1])), y1 = Math.max(...l.map((p) => p[1]));
  const st = Math.max(0.15, Math.max(x1 - x0, y1 - y0) / 400), nx = Math.ceil((x1 - x0) / st), ny = Math.ceil((y1 - y0) / st), g = new Uint8Array(nx * ny);
  for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const x = x0 + (i + 0.5) * st, y = y0 + (j + 0.5) * st; g[i + j * nx] = binnen(l, x, y) && totLus(l, x, y) >= d ? 1 : 0; }
  let n = 0;
  for (let k = 0; k < g.length; k++) {
    if (!g[k]) continue;
    let groot = 0; const st2 = [k]; g[k] = 0;
    while (st2.length) { const q = st2.pop(); groot++; const x = q % nx; for (const [r, ok] of [[q - 1, x > 0], [q + 1, x < nx - 1], [q - nx, q >= nx], [q + nx, q < g.length - nx]]) if (ok && g[r]) { g[r] = 0; st2.push(r); } }
    if (groot * st * st > 0.3) n++;
  }
  return n;
}

/** De lussen van de dop zonder het blokje in het midden (alleen met gelijkDicht: dat is altijd de grootste). */
const lipLussen = (dop, z, blok) => doorsnede(dop, z).lussen.slice(blok ? 1 : 0);
/** Kleinste oppervlak waarmee een binnendeel dicht op de dop staat, en de ruimte achter de lippen. */
function dichtOpDop(schalen, dop) {
  const [, hoog] = zBereik(dop), mid = (l) => [0, 1].map((c) => { const q = l.map((p) => p[c]); return (Math.min(...q) + Math.max(...q)) / 2; });
  const a = mid(doorsnede(dop, 1.5).lussen[0]), b = mid(doorsnede(schalen[0], 1.5).lussen[0]), zet = (l) => l.map(([x, y]) => [x + b[0] - a[0], y + b[1] - a[1]]);
  const top = doorsnede(dop, hoog - 0.01).lussen.map(zet), st = 0.2;
  const steun = schalen.slice(1).map((d) => {
    const [r, h] = doorsnede(d, 0.01).lussen; let n = 0;
    for (const l of top) { const X = l.map((p) => p[0]), Y = l.map((p) => p[1]); for (let x = Math.min(...X) + st / 2; x < Math.max(...X); x += st) for (let y = Math.min(...Y) + st / 2; y < Math.max(...Y); y += st) if (binnen(l, x, y) && binnen(r, x, y) && !(h && binnen(h, x, y))) n++; }
    return n * st * st;
  });
  let veer = Infinity;
  for (let z = 3.1; z < hoog; z += 0.7) { const [blok, ...lippen] = doorsnede(dop, z).lussen; for (const l of lippen) { for (const [x, y] of l) veer = Math.min(veer, -diepte(blok, x, y)); for (const [x, y] of blok) veer = Math.min(veer, -diepte(l, x, y)); } }
  return { steun: Math.min(...steun), veer };
}
/** Ruimte tussen twee delen als het binnenste h mm hoger staat. */
function dichtRuimte(a, b, h, snee) {
  const top = Math.min(zBereik(a)[1], zBereik(b)[1] + h); let m = Infinity;
  for (let k = 0; k < 30; k++) { const z = h + 0.01 + ((top - h - 0.02) * k) / 29; m = Math.min(m, ruimte(snee(a, z).lussen[1], snee(b, z - h).lussen[0])); }
  return m;
}

/** Legt de dop in gedachten onder de greep (zelfde vorm, alleen verschoven) en meet de ruimte rond de pen. */
function dopRuimte(greep, dop, blok) {
  const voet = doorsnede(greep, 1.0137).lussen[1], pen = lipLussen(dop, 3 + 1.0137, blok)[0];
  const vlak = doorsnede(dop, 1.5).lussen[0], buiten = doorsnede(greep, 1.0137).lussen[0];
  const mid = (l) => [0, 1].map((c) => { const q = l.map((p) => p[c]); return (Math.min(...q) + Math.max(...q)) / 2; });
  const a = mid(vlak), b = mid(buiten), dx = b[0] - a[0], dy = b[1] - a[1];
  return ruimte(voet, pen.map(([x, y]) => [x + dx, y + dy]));
}

/** Dop op zijn plek: hoeveel ruimte houden de lippen (rust), en hoe ver grijpt de neus achter de rand als je hem lostrekt? */
function dopKlik(greep, dop, blok) {
  const [, hoog] = zBereik(dop), mid = (l) => [0, 1].map((c) => { const q = l.map((p) => p[c]); return (Math.min(...q) + Math.max(...q)) / 2; });
  const a = mid(doorsnede(dop, 1.5).lussen[0]), b = mid(doorsnede(greep, 1.5).lussen[0]), dx = b[0] - a[0], dy = b[1] - a[1];
  const lippen = lipLussen(dop, 4.0137, blok).length, holte = geheugen((d, z) => doorsnede(d, z).lussen[1]);
  const zs = Array.from({ length: 60 }, (_, k) => 3.05 + ((hoog - 3.1) * k) / 59), pen = zs.map((z) => lipLussen(dop, z, blok).map((l) => l.map(([x, y]) => [x + dx, y + dy])));
  const los = (neer) => Array.from({ length: lippen }, (_, n) => Math.min(...zs.map((z, k) => (z - 3 - neer > 0.01 && pen[k][n] ? ruimte(holte(greep, z - 3 - neer), pen[k][n]) : Infinity))));
  let houdt = Infinity;
  const grepen = Array.from({ length: 8 }, (_, k) => los(0.5 * (k + 1))); // tot 4 mm lostrekken
  for (let n = 0; n < lippen; n++) houdt = Math.min(houdt, -Math.min(...grepen.map((g) => g[n])));
  return { lippen, rust: Math.min(...los(0)), houdt };
}
