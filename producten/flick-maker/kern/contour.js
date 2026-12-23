// Omtrek als rij rechte lijnen. Elke lijn schuift bij krimpen precies evenveel op,
// daardoor blijven wanden en spelingen overal evenwijdig.
// Lijn: n.x * x + n.y * y = c + d, met n naar binnen gericht en d = krimp in mm.

const GRAAD = Math.PI / 180;

export function oppervlak(p) {
  let a = 0;
  for (let i = 0; i < p.length; i++) {
    const q = p[(i + 1) % p.length];
    a += p[i][0] * q[1] - q[0] * p[i][1];
  }
  return a / 2;
}

/** Punten (mm, willekeurige draairichting) naar lijnen. Holle hoeken worden een waaier van
 *  lijnen door hetzelfde punt, zodat ze bij krimpen netjes rond worden. */
export function naarLijnen(punten) {
  let p = punten.filter((a, i) => {
    const b = punten[(i + 1) % punten.length];
    return Math.hypot(a[0] - b[0], a[1] - b[1]) > 1e-6;
  });
  if (p.length < 3) throw new Error('Deze vorm heeft te weinig punten.');
  if (oppervlak(p) < 0) p = p.slice().reverse();
  const recht = [];
  for (let i = 0; i < p.length; i++) {
    const a = p[i], b = p[(i + 1) % p.length];
    const l = Math.hypot(b[0] - a[0], b[1] - a[1]);
    recht.push({ h: Math.atan2(b[1] - a[1], b[0] - a[0]), p: a, l });
  }
  // lijnen die in elkaars verlengde liggen samenvoegen
  const uniek = [];
  for (const r of recht) {
    const v = uniek[uniek.length - 1];
    if (v && Math.abs(draai(v.h, r.h)) < 1e-6) continue;
    uniek.push(r);
  }
  while (uniek.length > 1 && Math.abs(draai(uniek[uniek.length - 1].h, uniek[0].h)) < 1e-6) uniek.shift();
  const uit = [];
  const voeg = (h, q) => {
    const nx = -Math.sin(h), ny = Math.cos(h);
    uit.push({ nx, ny, dx: Math.cos(h), dy: Math.sin(h), c: nx * q[0] + ny * q[1], id: uit.length });
  };
  for (let i = 0; i < uniek.length; i++) {
    const a = uniek[i], b = uniek[(i + 1) % uniek.length];
    voeg(a.h, a.p);
    const t = draai(a.h, b.h);
    if (t < -10 * GRAAD) {
      const k = Math.ceil(-t / (6 * GRAAD));
      for (let j = 1; j < k; j++) voeg(a.h + (t * j) / k, b.p);
    }
  }
  return uit;
}

function draai(a, b) {
  let t = b - a;
  while (t <= -Math.PI) t += 2 * Math.PI;
  while (t > Math.PI) t -= 2 * Math.PI;
  return t;
}

/** Snijpunt van twee opeenvolgende lijnen bij krimp d. */
export function hoekpunt(a, b, d) {
  const det = a.nx * b.ny - a.ny * b.nx;
  if (Math.abs(det) < 1e-9) return null;
  const ca = a.c + d, cb = b.c + d;
  return [(ca * b.ny - cb * a.ny) / det, (a.nx * cb - b.nx * ca) / det];
}

/** Hoekpunten bij krimp d; punt i ligt tussen lijn i-1 en lijn i. */
export function lus(lijnen, d) {
  const n = lijnen.length, uit = new Array(n);
  for (let i = 0; i < n; i++) {
    const p = hoekpunt(lijnen[(i + n - 1) % n], lijnen[i], d);
    if (!p) return null;
    uit[i] = p;
  }
  return uit;
}

function lengte(l, i, d) {
  const n = l.length, e = l[i];
  const a = hoekpunt(l[(i + n - 1) % n], e, d), b = hoekpunt(e, l[(i + 1) % n], d);
  if (!a || !b) return -Infinity;
  return (b[0] - a[0]) * e.dx + (b[1] - a[1]) * e.dy;
}

/** Laat lijntjes weg die bij krimp d zijn verdwenen. Geeft null als de vorm dan niet meer klopt. */
export function overgebleven(lijnen, dVan, d, maxAfwijking = 1.5, momenten = null) {
  const l = lijnen.slice(), MIN = 0.003;
  for (;;) {
    if (l.length < 3) return null;
    let slechtste = -1, vroegst = Infinity;
    for (let i = 0; i < l.length; i++) {
      const eind = lengte(l, i, d);
      if (eind >= MIN) continue;
      const begin = lengte(l, i, dVan);
      const wanneer = begin <= MIN ? -1 / (1 + Math.abs(eind)) : (begin - MIN) / (begin - eind);
      if (wanneer < vroegst) { vroegst = wanneer; slechtste = i; }
    }
    if (slechtste < 0) return l;
    const n = l.length, weg = l[slechtste];
    const p = hoekpunt(l[(slechtste + n - 1) % n], l[(slechtste + 1) % n], dVan);
    if (!p) return null;
    if (Math.abs(weg.nx * p[0] + weg.ny * p[1] - weg.c - dVan) > maxAfwijking) return null;
    momenten?.push(dVan + Math.max(0, vroegst) * (d - dVan));
    l.splice(slechtste, 1);
  }
}

function kruist(a, b, c, d) {
  const o = (p, q, r) => (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]);
  return o(a, b, c) * o(a, b, d) < 0 && o(c, d, a) * o(c, d, b) < 0;
}

/** Positief oppervlak en nergens over zichzelf heen. */
export function enkelvoudig(p) {
  if (!p || p.length < 3 || oppervlak(p) <= 0) return false;
  const n = p.length;
  for (let i = 0; i < n; i++) {
    const a = p[i], b = p[(i + 1) % n];
    const x0 = Math.min(a[0], b[0]), x1 = Math.max(a[0], b[0]), y0 = Math.min(a[1], b[1]), y1 = Math.max(a[1], b[1]);
    for (let j = i + 2; j < n; j++) {
      if (i === 0 && j === n - 1) continue;
      const c = p[j], e = p[(j + 1) % n];
      if (Math.max(c[0], e[0]) < x0 || Math.min(c[0], e[0]) > x1 || Math.max(c[1], e[1]) < y0 || Math.min(c[1], e[1]) > y1) continue;
      if (kruist(a, b, c, e)) return false;
    }
  }
  return true;
}

export function schaal(lijnen, f) {
  return lijnen.map((l) => ({ ...l, c: l.c * f }));
}
