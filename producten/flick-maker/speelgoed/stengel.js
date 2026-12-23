// De binnenste buis krijgt bovenop een ronde pen in plaats van een stompe kop. De bloem of ster schuift daar overheen.
// Zo is er geen los pennetje nodig, en hoef je op die plek maar een keer te lijmen.
import { hyp } from '../greep/basis.js';

const HOEKEN = 48, AF = 0.5; // punten rond de pen, en zoveel mm afgeschuind bovenaan

/** Straal van de grootste cirkel om de as die op hoogte z overal binnen de buis blijft. */
export function binnenstraal(deel, as, z) {
  const { rand } = knip(deel.driehoeken, z);
  let r = Infinity;
  rand.forEach(([a, b]) => {
    const vx = b[0] - a[0], vy = b[1] - a[1], ux = as[0] - a[0], uy = as[1] - a[1], t = Math.min(1, Math.max(0, (ux * vx + uy * vy) / (vx * vx + vy * vy || 1)));
    r = Math.min(r, hyp(ux - t * vx, uy - t * vy));
  });
  return r;
}

/** Alles boven z eraf. Geeft wat overblijft en de open rand, als lijntjes [van, naar] met materiaal links, van boven gezien. */
function knip(hoeken, z) {
  const over = [], rand = [], midden = new Map();
  const tussen = (a, b) => {
    const [laag, hoog] = a[2] < b[2] ? [a, b] : [b, a];
    if (!midden.has(laag)) midden.set(laag, new Map());
    const m = midden.get(laag);
    if (!m.has(hoog)) { const f = (z - laag[2]) / (hoog[2] - laag[2]); m.set(hoog, [laag[0] + (hoog[0] - laag[0]) * f, laag[1] + (hoog[1] - laag[1]) * f, z]); }
    return m.get(hoog);
  };
  for (let i = 0; i < hoeken.length; i += 3) {
    const d = [hoeken[i], hoeken[i + 1], hoeken[i + 2]], n = d.filter((p) => p[2] < z).length;
    if (n === 3) { over.push(...d); continue; }
    if (!n) continue;
    const k = d.findIndex((p) => (p[2] < z) === (n === 1)), [a, b, c] = [d[k], d[(k + 1) % 3], d[(k + 2) % 3]], ab = tussen(a, b), ac = tussen(a, c);
    if (n === 1) { over.push(a, ab, ac); rand.push([ab, ac]); } else { over.push(ab, b, c, ab, c, ac); rand.push([ac, ab]); }
  }
  return { over, rand: rand.map(([a, b]) => [b, a]) };
}

/** Knipt de buis af op hoogte `van` en zet er een pen op met deze straal, tot hoogte `top`. */
export function metPen(deel, { as, van, straal, top }) {
  const { over, rand } = knip(deel.driehoeken, van);
  const volgende = new Map(rand.map(([a, b]) => [a, b])), lijn = [];
  for (let p = rand[0][0]; lijn.length <= rand.length; p = volgende.get(p)) { if (p === lijn[0]) break; lijn.push(p); }
  if (lijn.length !== rand.length) throw new Error('De binnenste buis is op deze hoogte niet massief.');
  const hoek = (p) => Math.atan2(p[1] - as[1], p[0] - as[0]);
  const cirkel = (r, z) => Array.from({ length: HOEKEN }, (_, i) => [as[0] + r * Math.cos((2 * Math.PI * i) / HOEKEN), as[1] + r * Math.sin((2 * Math.PI * i) / HOEKEN), z]);
  const ringen = [cirkel(straal, van + 1), cirkel(straal, top - AF), cirkel(straal - AF, top)], uit = [...over];

  // van de rand van de buis naar de eerste cirkel: steeds het punt dat het eerst aan de beurt is
  const begin = lijn.reduce((m, p, i) => (hoek(p) < hoek(lijn[m]) ? i : m), 0);
  const a = [...lijn.slice(begin), ...lijn.slice(0, begin)], b = [...ringen[0]].sort((p, q) => hoek(p) - hoek(q));
  const op = (l, i) => hoek(l[i % l.length]) + 2 * Math.PI * Math.floor(i / l.length);
  for (let i = 0, j = 0; i < a.length || j < b.length;) {
    const p = a[i % a.length], q = b[j % b.length];
    if (j >= b.length || (i < a.length && op(a, i + 1) <= op(b, j + 1))) { uit.push(p, a[(i + 1) % a.length], q); i++; } else { uit.push(p, b[(j + 1) % b.length], q); j++; }
  }
  for (let k = 0; k < 2; k++) for (let i = 0; i < HOEKEN; i++) {
    const n = (i + 1) % HOEKEN, [o, h] = [ringen[k], ringen[k + 1]];
    uit.push(o[i], o[n], h[n], o[i], h[n], h[i]);
  }
  for (let i = 1; i + 1 < HOEKEN; i++) uit.push(ringen[2][0], ringen[2][i], ringen[2][i + 1]);
  return { ...deel, driehoeken: uit };
}
