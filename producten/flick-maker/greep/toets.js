// Keurt alleen het STL-bestand van een greep, los van de code die hem maakt. Geeft { fouten, metingen }.
import { leesSTL } from '../kern/stl.js';
import { ruimte } from '../kern/toetsen.js';

export const GRENS = {
  overhang: 45, meetruis: 2,   // graden; een net van rechte vlakjes wijkt tot 2 graden af van een rond vlak
  plek: 1.5, strook: 0.7,      // steiler mag alleen als het vlekje kleiner is dan 1,5 mm2 of gemiddeld smaller dan 0,7 mm (nok van een schuin dak)
  wand: 1.2, meet: 0.03,
  passingMin: 0.12, passingMax: 0.35, // mm ruimte per kant om de echte koker
  hoog: 180, bed: 180, voet: 250, // mm2 op het bed
  kind: { omtrek: [66, 92], lang: 62 }, volwassen: { omtrek: [84, 112], lang: 80 }, // mm rond het handvat en vrije lengte
};
const min = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], kruis = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

/** Doorsnede op hoogte z: gesloten lussen met richting (oppervlak positief = buitenrand, negatief = gat). */
export function snede({ p, t }, z) {
  const van = new Map(), plek = new Map();
  for (const [a, b, c] of t) {
    let in_, uit;
    for (const [u, v] of [[a, b], [b, c], [c, a]]) {
      if (p[u][2] > z === p[v][2] > z) continue;
      const s = u < v ? `${u},${v}` : `${v},${u}`, [q, r] = u < v ? [p[u], p[v]] : [p[v], p[u]], f = (z - q[2]) / (r[2] - q[2]);
      plek.set(s, [q[0] + (r[0] - q[0]) * f, q[1] + (r[1] - q[1]) * f]);
      if (p[v][2] > z) uit = s; else in_ = s;
    }
    if (in_) van.set(in_, uit);
  }
  const lussen = [];
  while (van.size) {
    const l = [];
    for (let s = van.keys().next().value; van.has(s);) { l.push(plek.get(s)); const n = van.get(s); van.delete(s); s = n; }
    let opp = 0; l.forEach((q, i) => { const r = l[(i + 1) % l.length]; opp += (q[0] * r[1] - r[0] * q[1]) / 2; });
    lussen.push({ l, opp });
  }
  return lussen.filter((q) => Math.abs(q.opp) > 0.01).sort((a, b) => Math.abs(b.opp) - Math.abs(a.opp));
}
const omvang = (l) => l.reduce((s, q, i) => { const r = l[(i + 1) % l.length]; return s + Math.hypot(q[0] - r[0], q[1] - r[1]); }, 0);

/** Omtrek zoals een hand of een touwtje hem voelt: strak om de buitenste punten, niet elk randje van een letter in. */
export function touwtje(l) {
  const p = [...l].sort((a, b) => a[0] - b[0] || a[1] - b[1]), kr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const helft = (q) => { const u = []; for (const x of q) { while (u.length > 1 && kr(u[u.length - 2], u[u.length - 1], x) <= 0) u.pop(); u.push(x); } u.pop(); return u; };
  return omvang([...helft(p), ...helft(p.reverse())]);
}

/** Straal recht naar binnen: afstand tot de overkant, als die er ongeveer tegenover ligt. */
function wandMeter({ p, t }, N) {
  const V = 4, vak = new Map(), sl = (a, b, c) => (a + 200) * 160000 + (b + 200) * 400 + c + 200;
  t.forEach((f, i) => {
    const lo = [0, 1, 2].map((k) => Math.floor(Math.min(...f.map((q) => p[q][k])) / V)), hi = [0, 1, 2].map((k) => Math.floor(Math.max(...f.map((q) => p[q][k])) / V));
    for (let a = lo[0]; a <= hi[0]; a++) for (let b = lo[1]; b <= hi[1]; b++) for (let c = lo[2]; c <= hi[2]; c++) { const s = sl(a, b, c); vak.has(s) ? vak.get(s).push(i) : vak.set(s, [i]); }
  });
  return (o, r, max) => {
    const zien = new Set(); let best = max;
    for (let d = 0; d <= max + 1; d += 1) for (const i of vak.get(sl(...o.map((q, k) => Math.floor((q + r[k] * d) / V)))) ?? []) {
      if (zien.has(i)) continue; zien.add(i);
      const [a, b, c] = t[i].map((q) => p[q]), e1 = min(b, a), e2 = min(c, a), h = kruis(r, e2), det = dot(e1, h);
      if (Math.abs(det) < 1e-12) continue;
      const s = min(o, a), u = dot(s, h) / det; if (u < 0 || u > 1) continue;
      const q = kruis(s, e1), v = dot(r, q) / det; if (v < 0 || u + v > 1) continue;
      const w = dot(e2, q) / det;
      if (w > 0.02 && w < best && dot(N[i], r) > 0.7) best = w;
    }
    return best;
  };
}

/** koker: { lijn: [[x, y]...], van, tot } = de echte koker uit kern in printstand; hand: 'kind' of 'volwassen'; handvat: [z0, z1] in printstand. */
export function toets(stl, { koker, hand, handvat }) {
  const fouten = [], metingen = {}, zeg = (t) => fouten.push(t);
  let delen;
  try { delen = leesSTL(stl); } catch (e) { return { fouten: [`onleesbaar bestand: ${e.message}`], metingen }; }
  if (!delen.length) return { fouten: ['leeg bestand'], metingen };
  if (delen.length !== 1) zeg(`${delen.length} losse stukken in plaats van een`);
  const d = delen.sort((a, b) => b.t.length - a.t.length)[0], { p, t } = d;

  // 1. dicht, overal twee driehoeken per rand, en naar buiten gericht
  const rand = new Map(); let gek = 0, vol = 0;
  for (const f of t) {
    if (f[0] === f[1] || f[1] === f[2] || f[2] === f[0]) gek++;
    for (let k = 0; k < 3; k++) { const s = f[k] * p.length + f[(k + 1) % 3]; rand.set(s, (rand.get(s) ?? 0) + 1); }
    vol += dot(p[f[0]], kruis(p[f[1]], p[f[2]])) / 6;
  }
  let open = 0; for (const [s, n] of rand) if (n !== 1 || rand.get((s % p.length) * p.length + Math.floor(s / p.length)) !== 1) open++;
  if (gek) zeg(`${gek} driehoeken zonder oppervlak`);
  if (open) zeg(`niet dicht: ${open} losse of dubbele randen`);
  if (vol <= 0) zeg('binnenstebuiten');
  if (gek || open || vol <= 0) return { fouten, metingen };
  metingen.inhoud = vol / 1000;

  // 2. bed en maat
  const lo = [0, 1, 2].map((k) => p.reduce((m, q) => Math.min(m, q[k]), Infinity)), hi = [0, 1, 2].map((k) => p.reduce((m, q) => Math.max(m, q[k]), -Infinity));
  metingen.maat = hi.map((q, k) => q - lo[k]);
  if (Math.abs(lo[2]) > 0.02) zeg(`staat niet op het bed maar op ${lo[2].toFixed(2)} mm`);
  if (metingen.maat[2] > GRENS.hoog || metingen.maat[0] > GRENS.bed || metingen.maat[1] > GRENS.bed) zeg('groter dan het bed van 180 mm');
  const N = t.map((f) => { const n = kruis(min(p[f[1]], p[f[0]]), min(p[f[2]], p[f[0]])), l = Math.hypot(...n) || 1; return Object.assign(n.map((q) => q / l), { opp: l / 2 }); });
  const mid = t.map((f) => [0, 1, 2].map((k) => (p[f[0]][k] + p[f[1]][k] + p[f[2]][k]) / 3));
  metingen.voet = N.reduce((s, n, i) => s + (n[2] < -0.999 && mid[i][2] < 0.03 ? n.opp : 0), 0);
  if (metingen.voet < GRENS.voet) zeg(`maar ${metingen.voet.toFixed(0)} mm2 op het bed`);

  // 3. geen steun nodig: geen plek steiler dan 45 graden en niets dat in de lucht begint
  const steil = -Math.sin(((GRENS.overhang + GRENS.meetruis) * Math.PI) / 180), slecht = t.map((f, i) => N[i][2] < steil && f.some((q) => p[q][2] > 0.03));
  const perPunt = new Map(); t.forEach((f, i) => slecht[i] && f.forEach((q) => (perPunt.has(q) ? perPunt.get(q).push(i) : perPunt.set(q, [i]))));
  const gehad = new Set(); metingen.steil = 0; let waar;
  t.forEach((_, i) => {
    if (!slecht[i] || gehad.has(i)) return;
    let opp = 0; const rij = [i], buiten = new Map(); gehad.add(i);
    while (rij.length) { const j = rij.pop(); opp += N[j].opp; for (let k = 0; k < 3; k++) { const a = t[j][k], b = t[j][(k + 1) % 3], s = a < b ? `${a},${b}` : `${b},${a}`; buiten.has(s) ? buiten.delete(s) : buiten.set(s, Math.hypot(...min(p[a], p[b]))); } for (const q of t[j]) for (const k of perPunt.get(q)) if (!gehad.has(k)) { gehad.add(k); rij.push(k); } }
    const breed = (2 * opp) / [...buiten.values()].reduce((a, b) => a + b, 0); // gemiddelde breedte van het vlekje
    if (opp > GRENS.plek && breed < GRENS.strook) { metingen.nok = Math.max(metingen.nok ?? 0, breed); return; }
    if (opp > metingen.steil) { metingen.steil = opp; metingen.steilBreed = breed; waar = mid[i]; }
  });
  if (metingen.steil > GRENS.plek) zeg(`overhang boven ${GRENS.overhang} graden: ${metingen.steil.toFixed(1)} mm2, ${metingen.steilBreed.toFixed(2)} mm breed, bij ${waar.map((q) => q.toFixed(0))}`);
  const lager = new Uint8Array(p.length); for (const f of t) for (const a of f) for (const b of f) if (p[b][2] < p[a][2] - 1e-6) lager[a] = 1;
  const vlakBuur = new Map(); for (const f of t) for (const a of f) if (!lager[a]) for (const b of f) if (Math.abs(p[b][2] - p[a][2]) <= 1e-6) (vlakBuur.get(a) ?? vlakBuur.set(a, []).get(a)).push(b);
  let zweeft = 0; const gezien = new Set();
  for (let a = 0; a < p.length; a++) {
    if (lager[a] || p[a][2] < 0.03 || gezien.has(a)) continue;
    const groep = [a]; let vast = false; gezien.add(a);
    for (let k = 0; k < groep.length; k++) for (const b of vlakBuur.get(groep[k]) ?? []) { if (lager[b]) vast = true; else if (!gezien.has(b)) { gezien.add(b); groep.push(b); } }
    // een laagste punt met de wand erboven naar buiten is een zwevend begin; een putje in een vloer mag wel
    if (!vast && t.some((f, i) => f.includes(a) && N[i][2] < -0.2)) { zweeft++; metingen.lucht = p[a]; }
  }
  metingen.zweeft = zweeft;
  if (zweeft) zeg(`${zweeft} plekken beginnen in de lucht, bijvoorbeeld ${metingen.lucht.map((q) => q.toFixed(1))}`);

  // 4. wanddikte: vanaf elk vlakje recht naar binnen
  const straal = wandMeter(d, N); metingen.wand = Infinity; let dun = 0, dunst;
  t.forEach((f, i) => {
    if (N[i].opp < 0.02) return;
    const r = N[i].slice(0, 3).map((q) => -q), w = straal(mid[i].map((q, k) => q + r[k] * 0.001), r, 4);
    if (w < metingen.wand) { metingen.wand = w; dunst = mid[i]; }
    if (w < GRENS.wand - GRENS.meet) dun += N[i].opp;
  });
  metingen.dun = dun;
  if (dun > 1) zeg(`wand ${metingen.wand.toFixed(2)} mm bij ${dunst.map((q) => q.toFixed(0))} (${dun.toFixed(1)} mm2 te dun)`);

  // 5. de echte koker past erin, over de hele insteek, niet te krap en niet te los
  let krap = Infinity, los = 0, bus = Infinity;
  for (let z = koker.van + 1.3; z < koker.tot - 1.2; z += 2.1) {
    const l = snede(d, z), gat = l.filter((q) => q.opp < 0).map((q) => q.l.slice().reverse()).sort((a, b) => ruimte(b, koker.lijn) - ruimte(a, koker.lijn))[0];
    if (!gat) { krap = -1; break; }
    krap = Math.min(krap, ruimte(gat, koker.lijn)); // negatief: koker steekt in de wand
    los = Math.max(los, Math.max(...gat.map(([x, y]) => -diepte(koker.lijn, x, y))));
    const buiten = l.filter((q) => q.opp > 0).map((q) => q.l)[0];
    bus = Math.min(bus, ruimte(buiten, gat));
  }
  Object.assign(metingen, { krap, los, bus });
  if (krap < GRENS.passingMin) zeg(`koker past niet: ${krap.toFixed(2)} mm ruimte per kant`);
  // in scherpe hoeken zit een uitsparinkje van 0,35 mm extra
  if (krap >= 0 && los > GRENS.passingMax + 0.35) zeg(`koker zit te los: ${los.toFixed(2)} mm`);
  if (bus < GRENS.wand - GRENS.meet) zeg(`wand om de koker is ${bus.toFixed(2)} mm`);

  // 6. handmaat: vrije lengte, en omtrek op 29 hoogtes tussen 15 en 85 procent van het handvat
  const g = GRENS[hand], sneden = Array.from({ length: 29 }, (_, i) => snede(d, handvat[0] + (handvat[1] - handvat[0]) * (0.15 + (0.7 * i) / 28)).filter((q) => q.opp > 0)[0]?.l ?? []), om = sneden.map(touwtje);
  metingen.omtrek = Math.max(...om); metingen.randjes = Math.max(...sneden.map(omvang)); metingen.lang = handvat[1] - handvat[0]; // randjes: oude maat, volgt elke letterrand
  if (metingen.lang < g.lang - 0.01) zeg(`handvat is ${metingen.lang.toFixed(0)} mm lang, te kort voor ${hand}`);
  if (Math.min(...om) < g.omtrek[0] || metingen.omtrek > g.omtrek[1]) zeg(`handvat is ${metingen.omtrek.toFixed(1)} mm rond, past niet bij ${hand} (${g.omtrek[0]} tot ${g.omtrek[1]})`);
  return { fouten, metingen };
}
function diepte(l, x, y) { // positief binnen
  let m = Infinity, in_ = false;
  for (let i = 0, j = l.length - 1; i < l.length; j = i++) {
    const [ax, ay] = l[j], vx = l[i][0] - ax, vy = l[i][1] - ay, px = x - ax, py = y - ay, k = Math.max(0, Math.min(1, (px * vx + py * vy) / (vx * vx + vy * vy || 1)));
    m = Math.min(m, Math.hypot(px - k * vx, py - k * vy));
    if (l[i][1] > y !== ay > y && x < (vx * py) / vy + ax) in_ = !in_;
  }
  return in_ ? m : -m;
}
