// Keurt de raket, alleen uit de STL-bestanden. Van index.js komen alleen de standen (waar elk deel hoort) en de spoed.
// node toets.js        alles
// node toets.js kind   alleen regels waar dit woord in staat
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { pathToFileURL } from 'node:url';
import { naarSTL, leesSTL } from '../../kern/index.js';
import { doorZichzelf, sorteer } from '../../kern/toetsen.js';
import { toetsSpiraal, dicht, lagen } from '../../kern/toets-spiraal.js';
import { houding } from '../../kern/spiraal.js';
import { snede, toets as greepToets } from '../../greep/toets.js';
import { tussen, zet } from '../toverstaf/toets.js';
import { maakRaket, HAND } from './index.js';

const GRENS = { lijm: 0.1, lijmRuim: 0.45, los: 0.4, bestand: 20, neus: 4, vlam: 2, weg: 0.5, hoog: 180, voet: { pen: 45, vlam: 150 } }; // mm ruimte bij lijmen (minst, meest), mm tussen losse delen, MB samen, straal van neus en vlampunt, zo diep ligt de vlam in de staart, bed, mm2 op het bed
const LIJM = [['Flame', 'Pin'], ['Pin', 'buis 1'], ['Rocket', 'buis 0']]; // buis 0 is de buitenste, buis 1 hier de binnenste

/** Straal van een bolle top, uit de breedte van een snede `h` mm onder het hoogste punt. */
function topstraal(d, h = 0.8) {
  const top = d.p.reduce((a, q) => Math.max(a, q[2]), -Infinity), l = snede(d, top - h).filter((q) => q.opp > 0), r = Math.sqrt(l.reduce((s, q) => s + q.opp, 0) / Math.PI);
  return (r * r + h * h) / (2 * h);
}

export function toets(speelgoed, hand, speling) {
  const fouten = [], meet = {}, eis = (ok, t) => { if (!ok) fouten.push(t); };
  const { steel, maten } = speelgoed, n = steel.instellingen.schalen, bestand = { steel: naarSTL(steel.delen) };
  // 1. de buizen: alle eisen van de draaiende buizen, met draaien erbij
  const b = toetsSpiraal(bestand.steel, steel.instellingen, steel.spiraal);
  fouten.push(...b.fouten.map((f) => `buizen: ${f}`));
  Object.assign(meet, { speling: b.meet.speling, wandBuis: b.meet.wand, overhangBuis: b.meet.overhang, uit: b.meet.lengte });

  // 2. de losse delen: dicht, een stuk, op het bed, geen steun, wand 1,2 mm, nergens door zichzelf
  const los = {};
  for (const k of ['raket', 'vlam', 'pen']) {
    const deel = speelgoed[k], stl = bestand[k] = naarSTL([deel]), d = los[deel.naam] = leesSTL(stl)[0];
    // de raket krijgt de ronde buis als proef, de andere twee worden hieronder in de ruimte op passen gekeurd
    const rondom = Array.from({ length: 72 }, (_, i) => [maten.buis * Math.cos((i * Math.PI) / 36), maten.buis * Math.sin((i * Math.PI) / 36)]);
    const g = greepToets(stl, { koker: { lijn: rondom, van: 0, tot: maten.eind - 20 }, hand, handvat: k === 'raket' ? maten.handvat : [1, 2] });
    // de pen en de vlam zijn kleine, lage delen op een klein voetje: daar geldt een eigen ondergrens
    fouten.push(...g.fouten.filter((f) => k === 'raket' || !/^(koker|wand om de koker|handvat)/.test(f)).filter((f) => k === 'raket' || !f.endsWith('op het bed')).map((f) => `${deel.naam}: ${f}`));
    if (k !== 'raket') eis(g.metingen.voet > GRENS.voet[k], `${deel.naam}: maar ${g.metingen.voet?.toFixed(0)} mm2 op het bed`);
    const x = lagen(d).reduce((m, t) => m + doorZichzelf({ p: d.p, t }), 0);
    eis(x === 0, `${deel.naam}: loopt door zichzelf heen, ${x} plekken`);
    eis(dicht(d).fout === 0, `${deel.naam}: niet dicht`);
    meet[deel.naam] = { wand: g.metingen.wand, maat: g.metingen.maat, voet: g.metingen.voet, omtrek: k === 'raket' ? g.metingen.omtrek : undefined };
    const hoog = d.p.reduce((a, q) => Math.max(a, q[2]), 0);
    eis(hoog <= GRENS.hoog, `${deel.naam}: ${hoog.toFixed(0)} mm hoog, past niet op elke printer`);
  }
  meet.mb = Object.values(bestand).reduce((s, q) => s + q.length, 0) / 1e6;
  eis(meet.mb <= GRENS.bestand, `bestanden zijn samen ${meet.mb.toFixed(0)} MB`);
  if (fouten.length) return { ok: false, fouten, meet };

  // 3. in elkaar gezet, van dicht tot open: niets raakt elkaar
  const { schalen } = sorteer(bestand.steel);
  meet.lijm = {}; meet.vrij = Infinity;
  for (const f of [0, 0.02, 0.2, 0.4, 0.5, 0.6, 0.8, 0.98, 1]) {
    const h = houding(steel, n - 1, f);
    const op = { Rocket: zet(los.Rocket, speelgoed.raket.stand), Flame: zet(los.Flame, speelgoed.vlam.stand, h) };
    schalen.forEach((d, k) => { op[`buis ${k === n - 1 ? 1 : k === 0 ? 0 : `m${k}`}`] = zet(d, speelgoed.buizen.stand, houding(steel, k, f)); });
    op.Pin = zet(los.Pin, speelgoed.pen.stand, h);
    if (f === 0) { // dicht zit de vlam helemaal in de staart, dan kan de raket rechtop staan
      const top = (d) => d.p.reduce((a, q) => Math.max(a, q[2]), -Infinity);
      meet.weg = top(op.Rocket) - top(op.Flame);
      eis(meet.weg >= GRENS.weg, `Flame steekt dicht uit de staart: ${(-meet.weg).toFixed(1)} mm`);
    }
    const namen = Object.keys(op);
    namen.forEach((a, i) => namen.slice(i + 1).forEach((c) => {
      if (a.startsWith('buis') && c.startsWith('buis')) return; // al gekeurd bij 1
      const samen = LIJM.some((q) => q.includes(a) && q.includes(c));
      if (samen && f > 0) return; // gelijmde delen bewegen samen
      // de buitenste buis rust tegen het eind van het gat: meet hem 0,5 mm verder, meegedraaid, dan telt alleen de zijkant
      const d = tussen(op[a], samen && c === 'buis 0' ? zet(schalen[0], speelgoed.buizen.stand, { omhoog: 0.5, draai: 0.5 * steel.spiraal.spoed }) : op[c]);
      if (samen) {
        meet.lijm[`${a}+${c}`] = d;
        eis(d >= GRENS.lijm, `${a} en ${c} hebben ${d.toFixed(2)} mm ruimte`);
        eis(d <= GRENS.lijmRuim, `${a} en ${c} raken elkaar bijna nergens: ${d.toFixed(2)} mm`);
        if (c === 'buis 0') eis(tussen(op[a], op[c]) > 0, 'buis 0 zit in de neus');
      } else {
        if (d < meet.vrij) { meet.vrij = d; meet.vrijst = `${a} en ${c} op ${(f * 100).toFixed(0)}%`; }
        eis(d >= GRENS.los - 0.001 && d >= speling - 0.001, `${a} en ${c} komen op ${(f * 100).toFixed(0)}% tot ${d.toFixed(2)} mm`);
      }
    }));
  }
  // 4. niets scherps: de neus en de punt van de vlam zijn rond
  meet.neus = topstraal(los.Rocket); meet.vlampunt = topstraal(los.Flame);
  eis(meet.neus >= GRENS.neus, `Rocket: de neus heeft een straal van ${meet.neus.toFixed(1)} mm`);
  eis(meet.vlampunt >= GRENS.vlam, `Flame: de punt heeft een straal van ${meet.vlampunt.toFixed(1)} mm`);
  return { ok: !fouten.length, fouten, meet };
}

const TAKEN = [
  { hand: 'volwassen', naam: 'LUNA' }, { hand: 'kind', naam: 'NOAH' }, { hand: 'volwassen', naam: 'Alexander' }, { hand: 'kind', naam: 'Zoë' },
  { hand: 'volwassen', naam: '' }, { hand: 'kind', naam: 'Şükrü', speling: 0.3 }, { hand: 'volwassen', naam: 'Emma ♥', speling: 0.5 }, { hand: 'kind', naam: 'Isabella', speling: 0.5 },
  ...['vlamlaag', 'vlamver', 'pendik', 'krap', 'gat', 'neus'].map((kapot) => ({ hand: 'kind', naam: 'Sam', kapot })),
];
function voer(t) {
  const t0 = performance.now(), r0 = maakRaket(t), sec = (performance.now() - t0) / 1000;
  const elk = (d, f) => { for (const p of new Set(d)) f(p); };
  let verwacht;
  if (t.kapot === 'vlamlaag') { r0.vlam.stand[11] -= 2; verwacht = 'buis 0 en Flame|Flame en buis 0'; }
  if (t.kapot === 'vlamver') { r0.vlam.stand[11] += 3; verwacht = 'Flame steekt dicht uit de staart'; }
  if (t.kapot === 'pendik') { elk(r0.pen.driehoeken, (p) => { p[0] *= 1.2; p[1] *= 1.2; }); verwacht = 'Flame en Pin'; }
  if (t.kapot === 'krap') { elk(r0.raket.driehoeken, (p) => { p[0] *= 0.97; p[1] *= 0.97; }); verwacht = 'Rocket: koker'; }
  if (t.kapot === 'gat') { r0.vlam.driehoeken = r0.vlam.driehoeken.slice(3); verwacht = 'Flame: niet dicht'; }
  if (t.kapot === 'neus') { const top = r0.maten.top; elk(r0.raket.driehoeken, (p) => { const k = Math.max(0, p[2] - top + 5) / 5; p[0] *= 1 - 0.7 * k; p[1] *= 1 - 0.7 * k; }); verwacht = 'Rocket: de neus'; }
  const r = toets(r0, t.hand, t.speling ?? 0.4);
  return t.kapot ? { ...r, ok: r.fouten.some((f) => verwacht.split('|').some((v) => f.includes(v))) } : { ...r, sec };
}

if (workerData === 'toets-raket') parentPort.on('message', ({ n, t }) => { let r; try { r = voer(t); } catch (e) { r = { ok: false, fouten: [e.stack], meet: {} }; } parentPort.postMessage({ n, r }); });
else if (isMainThread && process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const woord = process.argv.slice(2), taken = TAKEN.filter((t) => !woord.length || woord.some((w) => JSON.stringify(t).includes(w)));
  let volgende = 0, klaar = 0, mis = 0;
  await new Promise((af) => { for (let k = 0; k < Math.min(3, taken.length); k++) {
    const w = new Worker(new URL(import.meta.url), { workerData: 'toets-raket' }), geef = () => (volgende < taken.length ? w.postMessage({ n: volgende, t: taken[volgende++] }) : w.terminate());
    w.on('message', ({ n, r }) => {
      if (!r.ok) mis++;
      console.log(`${r.ok ? 'goed' : 'FOUT'} ${JSON.stringify(taken[n])}${taken[n].kapot ? ` afgekeurd op: ${r.fouten.slice(0, 2).join('; ')}` : ` ${r.sec?.toFixed(1)} s ${JSON.stringify(r.meet, (_, v) => (typeof v === 'number' ? Math.round(v * 100) / 100 : v))} ${r.fouten.join('; ')}`}`);
      geef(); if (++klaar === taken.length) af();
    });
    geef();
  } });
  const zeg = (ok, t) => { if (!ok) mis++; console.log(`${ok ? 'goed' : 'FOUT'} ${t}`); };
  const fout = (i) => { try { maakRaket({ ...i, cel: 1 }); return ''; } catch (e) { return `${e.constructor.name} ${e.message}`; } };
  if (!woord.length) for (const hand of Object.keys(HAND)) zeg(fout({ hand, naam: 'Een veel te lange naam voor deze raket' }).startsWith('NaamTeLang'), `te lange naam wordt geweigerd (${hand})`);
  console.log(`${taken.length} modellen, ${mis} fout`);
  process.exit(mis ? 1 : 0);
}
