// Draaiende kling: dezelfde delen als ontwerp.js, maar elke laag is een stukje verder gedraaid.
//
// Waarom dit schuift: elk deel heeft precies dezelfde spoed (graden per mm). Schuift een deel h mm omhoog en
// draait het daarbij spoed * h mee, dan ziet elke laag eruit als bij de rechte kling, alleen gedraaid.
// Wand, spleet en vaste stop blijven dus gelijk. Het is een schroef: recht omhoog trekken kan niet.
//
// Wat wel verandert: een gedraaid vlak staat schuin. Een wand die in de laag w mm dik is, is dan nog
// w * cos(schuinte) dik, en de spleet ook. Daarom gaan wand, speling en marge vooraf door cos(schuinte).
import { ontwerp, STANDAARD, DOPMATEN } from './ontwerp.js';

export const SPIRAAL = {
  draai: 'auto',  // graden over de hoogte van een deel. Negatief draait de andere kant op
  liefst: 120,    // bij 'auto': zoveel, of minder als de vorm dat niet aankan
  schuinTot: 21,  // zo schuin mag een vlak door het draaien worden. De groef voor de dop hangt zelf al 38 graden, samen blijft dat onder 50
  zichtbaar: 1,   // zoveel mm moet de rand minstens uit het rond liggen, anders zie je niets draaien
};
// Fijnheid van het net in mm: hoogte van een strook, breedte van een vakje. Een draaiend vlak is krom, elk vakje is plat.
// Onderaan en bovenaan ligt het klemvlak van de vaste stop: daar fijner.
const NET = { hoog: 2, breed: 2.5, klem: { hoog: 1, breed: 1.25 } };
const RAND = Math.tan((48 * Math.PI) / 180); // het schuine randje onderaan (45 graden) wordt zoveel steiler dat het met draai erbij hieronder blijft
const REST = 0.015; // extra speling voor die platte vakjes
const TUSSEN = 5;    // mm tussen greep en dop op het bed

/** Zelfde instellingen en uitkomst als ontwerp(), met draai erbij. */
export function spiraal(instellingen = {}, { afwijking = 0 } = {}) {
  const { draai: keuze = SPIRAAL.draai, ...rest } = instellingen, auto = keuze === 'auto';
  let draai = auto ? SPIRAAL.liefst : keuze;
  if (!Number.isFinite(draai)) throw new Error('Vul een getal in bij draai.');
  if (Math.abs(draai) < 10) throw new Error('Kies minstens 10 graden draai, of neem de rechte kling.');
  // een dikkere wand maakt de kling groter en dus schuiner, daarom een paar rondes
  let cos = 1, recht, vorm;
  for (let ronde = 0; ; ronde++) {
    if (ronde > 12) throw new Error('Deze draai past niet bij deze vorm. Kies minder draai.');
    [recht, cos] = proef(rest, cos);
    vorm = meet(recht, draai);
    if (vorm.uitRond < SPIRAAL.zichtbaar) throw new Error('Deze vorm is rond, daar zie je niets aan draaien. Kies een vorm met hoeken.');
    if (vorm.schuin > SPIRAAL.schuinTot) {
      const kan = Math.floor((Math.abs(draai) * Math.tan(rad(SPIRAAL.schuinTot))) / Math.tan(rad(vorm.schuin)));
      if (!auto) throw new Error(`Zoveel draai kan deze vorm niet hebben: de wand hangt dan ${Math.ceil(vorm.schuin)} graden over. Kies hooguit ${kan} graden.`);
      draai = kan;
      continue;
    }
    const nodig = Math.cos(rad(vorm.schuin));
    if (nodig >= cos - 1e-4) break;
    cos = nodig - 5e-4;
  }
  const { as, spoed } = vorm, voet = DOPMATEN.voet;
  const o = afwijking ? ontwerp(ruimer(rest, cos), { afwijking: afwijking / cos }) : recht;
  const straal = o.delen.filter((d) => d.soort !== 'dop').reduce((m, d) => d.driehoeken.reduce((q, p) => Math.max(q, Math.hypot(p[0] - as[0], p[1] - as[1])), m), 0);
  const dopAs = o.dopVerschuiving && naast(o.aansluiting.omtrek, as, straal, spoed);
  const steil = 1 / (RAND - Math.tan(rad(vorm.schuin))), net = { hals: o.maten.hals, L: o.maten.schaalLengte };
  const delen = o.delen.map((d) => {
    if (d.soort !== 'dop') return { ...d, driehoeken: draaiNet(randje(d.driehoeken, o.maten.voetrand, steil), as, as, spoed, 0, net) };
    const van = [as[0] + o.dopVerschuiving[0], as[1] + o.dopVerschuiving[1]];
    return { ...d, driehoeken: draaiNet(randje(d.driehoeken, 0.4, steil), van, dopAs, spoed, voet, net) }; // de pen begint op de onderkant van de greep
  });
  const { speling, wand, marge, dopSpeling } = { ...STANDAARD, ...rest };
  return {
    ...o, delen,
    instellingen: { ...o.instellingen, speling, wand, marge, dopSpeling, draai },
    dopVerschuiving: dopAs && [dopAs[0] - as[0], dopAs[1] - as[1]],
    aansluiting: { ...o.aansluiting, spoed, as, straal }, // een losse greep moet een even hard gedraaid gat hebben, of een rond gat
    maten: { ...o.maten, breed: 2 * straal, diep: 2 * straal },
    spiraal: { spoed, as, dopAs, dopVoet: voet, schuin: vorm.schuin, perDeel: draai, perSlag: graad(spoed * o.maten.slag), uitgeschoven: graad(spoed * o.maten.totaal) },
  };
}

/** Plek voor de dop: zo dicht mogelijk bij de greep, in de richting waarin alles samen het minste bed kost. De dop is
 *  laag, dus alleen het onderste stuk van de greep telt; hogerop mag de greep er best boven langs draaien. */
function naast(omtrek, as, straal, spoed) {
  const plat = omtrek.map(([x, y]) => [x - as[0], y - as[1]]), hoog = DOPMATEN.voet + DOPMATEN.pen + TUSSEN;
  const gedraaid = (h) => { const c = Math.cos(h), s = Math.sin(h); return plat.map(([x, y]) => [x * c - y * s, x * s + y * c]); };
  const greep = Array.from({ length: 7 }, (_, k) => gedraaid((spoed * hoog * k) / 6)), dop = [gedraaid(-spoed * DOPMATEN.voet), gedraaid(0)];
  let best = null;
  for (let g = 0; g < 360; g += 5) {
    const u = [Math.cos(rad(g)), Math.sin(rad(g))], past = (ver) => greep.every((a) => dop.every((b) => vrij(a, b.map(([x, y]) => [x + u[0] * ver, y + u[1] * ver]), TUSSEN)));
    let [lo, hi] = [0, 2 * straal + TUSSEN];
    for (let k = 0; k < 9; k++) { const m = (lo + hi) / 2; if (past(m)) hi = m; else lo = m; }
    const bed = [0, 1].map((c) => Math.max(straal, ...dop.flatMap((b) => b.map((p) => p[c] + u[c] * hi))) - Math.min(-straal, ...dop.flatMap((b) => b.map((p) => p[c] + u[c] * hi))));
    const score = Math.max(...bed) + 0.01 * Math.min(...bed);
    if (!best || score < best.score - 1e-6) best = { score, plek: [as[0] + u[0] * hi, as[1] + u[1] * hi] };
  }
  return best.plek;
}
/** Liggen twee omtrekken overal minstens m uit elkaar, en niet in elkaar? */
function vrij(a, b, m) {
  const los = (p, l) => p.every(([x, y]) => {
    let in_ = false;
    for (let i = 0, j = l.length - 1; i < l.length; j = i++) {
      const [ax, ay] = l[j], vx = l[i][0] - ax, vy = l[i][1] - ay, t = Math.max(0, Math.min(1, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy || 1)));
      if ((x - ax - t * vx) ** 2 + (y - ay - t * vy) ** 2 < m * m) return false;
      if (ay + vy > y !== ay > y && x < (vx * (y - ay)) / vy + ax) in_ = !in_;
    }
    return !in_;
  });
  return los(a, b) && los(b, a);
}

/** Stand van deel k (0 = greep) voor een bewegend beeld, deel 0..1 uitgeschoven: eerst draaien om spiraal.as, dan omhoog. */
export function houding(o, k, deel) {
  const omhoog = k * o.maten.slag * deel;
  return { omhoog, draai: o.spiraal.spoed * omhoog };
}

/** Een grillige vorm (boom) lukt in ontwerp.js soms net niet op een bepaalde maat. Een haar dikkere wand lost dat op. */
function proef(rest, cos) {
  for (let k = 0; ; k++) {
    try { return [ontwerp(ruimer(rest, cos)), cos]; } catch (e) {
      if (k === 5 || !e.message.includes('niet te vullen')) throw e;
      cos -= 0.004;
    }
  }
}

const rad = (g) => (g * Math.PI) / 180, graad = (r) => (r * 180) / Math.PI;

function ruimer(i, cos) {
  const { speling, wand, marge, dopSpeling } = { ...STANDAARD, ...i };
  return { ...i, speling: speling / cos + REST, wand: wand / cos, marge: marge / cos, dopSpeling: dopSpeling - 0.01 };
}

/** Draai-as, spoed en de schuinste plek van de buitenkant. */
function meet(o, draai) {
  const p = o.aansluiting.omtrek, as = midden(p), spoed = rad(draai) / o.maten.schaalLengte;
  let ver = 0, dichtst = Infinity, verst = 0;
  // Een punt op afstand r schuift per mm hoogte spoed * r opzij. Alleen het stuk dwars op de wand maakt hem schuin.
  p.forEach((a, i) => {
    const b = p[(i + 1) % p.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, u = [(b[0] - a[0]) / l, (b[1] - a[1]) / l];
    const langs = [a, b].map((q) => (q[0] - as[0]) * u[0] + (q[1] - as[1]) * u[1]);
    ver = Math.max(ver, ...langs.map(Math.abs));
    const t = Math.max(0, Math.min(l, -langs[0]));
    dichtst = Math.min(dichtst, Math.hypot(a[0] + u[0] * t - as[0], a[1] + u[1] * t - as[1]));
    verst = Math.max(verst, Math.hypot(a[0] - as[0], a[1] - as[1]));
  });
  return { as, spoed, schuin: graad(Math.atan(Math.abs(spoed) * ver)), uitRond: verst - dichtst };
}
/** Midden van de kleinste cirkel om de omtrek: daar omheen draaien maakt het minst schuin. */
function midden(p) {
  let [x, y] = [0, 0];
  for (let k = 1; k <= 4000; k++) {
    let ver = p[0], d = -1;
    for (const q of p) { const e = (q[0] - x) ** 2 + (q[1] - y) ** 2; if (e > d) { d = e; ver = q; } }
    x += (ver[0] - x) / (k + 1); y += (ver[1] - y) / (k + 1);
  }
  return [x, y];
}

// ---------- net verfijnen en draaien ----------
/** Het randje onderaan loopt tot hoogte c. Die hoogte gaat maal f: even breed, maar steiler. */
function randje(driehoeken, c, f) {
  return c > 0 ? driehoeken.map((q) => (Math.abs(q[2] - c) < 1e-9 ? [q[0], q[1], c * f] : q)) : driehoeken;
}

/** Snijdt het net in kleine vakjes en draait daarna elk punt om de as. z0 = hoogte die niet draait. */
function draaiNet(driehoeken, van, naar, spoed, z0, { hals, L }) {
  // eerst dezelfde punten samenvoegen zoals het STL-bestand dat ook doet, dan blijft het net dicht
  const p = [], nr = new Map();
  const punt = (q) => {
    const s = q.map(Math.fround).join();
    let i = nr.get(s);
    if (i === undefined) { i = p.length; nr.set(s, i); p.push([...q]); }
    return i;
  };
  let t = [];
  for (let i = 0; i < driehoeken.length; i += 3) t.push([punt(driehoeken[i]), punt(driehoeken[i + 1]), punt(driehoeken[i + 2])]);

  const klem = (z) => z < hals + 1e-6 || z > L - hals - 1e-6;
  const hoogtes = [...new Set(p.map((q) => q[2]))].sort((a, b) => a - b), sneden = [];
  // op elke hoogte die er al is en netjes verdeeld ertussen, dan ontstaan er geen splinters
  hoogtes.forEach((z, k) => {
    sneden.push(z);
    const gat = (hoogtes[k + 1] ?? z) - z, n = Math.ceil(gat / (klem(z + gat / 2) ? NET.klem : NET).hoog);
    for (let j = 1; j < n; j++) sneden.push(z + (gat * j) / n);
  });
  t = verdeel(p, plakken(p, t, sneden), klem);

  const q = p.map(([x, y, z]) => {
    const h = spoed * (z - z0), c = Math.cos(h), s = Math.sin(h), u = x - van[0], v = y - van[1];
    return [naar[0] + u * c - v * s, naar[1] + u * s + v * c, z];
  });
  return t.flatMap((d) => d.map((i) => q[i]));
}

/** Zoekt wandvakken: twee driehoeken in een vlak met een liggende onderrand a-b en een liggende bovenrand d-c. Zonder de
 *  schuine lijn ertussen is het net de helft kleiner. Geeft de vakken als [a, b, c, d] en de driehoeken die overblijven. */
function vakken(p, driehoeken) {
  const van = new Map(), weg = new Set(), vak = [], z = (i) => p[i][2];
  driehoeken.forEach((d, n) => d.forEach((i, k) => van.set(i * 1e8 + d[(k + 1) % 3], n)));
  const haaks = ([a, b, c]) => {
    const [u, v] = [b, c].map((i) => [0, 1, 2].map((k) => p[i][k] - p[a][k])), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n);
    return n.map((x) => x / l);
  };
  driehoeken.forEach((d, n) => {
    const k = [0, 1, 2].find((x) => z(d[x]) === z(d[(x + 1) % 3]) && z(d[(x + 2) % 3]) > z(d[x]));
    if (k === undefined || weg.has(n)) return;
    const [a, b, t] = [0, 1, 2].map((x) => d[(k + x) % 3]), h = haaks(d);
    for (const [i, j] of [[a, t], [t, b]]) { // de buurman heeft dezelfde schuine rand, andersom
      const m = van.get(i * 1e8 + j);
      if (m === undefined || weg.has(m)) continue;
      const u = driehoeken[m].find((x) => x !== i && x !== j);
      if (z(u) !== z(t) || haaks(driehoeken[m]).reduce((som, x, c) => som + x * h[c], 0) < 1 - 1e-10) continue;
      weg.add(n).add(m);
      vak.push(i === a ? [a, b, t, u] : [a, b, u, t]);
      break;
    }
  });
  return { vak, rest: driehoeken.filter((_, n) => !weg.has(n)) };
}

/** Snijdt alles in plakken. Elke hoogte waarop een punt ligt zit in de rij, dus een plak is een drie- of vierhoek. */
function plakken(p, driehoeken, hoogtes) {
  const nr = new Map(hoogtes.map((z, k) => [z, k])), rij = new Map(), uit = [];
  const langs = (i, j) => { // alle punten op de rand van laag punt i naar hoog punt j; beide buren krijgen dezelfde
    const s = i * 1e8 + j;
    if (!rij.has(s)) {
      const [a, b] = [p[i], p[j]], r = [i];
      for (let k = nr.get(a[2]) + 1; k < nr.get(b[2]); k++) {
        const z = hoogtes[k], f = (z - a[2]) / (b[2] - a[2]);
        r.push(p.push([a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, z]) - 1);
      }
      rij.set(s, [...r, j]);
    }
    return rij.get(s);
  };
  const lengte = (i, j) => Math.hypot(p[i][0] - p[j][0], p[i][1] - p[j][1], p[i][2] - p[j][2]);
  const { vak, rest } = vakken(p, driehoeken);
  for (const d of rest) {
    const z = d.map((i) => nr.get(p[i][2]));
    if (z[0] === z[1] && z[1] === z[2]) { uit.push(d); continue; }
    const s = z.indexOf(Math.min(...z)), [a, b, e] = [0, 1, 2].map((x) => d[(s + x) % 3]), [zb, ze] = [z[(s + 1) % 3], z[(s + 2) % 3]];
    // twee zijden omhoog vanaf het laagste punt; de laagste van de twee loopt door over de derde rand
    let R = langsOf(a, b), L = langsOf(a, e);
    if (zb < ze) R = zb === z[s] ? langs(b, e) : [...R.slice(0, -1), ...langs(b, e)];
    if (ze < zb) L = ze === z[s] ? langs(e, b) : [...L.slice(0, -1), ...langs(e, b)];
    ladder(R, L);
  }
  for (const [a, b, c, d] of vak) ladder(langs(b, c), langs(a, d));
  return uit;

  function ladder(R, L) { // vult tussen een rechter- en linkerrand die op dezelfde hoogtes zijn gesneden
    for (let k = 0; k + 1 < R.length; k++) {
      const [r0, r1, l0, l1] = [R[k], R[k + 1], L[k], L[k + 1]];
      if (r0 === l0) uit.push([r0, r1, l1]);
      else if (r1 === l1) uit.push([r0, r1, l0]);
      else if (lengte(r0, l1) < lengte(l0, r1)) uit.push([l0, r0, l1], [r0, r1, l1]);
      else uit.push([l0, r0, r1], [l0, r1, l1]);
    }
  }

  function langsOf(i, j) { return p[i][2] === p[j][2] ? [i] : langs(i, j); }
}

/** Verdeelt lange randen in stukjes. Hoeveel hangt alleen van de rand af, dus beide buren doen hetzelfde. */
function verdeel(p, driehoeken, klem) {
  const rij = new Map(), uit = [];
  const rand = (i, j) => { // punten van i tot vlak voor j
    const [a, b] = i < j ? [i, j] : [j, i], s = a * 1e8 + b;
    if (!rij.has(s)) {
      const n = Math.ceil(Math.hypot(p[b][0] - p[a][0], p[b][1] - p[a][1]) / (klem((p[a][2] + p[b][2]) / 2) ? NET.klem : NET).breed), r = [];
      for (let k = 1; k < n; k++) r.push(p.push([0, 1, 2].map((c) => p[a][c] + ((p[b][c] - p[a][c]) * k) / n)) - 1);
      rij.set(s, r);
    }
    const r = rij.get(s);
    return i < j ? r : r.slice().reverse();
  };
  // d = hoeken, r = punten op de rand van hoek k naar hoek k + 1
  const vul = (d, r) => {
    const vol = r.filter((x) => x.length).length;
    if (!vol) { uit.push(d); return; }
    if (vol === 3) { // aan drie kanten lang: halveren tot er een korte kant is, anders komen er lange platte stukken
      const s = [0, 1, 2].reduce((x, k) => (r[k].length > r[x].length ? k : x), 0), [a, b, e] = [0, 1, 2].map((x) => d[(s + x) % 3]);
      const h = r[s].length >> 1, m = r[s][h], naad = rand(m, e);
      vul([a, m, e], [r[s].slice(0, h), naad, r[(s + 2) % 3]]);
      vul([m, b, e], [r[s].slice(h + 1), r[(s + 1) % 3], naad.slice().reverse()]);
      return;
    }
    // strook tussen de twee randen die bij hoek a samenkomen; de rand ertegenover is kort of juist de enige lange
    const s = vol === 1 ? (r.findIndex((x) => x.length) + 2) % 3 : (r.findIndex((x) => !x.length) + 2) % 3;
    const [a, b, e] = [0, 1, 2].map((x) => d[(s + x) % 3]);
    if (vol === 1) {
      const om = [b, ...r[(s + 1) % 3], e];
      for (let k = 0; k + 1 < om.length; k++) uit.push([a, om[k], om[k + 1]]);
      return;
    }
    const A = [...r[s], b], B = [...r[(s + 2) % 3].slice().reverse(), e]; // allebei van a af
    uit.push([a, A[0], B[0]]);
    for (let i = 0, j = 0; i + 1 < A.length || j + 1 < B.length;) {
      if (j + 1 >= B.length || (i + 1 < A.length && (i + 1) / A.length <= (j + 1) / B.length)) { uit.push([A[i], A[i + 1], B[j]]); i++; }
      else { uit.push([A[i], B[j + 1], B[j]]); j++; }
    }
  };
  for (const d of driehoeken) vul(d, [0, 1, 2].map((k) => rand(d[k], d[(k + 1) % 3])));
  return uit;
}
