// Van losse driehoeken naar een net dat we durven weg te geven. Alles wordt gemeten op de getallen die
// echt in het bestand komen (32-bits kommagetallen, zoals STL ze opslaat en de slicers ze inlezen).

/** Een driehoek lager dan dit (mm) heeft voor een slicer geen oppervlak. */
export const PLAT = 5e-5;

export class ExportFout extends Error {
  constructor(regels) { super(regels.join(' ')); this.name = 'ExportFout'; this.regels = regels; }
}

const rond = (x) => { const f = Math.fround(x); return Math.abs(f) < 1e-6 ? 0 : f; };
const min = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const kruis = (u, w) => [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]];
const lengte = (u) => Math.sqrt(u[0] * u[0] + u[1] * u[1] + u[2] * u[2]);
const afstand = (a, b) => lengte(min(a, b));

/** Hoogte op de langste zijde: 0 betekent drie punten op een lijn. */
function hoogte(a, b, c) {
  const lang = Math.max(afstand(a, b), afstand(b, c), afstand(c, a));
  return lang ? lengte(kruis(min(b, a), min(c, a))) / lang : 0;
}

export function inhoud(p, t) {
  if (!t.length) return 0;
  const o = p[t[0][0]];
  let v = 0;
  for (const [a, b, c] of t) {
    const A = min(p[a], o), k = kruis(min(p[b], o), min(p[c], o));
    v += A[0] * k[0] + A[1] * k[1] + A[2] * k[2];
  }
  return v / 6;
}

export function omvang(p) {
  const lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
  for (const q of p) for (let k = 0; k < 3; k++) { if (q[k] < lo[k]) lo[k] = q[k]; if (q[k] > hi[k]) hi[k] = q[k]; }
  return { lo, hi };
}

/**
 * deel.driehoeken: platte lijst punten [x, y, z] in mm, per drie een driehoek (zo levert de kern ze).
 * Geeft { naam, punten, vlakken }: gelijke punten samengevoegd, platte driehoeken weggewerkt zonder
 * gaten te maken. Lukt dat niet, dan zegt keurNet het en wordt er niets geschreven.
 */
export function schoonNet(deel) {
  const bron = deel.driehoeken, naam = deel.naam ?? 'deel';
  if (!bron?.length || bron.length % 3) throw new ExportFout([`"${naam}" heeft geen hele driehoeken.`]);
  const p = [], nr = new Map();
  let t = [];
  for (let i = 0; i < bron.length; i += 3) {
    const vlak = [];
    for (let k = 0; k < 3; k++) {
      const q = [rond(bron[i + k][0]), rond(bron[i + k][1]), rond(bron[i + k][2])];
      if (!q.every(Number.isFinite)) throw new ExportFout([`"${naam}" bevat een punt zonder geldige maat.`]);
      const s = q.join();
      let n = nr.get(s);
      if (n === undefined) { n = p.length; nr.set(s, n); p.push(q); }
      vlak.push(n);
    }
    t.push(vlak);
  }
  t = werkPlatWeg(p, t);
  const nieuw = new Map(), punten = [];
  const vlakken = t.map((v) => v.map((i) => {
    if (!nieuw.has(i)) { nieuw.set(i, punten.length); punten.push(p[i]); }
    return nieuw.get(i);
  }));
  return { naam, punten, vlakken };
}

/** Weggooien van een platte driehoek laat een gat. Daarom: korte zijde dichtklappen, of de diagonaal omzetten. */
function werkPlatWeg(p, t) {
  const isPlat = ([a, b, c]) => a === b || b === c || c === a || hoogte(p[a], p[b], p[c]) < PLAT;
  for (let ronde = 0; ronde < 20; ronde++) {
    t = t.filter(([a, b, c]) => a !== b && b !== c && c !== a);
    if (!t.some(isPlat)) return t;
    // 1. twee punten (bijna) op dezelfde plek: maak er een punt van
    const baas = p.map((_, i) => i), vind = (i) => { while (baas[i] !== i) i = baas[i]; return i; };
    let samen = 0;
    for (const v of t) for (let k = 0; k < 3; k++) {
      const a = vind(v[k]), b = vind(v[(k + 1) % 3]);
      if (a !== b && afstand(p[a], p[b]) < PLAT) { baas[Math.max(a, b)] = Math.min(a, b); samen++; }
    }
    if (samen) { t = t.map((v) => v.map(vind)); continue; }
    // 2. middelste punt op de langste zijde: die zijde vervangen door de andere diagonaal
    const rand = new Map(), sl = (a, b) => a * p.length + b;
    t.forEach((v, i) => { for (let k = 0; k < 3; k++) rand.set(sl(v[k], v[(k + 1) % 3]), i); });
    const klaar = new Set();
    let om = 0;
    for (let i = 0; i < t.length; i++) {
      if (klaar.has(i) || !isPlat(t[i])) continue;
      let k = 0;
      for (let j = 1; j < 3; j++) if (afstand(p[t[i][j]], p[t[i][(j + 1) % 3]]) > afstand(p[t[i][k]], p[t[i][(k + 1) % 3]])) k = j;
      const c = t[i][k], a = t[i][(k + 1) % 3], b = t[i][(k + 2) % 3]; // langste zijde c-a, b ligt erop
      const j = rand.get(sl(a, c));
      if (j === undefined || j === i || klaar.has(j)) continue;
      const d = t[j].find((x) => x !== a && x !== c);
      if (d === b || rand.has(sl(b, d)) || rand.has(sl(d, b))) continue;
      t[i] = [a, b, d]; t[j] = [b, c, d];
      klaar.add(i); klaar.add(j); om++;
    }
    if (!om) return t;
  }
  return t;
}

/** Keurt een net. fouten is leeg als het deel dicht is, overal naar buiten wijst en geen rare vlakken heeft. */
export function keurNet({ naam, punten: p, vlakken: t }) {
  const N = p.length, rand = new Map(), zelfde = new Map();
  let plat = 0, dubbel = 0, tegen = 0, open = 0, verkeerd = 0;
  const vorm = ([a, b, c]) => (a < b && a < c ? [a, b, c] : b < c ? [b, c, a] : [c, a, b]).join();
  for (const v of t) {
    if (hoogte(p[v[0]], p[v[1]], p[v[2]]) < PLAT) plat++;
    const r = vorm(v), o = vorm([v[0], v[2], v[1]]);
    if (zelfde.has(r)) dubbel++;
    if (zelfde.has(o)) tegen++;
    zelfde.set(r, 1);
    for (let k = 0; k < 3; k++) { const s = v[k] * N + v[(k + 1) % 3]; rand.set(s, (rand.get(s) ?? 0) + 1); }
  }
  for (const [s, n] of rand) {
    const a = Math.floor(s / N), b = s % N, m = rand.get(b * N + a) ?? 0;
    if (n > 1) verkeerd++;        // twee vlakken lopen in dezelfde richting over deze rand
    else if (!m) open++;
  }
  // samenhangende stukken: een stuk dat binnenstebuiten staat mag alleen als holte binnen een ander stuk
  const baas = p.map((_, i) => i), vind = (i) => { while (baas[i] !== i) i = baas[i] = baas[baas[i]]; return i; };
  for (const [a, b, c] of t) { baas[vind(b)] = vind(a); baas[vind(c)] = vind(a); }
  const stuk = new Map();
  for (const v of t) { const g = vind(v[0]); if (!stuk.has(g)) stuk.set(g, []); stuk.get(g).push(v); }
  const stukken = [...stuk.values()].map((v) => ({ v: inhoud(p, v), ...omvang(v.flat().map((i) => p[i])) }));
  const binnen = (a, b) => a.lo.every((x, k) => x > b.lo[k]) && a.hi.every((x, k) => x < b.hi[k]);
  const om = stukken.filter((s) => s.v <= 0 && !stukken.some((q) => q.v > 0 && binnen(s, q))).length;
  const fouten = [];
  const zeg = (n, tekst) => { if (n) fouten.push(`"${naam}": ${n} ${tekst}.`); };
  zeg(plat, 'driehoeken zonder oppervlak');
  zeg(dubbel, 'dubbele vlakken');
  zeg(tegen, 'vlakken die op hun spiegelbeeld liggen');
  zeg(open, 'open randen');
  zeg(verkeerd, 'randen met een omgedraaid of extra vlak');
  zeg(om, 'stukken die binnenstebuiten staan');
  return { fouten, vlakken: t.length, punten: N, stukken: stukken.length, inhoud: inhoud(p, t), ...omvang(p) };
}

/** Alle delen schoonmaken en keuren. Gooit ExportFout als er iets niet klopt, zodat er nooit een half bestand uitkomt. */
export function bereidVoor(delen) {
  if (!delen?.length) throw new ExportFout(['Er zijn geen delen om op te slaan.']);
  const fouten = [];
  const netten = delen.map((d) => {
    const net = schoonNet(d), k = keurNet(net);
    fouten.push(...k.fouten);
    // het schoonmaken mag de maat niet veranderen
    const bron = omvang(d.driehoeken);
    for (let i = 0; i < 3; i++) if (Math.abs(bron.lo[i] - k.lo[i]) > 2 * PLAT || Math.abs(bron.hi[i] - k.hi[i]) > 2 * PLAT) { fouten.push(`"${net.naam}": maat veranderd bij het opslaan.`); break; }
    return { ...d, ...net, keuring: k };
  });
  if (fouten.length) throw new ExportFout(fouten);
  return netten;
}
