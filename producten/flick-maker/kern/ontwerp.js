import { naarLijnen, hoekpunt, lus, overgebleven, enkelvoudig, oppervlak, schaal } from './contour.js';
import { VORMEN, vloeiend } from './vormen.js';
import { naamStreken, afstandTotStreken } from './letters.js';

export const STANDAARD = {
  vorm: 'kling',        // naam uit VORMEN, of 'tekening' met punten: [[x, y], ...]
  punten: null,
  naam: '',             // komt verhoogd op de greep (de buitenste schaal)
  lengte: 770,          // uitgeschoven lengte in mm bij de ingestelde speling
  schalen: 6,           // aantal delen, greep en kern meegeteld
  wand: 1.2,
  speling: 0.4,         // ruimte tussen twee delen, per kant
  conus: 'auto',        // graden per kant, of 'auto': dan rekent de kern hem uit
  overlap: 20,          // zoveel mm moet er minstens in elkaar blijven...
  marge: 0.1,           // ...ook als de printer de speling zoveel mm groter maakt
  maat: 'auto',         // grootste breedte van de greep in mm
  maxHoogte: 180,
  bed: 180,
  dop: true,            // losse afsluitdop voor de onderkant van de greep
  dopSpeling: 0.2,
  letterDiepte: 0.8,
};
const BASIS = 0.5;      // eerste krimp, maakt holle hoeken al aan de buitenkant rond
const DOP_VOET = 3, DOP_PEN = 6;
const PUNT_KRIMP = 1.5, PUNT_HOOGTE = 10, KERN_REST = 1.2;

const mm = (x) => Math.round(x * 100) / 100;

/** De maten langs de as. h = 1/helling: zoveel mm schuift een deel uit per mm speling. */
export function maten(i) {
  const n = i.schalen;
  let h, L;
  if (i.conus === 'auto') {
    // L = (speling + marge) * h + overlap   en   lengte = L + (n - 1) * speling * h
    h = (i.lengte - i.overlap) / (i.speling + i.marge + (n - 1) * i.speling);
    L = (i.speling + i.marge) * h + i.overlap;
  } else {
    h = 1 / Math.tan((i.conus * Math.PI) / 180);
    L = i.lengte - (n - 1) * i.speling * h;
  }
  const slag = i.speling * h;
  return {
    helling: 1 / h, conus: (Math.atan(1 / h) * 180) / Math.PI, schaalLengte: L, slag,
    overlap: L - slag, overlapRuim: L - (i.speling + i.marge) * h,
    totaal: L + (n - 1) * slag, totaalKrap: L + (n - 1) * Math.max(0, i.speling - i.marge) * h,
    perTiendeMm: 0.1 * h,
  };
}

function controleer(i, m) {
  const fout = (t) => { throw new Error(t); };
  for (const k of ['lengte', 'schalen', 'wand', 'speling', 'overlap', 'marge', 'maxHoogte']) {
    if (!Number.isFinite(i[k])) fout(`Vul een getal in bij ${k}.`);
  }
  if (!Number.isInteger(i.schalen) || i.schalen < 2 || i.schalen > 10) fout('Kies 2 tot 10 schalen.');
  if (i.wand < 0.8) fout('De wand moet minstens 0,8 mm zijn.');
  if (i.speling < 0.15) fout('Onder 0,15 mm speling smelten de delen aan elkaar.');
  if (i.marge >= i.speling) fout('De marge moet kleiner zijn dan de speling.');
  if (!(m.helling > 0)) fout('Deze lengte is te kort voor deze overlap.');
  if (m.schaalLengte > i.maxHoogte + 1e-9) fout(`Elk deel zou ${mm(m.schaalLengte)} mm hoog worden, meer dan ${i.maxHoogte} mm. Kies meer schalen of minder lengte.`);
  if (m.overlapRuim < i.overlap - 1e-6) fout(`Er blijft maar ${mm(m.overlapRuim)} mm in elkaar als de printer ruim print, gevraagd is ${i.overlap} mm. Kies een grotere conus of meer schalen.`);
}

/** Alle buitenkanten en holtes als precieze krimp van dezelfde omtrek, van buiten naar binnen.
 *  Een lijntje dat onderweg opraakt valt pas weg op de hoogte waar het echt nul is, dus wand en
 *  spleet houden overal hun maat. Geeft null als de vorm op deze maat te klein is. */
function kanalen(lijnen, i, m, e2 = 0) {
  const f = Math.hypot(1, m.helling), w = i.wand * f, g = i.speling * f;
  const L = m.schaalLengte, t = m.helling, T = t * L, c = voetrand(i), n = i.schalen;
  if (T >= w - 0.05) throw new Error('De conus is te groot voor deze wand. Kies een dikkere wand of een kleinere conus.');
  const basis = Array.from({ length: n }, (_, k) => BASIS + k * (w + g));
  let set = lijnen, d = BASIS, ok = true, vorigeLus = null;
  const naar = (nieuw) => {
    if (!ok) return null;
    set = overgebleven(set, d, nieuw, 0.5); d = nieuw;
    if (!set) { ok = false; return null; }
    return { set, d };
  };
  const goed = (p, afstand) => { // één gesloten lijn, en echt overal minstens zo ver van de vorige
    if (!ok) return;
    const l = lus(p.set, p.d);
    if (!enkelvoudig(l) || (vorigeLus && !minstens(vorigeLus, l, afstand - 0.002))) ok = false;
    vorigeLus = l;
  };
  const greep = naar(BASIS + Math.max(T, c) + Math.max(0, e2));
  if (!ok) return null;
  greep.d = BASIS + e2;
  goed(greep, 0);
  const lagen = [];
  for (let k = 1; k < n; k++) {
    const holte0 = basis[k - 1] + w - e2, buiten0 = basis[k] + e2;
    const h0 = naar(holte0), dop = k === 1 && i.dop ? { d: basis[0] + w + i.dopSpeling + e2 } : null;
    if (!ok) return null;
    goed(h0, holte0 - vorigeLus.d0);
    const weg = [];
    const eind = overgebleven(h0.set, holte0, Math.max(buiten0 + Math.max(T, c), holte0 + T), 0.5, weg);
    if (!eind) return null;
    const kern = k === n - 1, top = kern ? L - PUNT_HOOGTE : L;
    // Waar een lijntje opraakt komt een hoogte vlak ervoor en vlak erna, zo blijven alle vlakken precies.
    const hoogtes = (d0, van, tot) => {
      const tussen = weg.flatMap((d) => [d - 5e-5, d + 5e-5]).map((d) => (d - d0) / t).filter((z) => z > van + 0.05 && z < tot - 0.05).sort((x, y) => x - y);
      return [van, ...tussen.filter((z, j) => !j || z - tussen[j - 1] > 0.005), tot];
    };
    // alle krimpmaten die in dit kanaal nodig zijn, oplopend, zodat elke rand een deel van de vorige is
    const vraag = [
      ...hoogtes(holte0, 0, L).map((z) => ({ wat: 'holte', z, d: holte0 + t * z })),
      ...hoogtes(buiten0, c, top).map((z) => ({ wat: 'buiten', z, d: buiten0 + t * z })),
    ];
    if (c > 0) vraag.push({ wat: 'voet', z: 0, d: buiten0 + c });
    if (dop) vraag.push({ wat: 'dop0', d: dop.d }, { wat: 'dop1', d: dop.d + 0.6 });
    vraag.sort((x, y) => x.d - y.d);
    for (const v of vraag) { const r = naar(v.d); if (!r) return null; v.set = r.set; }
    const eerste = vraag.find((v) => v.wat === 'buiten');
    goed(eerste, eerste.d - holte0);
    const laatste = vraag[vraag.length - 1];
    vorigeLus.d0 = eerste.d;
    goed(laatste, laatste.d - eerste.d);
    if (!ok) return null;
    vorigeLus = lus(eerste.set, eerste.d); vorigeLus.d0 = eerste.d;
    const kies = (wat) => vraag.filter((v) => v.wat === wat);
    lagen.push({ holte: kies('holte'), buiten: kies('buiten'), voet: kies('voet')[0] ?? eerste, dop: kies('dop0').concat(kies('dop1')) });
  }
  const kop = basis[n - 1] + e2 + T, punt = naar(Math.max(d, kop) + PUNT_KRIMP);
  if (!punt) return null;
  punt.set = set;
  goed(punt, 0);
  const rest = naar(d + KERN_REST);
  if (!rest || !enkelvoudig(lus(rest.set, rest.d))) return null;
  return ok ? { greep: greep.set, lagen, punt, c } : null;
}

/** Ligt lijn b overal minstens m binnen lijn a? */
function minstens(a, b, m) {
  const kijk = (p, l) => {
    for (const [x, y] of p) for (let i = 0, j = l.length - 1; i < l.length; j = i++) {
      const ax = l[j][0], ay = l[j][1], vx = l[i][0] - ax, vy = l[i][1] - ay, px = x - ax, py = y - ay;
      let t = (px * vx + py * vy) / (vx * vx + vy * vy || 1);
      t = t < 0 ? 0 : t > 1 ? 1 : t;
      if ((px - t * vx) ** 2 + (py - t * vy) ** 2 < m * m) return false;
    }
    return true;
  };
  return m <= 0 || (kijk(b, a) && kijk(a, b));
}

// Schuin randje onderaan de buitenkant, zodat een uitgezakte eerste laag niet vastsmelt aan het deel eromheen.
// Alleen zo groot dat de wand ook bij een ruim printende printer 0,8 mm houdt.
const voetrand = (i) => Math.max(0, Math.min(0.3, Math.round((i.wand - 0.8 - i.marge) * 1000) / 1000));

function omvang(p) {
  const x = p.map((q) => q[0]), y = p.map((q) => q[1]);
  return { x0: Math.min(...x), x1: Math.max(...x), y0: Math.min(...y), y1: Math.max(...y) };
}
const breedte = (o) => Math.max(o.x1 - o.x0, o.y1 - o.y0);
const smal = (o) => Math.min(o.x1 - o.x0, o.y1 - o.y0);

function kiesMaat(eenheid, i, m) {
  const past = (f) => kanalen(schaal(eenheid, f), i, m);
  const o1 = (f) => omvang(lus(schaal(eenheid, f), BASIS));
  let hi = 8;
  while (!past(hi) && hi < 600) hi *= 1.25;
  if (hi >= 600) throw new Error('Deze vorm heeft te fijne stukjes. Maak hem ronder of eenvoudiger.');
  let lo = hi / 1.25;
  for (let k = 0; k < 18; k++) { const q = (lo + hi) / 2; if (past(q)) hi = q; else lo = q; }
  let f = hi * 1.01;
  const minst = breedte(o1(f));
  if (i.maat !== 'auto') {
    if (i.maat < minst - 0.01) throw new Error(`Deze vorm past met ${i.schalen} schalen pas vanaf ${Math.ceil(minst)} mm breed.`);
    for (let k = 0; k < 30; k++) f *= i.maat / breedte(o1(f));
  } else {
    for (let k = 0; k < 30 && smal(o1(f)) < 22; k++) f *= 22.1 / smal(o1(f));
  }
  const ketting = past(f);
  if (!ketting) throw new Error('Deze maat past niet bij deze vorm.');
  return { lijnen: schaal(eenheid, f), ketting, minst };
}

// ---------- net bouwen ----------
class Net {
  constructor() { this.d = []; }
  tri(a, b, c) { this.d.push(a, b, c); }
}
/** Rand als rij {id, p:[begin, ..., eind]} per lijn. extra: Map id -> rij plekken tussen 0 en 1. */
function rand(set, d, z, extra) {
  const n = set.length, h = lus(set, d).map((p) => [p[0], p[1], z]);
  return set.map((l, i) => {
    const a = h[i], b = h[(i + 1) % n], tussen = extra?.get(l.id) ?? [];
    return { id: l.id, p: [a, ...tussen.map((s) => [a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s, z]), b] };
  });
}
/** Vlak tussen een buitenrand en een binnenrand; de binnenrand mag minder lijnen hebben. */
function ring(net, buiten, binnen, omhoog) {
  const t = (a, b, c) => (omhoog ? net.tri(a, b, c) : net.tri(a, c, b));
  const plek = new Map(buiten.map((l, i) => [l.id, i]));
  binnen.forEach((l, j) => {
    const a = l.p[0], b = l.p[l.p.length - 1], q = buiten[plek.get(l.id)].p;
    for (let k = 0; k + 1 < q.length; k++) t(q[k], q[k + 1], a);
    t(q[q.length - 1], b, a);
    const eind = plek.get(binnen[(j + 1) % binnen.length].id);
    for (let i = (plek.get(l.id) + 1) % buiten.length; i !== eind; i = (i + 1) % buiten.length) {
      const r = buiten[i].p;
      for (let k = 0; k + 1 < r.length; k++) t(r[k], r[k + 1], b);
    }
  });
}
/** Strook tussen twee staande kolommen met elk hun eigen hoogtes. */
function strook(net, A, B, naarBuiten) {
  const t = (a, b, c) => (naarBuiten ? net.tri(a, b, c) : net.tri(a, c, b));
  let i = 0, j = 0;
  while (i + 1 < A.length || j + 1 < B.length) {
    if (j + 1 < B.length && (i + 1 >= A.length || B[j + 1][2] <= A[i + 1][2])) { t(A[i], B[j], B[j + 1]); j++; }
    else { t(A[i], B[j], A[i + 1]); i++; }
  }
}
function muur(net, randen, naarBuiten) {
  randen[0].forEach((l, i) => {
    for (let k = 0; k + 1 < l.p.length; k++) strook(net, randen.map((r) => r[i].p[k]), randen.map((r) => r[i].p[k + 1]), naarBuiten);
  });
}
/** Vol vlak, oren knippen. */
function deksel(net, r, omhoog) {
  const p = r.flatMap((l) => l.p.slice(0, -1)), v = p.map((_, i) => i);
  const kr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  while (v.length > 3) {
    let beste = -1, score = -1;
    for (let i = 0; i < v.length; i++) {
      const a = p[v[(i + v.length - 1) % v.length]], b = p[v[i]], c = p[v[(i + 1) % v.length]];
      const o = kr(a, b, c);
      if (o <= 1e-9) continue;
      const k = o / (Math.hypot(c[0] - a[0], c[1] - a[1]) ** 2 + Math.hypot(b[0] - a[0], b[1] - a[1]) ** 2 + Math.hypot(c[0] - b[0], c[1] - b[1]) ** 2);
      if (k <= score) continue;
      if (v.some((q) => p[q] !== a && p[q] !== b && p[q] !== c && kr(a, b, p[q]) >= 0 && kr(b, c, p[q]) >= 0 && kr(c, a, p[q]) >= 0)) continue;
      score = k; beste = i;
    }
    if (beste < 0) throw new Error('Het vlak van deze vorm is niet te vullen.');
    const n = v.length, [a, b, c] = [p[v[(beste + n - 1) % n]], p[v[beste]], p[v[(beste + 1) % n]]];
    omhoog ? net.tri(a, b, c) : net.tri(a, c, b);
    v.splice(beste, 1);
  }
  const [a, b, c] = v.map((q) => p[q]);
  omhoog ? net.tri(a, b, c) : net.tri(a, c, b);
}

// ---------- naam op de greep ----------
function naamPlan(set, i, L) {
  const s = naamStreken(i.naam.trim());
  const r = rand(set, BASIS, 0), stukken = [];
  let u = 0;
  for (const l of r) {
    const [a, b] = [l.p[0], l.p[1]], len = Math.hypot(b[0] - a[0], b[1] - a[1]);
    stukken.push({ id: l.id, u, len, h: Math.atan2(b[1] - a[1], b[0] - a[0]) });
    u += len;
  }
  const rond = u, D = i.letterDiepte, flank = D / 0.75;
  // bochten: plek langs de rand en hoe scherp
  const bocht = stukken.map((q, k) => {
    let t = q.h - stukken[(k + stukken.length - 1) % stukken.length].h;
    while (t > Math.PI) t -= 2 * Math.PI;
    while (t < -Math.PI) t += 2 * Math.PI;
    return { u: q.u, t: Math.abs(t) * (180 / Math.PI) };
  });
  const kromming = (mid, half) => {
    let som = 0, top = 0;
    for (const q of bocht) {
      let d = Math.abs(q.u - mid) % rond;
      d = Math.min(d, rond - d);
      if (d <= half) { som += q.t; top = Math.max(top, q.t); }
    }
    return { som, top };
  };
  for (let H = 13; H >= 5; H -= 0.5) {
    const k = H / 10, halfLijn = Math.max(0.65, 0.075 * H), arm = halfLijn + flank / 2;
    const lang = s.breedte * k + 2 * arm, hoog = (s.boven - s.onder) * k + 2 * arm + 0.6;
    if (lang > L - Math.min(24, L * 0.3) || hoog > rond / 2) continue;
    let best = null;
    for (let mid = 0; mid < rond; mid += 0.5) {
      const a = kromming(mid, hoog / 2);
      if (a.som > 55 || a.top > 16) continue;
      const score = a.som + 0.1 * kromming(mid, hoog * 0.7).som + 0.01 * kromming(mid, hoog).som;
      if (!best || score < best.score - 1e-9) best = { mid, score };
    }
    if (!best) continue;
    return { s, k, H, D, flank, arm, lang, hoog, mid: best.mid, rond, stukken, midY: ((s.boven + s.onder) / 2) * k };
  }
  throw new Error(`De naam "${i.naam}" past niet leesbaar op deze greep. Kies een kortere naam, meer lengte of een grotere maat.`);
}

function greepBuiten(net, set, dOp, L, c, plan) {
  // geeft de onderrand en bovenrand terug, met de extra punten van het naamvlak erin
  const extra = new Map(), kolomU = new Map(), stap = 0.32;
  const inVlak = (u) => { let d = u - plan.mid; d -= Math.round(d / plan.rond) * plan.rond; return d; };
  if (plan) {
    for (const q of plan.stukken) {
      const n = Math.ceil(q.len / stap), pl = [];
      for (let k = 1; k < n; k++) if (Math.abs(inVlak(q.u + (q.len * k) / n)) <= plan.hoog / 2 + stap) pl.push(k / n);
      extra.set(q.id, pl);
      kolomU.set(q.id, [q.u, ...pl.map((s) => q.u + s * q.len), q.u + q.len]);
    }
  }
  const zs = c > 0 ? [0, c, L] : [0, L];
  const randen = zs.map((z) => rand(set, dOp(z), z, extra));
  if (!plan) { muur(net, randen, true); return randen; }
  const z0 = L / 2 - plan.lang / 2 - 0.4, nz = Math.ceil((plan.lang + 0.8) / stap), dz = (plan.lang + 0.8) / nz;
  const fijn = Array.from({ length: nz + 1 }, (_, k) => z0 + k * dz);
  const n = set.length;
  const kolom = (i, k) => {
    const l = randen[0][i], u = kolomU.get(l.id)[k], v = inVlak(u);
    const grof = randen.map((r) => r[i].p[k]);
    if (Math.abs(v) > plan.hoog / 2) return grof;
    // normaal: op een knik het midden van twee lijnen
    const e = set[i];
    let nx = -e.nx, ny = -e.ny;
    const buur = k === 0 ? set[(i + n - 1) % n] : k === l.p.length - 1 ? set[(i + 1) % n] : null;
    if (buur) { nx -= buur.nx; ny -= buur.ny; const q = Math.hypot(nx, ny); nx /= q; ny /= q; }
    const onder = randen[randen.length - 2][i].p[k], boven = randen[randen.length - 1][i].p[k];
    const za = onder[2], zb = boven[2];
    const op = fijn.map((z) => {
      const t = (z - za) / (zb - za);
      const a = afstandTotStreken(plan.s.streken, (z - z0 - 0.4 - plan.arm) / plan.k, (plan.midY - v) / plan.k) * plan.k;
      const uit = Math.max(0, Math.min(plan.D, (plan.arm - a) * 0.75));
      return [onder[0] + (boven[0] - onder[0]) * t + nx * uit, onder[1] + (boven[1] - onder[1]) * t + ny * uit, z];
    });
    return [...grof.slice(0, -1), ...op, boven];
  };
  for (let i = 0; i < n; i++) {
    const aantal = randen[0][i].p.length;
    let vorige = kolom(i, 0);
    for (let k = 1; k < aantal; k++) { const nu = kolom(i, k); strook(net, vorige, nu, true); vorige = nu; }
  }
  return randen;
}

// ---------- alles samen ----------
/** instellingen -> losse delen in geprinte stand. afwijking: rekenproef waarin de printer elke speling
 *  zoveel mm ruimer (+) of krapper (-) maakt; maat en conus blijven dan die van het gewone ontwerp. */
export function ontwerp(instellingen = {}, { afwijking = 0 } = {}) {
  const i = { ...STANDAARD, ...instellingen }, m = maten(i);
  controleer(i, m);
  let punten;
  if (i.vorm === 'tekening') {
    if (!Array.isArray(i.punten) || i.punten.length < 5) throw new Error('Een eigen tekening heeft minstens 5 punten nodig.');
    punten = vloeiend(i.punten);
  } else {
    if (!Object.hasOwn(VORMEN, i.vorm)) throw new Error(`Onbekende vorm: ${i.vorm}`);
    punten = VORMEN[i.vorm]();
  }
  let eenheid = naarLijnen(punten);
  // op maat 1 brengen, zodat elke tekening met dezelfde zoektocht werkt
  eenheid = schaal(eenheid, 2 / Math.max(1e-9, breedte(omvang(punten))));
  const { ketting, lijnen, minst } = kiesMaat(eenheid, i, m);
  const L = m.schaalLengte, t = m.helling, e2 = (afwijking / 2) * Math.hypot(1, t), n = i.schalen;
  const q = afwijking ? kanalen(lijnen, i, m, e2) : ketting;
  if (!q) throw new Error('Rekenproef met deze afwijking past niet in deze maat.');
  const delen = [];
  let plan = null;
  if (i.naam && i.naam.trim()) plan = naamPlan(q.greep, i, L);

  const r = (v) => rand(v.set, v.d, v.z);
  for (let k = 0; k < n; k++) {
    const net = new Net(), kern = k === n - 1;
    let voet, kop;
    if (k === 0) {
      const dOp = (z) => BASIS + e2 + (z < q.c ? q.c - z * (1 - t) : t * z);
      const randen = greepBuiten(net, q.greep, dOp, L, q.c, plan);
      voet = randen[0]; kop = randen[randen.length - 1];
    } else {
      const { buiten, voet: vt } = q.lagen[k - 1], b = buiten.map(r);
      for (let s = 0; s + 1 < b.length; s++) ring(net, b[s], b[s + 1], true);
      voet = b[0]; kop = b[b.length - 1];
      if (vt !== buiten[0]) { voet = r(vt); ring(net, b[0], voet, false); }
    }
    if (kern) {
      const top = rand(q.punt.set, q.punt.d, L);
      ring(net, kop, top, true);
      deksel(net, top, true);
      deksel(net, voet, false);
    } else {
      const h = q.lagen[k].holte.map(r);
      for (let s = 0; s + 1 < h.length; s++) ring(net, h[s], h[s + 1], false);
      ring(net, kop, h[h.length - 1], true);
      ring(net, voet, h[0], false);
    }
    delen.push({ naam: k === 0 ? 'greep' : kern ? 'kern' : `schaal ${k + 1}`, soort: 'schaal', driehoeken: net.d });
  }

  const o = omvang(lus(q.greep, BASIS));
  let dopVerschuiving = null;
  if (i.dop) {
    const net = new Net(), V = q.greep, [a, b] = q.lagen[0].dop;
    const rb = rand(V, BASIS + 0.4 + e2, 0), r0 = rand(V, BASIS + e2, 0.4), r1 = rand(V, BASIS + e2, DOP_VOET);
    const p0 = rand(a.set, a.d, DOP_VOET), p1 = rand(a.set, a.d, DOP_VOET + DOP_PEN - 1), p2 = rand(b.set, b.d, DOP_VOET + DOP_PEN);
    deksel(net, rb, false);
    muur(net, [rb, r0, r1], true);
    ring(net, r1, p0, true);
    muur(net, [p0, p1], true);
    ring(net, p1, p2, true);
    deksel(net, p2, true);
    // naast het model leggen, langs de smalle kant
    const w = o.x1 - o.x0 + 6, h = o.y1 - o.y0 + 6;
    dopVerschuiving = w <= h ? [w, 0] : [0, h];
    if (plan) dopVerschuiving = dopVerschuiving.map((x) => (x ? x + 2 * plan.D : 0));
    for (const p of new Set(net.d)) { p[0] += dopVerschuiving[0]; p[1] += dopVerschuiving[1]; }
    delen.push({ naam: 'dop', soort: 'dop', driehoeken: net.d });
  }
  const tekst = plan ? { hoogte: plan.H, lengte: mm(plan.lang) } : null;
  return {
    instellingen: i, delen, tekst, dopVerschuiving,
    waarschuwingen: q.c < 0.2 ? ['Wand onder 1,1 mm: het schuine randje onderaan is klein. Print met een goed afgestelde eerste laag, anders smelten de delen daar vast.'] : [],
    maten: { ...m, breed: o.x1 - o.x0, diep: o.y1 - o.y0, minsteMaat: minst, voetrand: q.c, omtrek: omtrek(lus(q.lagen[0].buiten[0].set, q.lagen[0].buiten[0].d)) },
  };
}
const omtrek = (p) => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + Math.hypot(b[0] - a[0], b[1] - a[1]); }, 0);
export const DOPMATEN = { voet: DOP_VOET, pen: DOP_PEN };
