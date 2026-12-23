// Keurt de toverstaf, alleen uit de STL-bestanden. Van index.js komen alleen de standen (waar elk deel hoort) en de spoed.
// node toets.js        alles
// node toets.js kind   alleen regels waar dit woord in staat
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { pathToFileURL } from 'node:url';
import { naarSTL, leesSTL } from '../../kern/index.js';
import { doorZichzelf, sorteer } from '../../kern/toetsen.js';
import { toetsSpiraal, afstand, dicht, lagen } from '../../kern/toets-spiraal.js';
import { houding } from '../../kern/spiraal.js';
import { snede, toets as greepToets } from '../../greep/toets.js';
import { maakToverstaf, plaats, HAND } from './index.js';

const GRENS = { lijm: 0.1, lijmRuim: 0.45, los: 0.4, bestand: 20, punt: 2 }; // mm ruimte bij lijmen (minst, meest), mm tussen losse delen, MB samen, straal van de sterpunten
const LIJM = [['Star', 'buis 1'], ['Handle', 'buis 0']]; // buis 0 is de buitenste, buis 1 hier de binnenste

export const zet = (d, m, h) => ({ p: plaats(d.p, m, h), t: d.t });
const laagste = (d) => d.p.reduce((a, q) => Math.min(a, q[2]), Infinity);
/** Kleinste afstand tussen twee delen die al op hun plek staan. Lagen beginnen bij 0, dus eerst alles omhoog. */
export function tussen(a, b, ver = 1.4) {
  const onder = Math.min(laagste(a), laagste(b)), op = (d) => ({ p: d.p.map(([x, y, z]) => [x, y, z - onder]), t: d.t });
  return afstand(op(a), op(b), { ver });
}

/** Kleinste straal van een bolle bocht, gemeten over 3 mm rand. */
function krapsteBocht(l) {
  const stap = 0.25, p = [];
  l.forEach((a, i) => { const b = l[(i + 1) % l.length], n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / stap)); for (let k = 0; k < n; k++) p.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n]); });
  let krap = Infinity;
  p.forEach((q, i) => {
    if (Math.abs(q[0]) < 10 && q[1] < 0) return; // hier zit de mond van het gat voor de pen
    // cirkel door drie punten, telkens ongeveer 1,5 mm uit elkaar
    const a = p[(i + p.length - 6) % p.length], b = p[(i + 6) % p.length], k = (q[0] - a[0]) * (b[1] - a[1]) - (q[1] - a[1]) * (b[0] - a[0]);
    if (k > 1e-6) krap = Math.min(krap, (Math.hypot(q[0] - a[0], q[1] - a[1]) * Math.hypot(b[0] - q[0], b[1] - q[1]) * Math.hypot(b[0] - a[0], b[1] - a[1])) / (2 * k));
  });
  return krap;
}

export function toets(staf, hand, speling) {
  const fouten = [], meet = {}, eis = (ok, t) => { if (!ok) fouten.push(t); };
  const { steel, maten } = staf, n = steel.instellingen.schalen, bestand = { steel: naarSTL(staf.delen) };
  // 1. de buizen: alle eisen van de draaiende kling, met draaien erbij
  const b = toetsSpiraal(naarSTL(steel.delen), steel.instellingen, steel.spiraal);
  fouten.push(...b.fouten.map((f) => `buizen: ${f}`));
  Object.assign(meet, { speling: b.meet.speling, wandBuis: b.meet.wand, overhangBuis: b.meet.overhang, uit: b.meet.lengte });

  // 2. de losse delen: dicht, een stuk, op het bed, geen steun, wand 1,2 mm, nergens door zichzelf
  const los = {}, top = { ...staf.delen[n - 1], naam: 'Tip' };
  for (const k of ['handvat', 'ster', 'top']) {
    const deel = k === 'top' ? top : staf[k], stl = naarSTL([deel]), d = los[deel.naam] = leesSTL(stl)[0];
    // het handvat krijgt de ronde buis als proef, de andere twee worden hieronder in de ruimte op passen gekeurd
    const rondom = Array.from({ length: 72 }, (_, i) => [maten.buis * Math.cos((i * Math.PI) / 36), maten.buis * Math.sin((i * Math.PI) / 36)]);
    const g = greepToets(stl, { koker: { lijn: rondom, van: 22, tot: maten.top }, hand, handvat: k === 'handvat' ? maten.handvat : [1, 2] });
    if (k !== 'top') bestand[k] = stl; // de top zit al bij de buizen
    // de binnenste buis staat smal, tussen de andere in: daar telt het voetje niet
    fouten.push(...g.fouten.filter((f) => k === 'handvat' || !/^(koker|wand om de koker|handvat)/.test(f)).filter((f) => k !== 'top' || !f.endsWith('op het bed')).map((f) => `${deel.naam}: ${f}`));
    const x = lagen(d).reduce((m, t) => m + doorZichzelf({ p: d.p, t }), 0);
    eis(x === 0, `${deel.naam}: loopt door zichzelf heen, ${x} plekken`);
    eis(dicht(d).fout === 0, `${deel.naam}: niet dicht`);
    meet[deel.naam] = { wand: g.metingen.wand, maat: g.metingen.maat, omtrek: k === 'handvat' ? g.metingen.omtrek : undefined };
  }
  meet.mb = Object.values(bestand).reduce((s, q) => s + q.length, 0) / 1e6;
  eis(meet.mb <= GRENS.bestand, `bestanden zijn samen ${meet.mb.toFixed(0)} MB`);
  if (fouten.length) return { ok: false, fouten, meet };

  // 3. in elkaar gezet, van dicht tot open: niets raakt elkaar
  const { schalen } = sorteer(bestand.steel);
  meet.lijm = {}; meet.vrij = Infinity;
  for (const f of [0, 0.02, 0.2, 0.4, 0.6, 0.8, 0.98]) {
    const h = houding(steel, n - 1, f);
    const op = { Handle: zet(los.Handle, staf.handvat.stand) };
    schalen.forEach((d, k) => { op[`buis ${k === n - 1 ? 1 : k === 0 ? 0 : `m${k}`}`] = zet(d, staf.buizen.stand, houding(steel, k, f)); });
    op.Star = zet(los.Star, staf.ster.stand, h);
    const namen = Object.keys(op);
    namen.forEach((a, i) => namen.slice(i + 1).forEach((c) => {
      if (a.startsWith('buis') && c.startsWith('buis')) return; // al gekeurd bij 1
      const samen = LIJM.some((q) => q.includes(a) && q.includes(c));
      if (samen && f > 0) return; // gelijmde delen bewegen samen
      // de buitenste buis rust op de bodem van het handvat: meet hem 0,5 mm hoger, meegedraaid, dan telt alleen de zijkant
      const d = tussen(op[a], samen && c === 'buis 0' ? zet(schalen[0], staf.buizen.stand, { omhoog: 0.5, draai: 0.5 * steel.spiraal.spoed }) : op[c]);
      if (samen) {
        meet.lijm[`${a}+${c}`] = d;
        eis(d >= GRENS.lijm, `${a} en ${c} hebben ${d.toFixed(2)} mm ruimte`);
        eis(d <= GRENS.lijmRuim, `${a} en ${c} raken elkaar bijna nergens: ${d.toFixed(2)} mm`);
      } else if (f === 0 && a === 'Handle' && c.startsWith('buis')) eis(d > 0, `${c} zakt door de bodem`); // dicht rusten de buizen op de bodem
      else {
        if (d < meet.vrij) { meet.vrij = d; meet.vrijst = `${a} en ${c} op ${(f * 100).toFixed(0)}%`; }
        eis(d >= GRENS.los - 0.001 && d >= speling - 0.001, `${a} en ${c} komen op ${(f * 100).toFixed(0)}% tot ${d.toFixed(2)} mm`);
      }
    }));
  }
  // 4. niets scherps: van voren gezien heeft de ster nergens een punt met een straal onder 2 mm
  meet.punt = krapsteBocht(snede(los.Star, 6).filter((q) => q.opp > 0)[0].l);
  eis(meet.punt >= GRENS.punt, `Star: een punt heeft een straal van ${meet.punt.toFixed(1)} mm`);
  return { ok: !fouten.length, fouten, meet };
}

const TAKEN = [
  { hand: 'volwassen', naam: 'LUNA' }, { hand: 'kind', naam: 'NOAH' }, { hand: 'volwassen', naam: 'Alexander' }, { hand: 'kind', naam: 'Zoë' },
  { hand: 'volwassen', naam: '' }, { hand: 'kind', naam: 'Şükrü', speling: 0.3 }, { hand: 'volwassen', naam: 'Emma ♥', speling: 0.5 }, { hand: 'kind', naam: 'Isabella', speling: 0.5 },
  ...['sterlaag', 'pendik', 'handkrap', 'gat', 'pensteil'].map((kapot) => ({ hand: 'kind', naam: 'Sam', kapot })),
];
function voer(t) {
  const t0 = performance.now(), staf = maakToverstaf(t), sec = (performance.now() - t0) / 1000;
  const elk = (d, f) => { for (const p of new Set(d)) f(p); };
  let verwacht;
  if (t.kapot === 'sterlaag') { staf.ster.stand = staf.ster.stand.slice(); staf.ster.stand[11] -= 3; verwacht = 'Star'; }
  const as = staf.steel.spiraal.as, top = staf.delen.at(-1), pen = staf.steel.maten.schaalLengte;
  if (t.kapot === 'pendik') { elk(top.driehoeken, (p) => { if (p[2] > pen) for (const k of [0, 1]) p[k] = as[k] + (p[k] - as[k]) * 1.2; }); verwacht = 'buis 1 en Star'; }
  if (t.kapot === 'handkrap') { elk(staf.handvat.driehoeken, (p) => { p[0] *= 0.97; p[1] *= 0.97; }); verwacht = 'Handle: koker'; }
  if (t.kapot === 'gat') { staf.ster.driehoeken = staf.ster.driehoeken.slice(3); verwacht = 'Star: niet dicht'; }
  if (t.kapot === 'pensteil') { elk(top.driehoeken, (p) => { if (p[2] > pen) for (const k of [0, 1]) p[k] = as[k] + (p[k] - as[k]) * 12; }); verwacht = 'Tip: overhang'; }
  const r = toets(staf, t.hand, t.speling ?? 0.4);
  return t.kapot ? { ...r, ok: r.fouten.some((f) => f.includes(verwacht)) } : { ...r, sec };
}

if (workerData === 'toets-toverstaf') parentPort.on('message', ({ n, t }) => { let r; try { r = voer(t); } catch (e) { r = { ok: false, fouten: [e.stack], meet: {} }; } parentPort.postMessage({ n, r }); });
else if (isMainThread && process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const woord = process.argv.slice(2), taken = TAKEN.filter((t) => !woord.length || woord.some((w) => JSON.stringify(t).includes(w)));
  let volgende = 0, klaar = 0, mis = 0;
  await new Promise((af) => { for (let k = 0; k < Math.min(3, taken.length); k++) {
    const w = new Worker(new URL(import.meta.url), { workerData: 'toets-toverstaf' }), geef = () => (volgende < taken.length ? w.postMessage({ n: volgende, t: taken[volgende++] }) : w.terminate());
    w.on('message', ({ n, r }) => {
      if (!r.ok) mis++;
      console.log(`${r.ok ? 'goed' : 'FOUT'} ${JSON.stringify(taken[n])}${taken[n].kapot ? ` afgekeurd op: ${r.fouten.slice(0, 2).join('; ')}` : ` ${r.sec?.toFixed(1)} s ${JSON.stringify(r.meet, (_, v) => (typeof v === 'number' ? Math.round(v * 100) / 100 : v))} ${r.fouten.join('; ')}`}`);
      geef(); if (++klaar === taken.length) af();
    });
    geef();
  } });
  const zeg = (ok, t) => { if (!ok) mis++; console.log(`${ok ? 'goed' : 'FOUT'} ${t}`); };
  const fout = (i) => { try { maakToverstaf({ ...i, cel: 1 }); return ''; } catch (e) { return `${e.constructor.name} ${e.message}`; } };
  if (!woord.length) for (const hand of Object.keys(HAND)) zeg(fout({ hand, naam: 'Een veel te lange naam voor dit handvat' }).startsWith('NaamTeLang'), `te lange naam wordt geweigerd (${hand})`);
  console.log(`${taken.length} modellen, ${mis} fout`);
  process.exit(mis ? 1 : 0);
}
