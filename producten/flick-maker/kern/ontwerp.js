import { naarLijnen, hoekpunt, lus, overgebleven, enkelvoudig, oppervlak, schaal } from './contour.js';
import { VORMEN, vloeiend } from './vormen.js';
import { naamStreken, afstandTotStreken, schoneNaam } from './letters.js';

export const STANDAARD = {
  vorm: 'kling',        // naam uit VORMEN, of 'tekening' met punten: [[x, y], ...]
  punten: null,
  naam: '',             // komt verhoogd op de greep (de buitenste schaal)
  lengte: 770,          // uitgeschoven lengte in mm bij de ingestelde speling
  schalen: 6,           // aantal delen, greep en kern meegeteld
  wand: 1.2,
  speling: 0.4,         // ruimte tussen twee delen, per kant
  conus: 'auto',        // 'auto': vaste stop. Een getal in graden: gladde kegel zonder stop, zoals de teststukjes
  overlap: 20,          // zoveel mm moet er minstens in elkaar blijven...
  marge: 0.1,           // ...ook als de printer de speling zoveel mm groter maakt
  maat: 'auto',         // grootste breedte van de greep in mm
  maxHoogte: 180,
  bed: 180,
  dop: true,            // losse afsluitdop voor de onderkant van de greep
  dopSpeling: 0.2,
  letterDiepte: 0.8,
  stopHelling: 1 / 50,  // hoe schuin de vaste stop is. Steiler: valt er minder snel uit. Vlakker: zakt minder snel terug
  gelijkDicht: false,   // aan: buitenste deel hoger en een blokje in de dop, dan liggen dicht alle delen boven gelijk. Alleen met dop en vaste stop
  klikGroef: 0.45,      // zo diep grijpen de kliklippen van de dop. Dieper: laat minder snel los
};
/** Grenzen voor de twee knoppen waarmee een tester een ander bestand kan krijgen. */
export const INSTELBAAR = { stopHelling: [1 / 70, 1 / 30], klikGroef: [0.35, 0.6] };
const BASIS = 0.5;      // eerste krimp, maakt holle hoeken al aan de buitenkant rond
const DOP_VOET = 3, DOP_PEN = 10;
// Dicht staat alleen het tweede deel op de lippen (10 mm hoog); de rest valt ertussen door tot op de plaat. Met gelijkDicht
// staat er een blokje van 10 mm tussen de lippen, zodat alles even hoog rust, en is het buitenste deel 10,2 mm hoger.
const GELIJK = { hoger: DOP_PEN + 0.2, vrij: 1 }; // vrij: ruimte achter de lippen om te veren
// Vaste stop: onderaan elk deel een dikkere rand, bovenaan in elke holte een nauwere hals, met dezelfde
// helling. Daar loopt hij vast. De rest van de wand is bijna recht en raakt onderweg niets.
export const STOP = { helling: 1 / 50, ruim: 0.3, rest: 0.2, lucht: 0.05 };
// Kliklippen op de dop, maten in mm: lipdikte, hoogte van de neus boven de voet. De groef zelf is instelbaar (klikGroef).
const KLIK = { vrij: 0.01, dik: 1.2, neus: 8.5, vlak: 0.4, slak: 0.2, schuin: 1.3, breed: [10, 8, 6, 5], aantal: 4 };
// Zwakste plek bij duwen aan de punt: 30 MPa tussen de laagjes is een aanname, dus alleen om te vergelijken.
const STERK = { mpa: 30, doel: 25, let: 15 };
const PUNT_KRIMP = 1.5, PUNT_HOOGTE = 10, KERN_REST = 1.2; // stompe punt, alleen nog zonder stop
// Stompe kop met vaste stop: over de bovenste 12 mm bol naar binnen, tot 64 graden op de lange kant en 45 op de korte.
// Bovenaan blijft 0,44 van de breedte en 0,71 van de diepte over. dik: zo dik moet de kern onder de kop minstens zijn,
// eigen: hetzelfde bij een zelfgekozen maat, rest: zoveel van de dikte houdt de top altijd. Speelgoed: dus nergens een prikpunt.
// hoek, breed: een scherpere hoek dan 88 graden wordt bovenaan schuin afgesneden tot 3,2 mm breed.
// uit: geen hoek in de top steekt verder dan 0,7 mm voorbij een cirkel van 1,5 mm: dus nergens scherper dan 60 graden of smaller dan 1,5 mm.
const KOP = { hoog: 12, lang: 1.12, kort: 0.784, stap: 11, dik: 4.85, eigen: 3.7, top: 5, rest: 0.95, hoek: 88, breed: 3.2, uit: 0.7 };
const kopHoogte = (m) => (m.hals ? Math.min(KOP.hoog, (m.schaalLengte - m.hals) * 0.4) : PUNT_HOOGTE);

const mm = (x) => Math.round(x * 100) / 100;

/** De maten langs de as. helling = steilheid van het klemvlak, loop = die van de rest van de wand (mm per mm).
 *  Met stop: slag = (speling + (helling - loop) * (L - hals)) / helling. Zonder stop zijn beide hellingen gelijk
 *  en is slag = speling / helling. 0,1 mm printerafwijking is dus 0,1 / helling mm per deel. */
export function maten(i) {
  const n = i.schalen, E = i.gelijkDicht ? GELIJK.hoger : 0;
  let Q, L, loop, hals = 0;
  if (i.conus === 'auto') {
    Q = i.stopHelling ?? STOP.helling;
    const over = Math.max(i.overlap + i.marge / Q, (STOP.ruim + STOP.rest) / Q);
    // zoveel van de speling mag de wand onderweg opeten; ook krap geprint raakt hij dan pas bij de stop
    const eet = Math.max(0, i.speling - i.marge - STOP.lucht);
    L = (i.lengte - E + (n - 1) * over) / n;
    hals = over + (i.speling - eet) / Q;
    loop = eet / (L - hals);
    if (L - hals < 20) throw new Error('Deze lengte is te kort voor deze overlap. Kies meer lengte of minder schalen.');
  } else {
    Q = loop = Math.tan((i.conus * Math.PI) / 180);
    L = i.lengte - (n - 1) * i.speling / Q;
  }
  const m = { ...(E ? { hoger: E } : {}), helling: Q, loop, hals, rand: (Q - loop) * hals, conus: (Math.atan(Q) * 180) / Math.PI, schaalLengte: L };
  const slag = slagBij(m, i.speling), krap = slagBij(m, Math.max(0, i.speling - i.marge));
  return {
    ...m, slag, overlap: L - slag, overlapRuim: L - slagBij(m, i.speling + i.marge),
    totaal: L + E + (n - 1) * slag, totaalKrap: L + E + (n - 1) * krap, perTiendeMm: 0.1 / Q,
    vastTot: L * Q - (Q - loop) * (L - hals) - i.speling, // zoveel mm ruimer mag de printer zijn voor hij eruit valt
  };
}
/** Hoe ver een deel uitschuift bij een werkelijke speling g. */
export function slagBij(m, g) {
  if (g <= 0) return 0;
  const stop = (g + (m.helling - m.loop) * (m.schaalLengte - m.hals)) / m.helling;
  return m.loop > 0 && g / m.loop < stop ? g / m.loop : stop;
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
  if (i.gelijkDicht && (!i.dop || i.conus !== 'auto')) fout('Dicht alles gelijk kan alleen met de dop en de vaste stop.');
  const hoogst = m.schaalLengte + (m.hoger ?? 0);
  if (hoogst > i.maxHoogte + 1e-9) fout(`Elk deel zou ${mm(hoogst)} mm hoog worden, meer dan ${i.maxHoogte} mm. Kies meer schalen of minder lengte.`);
  if (m.overlapRuim < i.overlap - 1e-6) fout(`Er blijft maar ${mm(m.overlapRuim)} mm in elkaar als de printer ruim print, gevraagd is ${i.overlap} mm. Kies een grotere conus of meer schalen.`);
}

/** Alle buitenkanten en holtes als precieze krimp van dezelfde omtrek, van buiten naar binnen.
 *  Een lijntje dat onderweg opraakt valt pas weg op de hoogte waar het echt nul is, dus wand en
 *  spleet houden overal hun maat. Geeft null als de vorm op deze maat te klein is. */
function kanalen(lijnen, i, m, e2 = 0) {
  const f = Math.hypot(1, m.helling), w = i.wand * f, g = i.speling * f, F = m.rand;
  const L = m.schaalLengte, t = m.loop, T = t * L, c = voetrand(i), n = i.schalen, groef = i.dop ? i.klikGroef + 0.03 : 0, GROEF = groefHoogtes(i.klikGroef);
  // het buitenste deel mag hoger zijn: in de holte komt onder de hals een recht stuk erbij, dus dop, klik en stop blijven precies gelijk
  const Lo = L + (m.hoger ?? 0);
  if (T >= w - 0.05) throw new Error('De conus is te groot voor deze wand. Kies een dikkere wand of een kleinere conus.');
  // begin van holte k en van de buitenkant van deel k + 1, allebei onderaan; de greep is een groef dikker
  const holteBij = (k) => BASIS + groef + w + k * (w + g + F), buitenBij = (k) => holteBij(k - 1) + g;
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
    const holte0 = holteBij(k - 1) - e2, buiten0 = buitenBij(k) + e2, dop = k === 1 && i.dop ? { d: holteBij(0) + i.dopSpeling + e2 } : null;
    const diep = dop ? naar(holte0 - i.klikGroef) : null, h0 = naar(holte0);
    if (!ok) return null;
    goed(h0, holte0 - vorigeLus.d0);
    const weg = [];
    const eind = overgebleven(h0.set, holte0, buiten0 + Math.max(T + F, c), 0.5, weg);
    if (!eind) return null;
    const kern = k === n - 1, top = kern ? L - kopHoogte(m) : L;
    // Waar een lijntje opraakt komt een hoogte vlak ervoor en vlak erna, zo blijven alle vlakken precies.
    const langs = (wat, lijn) => lijn.flatMap(([z, d], j) => {
      const [z1, d1] = lijn[j + 1] ?? [z, d];
      const tussen = d1 - d < 1e-9 ? [] : weg.flatMap((x) => [x - 5e-5, x + 5e-5]).filter((x) => x > d && x < d1).map((x) => z + ((x - d) * (z1 - z)) / (d1 - d))
        .filter((x) => x > z + 0.05 && x < z1 - 0.05).sort((x, y) => x - y);
      return [z, ...tussen.filter((x, q) => !q || x - tussen[q - 1] > 0.005)].map((x) => ({ wat, z: x, d: x === z ? d : d + ((d1 - d) * (x - z)) / (z1 - z) }));
    });
    const voor = [[0, holte0]], Lk = k === 1 ? Lo : L;
    if (dop) {
      const [g0, g1, g2, g3] = GROEF;
      voor.push([g0, holte0 + t * g0], [g1, diep.d], [g2, diep.d], [g3, holte0 + t * g3]);
    }
    if (Lk > L) voor.push([L - m.hals, holte0 + t * (L - m.hals)]);
    if (F > 0) voor.push([Lk - m.hals, holte0 + t * (L - m.hals)]);
    voor.push([Lk, holte0 + T + F]);
    const om = [[c, buiten0 + m.helling * c]];
    if (F > 0) om.push([m.hals, buiten0 + t * m.hals + F]);
    om.push([top, buiten0 + t * top + F]);
    // alle krimpmaten die in dit kanaal nodig zijn, oplopend, zodat elke rand een deel van de vorige is
    const vraag = [...langs('holte', voor).filter((v) => { if (v.d > diep?.d + 1e-9 || !diep) return true; v.set = diep.set; return false; }), ...langs('buiten', om)];
    const inGroef = dop ? [{ z: GROEF[1], d: diep.d, set: diep.set }, { z: GROEF[2], d: diep.d, set: diep.set }] : [];
    if (c > 0) vraag.push({ wat: 'voet', z: 0, d: buiten0 + c });
    if (dop) vraag.push({ wat: 'dop0', d: dop.d }, { wat: 'dop1', d: dop.d + 0.6 });
    if (dop && m.hoger) vraag.push({ wat: 'blok', d: dop.d + KLIK.dik + GELIJK.vrij });
    vraag.sort((x, y) => x.d - y.d);
    for (const v of vraag) { const r = naar(v.d); if (!r) return null; v.set = r.set; }
    const eerste = vraag.find((v) => v.wat === 'buiten');
    goed(eerste, eerste.d - holte0);
    const laatste = vraag[vraag.length - 1];
    vorigeLus.d0 = eerste.d;
    goed(laatste, laatste.d - eerste.d);
    if (!ok) return null;
    vorigeLus = lus(eerste.set, eerste.d); vorigeLus.d0 = eerste.d;
    const kies = (wat) => vraag.filter((v) => v.wat === wat).sort((x, y) => x.z - y.z);
    lagen.push({ holte: kies('holte').concat(inGroef).sort((x, y) => x.z - y.z), buiten: kies('buiten'), voet: kies('voet')[0] ?? eerste, dop: kies('dop0').concat(kies('dop1')), blok: vraag.find((v) => v.wat === 'blok') });
  }
  if (F > 0) {
    const eind = lagen[n - 2].buiten.at(-1), rest = naar(Math.max(d, eind.d + KERN_REST));
    const smalst = rest && lus(rest.set, rest.d); // nergens een hals dunner dan 2 x KERN_REST
    return rest && ok && enkelvoudig(smalst) && minstens(lus(eind.set, eind.d), smalst, KERN_REST - 0.02) ? { greep: greep.set, lagen, punt: null, c } : null;
  }
  const kop = buitenBij(n - 1) + e2 + T + F, punt = naar(Math.max(d, kop) + PUNT_KRIMP);
  if (!punt) return null;
  punt.set = set;
  goed(punt, 0);
  const rest = naar(d + KERN_REST);
  if (!rest || !enkelvoudig(lus(rest.set, rest.d))) return null;
  return ok ? { greep: greep.set, lagen, punt, c } : null;
}

// hoogtes van de groef in de greep: open, diep, diep, dicht. De neus van de lip valt erin met wat speling omhoog en omlaag.
const groefHoogtes = (g) => [KLIK.neus - g * KLIK.schuin - KLIK.slak, KLIK.neus - KLIK.slak, KLIK.neus + KLIK.vlak + KLIK.slak, KLIK.neus + KLIK.vlak + KLIK.slak + g * KLIK.schuin];

/** Zwakste weerstandsmoment (mm3) van een doorsnede, gat eraf. */
function moment(buiten, gat) {
  const som = (p) => p.reduce((s, [x, y], i) => {
    const [u, v] = p[(i + 1) % p.length], k = x * v - u * y;
    return [s[0] + k / 2, s[1] + ((x + u) * k) / 6, s[2] + ((y + v) * k) / 6, s[3] + ((x * x + x * u + u * u) * k) / 12, s[4] + ((y * y + y * v + v * v) * k) / 12, s[5] + ((x * v + 2 * x * y + 2 * u * v + u * y) * k) / 24];
  }, [0, 0, 0, 0, 0, 0]);
  const g = gat ? som(gat) : [0, 0, 0, 0, 0, 0], [A, X, Y, XX, YY, XY] = som(buiten).map((q, i) => q - g[i]), cx = X / A, cy = Y / A;
  let best = Infinity;
  for (let k = 0; k < 24; k++) {
    const c = Math.cos((k * Math.PI) / 24), s = Math.sin((k * Math.PI) / 24);
    const I = (XX - A * cx * cx) * c * c + (YY - A * cy * cy) * s * s + 2 * (XY - A * cx * cy) * s * c;
    best = Math.min(best, I / Math.max(...buiten.map((p) => Math.abs((p[0] - cx) * c + (p[1] - cy) * s))));
  }
  return best;
}
/** Newton aan de punt waarbij de zwakste plek breekt, alles uitgeschoven en de greep vast. Alleen om te vergelijken. */
function breekKracht(q, m, n) {
  let laagst = Infinity;
  for (let k = 0; k < n; k++) {
    const b = k ? q.lagen[k - 1].buiten.find((v) => v.z >= m.hals) : { set: q.greep, d: BASIS }, h = q.lagen[k]?.holte[0];
    const arm = m.totaal - (k ? k * m.slag + m.overlap + (m.hoger ?? 0) : 0);
    laagst = Math.min(laagst, (STERK.mpa * moment(lus(b.set, b.d), h && lus(h.set, h.d))) / arm);
  }
  return laagst;
}

/** Ligt lijn b overal minstens m binnen lijn a? */
function minstens(a, b, m) {
  const kijk = (p, l) => {
    for (const [x, y] of p) for (let i = 0, j = l.length - 1; i < l.length; j = i++) {
      const ax = l[j][0], ay = l[j][1], bx = l[i][0], by = l[i][1];
      // ligt het punt buiten de doos rond dit lijntje plus m, dan is het zeker ver genoeg (scheelt veel rekentijd)
      if ((x < ax - m && x < bx - m) || (x > ax + m && x > bx + m) || (y < ay - m && y < by - m) || (y > ay + m && y > by + m)) continue;
      const vx = bx - ax, vy = by - ay, px = x - ax, py = y - ay;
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
/** Afstand van een punt tot de rand van een veelhoek, negatief erbuiten. */
function diepIn(p, x, y) {
  let m = Infinity, in_ = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) {
    const [ax, ay] = p[j], vx = p[i][0] - ax, vy = p[i][1] - ay, t = Math.max(0, Math.min(1, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy || 1)));
    m = Math.min(m, Math.hypot(x - ax - t * vx, y - ay - t * vy));
    if (p[i][1] > y !== ay > y && x < (vx * (y - ay)) / vy + ax) in_ = !in_;
  }
  return in_ ? m : -m;
}
/** Middellijn van de grootste cirkel die in een veelhoek past: eerst grof zoeken, dan rond de beste plekken fijner. */
function dikte(p) {
  const o = omvang(p), N = 24;
  let sx = (o.x1 - o.x0) / N, sy = (o.y1 - o.y0) / N, best = [];
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { const x = o.x0 + (a + 0.5) * sx, y = o.y0 + (b + 0.5) * sy; best.push([diepIn(p, x, y), x, y]); }
  best = best.sort((a, b) => b[0] - a[0]).slice(0, 4);
  for (let k = 0; k < 7; k++, sx /= 2, sy /= 2) best = best.map((q) => [-1, 0, 1].flatMap((a) => [-1, 0, 1].map((b) => (a || b ? [diepIn(p, q[1] + (a * sx) / 2, q[2] + (b * sy) / 2), q[1] + (a * sx) / 2, q[2] + (b * sy) / 2] : q))).reduce((a, b) => (b[0] > a[0] ? b : a)));
  return 2 * Math.max(...best.map((q) => q[0]));
}
const breedte = (o) => Math.max(o.x1 - o.x0, o.y1 - o.y0);
const smal = (o) => Math.min(o.x1 - o.x0, o.y1 - o.y0);

function kiesMaat(eenheid, i, m) {
  // bij de automatische maat blijft er ook plek als de printer veel ruimer print
  const speelt = m.hals && i.maat === 'auto' ? (STOP.ruim / 2) * Math.hypot(1, m.helling) : 0;
  // de kern moet onder de kop dik genoeg zijn voor een stompe top
  const stomp = (q) => { const e = q && (q.punt ?? q.lagen.at(-1).buiten.at(-1)); return q && (dikte(lus(e.set, e.d)) >= (i.maat === 'auto' ? KOP.dik : KOP.eigen)) ? q : null; };
  const past = (f) => { const l = schaal(eenheid, f), q = stomp(kanalen(l, i, m)); return q && (!speelt || kanalen(l, i, m, speelt)) ? q : null; };
  const ruw = (f) => stomp(kanalen(schaal(eenheid, f), i, m, speelt)); // sneller zoeken met alleen de strengste stand
  const o1 = (f) => omvang(lus(schaal(eenheid, f), BASIS));
  let hi = 8;
  while (!ruw(hi) && hi < 600) hi *= 1.25;
  if (hi >= 600) throw new Error('Deze vorm heeft te fijne stukjes. Maak hem ronder of eenvoudiger.');
  let lo = hi / 1.25;
  for (let k = 0; k < 18; k++) { const q = (lo + hi) / 2; if (ruw(q)) hi = q; else lo = q; }
  let f = hi * 1.01;
  for (let k = 0; k < 20 && !past(f); k++) f *= 1.005;
  const minst = breedte(o1(f));
  if (i.maat !== 'auto') {
    if (i.maat < minst - 0.01) throw new Error(`Deze vorm past met ${i.schalen} schalen pas vanaf ${Math.ceil(minst)} mm breed.`);
    for (let k = 0; k < 30; k++) f *= i.maat / breedte(o1(f));
  } else {
    for (let k = 0; k < 30 && smal(o1(f)) < 22; k++) f *= 22.1 / smal(o1(f));
    // groter tot de zwakste plek genoeg kan hebben: dikker maken van de wand helpt veel minder
    if (m.hals) for (let k = 0, q = past(f); k < 60 && q && breekKracht(q, m, i.schalen) < STERK.doel; k++) q = past(f *= 1.02);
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
function deksel(net, r, omhoog) { vul(net, r.flatMap((l) => l.p.slice(0, -1)), omhoog); }
/** Vlakke veelhoek vullen. plat: dezelfde punten in twee maten, als het vlak niet liggend is. */
function vul(net, punten, omhoog, plat = punten) {
  const p = plat, v = p.map((_, i) => i), uit = [];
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
    if (beste < 0) {
      // ligt alles wat over is op een rechte lijn, dan zijn het platte driehoeken: die worden hieronder met hun buren verdeeld
      if (v.some((_, i) => Math.abs(kr(p[v[0]], p[v[i]], p[v[(i + 1) % v.length]])) > 1e-6)) throw new Error('Het vlak van deze vorm is niet te vullen.');
      beste = 1;
    }
    const n = v.length;
    uit.push([v[(beste + n - 1) % n], v[beste], v[(beste + 1) % n]]);
    v.splice(beste, 1);
  }
  uit.push([...v]);
  // drie punten op een rechte lijn geven een platte driehoek: samen met zijn buur aan de andere kant verdelen
  const groot = (t) => kr(...t.map((q) => p[q]));
  for (let keer = 0; keer < 20; keer++) {
    let anders = false;
    uit.forEach((t, i) => {
      if (groot(t) > 1e-4) return;
      for (let k = 0; k < 3; k++) {
        const [a, b, c] = [t[k], t[(k + 1) % 3], t[(k + 2) % 3]]; // over de zijde c-a heen
        const j = uit.findIndex((q, x) => x !== i && [0, 1, 2].some((e) => q[e] === a && q[(e + 1) % 3] === c));
        if (j < 0) continue;
        const d = uit[j].find((q) => q !== a && q !== c), n1 = [a, b, d], n2 = [b, c, d];
        if (Math.min(groot(n1), groot(n2)) <= Math.max(1e-9, Math.min(groot(t), groot(uit[j])))) continue;
        uit[i] = n1; uit[j] = n2; anders = true;
        return;
      }
    });
    if (!anders) break;
  }
  for (const t of uit) { const [a, b, c] = t.map((q) => punten[q]); omhoog ? net.tri(a, b, c) : net.tri(a, c, b); }
}

/** Steekt er een hoek van een veelhoek uit voorbij een cirkel van 1,5 mm die er nog in past? */
function steektUit(p) {
  return p.some((b, i) => {
    const a = p.at(i - 1), c = p[(i + 1) % p.length], t = Math.atan2((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1]));
    if (t < 0.4) return false; // flauwe bochten steken nooit uit
    for (let r = 0.75; r <= 0.75 + KOP.uit; r += 0.05) for (let k = 0; k < 72; k++) if (diepIn(p, b[0] + r * Math.cos((k * Math.PI) / 36), b[1] + r * Math.sin((k * Math.PI) / 36)) >= 0.74) return false;
    return true;
  });
}

/** Stompe kop van de kern: elke doorsnede is dezelfde vorm, kleiner, en de zijkant loopt bol naar binnen. Nooit naar buiten, dus zonder steun.
 *  Scherpe hoeken van de vorm (ster, maan) worden naar boven toe stomper. Is de rand niet vanuit een punt te zien
 *  (hart, poot, bliksem, klaver), of blijft er dan een scherpe hoek over, dan krimpt hij gelijkmatig en worden scherpe hoeken schuin afgesneden. Geeft de maten van de top terug. */
function stompeKop(net, eind, kop, L, loop) {
  // de holte eromheen loopt naar boven ook iets toe: elke doorsnede begint daarom loop per mm kleiner dan de kop
  const z0 = kop[0].p[0][2], basis = overgebleven(eind.set, eind.d, eind.d + loop * (L - z0), 0.5) ?? eind.set, dun = (z) => eind.d + loop * (z - z0);
  const rand0 = kop.map((l) => l.p[0]), p = lus(basis, dun(L)), n = p.length, o = omvang(p), dik = dikte(p);
  const zs = (u) => z0 + ((L - z0) * Math.sin(u * KOP.lang)) / Math.sin(KOP.lang);
  const klaar = (r) => { const q = omvang(r.map((l) => l.p[0])); return { breed: q.x1 - q.x0, diep: q.y1 - q.y0, dik: dikte(r.map((l) => l.p[0])) }; };
  const genoeg = Math.min(KOP.top, KOP.rest * dik);
  // het dikste punt van waaruit je de hele rand kunt zien
  let mid = null;
  const N = 48, cx = (o.x0 + o.x1) / 2, cy = (o.y0 + o.y1) / 2;
  for (let a = 1; a < N; a++) for (let b = 1; b < N; b++) {
    const x = o.x0 + ((o.x1 - o.x0) * a) / N, y = o.y0 + ((o.y1 - o.y0) * b) / N, v = diepIn(p, x, y);
    const score = v - 0.05 * Math.hypot(x - cx, y - cy); // liever dik, en bij gelijke dikte liever in het midden
    if (v < 0.3 || (mid && score <= mid.score)) continue;
    if (p.every(([u, w], i) => { const [r, s] = p[(i + 1) % n]; return (u - x) * (s - y) - (w - y) * (r - x) > 1e-6; })) mid = { x, y, score };
  }
  if (mid) {
    const w = [o.x1 - o.x0, o.y1 - o.y0], kort = Math.min(...w), langer = Math.min(1, Math.max(...w) / kort - 1);
    const doel = w.map((x) => Math.min(KOP.rest, Math.max(Math.cos(x === kort ? KOP.kort : KOP.kort + (KOP.lang - KOP.kort) * langer), KOP.top / x)));
    const samen = doel.map(() => Math.max(...doel));
    for (let k = 0; k < 14; k++) { // blijft de top te dun, of steekt hij door een holle zijkant, dan minder ver naar binnen
      const f = (k < 7 ? doel : samen).map((x) => x + ((KOP.rest - x) * (k % 7)) / 6), m = [mid.x, mid.y], eindig = p.map(() => 1);
      const top = (i) => [0, 1].map((c) => m[c] + (p[i][c] - m[c]) * f[c] * eindig[i]);
      for (let keer = 0; keer < 60; keer++) {
        const scherp = p.map((_, i) => { const a = top((i + n - 1) % n), b = top(i), c = top((i + 1) % n), u = [b[0] - a[0], b[1] - a[1]], v = [c[0] - b[0], c[1] - b[1]]; return Math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]) > (Math.PI * 87) / 180; });
        if (!scherp.some(Boolean)) break;
        scherp.forEach((x, i) => { if (x) eindig[i] *= 0.98; });
      }
      const ring_ = (u) => { const z = u === 1 ? L : zs(u), pt = lus(basis, dun(z)).map((q, i) => [...[0, 1].map((c) => { const e = f[c] * eindig[i], h = Math.acos(f[c]); return m[c] + (q[c] - m[c]) * (1 - ((1 - e) * (1 - Math.cos(u * h))) / (1 - f[c])); }), z]); return basis.map((l, i) => ({ id: l.id, p: [pt[i], pt[(i + 1) % n]] })); };
      const r = Array.from({ length: KOP.stap }, (_, q) => ring_((q + 1) / KOP.stap)), uit = klaar(r.at(-1));
      const erin = r.every((x) => { const l = x.map((q) => q.p[0]), m_ = loop * (l[0][2] - z0) - 1e-6; return l.every(([a, b]) => diepIn(rand0, a, b) >= m_) && rand0.every(([a, b]) => diepIn(l, a, b) <= -m_); });
      if (!erin || uit.dik < genoeg - 0.02 || steektUit(r.at(-1).map((l) => l.p[0]))) continue;
      ring(net, kop, r[0], true); muur(net, r, true); deksel(net, r.at(-1), true);
      return uit;
    }
  }
  // gelijkmatig krimpen, in stapjes van hooguit 0,1 mm
  // tot waar kan dat: smalle halzen (poot, klaver) moeten zelf ook minstens 1,2 mm dik blijven
  let kan = { set: eind.set, d: eind.d };
  while (kan.d < eind.d + dik / 2) {
    const d = kan.d + 0.1, set = overgebleven(kan.set, kan.d, d, 0.5), l = set && lus(set, d);
    if (!l || !enkelvoudig(l) || !minstens(lus(kan.set, kan.d), l, 0.09)) break;
    kan = { set, d };
  }
  const ver = Math.max(0, Math.min((dik * (1 - Math.cos(KOP.kort))) / 2, (dik - genoeg) / 2, kan.d - eind.d - 0.6)), stappen = Math.max(KOP.stap, Math.ceil(ver / 0.1)), rij = [{ set: eind.set, d: eind.d }];
  for (let k = 1; k <= stappen; k++) {
    const v = rij.at(-1), d = dun(zs(k / stappen)) + (ver * (1 - Math.cos((k / stappen) * KOP.kort))) / (1 - Math.cos(KOP.kort)), set = overgebleven(v.set, v.d, d, 0.5), l = set && lus(set, d);
    if (!l || !enkelvoudig(l) || !minstens(lus(v.set, v.d), l, (d - v.d) * 0.9)) break;
    rij.push({ set, d, u: k / stappen });
  }
  if (rij.length === 1) rij.push({ set: basis, d: dun(L), u: 1 });
  // scherpe hoeken: vanaf de tweede doorsnede een extra lijntje dat de hoek steeds verder afschuint
  const eerste = rij[2] && { ...rij[1], set: rij[2].set }, hoeken = [], dTop = rij.at(-1).d, l0 = eerste && lus(eerste.set, dTop);
  if (eerste) eerste.set.forEach((b, i) => {
    const a = eerste.set.at(i - 1), t = Math.atan2(a.dx * b.dy - a.dy * b.dx, a.dx * b.dx + a.dy * b.dy);
    if (t < ((180 - KOP.hoek) * Math.PI) / 180) return;
    // zit er een kort eindje aan een smalle uitloper (bliksem), dan de hele uitloper haaks afsnijden in plaats van alleen de hoek
    const m = eerste.set.length, kort = (j) => { const p = l0[(j + m) % m], q = l0[(j + 1 + m) % m]; return Math.hypot(p[0] - q[0], p[1] - q[1]) < 4; };
    const a2 = eerste.set[(i - 2 + m) % m], b2 = eerste.set[(i + 1) % m], tegen = (x, y) => x.dx * y.dx + x.dy * y.dy < -0.9;
    const [v, w] = kort(i - 1) && tegen(a2, b) ? [a2, b] : kort(i) && tegen(a, b2) ? [a, b2] : [a, b];
    const nx = w.dx - v.dx, ny = w.dy - v.dy, q = Math.hypot(nx, ny), hele = v !== a || w !== b;
    // zo diep dat het eind van de uitloper minstens 2 mm breed is, hooguit 32 mm
    const eind0 = l0[v === a ? i : (i - 1 + m) % m], breed = w.nx * eind0[0] + w.ny * eind0[1] - w.c - dTop, wig = Math.acos(Math.min(1, -(v.dx * w.dx + v.dy * w.dy)));
    const haaks = Math.min(32, Math.max(3, (2 - breed) / Math.max(1e-6, 2 * Math.tan(wig / 2))));
    hoeken.push({ a, b, hele, half: (Math.PI - t) / 2, diep: hele ? haaks : KOP.breed / 2 / Math.tan((Math.PI - t) / 2), l: { nx: nx / q, ny: ny / q, dx: ny / q, dy: -nx / q, id: `hoek ${b.id}` } });
  });
  // twee afgeschuinde hoeken aan hetzelfde korte lijntje: samen niet meer weghalen dan er is
  const diep0 = hoeken.map((h) => h.diep);
  hoeken.forEach((h, i) => hoeken.forEach((g, j) => {
    if (h.b !== g.a || h.hele || g.hele) return;
    const k = eerste.set.indexOf(h.b), p = l0[k], q = l0[(k + 1) % l0.length], deel = (0.85 * Math.hypot(p[0] - q[0], p[1] - q[1])) / (diep0[i] / Math.cos(h.half) + diep0[j] / Math.cos(g.half));
    if (deel < 1) { h.diep = Math.min(h.diep, diep0[i] * deel); g.diep = Math.min(g.diep, diep0[j] * deel); }
  }));
  const afschuinen = (set, d, diep) => set.map((l) => { const h = hoeken.find((q) => q.l.id === l.id); if (!h) return l; const p0 = hoekpunt(h.a, h.b, d); return { ...l, c: l.nx * p0[0] + l.ny * p0[1] - d + diep(h) }; });
  if (hoeken.length) {
    rij[1] = eerste;
    let nu = eerste.set.flatMap((l) => [...hoeken.filter((h) => h.b === l).map((h) => h.l), l]);
    const begin = [0.15, 0.08, 0.04, 0.02].find((x) => { // de eerste afschuining is klein: er mag dan nog geen ander lijntje verdwijnen
      const l = afschuinen(nu, rij[2].d, () => x);
      return enkelvoudig(lus(l, rij[2].d)) && overgebleven(l, rij[2].d, rij[2].d)?.length === l.length;
    });
    if (!begin) nu = eerste.set;
    for (let k = 2; k < rij.length; k++) {
      const { d, u } = rij[k], af = (1 - Math.cos(u * KOP.lang)) / (1 - Math.cos(KOP.lang));
      nu = afschuinen(nu, d, (h) => (k === 2 ? begin : Math.max(begin, h.diep * af)));
      const nieuw = overgebleven(nu, k === 2 ? d : rij[k - 1].d, d, 3);
      if (!nieuw || !enkelvoudig(lus(nieuw, d))) { rij.length = k; break; }
      nu = nieuw; rij[k] = { set: nu, d, u };
    }
  }
  let vorige = kop;
  rij.slice(1).forEach((v, k) => {
    const nu = rand(v.set, v.d, k === rij.length - 2 ? L : zs(v.u));
    nu.length > vorige.length ? ring(net, nu, vorige, false) : ring(net, vorige, nu, true);
    vorige = nu;
  });
  deksel(net, vorige, true);
  return klaar(vorige);
}

/** Gaten in een veelhoek: elk gat met een naad aan de rand vastmaken, daarna is het weer één lijn. */
function metGaten(rand, gaten) {
  let uit = rand;
  const kr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const over = (a, b, l) => l.some((c, i) => { const e = l[(i + 1) % l.length]; return c !== a && c !== b && e !== a && e !== b && kr(a, b, c) * kr(a, b, e) <= 0 && kr(c, e, a) * kr(c, e, b) <= 0; });
  const open = gaten.slice();
  while (open.length) {
    const paren = open.flatMap((g, n) => uit.flatMap((a, i) => g.map((b, j) => ({ n, i, j, a, b, l: Math.hypot(a[0] - b[0], a[1] - b[1]) })))).sort((x, y) => x.l - y.l);
    const k = paren.find((q) => !over(q.a, q.b, uit) && open.every((g) => !over(q.a, q.b, g)));
    if (!k) throw new Error('De dop van deze vorm is niet te maken.');
    const g = open.splice(k.n, 1)[0];
    uit = [...uit.slice(0, k.i + 1), ...g.slice(k.j), ...g.slice(0, k.j + 1), ...uit.slice(k.i)];
  }
  return uit;
}

// ---------- kliklippen op de dop ----------
/** Zoekt rustige stukken van de omtrek en geeft per lip de plekken langs de rand: op(x) = punt x mm naar buiten. */
function lipPlekken(set, d) {
  const n = set.length, p = lus(set, d), u = [0];
  p.forEach((a, i) => { const b = p[(i + 1) % n]; u.push(u[i] + Math.hypot(b[0] - a[0], b[1] - a[1])); });
  const rond = u[n], diepte = (x, y) => { let m = Infinity; p.forEach((a, i) => { const b = p[(i + 1) % n], vx = b[0] - a[0], vy = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * vx + (y - a[1]) * vy) / (vx * vx + vy * vy))); m = Math.min(m, Math.hypot(x - a[0] - t * vx, y - a[1] - t * vy)); }); return m; };
  const maak = (mid, breed) => {
    const van = (((mid - breed / 2) % rond) + rond) % rond, tot = van + breed, op = [];
    const opLijn = (s) => { const i = u.findIndex((q, k) => k < n && s >= q && s < u[k + 1]), l = set[i], a = p[i]; return { i, f: (x) => [a[0] + l.dx * (s - u[i]) - l.nx * x, a[1] + l.dy * (s - u[i]) - l.ny * x] }; };
    const a = opLijn(van), b = opLijn(tot % rond);
    op.push(a.f);
    let draai = 0;
    for (let k = 1; k <= n; k++) {
      const j = (a.i + k) % n, l = set[(j + n - 1) % n], r = set[j], s = u[j] + (j <= a.i ? rond : 0);
      if (s >= tot) break;
      const h = Math.asin(Math.max(-1, Math.min(1, l.dx * r.dy - l.dy * r.dx)));
      if (Math.abs(h) > 0.35 || l.dx * r.dx + l.dy * r.dy < 0) return null;
      draai += Math.abs(h);
      if (Math.abs(h) > 1e-6 && s - van > 0.1 && tot - s > 0.1) op.push((x) => hoekpunt(l, r, d - x));
    }
    op.push(b.f);
    if (draai > 1.1) return null;
    // achter de lip moet ruimte zijn om te veren, en de lip mag nergens anders de rand raken
    const achter = op.map((f) => f(-KLIK.dik - 0.6));
    if (achter.some(([x, y]) => diepte(x, y) < KLIK.dik + 0.5)) return null;
    for (let k = 0; k + 1 < op.length; k++) { const [a0, a1, b0, b1] = [op[k](0), op[k + 1](0), op[k](-KLIK.dik), op[k + 1](-KLIK.dik)]; if ((a1[0] - a0[0]) * (b1[0] - b0[0]) + (a1[1] - a0[1]) * (b1[1] - b0[1]) <= 0) return null; }
    return { op, draai, vlek: [...op.map((f) => f(0)), ...op.map((f) => f(-KLIK.dik)).reverse()] };
  };
  // twee lippen minstens 2 mm uit elkaar, langs hun hele omtrek: alleen hoeken vergelijken miste lippen die over elkaar heen lagen
  const naast = (P, Q) => P.every(([x, y]) => diepIn(Q, x, y) < -2);
  const over = (P, Q) => P.some((a, i) => { const b = P[(i + 1) % P.length]; return Q.some((c, j) => { const e = Q[(j + 1) % Q.length], kr = (p, q, r) => (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); return kr(a, b, c) * kr(a, b, e) <= 0 && kr(c, e, a) * kr(c, e, b) <= 0; }); });
  const ver = (a, b) => naast(a.vlek, b.vlek) && naast(b.vlek, a.vlek) && !over(a.vlek, b.vlek);
  for (const breed of KLIK.breed) {
    const lippen = [];
    for (let k = 0; k < KLIK.aantal; k++) {
      let best = null;
      for (let s = -0.45; s <= 0.45; s += 0.05) {
        const l = maak(((k + 0.5 + s) * rond) / KLIK.aantal, breed);
        if (l && lippen.every((q) => ver(q, l)) && (!best || l.draai + Math.abs(s) * 0.5 < best.score)) best = { ...l, score: l.draai + Math.abs(s) * 0.5 };
      }
      if (best) lippen.push(best);
    }
    if (lippen.length >= 3) return lippen;
  }
  return [];
}
/** Lip op hoogte z0 bouwen; geeft de omtrek van zijn voet terug (tegen de klok in). */
function lip(net, op, z0, dopSpeling, groef) {
  const uit = dopSpeling + groef - KLIK.vrij, { neus: z, vlak, schuin, dik } = KLIK;
  const vorm = [[0, 0], [0, z - uit * schuin], [uit, z], [uit, z + vlak], [-0.4, DOP_PEN], [-dik, DOP_PEN], [-dik, 0]];
  const kol = op.map((f) => vorm.map(([x, h]) => [...f(x), z0 + h]));
  for (let j = 0; j + 1 < kol.length; j++) for (let k = 0; k + 1 < vorm.length; k++) {
    const [a, b, c, e] = [kol[j][k], kol[j + 1][k], kol[j + 1][k + 1], kol[j][k + 1]];
    net.tri(a, b, c); net.tri(a, c, e);
  }
  vul(net, kol[0], true, vorm); vul(net, kol[kol.length - 1], false, vorm);
  return [...kol.map((k) => k[0]), ...kol.map((k) => k[vorm.length - 1]).reverse()];
}

// ---------- naam op de greep ----------
function naamPlan(set, i, L) {
  const s = naamStreken(i.naam);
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
    // holle bocht: het reliëf groeit daar naar elkaar toe en loopt door zichzelf als de bocht krapper is dan het reliëf dik
    const straal = (q.len + stukken[(k + stukken.length - 1) % stukken.length].len) / 2 / Math.max(1e-9, Math.abs(t));
    return { u: q.u, t: Math.abs(t) * (180 / Math.PI), krap: t < -1e-6 && straal < 2 * D };
  });
  const kromming = (mid, half) => {
    let som = 0, top = 0;
    for (const q of bocht) {
      let d = Math.abs(q.u - mid) % rond;
      d = Math.min(d, rond - d);
      if (d <= half) { som += q.t; top = Math.max(top, q.krap ? 90 : q.t); }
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
  const i = { ...STANDAARD, ...instellingen };
  for (const [k, [van, tot]] of Object.entries(INSTELBAAR)) {
    if (!Number.isFinite(i[k]) || i[k] < van - 1e-9 || i[k] > tot + 1e-9) throw new Error(`Kies voor ${k} een getal van ${String(Math.ceil(van * 1000) / 1000).replace('.', ',')} tot ${String(Math.floor(tot * 1000) / 1000).replace('.', ',')}.`);
  }
  const m = maten(i), naam = schoneNaam(i.naam);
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
  const L = m.schaalLengte, Lo = L + (m.hoger ?? 0), t = m.loop, tg = m.hoger ? (t * (L - m.hals)) / (Lo - m.hals) : t /* buitenkant van het buitenste deel */, e2 = (afwijking / 2) * Math.hypot(1, m.helling), n = i.schalen;
  const q = afwijking ? kanalen(lijnen, i, m, e2) : ketting;
  if (!q) throw new Error('Rekenproef met deze afwijking past niet in deze maat.');
  const delen = [];
  let plan = null, top = null;
  if (naam) plan = naamPlan(q.greep, { ...i, naam }, Lo);

  const r = (v) => rand(v.set, v.d, v.z);
  for (let k = 0; k < n; k++) {
    const net = new Net(), kern = k === n - 1;
    let voet, kop;
    if (k === 0) {
      const dOp = (z) => BASIS + e2 + (z < q.c ? q.c - z * (1 - tg) : tg * z);
      const randen = greepBuiten(net, q.greep, dOp, Lo, q.c, plan);
      voet = randen[0]; kop = randen[randen.length - 1];
    } else {
      const { buiten, voet: vt } = q.lagen[k - 1], b = buiten.map(r);
      for (let s = 0; s + 1 < b.length; s++) ring(net, b[s], b[s + 1], true);
      voet = b[0]; kop = b[b.length - 1];
      if (vt !== buiten[0]) { voet = r(vt); ring(net, b[0], voet, false); }
    }
    if (kern) {
      if (q.punt) {
        const r1 = rand(q.punt.set, q.punt.d, L), l1 = r1.map((l) => l.p[0]), o1 = omvang(l1);
        ring(net, kop, r1, true);
        deksel(net, r1, true);
        top = { breed: o1.x1 - o1.x0, diep: o1.y1 - o1.y0, dik: dikte(l1) };
      } else top = stompeKop(net, q.lagen[k - 1].buiten.at(-1), kop, L, m.loop * Math.hypot(1, m.helling));
      deksel(net, voet, false);
    } else {
      const h = q.lagen[k].holte.map(r);
      const z = q.lagen[k].holte;
      for (let s = 0; s + 1 < h.length; s++) z[s + 1].d < z[s].d ? ring(net, h[s + 1], h[s], true) : ring(net, h[s], h[s + 1], false);
      ring(net, kop, h[h.length - 1], true);
      ring(net, voet, h[0], false);
    }
    delen.push({ naam: k === 0 ? 'greep' : kern ? 'kern' : `schaal ${k + 1}`, soort: 'schaal', driehoeken: net.d });
  }

  const o = omvang(lus(q.greep, BASIS));
  let dopVerschuiving = null, klik = 0;
  if (i.dop) {
    const net = new Net(), V = q.greep, [a, b] = q.lagen[0].dop;
    // het schuine randje onder de dop is 0,4 mm kleiner: lijntjes die daar al weg zijn (punten van de maan) horen er niet meer bij
    const onder = overgebleven(V, BASIS + e2, BASIS + 0.4 + e2, 0.5) ?? V, rb = rand(onder, BASIS + 0.4 + e2, 0), r0 = rand(V, BASIS + e2, 0.4), r1 = rand(V, BASIS + e2, DOP_VOET);
    const lippen = lipPlekken(a.set, a.d);
    klik = lippen.length;
    deksel(net, rb, false);
    if (onder.length < V.length) { ring(net, r0, rb, false); muur(net, [r0, r1], true); } else muur(net, [rb, r0, r1], true);
    if (klik) {
      const voeten = lippen.map((l) => lip(net, l.op, DOP_VOET, i.dopSpeling, i.klikGroef)), blok = q.lagen[0].blok;
      if (blok) { // blokje waar de binnenste delen dicht op staan, even hoog als de lippen
        const b0 = rand(blok.set, blok.d, DOP_VOET), b1 = rand(blok.set, blok.d, DOP_VOET + DOP_PEN);
        muur(net, [b0, b1], true); deksel(net, b1, true); voeten.push(b0.map((l) => l.p[0]));
      }
      vul(net, metGaten(r1.flatMap((l) => l.p.slice(0, -1)), voeten.map((v) => v.reverse())), true);
    } else { // geen plek voor lippen: een volle pen om te lijmen
      const p0 = rand(a.set, a.d, DOP_VOET), p1 = rand(a.set, a.d, DOP_VOET + 5), p2 = rand(b.set, b.d, DOP_VOET + 6);
      ring(net, r1, p0, true);
      muur(net, [p0, p1], true);
      ring(net, p1, p2, true);
      deksel(net, p2, true);
    }
    // naast het model leggen, langs de smalle kant
    const w = o.x1 - o.x0 + 6, h = o.y1 - o.y0 + 6, lijn = lus(V, BASIS), naast = w <= h ? [1, 0] : [0, 1];
    let ver = Math.min(w, h);
    const vrij = (s) => minstens(lijn, lijn.map(([x, y]) => [x + naast[0] * s, y + naast[1] * s]), 5);
    if (2 * ver > i.bed) while (ver > 10 && vrij(ver - 1)) ver--; // schuin in elkaar leggen als het bed anders te klein is
    dopVerschuiving = naast.map((x) => x * ver);
    if (plan) dopVerschuiving = dopVerschuiving.map((x) => (x ? x + 2 * plan.D : 0));
    for (const p of new Set(net.d)) { p[0] += dopVerschuiving[0]; p[1] += dopVerschuiving[1]; }
    delen.push({ naam: 'dop', soort: 'dop', driehoeken: net.d });
  }
  const sterkte = breekKracht(ketting, m, n);
  const tekst = plan ? { naam, hoogte: plan.H, lengte: mm(plan.lang) } : null;
  return {
    instellingen: i, delen, tekst, dopVerschuiving,
    // buitenlijn onderaan in mm, in dezelfde stand als de STL; hij wijkt tot hoogte nergens meer dan verloop af
    aansluiting: { ...AANSLUITING, omtrek: lus(q.greep, BASIS + e2), vrij: !plan || Lo / 2 - plan.lang / 2 - 0.4 >= AANSLUITING.hoogte },
    waarschuwingen: [
      q.c < 0.2 && 'Wand onder 1,1 mm: het schuine randje onderaan is klein. Print met een goed afgestelde eerste laag, anders smelten de delen daar vast.',
      i.dop && !klik && 'De dop kan bij deze vorm niet klikken. Lijm hem vast, anders vallen de delen er onderaan uit.',
      m.hoger && !klik && 'Bij deze vorm heeft de dop geen lippen: dicht liggen de delen dan niet gelijk.',
      i.conus !== 'auto' && i.dop && 'Met een eigen conus is er geen vaste stop: print je printer ruimer dan gedacht, dan valt een deel eruit.',
      m.hals && sterkte < STERK.let && 'Deze maat is slank en breekt eerder. Kies een grotere maat, minder schalen of minder lengte.',
    ].filter(Boolean),
    maten: { ...m, breed: o.x1 - o.x0, diep: o.y1 - o.y0, minsteMaat: minst, voetrand: q.c, breekKracht: sterkte, klikLippen: klik, spits: false, top, puntHoogte: kopHoogte(m), omtrek: omtrek(lus(q.lagen[0].buiten[0].set, q.lagen[0].buiten[0].d)) },
  };
}
const omtrek = (p) => p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + Math.hypot(b[0] - a[0], b[1] - a[1]); }, 0);
/** Waar een losse stootplaat of handgreep op past: onderste stuk van de greepkoker, zonder naam of uitstulping. */
export const AANSLUITING = { hoogte: 34, verloop: 0.1 };
export const DOPMATEN = { voet: DOP_VOET, pen: DOP_PEN };
