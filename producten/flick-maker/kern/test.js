// node test.js : bouwt elk model, schrijft de STL en keurt daarna alleen dat bestand.
import { Worker, isMainThread, parentPort } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { ontwerp, naarSTL, toets, teststuk, spelingUitTest, TESTSPELING } from './index.js';

const KAT = [[0, -1], [0.7, -0.8], [1, -0.1], [0.95, 0.95], [0.4, 0.6], [-0.4, 0.6], [-0.95, 0.95], [-1, -0.1], [-0.7, -0.8]];
const W3 = ['rond', 'hart', 'ster', 'poot', 'bliksem', 'boom', 'zeshoek', 'klaver', 'maan', 'tekening'];
// Grens uit mw-w3-ideeen-2312.md, vastgelegd voordat er iets gebouwd was. Niet aanpassen.
const W3GRENS = { seconden: 10, lengte: 600, overlap: 15, bak: 180, zakkenMag: 0 };

const COMBI = [
  ...W3.map((vorm) => ({ w3: true, vorm, naam: 'EMMA', ...(vorm === 'tekening' ? { punten: KAT } : {}) })),
  { vorm: 'kling', naam: 'EMMA' },
  { vorm: 'kling', naam: 'Max', schalen: 5, lengte: 600 },
  { vorm: 'kling', naam: 'Alexander', maat: 60 },
  { vorm: 'kling', naam: 'Zoë', speling: 0.5, lengte: 800 },
  { vorm: 'hart', naam: 'Şükrü', wand: 0.9 },
  { vorm: 'hart', naam: 'Noor ♥', schalen: 4, lengte: 450, speling: 0.35 },
  { vorm: 'hart', schalen: 6, lengte: 700, speling: 0.3 },
  { vorm: 'ster', naam: 'Łukasz', schalen: 7, lengte: 880 },
  { vorm: 'ster', naam: 'Sam', wand: 1.6 },
  { vorm: 'rond', naam: 'Jan', schalen: 7, conus: 0.25, lengte: 700 },
  { vorm: 'zeshoek', naam: 'Team 7', schalen: 8, lengte: 1000 },
  { vorm: 'rond', schalen: 2, lengte: 200 },
  { vorm: 'klaver', naam: 'Lucky', schalen: 3, lengte: 380 },
];

const taken = [
  ...COMBI.flatMap((c, nr) => [0, -0.1, 0.1].map((af) => ({ soort: 'model', nr, af, c }))),
  ...TESTSPELING.flatMap((g) => [0, -0.1, 0.1].map((af) => ({ soort: 'teststuk', g, af }))),
  ...['gat', 'raakt', 'krap', 'eruit', 'overlap', 'dun', 'steil', 'zweeft'].map((k) => ({ soort: 'fout', k })),
];

function voer(t) {
  if (t.soort === 'fout') return foutModel(t.k);
  const t0 = performance.now();
  const o = t.soort === 'model' ? ontwerp(t.c, { afwijking: t.af }) : teststuk(t.g, { afwijking: t.af });
  const stl = naarSTL(o.delen), sec = (performance.now() - t0) / 1000, i = o.instellingen;
  const r = toets(stl, { ...i, speling: i.speling + t.af });
  return { ok: r.ok, fouten: r.fouten, meet: r.meet, sec, maten: o.maten, bytes: stl.length };
}

/** Expres kapotte modellen: elke toets moet ze ook echt afkeuren. */
function foutModel(k) {
  const basis = { vorm: 'hart', schalen: 3, lengte: 400 };
  const o = ontwerp(basis, { afwijking: { eruit: 0.4, overlap: 0.1, dun: 0.45 }[k] ?? 0 });
  const nodig = { ...o.instellingen }, d = o.delen, punten = (q) => new Set(q.driehoeken);
  let verwacht;
  if (k === 'gat') { d[1].driehoeken.splice(30, 3); verwacht = 'niet dicht'; }
  if (k === 'raakt') { for (const p of punten(d[1])) p[0] += 0.6; verwacht = 'raken elkaar'; }
  if (k === 'krap') { for (const p of punten(d[1])) p[0] += 0.1; verwacht = 'speling 0.3'; }
  if (k === 'eruit') { nodig.speling = 0.8; verwacht = 'kan aan de bovenkant uit'; }
  if (k === 'overlap') { nodig.speling = 0.5; nodig.overlap = 40; verwacht = 'klemt over'; }
  if (k === 'dun') { nodig.speling = 0.85; verwacht = 'wand 0.'; }
  if (k === 'steil') { for (const q of d) for (const p of punten(q)) p[2] *= 0.5; verwacht = 'overhang'; }
  if (k === 'zweeft') { for (const p of punten(d[1])) p[2] += 0.5; verwacht = 'zweeft'; }
  const r = toets(naarSTL(d), nodig);
  return { ok: !r.ok && r.fouten.some((f) => f.includes(verwacht)), fouten: r.fouten, verwacht };
}

if (!isMainThread) {
  parentPort.on('message', ({ n, t }) => {
    let r;
    try { r = voer(t); } catch (e) { r = { ok: false, fouten: [e.message], meet: {} }; }
    parentPort.postMessage({ n, r });
  });
} else {
  const uit = new Array(taken.length), start = performance.now();
  let volgende = 0, klaar = 0;
  await new Promise((af) => {
    const n = Math.max(1, Math.min(4, availableParallelism() - 1));
    for (let k = 0; k < n; k++) {
      const w = new Worker(new URL(import.meta.url)), geef = () => (volgende < taken.length ? w.postMessage({ n: volgende, t: taken[volgende++] }) : w.terminate());
      w.on('message', ({ n: nr, r }) => { uit[nr] = r; klaar++; geef(); if (klaar === taken.length) af(); });
      geef();
    }
  });
  const f = (x, d = 1) => (Number.isFinite(x) ? x.toFixed(d) : '-');
  let mis = 0;
  console.log('MODELLEN: speling in het echt / uitgeschoven / overlap / wand / overhang / tijd');
  taken.forEach((t, n) => {
    const r = uit[n], m = r.meet ?? {};
    if (!r.ok) mis++;
    if (t.soort === 'fout') return;
    const wat = t.soort === 'model' ? `${t.c.w3 ? 'W3 ' : '   '}${t.c.vorm} ${JSON.stringify({ ...t.c, vorm: undefined, w3: undefined, punten: undefined }).replace(/["{}]/g, '')}` : `   teststuk ${t.g}`;
    console.log(`${r.ok ? 'goed' : 'FOUT'} ${wat.padEnd(58)} ${f(m.speling, 3)}  ${f(m.lengte, 0).padStart(4)} mm  ${f(m.overlap).padStart(5)} mm  ${f(m.wand, 2)}  ${f(m.overhang)}  ${f(r.sec)} s${r.ok ? '' : '  ' + r.fouten.join('; ')}`);
  });
  console.log('\nEXPRES FOUTE MODELLEN (moeten zakken)');
  taken.forEach((t, n) => { if (t.soort === 'fout') console.log(`${uit[n].ok ? 'goed' : 'FOUT'} ${t.k.padEnd(9)} afgekeurd op: ${uit[n].fouten.join('; ')}`); });

  console.log('\nWEIGERINGEN EN REKENHULP');
  const zeg = (ok, t) => { if (!ok) mis++; console.log(`${ok ? 'goed' : 'FOUT'} ${t}`); };
  const weigert = (inst, stuk) => { try { ontwerp(inst); return false; } catch (e) { return e.message.includes(stuk); } };
  zeg(weigert({ naam: '太郎' }, 'kan nog niet'), 'onbekend teken wordt geweigerd');
  zeg(weigert({ naam: 'Een veel te lange naam voor deze greep' }, 'past niet leesbaar'), 'te lange naam wordt geweigerd');
  zeg(weigert({ conus: 0.12, lengte: 1100 }, 'in elkaar'), 'te kleine conus wordt geweigerd');
  zeg(weigert({ lengte: 1500 }, 'hoog'), 'te lang voor de printer wordt geweigerd');
  zeg(weigert({ wand: 0.6 }, '0,8'), 'te dunne wand wordt geweigerd');
  zeg(weigert({ maat: 20 }, 'pas vanaf'), 'te kleine maat wordt geweigerd');
  const s = spelingUitTest([{ nominaal: 0.3, mm: 11 }, { nominaal: 0.4, mm: 16 }, { nominaal: 0.5, mm: 21 }]);
  zeg(s.ok && s.zeker && Math.abs(s.speling - 0.48) < 1e-9, `printer die 0,08 mm krapper print krijgt advies ${s.speling} mm`);

  // de grens van W3, per vorm over drie werkelijke spelingen: 0,4 en 0,3 en 0,5
  const gezakt = [];
  W3.forEach((vorm, nr) => {
    const r = taken.map((t, n) => [t, uit[n]]).filter(([t]) => t.soort === 'model' && t.nr === nr).map(([, x]) => x);
    const ok = r.length === 3 && r.every((x) => x.ok && x.sec <= W3GRENS.seconden && x.meet.lengte >= W3GRENS.lengte && x.meet.overlap >= W3GRENS.overlap
      && Math.max(...x.meet.bed, x.meet.hoogte) <= W3GRENS.bak);
    if (!ok) gezakt.push(vorm);
  });
  console.log(`\nGRENS W3: ${10 - gezakt.length} van 10 vormen goed${gezakt.length ? ' (gezakt: ' + gezakt.join(', ') + ')' : ''} -> ${gezakt.length <= W3GRENS.zakkenMag ? 'JA' : gezakt.length === 1 ? 'NOG NIET: deze vorm schrappen en opnieuw meten' : 'NEE'}`);
  console.log(`${taken.length} modellen, ${mis} fout, ${f((performance.now() - start) / 1000, 0)} s`);
  process.exit(mis || gezakt.length ? 1 : 0);
}
