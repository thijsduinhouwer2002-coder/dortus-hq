// Keurt een draaiende kling. Meet alleen aan het STL-bestand; van spiraal.js komen alleen de spoed en de twee assen.
// node toets-spiraal.js          alles
// node toets-spiraal.js kling    alleen regels waar dit woord in staat
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { pathToFileURL } from 'node:url';
import { ontwerp } from './ontwerp.js';
import { naarSTL } from './stl.js';
import { GRENS, doorsnede, ruimte, afstand3D, doorZichzelf, sorteer } from './toetsen.js';
import { spiraal, houding } from './spiraal.js';

const GELIJK = 0.01; // zelfde grens als toetsen.js: zoveel mm mag het klemvlak plaatselijk vrij liggen
const min = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const kruis = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const zBereik = (d) => { let a = Infinity, b = -Infinity; for (const p of d.p) { if (p[2] < a) a = p[2]; if (p[2] > b) b = p[2]; } return [a, b]; };
const draaiOm = (as, hoek) => { const c = Math.cos(hoek), s = Math.sin(hoek); return ([x, y, ...z]) => [as[0] + (x - as[0]) * c - (y - as[1]) * s, as[1] + (x - as[0]) * s + (y - as[1]) * c, ...z]; };

/** Driehoeken van een deel in lagen van H mm hoog, zodat een snede niet het hele deel hoeft af te lopen. */
const H = 2;
export function lagen(d) {
  if (d.lagen) return d.lagen;
  const l = [];
  for (const t of d.t) {
    const z = t.map((i) => d.p[i][2]);
    for (let k = Math.max(0, Math.floor(Math.min(...z) / H)); k <= Math.floor(Math.max(...z) / H); k++) (l[k] ??= []).push(t);
  }
  return (d.lagen = l);
}
function snee(d, z) {
  d.sneden ??= new Map();
  const k = z.toFixed(6);
  if (!d.sneden.has(k)) d.sneden.set(k, doorsnede({ p: d.p, t: lagen(d)[Math.floor(z / H)] ?? [] }, z));
  return d.sneden.get(k);
}
/** Kleinste afstand in de ruimte tussen a en b, met b h mm omhoog en meegedraaid. Laag voor laag; verder dan ver mm (hooguit 1,5) telt niet. */
export function afstand(a, b, { h = 0, draai = (q) => q, ver = 0.7, laag = () => true } = {}) {
  const p = b.p.map((q) => { const [x, y, z] = draai(q); return [x, y, z + h]; }), lb = [];
  for (const t of b.t) {
    const z = t.map((i) => p[i][2]);
    for (let k = Math.max(0, Math.floor((Math.min(...z) - ver) / H)); k <= Math.floor((Math.max(...z) + ver) / H); k++) (lb[k] ??= []).push(t);
  }
  let m = ver;
  lagen(a).forEach((t, k) => { if (lb[k] && m > 0 && laag(k)) m = Math.min(m, afstand3D({ p: a.p, t }, { p, t: lb[k] })); });
  return m;
}

/** Foute randen, platte driehoeken en inhoud. */
export function dicht(d) {
  const r = new Set();
  let fout = 0, inhoud = 0;
  for (const t of d.t) {
    const [a, b, c] = t.map((i) => d.p[i]);
    inhoud += dot(a, kruis(b, c)) / 6;
    if (new Set(t).size < 3 || Math.hypot(...kruis(min(b, a), min(c, a))) < 1e-9) fout++;
    for (let k = 0; k < 3; k++) { const s = t[k] * 1e8 + t[(k + 1) % 3]; if (r.has(s)) fout++; r.add(s); }
  }
  for (const s of r) if (!r.has((s % 1e8) * 1e8 + Math.floor(s / 1e8))) fout++;
  return { fout, inhoud };
}

/** Buitenkant en binnenkant van een koker, los van elkaar: zonder de vlakke randen onder en boven hangen ze niet meer samen. */
function schillen(d) {
  const [, L] = zBereik(d), wand = d.t.filter((t) => { const z = t.map((i) => d.p[i][2]); return !(Math.max(...z) < 1e-5 || Math.min(...z) > L - 1e-5); });
  const baas = d.p.map((_, i) => i), vind = (a) => { while (baas[a] !== a) a = baas[a] = baas[baas[a]]; return a; };
  for (const [a, b, c] of wand) { baas[vind(a)] = vind(b); baas[vind(b)] = vind(c); }
  const groep = new Map();
  for (const t of wand) { const s = vind(t[0]); groep.has(s) ? groep.get(s).push(t) : groep.set(s, [t]); }
  return [...groep.values()].map((t) => ({ p: d.p, t }));
}

/** Stukken van een volle doorsnede die overblijven als er rondom r mm af gaat. */
function stukken(l, r) {
  const X = l.map((p) => p[0]), Y = l.map((p) => p[1]), x0 = Math.min(...X), y0 = Math.min(...Y), b = Math.max(...X) - x0, h = Math.max(...Y) - y0;
  const st = Math.max(0.15, Math.max(b, h) / 400), nx = Math.ceil(b / st), ny = Math.ceil(h / st), g = new Uint8Array(nx * ny);
  for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
    const x = x0 + (i + 0.5) * st, y = y0 + (j + 0.5) * st;
    let m = Infinity, in_ = false;
    for (let k = 0, q = l.length - 1; k < l.length; q = k++) {
      const [ax, ay] = l[q], vx = l[k][0] - ax, vy = l[k][1] - ay, t = Math.max(0, Math.min(1, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy)));
      m = Math.min(m, Math.hypot(x - ax - t * vx, y - ay - t * vy));
      if (ay + vy > y !== ay > y && x < (vx * (y - ay)) / vy + ax) in_ = !in_;
    }
    g[i + j * nx] = in_ && m >= r ? 1 : 0;
  }
  let n = 0;
  for (let k = 0; k < g.length; k++) {
    if (!g[k]) continue;
    let groot = 0; const rij = [k]; g[k] = 0;
    while (rij.length) { const q = rij.pop(), x = q % nx; groot++; for (const [w, ok] of [[q - 1, x > 0], [q + 1, x < nx - 1], [q - nx, q >= nx], [q + nx, q < g.length - nx]]) if (ok && g[w]) { g[w] = 0; rij.push(w); } }
    if (groot * st * st > 0.3) n++;
  }
  return n;
}

/** Schuift deel b uit deel a, met draaien erbij. De stand is hoogte h plus een eigen draaihoek. */
function uitdraaien(a, b, { spoed, as }, nr) {
  const [, L] = zBereik(a), rand = 0.45; // boven het schuine randje onderaan
  const gat = (h, z, hoek) => ruimte(snee(a, z).lussen[1], snee(b, z - h).lussen[0].map(draaiOm(as, hoek)));
  const hoogtes = (h, n) => [h + rand, L - 0.05, ...Array.from({ length: n }, (_, k) => h + rand + ((L - 0.05 - h - rand) * (k + 1)) / (n + 1))];
  const minste = (h, extra = 0, n = 6) => Math.min(...hoogtes(h, n).map((z) => gat(h, z, spoed * h + extra)));
  const einde = L - rand - 0.1;
  // elke mm van de weg; de ruimte verandert per mm hooguit 0,02 mm, dus daartussen kan niets gemist worden
  let vrij = 0, vast = null;
  for (let h = 0; h <= einde; h++) { if (minste(h) <= 0) { vast = h; break; } vrij = h; }
  if (vast === null) return { slag: null, overlap: 0, valt: true };
  if (vast === 0) return { slag: 0, overlap: L, vastgelopen: true };
  for (let k = 0; k < 14; k++) { const h = (vrij + vast) / 2; if (minste(h) <= 0) vast = h; else vrij = h; }
  const slag = (vrij + vast) / 2;

  // Voorbij de stop: ook met een beetje terug- of doordraaien mag hij er niet door
  let valt = false;
  for (let h = slag + 0.5; h <= einde; h += 3) for (let g = -6; g <= 6; g += 1) if (minste(h, (g * Math.PI) / 180, 1) >= 0) valt = true;
  // Hoeveel graden kan hij onderweg los heen en weer? En ligt de juiste hoek daar steeds binnen?
  const speelruimte = [0, 0.25, 0.5, 0.75, 0.98].map((f) => [-1, 1].map((kant) => {
    let goed = 0, fout = Math.PI / 4;
    if (minste(slag * f, kant * fout, 2) > 0) return Infinity;
    for (let k = 0; k < 14; k++) { const x = (goed + fout) / 2; if (minste(slag * f, kant * x, 2) > 0) goed = x; else fout = x; }
    return (goed * 180) / Math.PI;
  }));
  // Zonder draaien: hoe ver komt hij dan recht omhoog?
  let recht = 0;
  while (recht < slag && Math.min(...hoogtes(recht, 4).map((z) => gat(recht, z, 0))) > 0) recht += 0.5;
  // Ligt hij aan het eind rondom aan, over de hele overlap?
  let vrijst = 0;
  for (let k = 0; k <= 6; k++) vrijst = Math.max(vrijst, gat(slag, slag + rand + ((L - 0.05 - slag - rand) * k) / 6, spoed * slag));
  // In de ruimte gemeten op drie standen, voor elk paar andere, en vlak voor de stop. Elke stand kijkt naar een derde van
  // de lagen, samen dus naar het hele deel. Dit komt bovenop de meting per mm hierboven.
  const ruimte3D = [0.06 + 0.06 * nr, 0.5 + 0.06 * nr, 0.98].map((f, j) => afstand(a, b, { h: slag * f, draai: draaiOm(as, spoed * slag * f), laag: (k) => k % 3 === j }));
  return { slag, overlap: L - slag, valt, vrijst, recht, speelruimte, ruimte3D };
}

/** Dop onder de greep: ruimte in rust, en wat hem tegenhoudt als je hem eraf trekt, recht of draaiend. */
function dopMeten(greep, dop, { spoed, as, dopAs, dopVoet }) {
  const [, hoog] = zBereik(dop), schuif = (l) => l.map(([x, y]) => [x + as[0] - dopAs[0], y + as[1] - dopAs[1]]);
  const zs = Array.from({ length: 40 }, (_, k) => dopVoet + 0.05 + ((hoog - dopVoet - 0.1) * k) / 39), lippen = snee(dop, dopVoet + 1.0137).lussen.length;
  const los = (neer, hoek) => Array.from({ length: lippen }, (_, n) => Math.min(...zs.map((z) => {
    const l = snee(dop, z).lussen[n], g = z - dopVoet - neer;
    return l && g > 0.01 ? ruimte(snee(greep, g).lussen[1], schuif(l).map(draaiOm(as, hoek))) : Infinity;
  })));
  const pen = Math.min(...snee(dop, dopVoet + 1.0137).lussen.map((l) => ruimte(snee(greep, 1.0137).lussen[1], schuif(l))));
  let houdt = Infinity;
  for (const spoedje of [0, -spoed]) {
    const g = Array.from({ length: 8 }, (_, k) => los(0.5 * (k + 1), spoedje * 0.5 * (k + 1)));
    for (let n = 0; n < lippen; n++) houdt = Math.min(houdt, -Math.min(...g.map((x) => x[n])));
  }
  return { lippen, pen, rust: Math.min(...los(0, 0)), houdt };
}

/** Alle toetsen op een bestand. nodig: instellingen van het ontwerp, s: { spoed, as, dopAs, dopVoet } */
export function toetsSpiraal(bytes, nodig, s) {
  const fouten = [], meet = {}, eis = (ok, t) => { if (!ok) fouten.push(t); };
  const { schalen, rest, alle } = sorteer(bytes);
  eis(schalen.length === nodig.schalen && rest.length === (nodig.dop ? 1 : 0), `aantal delen: ${schalen.length} + ${rest.length}`);

  // 1. elk deel dicht, nergens door zichzelf, op het bed
  meet.inhoud = 0;
  alle.forEach((d, n) => {
    const { fout, inhoud } = dicht(d);
    meet.inhoud += inhoud;
    eis(fout === 0 && inhoud > 0, `deel ${n + 1} niet dicht: ${fout} foute randen of platte driehoeken`);
    eis(Math.abs(zBereik(d)[0]) < 1e-6, `deel ${n + 1} zweeft boven het bed`);
  });
  if (fouten.length) return { ok: false, fouten, meet };
  alle.forEach((d, n) => { const x = lagen(d).reduce((m, t) => m + doorZichzelf({ p: d.p, t }), 0); eis(x === 0, `deel ${n + 1} loopt door zichzelf heen: ${x} plekken`); });

  const L = zBereik(schalen[0])[1], zs = [0.0007, 0.31, ...Array.from({ length: 24 }, (_, k) => ((k + 0.513) * L) / 24), L - 0.0007];
  schalen.forEach((d, k) => zs.forEach((z) => { const q = snee(d, z); eis(!q.open && q.lussen.length === (k === schalen.length - 1 ? 1 : 2), `deel ${k + 1} heeft op ${z.toFixed(2)} mm ${q.lussen.length} randen`); }));
  if (fouten.length) return { ok: false, fouten: fouten.slice(0, 5), meet };

  // 2. los in geprinte stand, in de ruimte gemeten
  meet.speling = Math.min(...schalen.slice(1).map((d, k) => Math.min(afstand(schalen[k], d), ...zs.map((z) => ruimte(snee(schalen[k], z).lussen[1], snee(d, z).lussen[0])))));
  eis(meet.speling >= nodig.speling - GRENS.meet, `speling ${meet.speling.toFixed(4)} mm, gevraagd ${nodig.speling}`);

  // 3. uitschuiven met draaien
  const u = schalen.slice(0, -1).map((d, k) => uitdraaien(d, schalen[k + 1], s, k % 7));
  meet.overlap = Math.min(...u.map((x) => x.overlap));
  eis(!u.some((x) => x.vastgelopen), 'een deel loopt meteen vast');
  eis(!u.some((x) => x.valt), 'een deel kan aan de bovenkant uit het vorige');
  if (u.every((x) => x.slag)) {
    eis(meet.overlap >= nodig.overlap - 0.05, `klemt over ${meet.overlap.toFixed(1)} mm, gevraagd ${nodig.overlap}`);
    // de vaste stop hoort overal op dezelfde hoogte te zitten; eerder vastlopen is een botsing onderweg
    const [kort, lang] = [Math.min(...u.map((x) => x.slag)), Math.max(...u.map((x) => x.slag))];
    eis(lang - kort < 1, `een deel loopt onderweg vast: het ene schuift ${kort.toFixed(1)} mm, het andere ${lang.toFixed(1)} mm`);
    if (nodig.slag) eis(Math.abs(kort - nodig.slag) < 1.5, `schuift ${kort.toFixed(1)} mm in plaats van ${nodig.slag.toFixed(1)}`);
    meet.vrijst = Math.max(...u.map((x) => x.vrijst));
    eis(meet.vrijst < GELIJK, `klemvlak ligt niet overal aan: ${meet.vrijst.toFixed(3)} mm`);
    meet.onderweg = Math.min(...u.flatMap((x) => x.ruimte3D));
    eis(meet.onderweg > 0, 'delen raken elkaar tijdens het uitdraaien');
    meet.los = Math.max(...u.flatMap((x) => x.speelruimte.flat()));
    eis(u.every((x) => x.speelruimte.flat().every((g) => g > 0)), 'de draaihoek ligt onderweg niet vrij');
    eis(meet.los < 20, 'de vorm dwingt het draaien niet af: hij kan los rondtollen');
    meet.recht = Math.max(...u.map((x) => x.recht)); // zover komt hij zonder draaien
    eis(meet.recht < meet.overlap + 25, `schuift ook ${meet.recht.toFixed(0)} mm zonder draaien`);
    meet.lengte = L + u.reduce((a, x) => a + x.slag, 0);
    meet.graden = (Math.abs(s.spoed) * (meet.lengte) * 180) / Math.PI;
  }

  // 4. wand, haaks op het schuine vlak gemeten; de volle kern moet na 0,4 mm afpellen een geheel zijn
  meet.wand = Infinity;
  schalen.slice(0, -1).forEach((d, k) => {
    const q = schillen(d);
    eis(q.length === 2, `deel ${k + 1} heeft geen losse binnen- en buitenkant`);
    if (q.length === 2) meet.wand = Math.min(meet.wand, afstand(...q, { ver: 1.5 }));
  });
  eis(meet.wand >= GRENS.wand - GRENS.meet, `wand ${meet.wand.toFixed(3)} mm`);
  for (const z of [0.0007, L / 2, L - 0.0007]) { const n = stukken(snee(schalen.at(-1), z).lussen[0], GRENS.wand / 2); eis(n === 1, `kern heeft op ${z.toFixed(1)} mm ${n} stukken dikker dan 0,8 mm`); }

  // 5. overhang van elke driehoek, 0 = rechtop
  meet.overhang = 0;
  for (const d of alle) for (const t of d.t) {
    const [a, b, c] = t.map((i) => d.p[i]);
    if (a[2] < 1e-6 && b[2] < 1e-6 && c[2] < 1e-6) continue;
    const n = kruis(min(b, a), min(c, a));
    meet.overhang = Math.max(meet.overhang, (Math.asin(Math.max(-1, Math.min(1, -n[2] / Math.hypot(...n)))) * 180) / Math.PI);
  }
  eis(meet.overhang <= GRENS.overhang, `overhang ${meet.overhang.toFixed(1)} graden`);

  // 6. past op de printer
  meet.bed = [0, 1].map((c) => { let a = Infinity, b = -Infinity; for (const d of alle) for (const p of d.p) { a = Math.min(a, p[c]); b = Math.max(b, p[c]); } return b - a; });
  eis(meet.bed.every((x) => x <= nodig.bed) && L <= nodig.maxHoogte + 0.001, `past niet: ${meet.bed.map((x) => x.toFixed(0)).join(' x ')} x ${L.toFixed(0)}`);

  // 7. dop
  if (rest[0]) {
    const los = afstand(schalen[0], rest[0], { ver: 1.5 }), d = dopMeten(schalen[0], rest[0], s);
    Object.assign(meet, { dop: d.pen, klik: d.houdt, lippen: d.lippen });
    eis(los > 1, `dop ligt ${los.toFixed(2)} mm van de greep`);
    eis(d.pen > 0.05 && d.pen < 0.3, `dop heeft ${d.pen.toFixed(3)} mm ruimte in de greep`);
    eis(d.lippen >= 3 && d.rust > -0.12, `dop zit klem voor hij klikt: ${d.rust.toFixed(2)} mm, ${d.lippen} lippen`);
    eis(d.houdt >= 0.1, `dop houdt niet: neus grijpt ${d.houdt.toFixed(2)} mm`);
  }
  return { ok: !fouten.length, fouten, meet };
}


// ---------- de proeven ----------
const KAT = [[0, -1], [0.7, -0.8], [1, -0.1], [0.95, 0.95], [0.4, 0.6], [-0.4, 0.6], [-0.95, 0.95], [-1, -0.1], [-0.7, -0.8]];
const VORM = ['kling', 'ster', 'zeshoek', 'hart', 'klaver', 'maan', 'poot', 'bliksem', 'boom', 'tekening'];
const KORT = { vorm: 'kling', schalen: 3, lengte: 400 };
const MODELLEN = [
  ...VORM.map((vorm) => ({ c: { vorm, ...(vorm === 'tekening' ? { punten: KAT } : {}) } })),
  { c: { vorm: 'kling', draai: -90 } },            // andere kant op
  { c: { vorm: 'kling', draai: 160 } },            // bijna het meeste dat kan
  { c: { vorm: 'kling', naam: 'EMMA' } },
  { c: { vorm: 'ster', naam: 'Noor' } },
  { c: { vorm: 'kling', schalen: 4, lengte: 450 } }, // maat voor een kind
  { c: { vorm: 'zeshoek', schalen: 8, lengte: 1000 } },
  { c: { vorm: 'kling', speling: 0.3 } },
  { c: { vorm: 'ster', speling: 0.5, schalen: 5, lengte: 600 } },
  { c: { vorm: 'hart', wand: 0.9, schalen: 4, lengte: 450 } },
  // een printer die krapper of ruimer print dan ingesteld
  ...['kling', 'ster'].flatMap((vorm) => [-0.1, 0.1, 0.3].map((af) => ({ af, c: { vorm } }))),
];
const KAPOT = ['gat', 'spoed', 'recht', 'spiegel', 'as', 'raakt', 'dun', 'steil', 'eruit', 'zelf', 'dop'];

function voer(t) {
  if (t.kapot) return kapot(t.kapot);
  const t0 = performance.now(), o = spiraal(t.c, { afwijking: t.af ?? 0 }), bytes = naarSTL(o.delen), sec = (performance.now() - t0) / 1000, i = o.instellingen, af = t.af ?? 0;
  const r = toetsSpiraal(bytes, { ...i, speling: i.speling + af, ...(af > 0.2 ? { overlap: 8 } : af ? {} : { slag: o.maten.slag }) }, o.spiraal);
  // bij 0,3 mm ruimer zit de pen van de dop ook 0,3 losser, net als bij de rechte kling; of hij houdt wordt apart gemeten
  if (af > 0.2) { r.fouten = r.fouten.filter((f) => !f.startsWith('dop heeft')); r.ok = !r.fouten.length; }
  const h = houding(o, i.schalen - 1, 1); // wat het scherm laat zien moet de gemeten uitgeschoven stand zijn
  if (!af && r.meet.lengte && Math.abs(h.omhoog + o.maten.schaalLengte - r.meet.lengte) > 6) { r.fouten.push('houding() klopt niet met de gemeten lengte'); r.ok = false; }
  return { ...r, sec, mb: bytes.length / 1e6, schuin: o.spiraal.schuin, perDeel: o.spiraal.perDeel };
}

/** Expres kapotte modellen: elke toets moet ze ook echt afkeuren. */
function kapot(k) {
  const o = k === 'recht' ? null : spiraal(KORT, { afwijking: { dun: 0.5, eruit: 0.7 }[k] ?? 0 });
  const goed = o ?? spiraal(KORT), s = goed.spiraal, d = (o ?? ontwerp(KORT)).delen, nodig = { ...goed.instellingen, slag: goed.maten.slag }, punten = (q) => new Set(q.driehoeken);
  const verdraai = (q, f) => { for (const p of punten(q)) { const [x, y] = draaiOm(s.as, f(p[2]))(p); p[0] = x; p[1] = y; } };
  let verwacht;
  if (k === 'gat') { d[1].driehoeken.splice(300, 3); verwacht = 'niet dicht'; }
  // binnenste deel 3% meer spoed: past in geprinte stand nog net, maar loopt onderweg vast
  if (k === 'spoed') { verdraai(d[2], (z) => 0.03 * s.spoed * (z - goed.maten.schaalLengte / 2)); nodig.speling = 0; verwacht = 'vast|schuift'; }
  if (k === 'recht') { s.dopAs = [s.as[0] + d.length, s.as[1]]; nodig.dop = false; d.pop(); verwacht = 'vast|schuift'; }
  if (k === 'spiegel') { s.spoed = -s.spoed; verwacht = 'vast|schuift'; }
  if (k === 'as') { s.as = [s.as[0] + 2, s.as[1]]; nodig.dop = false; d.pop(); verwacht = 'vast|schuift'; }
  if (k === 'raakt') { for (const p of punten(d[1])) p[0] += 0.7; verwacht = 'speling 0.0|speling -'; }
  if (k === 'dun') { nodig.speling = 0.9; verwacht = 'wand 0.'; }
  if (k === 'steil') { for (const q of d) for (const p of punten(q)) p[2] *= 0.5; verwacht = 'overhang'; }
  if (k === 'eruit') { nodig.speling = 1.1; verwacht = 'kan aan de bovenkant uit'; }
  if (k === 'zelf') { // een punt van de buitenkant dwars door de wand heen getrokken
    const ver = (p) => Math.hypot(p[0] - s.as[0], p[1] - s.as[1]), [x, y, z] = [...punten(d[1])].filter((p) => p[2] > 50 && p[2] < 60).reduce((a, p) => (ver(p) > ver(a) ? p : a));
    for (const p of punten(d[1])) if (Math.hypot(p[0] - x, p[1] - y, p[2] - z) < 1e-6) { p[0] += (s.as[0] - x) * 0.3; p[1] += (s.as[1] - y) * 0.3; }
    verwacht = 'door zichzelf'; }
  if (k === 'dop') { for (const p of punten(d.at(-1))) if (p[2] > s.dopVoet + 0.01) { p[0] = s.dopAs[0] + (p[0] - s.dopAs[0]) * 0.94; p[1] = s.dopAs[1] + (p[1] - s.dopAs[1]) * 0.94; } verwacht = 'dop houdt niet'; }
  const r = toetsSpiraal(naarSTL(d), nodig, s);
  return { ok: !r.ok && r.fouten.some((f) => verwacht.split('|').some((v) => f.includes(v))), fouten: r.fouten, meet: {}, verwacht };
}

const weigert = (inst, stuk) => { try { spiraal(inst); return false; } catch (e) { return e.message.includes(stuk); } };

if (workerData === 'toets-spiraal') { // niet als een andere toets dit bestand in zijn eigen werker leent
  parentPort.on('message', ({ n, t }) => {
    let r;
    try { r = voer(t); } catch (e) { r = { ok: false, fouten: [e.message], meet: {} }; }
    parentPort.postMessage({ n, r });
  });
} else if (isMainThread && process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const naam = (t) => (t.kapot ? `kapot ${t.kapot}` : `${t.af ? `printer ${t.af > 0 ? '+' : ''}${t.af} ` : ''}${JSON.stringify({ ...t.c, punten: undefined }).replace(/["{}]/g, '')}`);
  const kies = process.argv.slice(2), taken = [...MODELLEN, ...KAPOT.map((kapot) => ({ kapot }))].filter((t) => !kies.length || kies.some((w) => naam(t).includes(w)));
  const f = (x, d = 1) => (Number.isFinite(x) ? x.toFixed(d) : '-').padStart(5), start = performance.now();
  let volgende = 0, klaar = 0, mis = 0;
  console.log('draai per deel / schuinte / speling / kleinste ruimte onderweg / overlap / lengte / wand / overhang / los heen en weer / recht omhoog vast na / rekentijd / bestand');
  await new Promise((af) => {
    for (let k = 0; k < Math.max(1, Math.min(4, availableParallelism() - 1, taken.length)); k++) {
      const w = new Worker(new URL(import.meta.url), { workerData: 'toets-spiraal' }), geef = () => (volgende < taken.length ? w.postMessage({ n: volgende, t: taken[volgende++] }) : w.terminate());
      w.on('message', ({ n, r }) => {
        const m = r.meet, t = taken[n];
        if (!r.ok) mis++;
        console.log(`${r.ok ? 'goed' : 'FOUT'} ${naam(t).padEnd(44)} ${t.kapot ? `afgekeurd op: ${r.fouten.slice(0, 4).join('; ')}` : `${f(r.perDeel, 0)}° ${f(r.schuin)}° ${f(m.speling, 3)} ${f(m.onderweg, 3)} ${f(m.overlap)} mm ${f(m.lengte, 0)} mm ${f(m.wand, 2)} ${f(m.overhang)}° ${f(m.los)}° ${f(m.recht)} mm ${f(r.sec)} s ${f(r.mb, 0)} MB${r.ok ? '' : '  ' + r.fouten.join('; ')}`}`);
        geef();
        if (++klaar === taken.length) af();
      });
      geef();
    }
  });
  if (!kies.length || kies.includes('weiger')) for (const [ok, wat] of [
    [weigert({ vorm: 'rond' }, 'rond'), 'ronde kling wordt geweigerd'],
    [weigert({ vorm: 'ster', draai: 300 }, 'Kies hooguit'), 'te veel draai wordt geweigerd, met het getal dat wel kan'],
    [weigert({ draai: 3 }, 'minstens 10'), 'te weinig draai wordt geweigerd'],
    [weigert({ draai: 'veel' }, 'getal'), 'geen getal wordt geweigerd'],
    [weigert({ lengte: 1500 }, 'hoog'), 'te lang voor de printer wordt geweigerd'],
  ]) { if (!ok) mis++; console.log(`${ok ? 'goed' : 'FOUT'} ${wat}`); }
  console.log(`${taken.length} modellen, ${mis} fout, ${f((performance.now() - start) / 1000, 0).trim()} s`);
  process.exit(mis ? 1 : 0);
}
