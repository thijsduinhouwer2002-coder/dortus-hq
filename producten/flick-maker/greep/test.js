// node test.js [snel]   bouwt alle grepen, keurt de STL's en controleert dat kapotte modellen worden afgekeurd.
import { ontwerp, naarSTL } from '../kern/index.js';
import { doorsnede } from '../kern/toetsen.js';
import { leesSTL } from '../kern/stl.js';
import { maakGreep, kokerUit, STIJLEN, HAND } from './index.js';
import { toets } from './toets.js';

const kies = process.argv.slice(2).filter((a) => STIJLEN.includes(a)); // node test.js snel hart bot: alleen die twee
const snel = process.argv.includes('snel'), cel = snel ? 0.8 : 0.5;
let fout = 0, goed = 0;
const klaar = (ok, tekst) => { ok ? goed++ : fout++; console.log(`${ok ? 'GOED ' : 'FOUT '} ${tekst}`); };
const KOKERS = {
  'volwassen kling': ['volwassen', { vorm: 'kling', lengte: 600, schalen: 5 }],
  'kind kling': ['kind', { vorm: 'kling', lengte: 450, schalen: 4 }],
  'volwassen rond': ['volwassen', { vorm: 'rond', lengte: 600, schalen: 5 }],
  'kind hart': ['kind', { vorm: 'hart', lengte: 450, schalen: 4 }],
};
const cache = {};
const kern = (n) => (cache[n] ??= (() => { const o = ontwerp({ ...KOKERS[n][1], naam: '' }); return { o, k: kokerUit(o) }; })());
/** Alles wat de toets moet weten; de koker komt uit de STL van kern, niet uit onze eigen berekening. */
function gegevens(g, n) {
  const { o, k } = kern(n), d = leesSTL(naarSTL([o.delen[0]]))[0], om = g.stand === 'omgekeerd';
  const lijn = doorsnede(d, 1.1).lussen[0].map(([x, y]) => [x - k.midden[0], (y - k.midden[1]) * (om ? -1 : 1)]);
  if (om) lijn.reverse();
  const H = g.maten.handruimte, z = [g.naarPrint([0, 0, 0])[2], g.naarPrint([0, 0, H])[2]].sort((a, b) => a - b);
  return { koker: { lijn, van: g.koker.van, tot: g.koker.tot }, hand: KOKERS[n][0], handvat: z };
}
const f1 = (x) => (Array.isArray(x) ? x.map((q) => q.toFixed(0)).join('x') : x?.toFixed(2));
let bewaar;
for (const stijl of kies.length ? kies : STIJLEN) for (const n of Object.keys(KOKERS)) {
  const t = Date.now();
  try {
    const g = maakGreep({ stijl, hand: KOKERS[n][0], naam: 'EMMA', koker: kern(n).k, cel }), stl = naarSTL(g.delen), geg = gegevens(g, n), r = toets(stl, geg);
    if (stijl === 'ridder' && n === 'volwassen kling') bewaar = { g, geg };
    const m = r.metingen;
    klaar(!r.fouten.length, `${stijl}, ${n}: ${f1(m.maat)} mm, wand ${f1(m.wand)}, bus ${f1(m.bus)}, passing ${f1(m.krap)}, steil ${f1(m.steil)} mm2, voet ${f1(m.voet)} mm2, hand ${f1(m.lang)} lang ${f1(m.omtrek)} rond (langs elk letterrandje ${f1(m.randjes)}), letter ${g.maten.letter} mm, ${(stl.length / 1e6).toFixed(1)} MB, ${((Date.now() - t) / 1000).toFixed(1)} s${r.fouten.length ? `  >> ${r.fouten.join('; ')}` : ''}`);
  } catch (e) { klaar(false, `${stijl}, ${n}: ${e.message}`); }
}

if (!bewaar) { console.log(`\n${goed} goed, ${fout} fout (alleen gekozen grepen)`); process.exit(fout ? 1 : 0); }

// ---------- expres kapot: de toets moet elk van deze afkeuren om de juiste reden ----------
const { g, geg } = bewaar, D = g.delen[0].driehoeken, hoog = g.maten.hoog;
const net = (d) => naarSTL([{ driehoeken: d }]), punt = (f) => { const m = new Map(); return D.map((p) => m.get(p) ?? m.set(p, f(p)).get(p)); };
const blokje = (x, y, z, r) => { const h = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => [x + (i & 1 ? r : -r), y + (i & 2 ? r : -r), z + (i & 4 ? r : -r)]); return [0, 2, 1, 1, 2, 3, 4, 5, 6, 5, 7, 6, 0, 1, 4, 1, 5, 4, 2, 6, 3, 3, 6, 7, 0, 4, 2, 2, 4, 6, 1, 3, 5, 3, 7, 5].map((i) => h[i]); };
const kapot = {
  'leeg bestand': [net([]), /leeg/],
  'driehoek weg': [net(D.slice(3)), /niet dicht/],
  'driehoek omgedraaid': [net([D[0], D[2], D[1], ...D.slice(3)]), /niet dicht/],
  'binnenstebuiten': [net(D.flatMap((p, i) => (i % 3 ? [] : [D[i], D[i + 2], D[i + 1]]))), /binnenstebuiten/],
  'ondersteboven geprint': [net(punt(([x, y, z]) => [x, -y, hoog - z])), /overhang|lucht/],
  'los blokje in de lucht': [net([...D, ...blokje(60, 0, 100, 4)]), /losse stukken/],
  'zweeft boven het bed': [net(punt(([x, y, z]) => [x, y, z + 2])), /niet op het bed/],
  'verkleind tot 90 procent': [net(punt((p) => p.map((q) => q * 0.9))), /koker past niet/],
  'vergroot tot 103 procent': [net(punt((p) => p.map((q) => q * 1.03))), /te los/],
  'platgeknepen': [net(punt(([x, y, z]) => [x, y * 0.6, z])), /koker past niet|wand/],
  'scheefgetrokken': [net(punt(([x, y, z]) => [x + z * 1.4, y, z])), /overhang/],
  'te groot voor het bed': [net(punt(([x, y, z]) => [x, y, z * 1.1])), /groter dan het bed/],
};
for (const [n, [stl, reden]] of Object.entries(kapot)) { const r = toets(stl, geg); klaar(r.fouten.some((q) => reden.test(q)), `kapot model afgekeurd, ${n}: ${r.fouten.join('; ').slice(0, 110) || 'NIET GEZIEN'}`); }
{ // te dunne wand: echt gemaakt met 0,6 mm, buiten de controle van maakGreep om
  const r = toets(naarSTL(maakGreep({ stijl: 'piraat', hand: 'volwassen', koker: kern('volwassen kling').k, cel: 0.7, wand: 0.7, proef: true }).delen), { ...geg });
  klaar(r.fouten.some((q) => /wand/.test(q)), `kapot model afgekeurd, dunne wand: ${r.fouten.join('; ').slice(0, 110) || 'NIET GEZIEN'}`);
  const q = toets(naarSTL(maakGreep({ stijl: 'bot', hand: 'volwassen', koker: kern('volwassen kling').k, cel: 0.7, steunvrij: false, proef: true }).delen), { ...geg, koker: { ...geg.koker, van: 26 + 1, tot: 200 } });
  klaar(q.fouten.some((x) => /overhang|lucht/.test(x)), `kapot model afgekeurd, zonder 45 graden regel: ${q.fouten.join('; ').slice(0, 110) || 'NIET GEZIEN'}`);
  const k = toets(naarSTL(maakGreep({ stijl: 'ridder', hand: 'kind', koker: kern('kind kling').k, cel: 0.7 }).delen), { ...gegevens(maakGreep({ stijl: 'ridder', hand: 'kind', koker: kern('kind kling').k, cel: 1 }), 'kind kling'), hand: 'volwassen' });
  klaar(k.fouten.some((x) => /handvat/.test(x)), `kindermaat afgekeurd voor volwassene: ${k.fouten.join('; ').slice(0, 110) || 'NIET GEZIEN'}`);
}
{ // echt te dikke handvatten, verder heel: alleen de handmaat mag erop zakken
  const dik = (basis, erbij) => { HAND.proef = { ...HAND[basis], a: HAND[basis].a + erbij, b: HAND[basis].b + erbij }; };
  for (const [basis, n, erbij, naam] of [['volwassen', 'volwassen kling', 1.2, ''], ['volwassen', 'volwassen kling', 1.2, 'SEM'], ['volwassen', 'volwassen kling', 4, ''], ['kind', 'kind kling', 1.2, '']]) {
    dik(basis, erbij);
    const d = maakGreep({ stijl: 'ridder', hand: 'proef', naam, koker: kern(n).k, cel: 0.7 }), r = toets(naarSTL(d.delen), gegevens(d, n));
    klaar(r.fouten.length === 1 && /mm rond, past niet/.test(r.fouten[0]), `te dikke greep afgekeurd, ${basis} ${erbij} mm dikker per kant${naam && ` met ${naam}`}: ${r.fouten.join('; ') || `NIET GEZIEN (${f1(r.metingen.omtrek)})`}`);
  }
  delete HAND.proef;
}
for (const [n, k] of Object.entries({ 'veel te lange naam': { naam: 'ALEXANDER MAXIMILIAAN' }, 'onbekend teken': { naam: 'A@B' }, 'wand 0,8': { wand: 0.8 }, 'zonder koker': { koker: null }, 'onbekende greep': { stijl: 'x' }, 'koker breder dan het bed aankan': { koker: { omtrek: [[-70, -70], [70, -70], [70, 70], [-70, 70]] } } })) {
  let m; try { maakGreep({ stijl: 'ridder', koker: kern('volwassen kling').k, cel: 1, ...k }); } catch (e) { m = e.message; }
  klaar(!!m, `geweigerd, ${n}: ${m ?? 'NIET GEWEIGERD'}`);
}
console.log(`\n${goed} goed, ${fout} fout`);
process.exit(fout ? 1 : 0);
