// node test.js : bouwt elk model, schrijft de STL en keurt daarna alleen dat bestand.
// node test.js 2/4 : alleen het tweede van vier stukken. Er draaien hooguit twee werkers, samen ruim onder 2 GB.
import { Worker, isMainThread, parentPort } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { STANDAARD, INSTELBAAR, schoneNaam, ontwerp, naarSTL, leesSTL, toets, teststuk, spelingUitTest, gevoeligheid, TESTSPELING } from './index.js';
import { doorsnede, ruimte } from './toetsen.js';
import { alleMaten, SETS } from './toets-maten.js';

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
  { vorm: 'ster', naam: 'EMMA', lengte: 600 }, // hier liep de naam door zichzelf heen (gemeld door het cloudproject)
  { vorm: 'ster', naam: 'Isabella', maat: 50 },
];

// Ook een printer die 0,3 mm ruimer print mag niets laten uitvallen.
const RUIM = { af: 0.3, overlap: 8, langer: 80 };
// Advies uit het passtuk voor wie ruim print: moet gewoon werken op de standaardmaat.
const LAAG = [0.2, 0.22, 0.25, 0.28].flatMap((speling) => ['kling', 'rond'].map((vorm) => ({ vorm, speling }))).concat([{ vorm: 'hart', speling: 0.2, naam: 'Noor' }, { vorm: 'poot', speling: 0.2 }]);

// De twee knoppen voor een tester, elk op de uiterste stand, ook als de printer 0,1 mm afwijkt.
const KNOP = ['kling', 'hart', 'ster', 'rond'].flatMap((vorm) => Object.entries(INSTELBAAR).flatMap(([k, g]) => g.map((x) => ({ vorm, [k]: x }))))
  .concat(['stopHelling', 'klikGroef'].flatMap((k) => INSTELBAAR[k].map((x) => ({ vorm: 'kling', lengte: 350, schalen: 4, maat: 45, [k]: x }))));

// gelijkDicht (staat standaard uit): elke vorm, de testkling met drie spelingen, kindermaat, en beide knoppen op de uiterste stand.
const GELIJK = [
  ...W3.concat('kling').map((vorm) => ({ vorm, naam: 'EMMA', ...(vorm === 'tekening' ? { punten: KAT } : {}) })),
  ...[0.3, 0.4, 0.5].map((speling) => ({ vorm: 'kling', lengte: 350, schalen: 4, maat: 45, speling })),
  ...['kling', 'rond', 'hart'].map((vorm) => ({ vorm, lengte: 450, schalen: 4 })),
  { vorm: 'rond', schalen: 2, lengte: 200 }, { vorm: 'kling', lengte: 900 },
  ...Object.entries(INSTELBAAR).flatMap(([k, g]) => g.map((x) => ({ vorm: 'kling', lengte: 350, schalen: 4, maat: 45, [k]: x }))),
].map((c) => ({ ...c, gelijkDicht: true }));

const alle = [
  ...W3.concat('kling').map((vorm) => ({ soort: 'ruim', c: { vorm, ...(vorm === 'tekening' ? { punten: KAT } : {}) } })),
  ...LAAG.map((c) => ({ soort: 'laag', af: 0, c })),
  ...COMBI.flatMap((c, nr) => [0, -0.1, 0.1].map((af) => ({ soort: 'model', nr, af, c }))),
  ...TESTSPELING.flatMap((g) => [0, -0.1, 0.1].map((af) => ({ soort: 'teststuk', g, af }))),
  ...['gat', 'raakt', 'krap', 'eruit', 'overlap', 'dun', 'steil', 'zweeft', 'zelf', 'lip', 'spits', 'stekel', 'inham', 'uitstek', 'geenblok'].map((k) => ({ soort: 'fout', k })),
  ...KNOP.flatMap((c) => [0, -0.1, 0.1].map((af) => ({ soort: 'knop', af, c }))),
  ...GELIJK.flatMap((c) => [0, -0.1, 0.1].map((af) => ({ soort: 'gelijk', af, c }))),
  ...['kling', 'rond', 'hart'].map((vorm) => ({ soort: 'ruim', c: { vorm, gelijkDicht: true } })),
];
const [stuk, stukken] = (process.argv[2] ?? '1/1').split('/').map(Number);
if (!(stuk >= 1 && stuk <= stukken)) throw new Error('Gebruik: node test.js 2/4');
// de drie proeven van een model blijven bij elkaar, anders is de grens van W3 niet te beoordelen
const taken = alle.filter((t, n) => (t.soort === 'model' ? t.nr : n) % stukken === stuk - 1);

function voer(t) {
  if (t.soort === 'fout') return foutModel(t.k);
  const t0 = performance.now();
  if (t.soort === 'ruim') {
    const o = ontwerp(t.c, { afwijking: RUIM.af }), i = o.instellingen, r = toets(naarSTL(o.delen), { ...i, speling: i.speling + RUIM.af, overlap: RUIM.overlap });
    // de pen van de dop zit dan 0,3 mm losser, dat hoort zo; of de lippen nog houden keurt toets apart
    const fouten = r.fouten.filter((f) => !f.startsWith('dop heeft'));
    if (!(r.meet.klik >= 0.1)) fouten.push('dop houdt niet bij een ruime printer');
    if (r.meet.lengte > i.lengte + RUIM.langer) fouten.push(`${r.meet.lengte.toFixed(0)} mm lang in plaats van ${i.lengte}`);
    return { ok: !fouten.length, fouten, meet: r.meet, sec: (performance.now() - t0) / 1000 };
  }
  const o = t.soort !== 'teststuk' ? ontwerp(t.c, { afwijking: t.af }) : teststuk(t.g, { afwijking: t.af });
  const stl = naarSTL(o.delen), sec = (performance.now() - t0) / 1000, i = o.instellingen;
  const r = toets(stl, { ...i, speling: i.speling + t.af });
  return { ok: r.ok, fouten: r.fouten, meet: r.meet, sec, maten: o.maten, bytes: stl.length };
}

/** Expres kapotte modellen: elke toets moet ze ook echt afkeuren. */
function foutModel(k) {
  const basis = { vorm: 'hart', schalen: 3, lengte: 400, gelijkDicht: k === 'uitstek' || k === 'geenblok' };
  const o = ontwerp(basis, { afwijking: { eruit: 0.6, overlap: 0.1, dun: 0.45 }[k] ?? 0 });
  const nodig = { ...o.instellingen }, d = o.delen, punten = (q) => new Set(q.driehoeken);
  let verwacht;
  if (k === 'gat') { d[1].driehoeken.splice(30, 3); verwacht = 'niet dicht'; }
  if (k === 'raakt') { for (const p of punten(d[1])) p[0] += 0.6; verwacht = 'raken elkaar'; }
  if (k === 'krap') { for (const p of punten(d[1])) p[0] += 0.1; verwacht = 'speling 0.3'; }
  if (k === 'eruit') { nodig.speling = 1; verwacht = 'kan aan de bovenkant uit'; }
  if (k === 'overlap') { nodig.speling = 0.5; nodig.overlap = 40; verwacht = 'klemt over'; }
  if (k === 'dun') { nodig.speling = 0.85; verwacht = 'wand 0.'; }
  if (k === 'steil') { for (const q of d) for (const p of punten(q)) p[2] *= 0.5; verwacht = 'overhang'; }
  if (k === 'zweeft') { for (const p of punten(d[1])) p[2] += 0.5; verwacht = 'zweeft'; }
  if (k === 'zelf') { const v = d[1].driehoeken[0], [x, y] = v; for (const p of punten(d[1])) if (p[2] < 1 && Math.hypot(p[0] - x, p[1] - y) < 0.6) { p[0] *= 0.7; p[1] *= 0.7; } verwacht = 'door zichzelf'; }
  if (k === 'lip') { const q = d.at(-1), X = [...punten(q)].map((p) => p[0]), Y = [...punten(q)].map((p) => p[1]), mx = (Math.min(...X) + Math.max(...X)) / 2, my = (Math.min(...Y) + Math.max(...Y)) / 2; for (const p of punten(q)) if (p[2] > 3.01) { p[0] = mx + (p[0] - mx) * 0.95; p[1] = my + (p[1] - my) * 0.95; } verwacht = 'dop houdt niet'; }
  if (k === 'spits') { const q = d[2], L = Math.max(...q.driehoeken.map((p) => p[2])), v = q.driehoeken.filter((p) => p[2] === L), m = [0, 1].map((c) => v.reduce((a, p) => a + p[c], 0) / v.length); for (const p of new Set(v)) for (const c of [0, 1]) p[c] = m[c] + (p[c] - m[c]) * 0.3; verwacht = 'punt te spits'; }
  if (k === 'stekel') { const q = d[1].driehoeken, L = Math.max(...q.map((p) => p[2])), v = q.find((p) => p[2] === L), [x, y] = v; for (const p of new Set(q)) if (p[2] === L && p[0] === x && p[1] === y) p[2] += 3; verwacht = 'punt te spits'; }
  // gelijkDicht: gewoon model voor gelijk uitgeven, gelijk model voor gewoon, en de dop zonder blokje eronder
  if (k === 'inham') { nodig.gelijkDicht = true; verwacht = 'mm onder de rand'; }
  if (k === 'uitstek') { nodig.gelijkDicht = false; verwacht = 'mm hoger'; }
  if (k === 'geenblok') { d[d.length - 1] = ontwerp({ ...basis, gelijkDicht: false, maat: o.maten.breed }).delen.at(-1); nodig.maat = o.maten.breed; verwacht = 'mm2 van de dop'; }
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
    const n = Math.max(1, Math.min(2, availableParallelism() - 1));
    for (let k = 0; k < n; k++) {
      const w = new Worker(new URL(import.meta.url), { argv: process.argv.slice(2), resourceLimits: { maxOldGenerationSizeMb: 700 } }), geef = () => (volgende < taken.length ? w.postMessage({ n: volgende, t: taken[volgende++] }) : w.terminate());
      w.on('message', ({ n: nr, r }) => { uit[nr] = r; klaar++; geef(); if (klaar === taken.length) af(); });
      geef();
    }
  });
  const f = (x, d = 1) => (Number.isFinite(x) ? x.toFixed(d) : '-');
  let mis = 0;
  console.log('MODELLEN: speling in het echt / uitgeschoven / overlap / wand / overhang / dikte van de kop / tijd');
  taken.forEach((t, n) => {
    const r = uit[n], m = r.meet ?? {};
    if (!r.ok) mis++;
    if (t.soort === 'fout') return;
    const wat = t.soort !== 'teststuk' ? `${t.soort === 'ruim' ? '+0,3 ' : t.c.w3 ? 'W3 ' : '   '}${t.c.vorm} ${JSON.stringify({ ...t.c, vorm: undefined, w3: undefined, punten: undefined }).replace(/["{}]/g, '')}` : `   teststuk ${t.g}`;
    console.log(`${r.ok ? 'goed' : 'FOUT'} ${wat.padEnd(58)} ${f(m.speling, 3)}  ${f(m.lengte, 0).padStart(4)} mm  ${f(m.overlap).padStart(5)} mm  ${f(m.wand, 2)}  ${f(m.overhang)}  ${f(m.punt)}  ${f(r.sec)} s${r.ok ? '' : '  ' + r.fouten.join('; ')}`);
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
  zeg(weigert({ stopHelling: 0.1 }, 'stopHelling') && weigert({ stopHelling: 0.01 }, 'stopHelling') && weigert({ stopHelling: 'veel' }, 'stopHelling'), 'te steile, te vlakke of onleesbare stop wordt geweigerd');
  zeg(weigert({ klikGroef: 0.8 }, 'klikGroef') && weigert({ klikGroef: 0.2 }, 'klikGroef'), 'te diepe of te ondiepe klik wordt geweigerd');
  zeg(STANDAARD.gelijkDicht === false && weigert({ gelijkDicht: true, dop: false }, 'met de dop') && weigert({ gelijkDicht: true, conus: 0.25, schalen: 7, lengte: 700 }, 'vaste stop') && weigert({ gelijkDicht: true, lengte: 920 }, 'hoog') && !weigert({ lengte: 920 }, 'hoog'), 'gelijkDicht staat standaard uit en wordt geweigerd zonder dop, zonder vaste stop of boven 180 mm');
  zeg(weigert({ naam: '🦄' }, 'kan nog niet'), 'plaatje in de naam wordt geweigerd met uitleg');
  const zelfde = (a, b) => Buffer.compare(naarSTL(ontwerp({ vorm: 'rond', naam: a }).delen), naarSTL(ontwerp({ vorm: 'rond', naam: b }).delen)) === 0;
  zeg(['❤️', '❤', '♡', '💙', '💖', '🖤', '🤍', '🧡', '🩷', '❣️'].every((h) => schoneNaam(`Noor ${h}`) === 'Noor ♥') && zelfde('Noor ❤️', 'Noor ♥'), 'elk hartje van een telefoon wordt het gewone hart');
  zeg(["’", "‘", "ʼ", "´", "`", "′"].every((h) => schoneNaam(`d${h}Arc`) === "d'Arc") && zelfde('d’Arc', "d'Arc"), 'kromme apostrof wordt een rechte');
  zeg(schoneNaam(' Jan\u00a0–\u200b Piet\ufe0f ') === 'Jan - Piet' && !ontwerp({ vorm: 'rond', naam: '\ufe0f ' }).tekst, 'lang streepje, vreemde spatie en onzichtbare tekens gaan goed');
  for (const set of SETS) { const m = alleMaten('kling', set); zeg(m.gemaakt > 50 && !m.fouten.length, `kling ${JSON.stringify(set)} werkt op elke hele maat vanaf ${m.begin} mm${m.fouten.length ? ': ' + m.fouten[0].join(' ') : ''}`); }
  const s = spelingUitTest([{ nominaal: 0.3, mm: 11 }, { nominaal: 0.4, mm: 16 }, { nominaal: 0.5, mm: 21 }]);
  zeg(s.ok && s.zeker && Math.abs(s.speling - 0.48) < 1e-9, `printer die 0,08 mm krapper print krijgt advies ${s.speling} mm`);

  for (const vorm of ['rond', 'ster', 'maan']) {
    const o = ontwerp({ vorm }), a = o.aansluiting, d = leesSTL(naarSTL(o.delen.slice(0, 1)))[0];
    zeg(a.vrij && [0.6, 17, a.hoogte].every((z) => { const l = doorsnede(d, z).lussen[0], af = ruimte(a.omtrek, l); return af > -0.001 && af < a.verloop; }), `aansluitmaat onderaan de greep klopt (${vorm})`);
  }
  const g = gevoeligheid(ontwerp({}).maten, { speling: 0.4, schalen: 6 }, [-0.1, 0, 0.1, 0.3]);
  zeg(g.every((x) => !x.valt) && g[2].lengte - g[1].lengte < 30 && g[1].lengte - g[0].lengte < 30, `0,1 mm printerafwijking scheelt ${f(g[2].lengte - g[1].lengte, 0)} mm op het geheel, bij 0,3 mm ruimer blijft er ${f(g[3].overlap, 0)} mm in elkaar`);

  // de grens van W3, per vorm over drie werkelijke spelingen: 0,4 en 0,3 en 0,5
  const gezakt = [];
  const W3HIER = W3.filter((_, nr) => nr % stukken === stuk - 1);
  W3.forEach((vorm, nr) => {
    if (!W3HIER.includes(vorm)) return;
    const r = taken.map((t, n) => [t, uit[n]]).filter(([t]) => t.soort === 'model' && t.nr === nr).map(([, x]) => x);
    const ok = r.length === 3 && r.every((x) => x.ok && x.sec <= W3GRENS.seconden && x.meet.lengte >= W3GRENS.lengte && x.meet.overlap >= W3GRENS.overlap
      && Math.max(...x.meet.bed, x.meet.hoogte) <= W3GRENS.bak);
    if (!ok) gezakt.push(vorm);
  });
  console.log(`\nGRENS W3: ${W3HIER.length - gezakt.length} van ${W3HIER.length} vormen goed${stukken > 1 ? ` in stuk ${stuk} van ${stukken}` : ''}${gezakt.length ? ' (gezakt: ' + gezakt.join(', ') + ')' : ''} -> ${gezakt.length <= W3GRENS.zakkenMag ? 'JA' : gezakt.length === 1 ? 'NOG NIET: deze vorm schrappen en opnieuw meten' : 'NEE'}`);
  console.log(`${taken.length} modellen, ${mis} fout, ${f((performance.now() - start) / 1000, 0)} s, geheugen hooguit ${f(process.resourceUsage().maxRSS / 1024, 0)} MB`);
  process.exit(mis || gezakt.length ? 1 : 0);
}
