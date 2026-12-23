// HET PAKKET
// node maak.js --proef              maakt en meet het hele pakket in de tijdelijke map. Verandert hier niets.
// node maak.js --zip                hetzelfde, na de tests van kern en greep. Alles goed? Dan pas nieuwe stl/, sword-test-print.zip en pagina/sword-test-print.zip.
// EEN TESTER
// node maak.js TEST <map> '{"speling":0.6}'      andere kling (speling, maat, wand, overlap, schalen, dopSpeling, stopHelling, klikGroef). Zet de speling van die tester er altijd bij.
// node maak.js TEST <map> '{}' '{"passing":0.34}'  andere greep (passing, wand)
// node maak.js NAAM <map>                        alleen een greep met die naam. Mag niet in de repo staan.
import { mkdirSync, mkdtempSync, writeFileSync, readFileSync, readdirSync, copyFileSync, renameSync, statSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, relative, isAbsolute } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { crc32, deflateRawSync, inflateRawSync } from 'node:zlib';
import { ontwerp, naarSTL, leesSTL, toets, teststuk } from '../kern/index.js';
import { doorsnede } from '../kern/toetsen.js';
import { maakGreep, kokerUit } from '../greep/index.js';
import { toets as toetsGreep } from '../greep/toets.js';

const HIER = fileURLToPath(new URL('.', import.meta.url)), REPO = resolve(HIER, '../../..');
const ZIP = 'sword-test-print.zip', KAART = 'TEST-CARD.txt';
// Een vaste maat voor alle drie de klingen: dan past dezelfde greep op A, B en C.
const KLING = { vorm: 'kling', lengte: 350, schalen: 4, naam: '', maat: 45 };
const SPELING = { A: 0.3, B: 0.4, C: 0.5 };
// Wat de testkaart belooft. delen, maat in mm (2 mm speling) en massieve inhoud in cm3 (8% speling; daarop rusten gewicht en printtijd).
const BELOOFD = {
  '1-fit-test-0.4.stl': { delen: 2, maat: [26.5, 26, 40], inhoud: 18.4, steekt: 20 },
  '1-fit-test-0.5.stl': { delen: 2, maat: [26.5, 26, 40], inhoud: 18.1, steekt: 25 },
  '2-blade-A.stl': { delen: 5, maat: [45, 50.3, 106.3], inhoud: 66.2, open: 350 },
  '2-blade-B.stl': { delen: 5, maat: [45, 50.3, 106.3], inhoud: 64, open: 350 },
  '2-blade-C.stl': { delen: 5, maat: [45, 50.3, 106.3], inhoud: 61.7, open: 350 },
  '3-grip.stl': { delen: 1, maat: [98.8, 26.4, 144], inhoud: 70.8 },
};
const TOTAAL = [460, 475]; // mm, kaart: "about 47 cm"

const fouten = [];
const meld = (wat, lijst, extra = '') => { console.log(`${lijst.length ? 'FOUT' : 'goed'}  ${wat} ${lijst.join('; ')} ${extra}`.trimEnd()); lijst.forEach((f) => fouten.push(`${wat}: ${f}`)); };
const kort = (m) => JSON.stringify(m, (q, v) => (typeof v === 'number' ? +v.toFixed(2) : v));

/** Maakt kling(en) en greep in map uit, en keurt ze. */
function maak(uit, { naam = 'TEST', kling = {}, greep = {}, passtuk = false } = {}) {
  mkdirSync(uit, { recursive: true });
  const wensen = {}, schrijf = (f, stl) => writeFileSync(join(uit, f), stl);
  if (passtuk) for (const s of [0.4, 0.5]) {
    const o = teststuk(s), stl = naarSTL(o.delen), f = `1-fit-test-${s}.stl`;
    schrijf(f, stl); wensen[f] = o.instellingen;
  }
  const spelingen = Object.keys(kling).length ? { X: kling.speling } : SPELING;
  const klingen = Object.entries(spelingen).map(([k, speling]) => [k, ontwerp({ ...KLING, ...kling, speling })]);
  for (const [k, o] of klingen) {
    const stl = naarSTL(o.delen), r = toets(stl, o.instellingen), f = `2-blade-${k}.stl`;
    meld(`kling ${k}`, r.fouten, `${o.maten.breed.toFixed(1)} x ${o.maten.diep.toFixed(1)} x ${o.maten.schaalLengte.toFixed(0)} mm, breekt ${o.maten.breekKracht.toFixed(0)} N (GOK), lippen ${o.maten.klikLippen} ${o.waarschuwingen.join(' ')}`);
    if (naam === 'TEST') { schrijf(f, stl); wensen[f] = o.instellingen; }
  }
  const midden = klingen[Math.floor(klingen.length / 2)][1];
  const g = maakGreep({ stijl: 'ridder', hand: 'kind', naam, koker: kokerUit(midden), passing: 0.3, ...greep }), stl = naarSTL(g.delen);
  keurGreep(stl, g, klingen);
  schrijf('3-grip.stl', stl);
  return { wensen, greep: g, klingen };
}
/** De greep tegen de echte koker uit elke kling, gemeten in de STL. */
function keurGreep(stl, g, klingen) {
  const z = [g.naarPrint([0, 0, 0])[2], g.naarPrint([0, 0, g.maten.handruimte])[2]].sort((a, b) => a - b);
  for (const [k, o] of klingen) {
    const m = kokerUit(o).midden, lijn = doorsnede(leesSTL(naarSTL([o.delen[0]]))[0], 1.1).lussen[0].map(([x, y]) => [x - m[0], (y - m[1]) * -1]).reverse();
    const r = toetsGreep(stl, { koker: { lijn, van: g.koker.van, tot: g.koker.tot }, hand: 'kind', handvat: z });
    meld(`greep op kling ${k}`, r.fouten, kort(r.metingen));
  }
}

// ---------- zip schrijven en lezen, zonder bibliotheek ----------
function maakZip(lijst) {
  const d = new Date(), tijd = (d.getHours() << 11) | (d.getMinutes() << 5) | (d.getSeconds() >> 1), dag = ((d.getFullYear() - 1980) << 9) | ((d.getMonth() + 1) << 5) | d.getDate();
  const stukken = [], index = []; let plek = 0;
  for (const [naam, inhoud] of lijst) {
    const n = Buffer.from(naam), klein = deflateRawSync(inhoud, { level: 9 }), kop = Buffer.alloc(26);
    [20, 0, 8, tijd, dag].forEach((v, k) => kop.writeUInt16LE(v, 2 * k));
    kop.writeUInt32LE(crc32(inhoud), 10); kop.writeUInt32LE(klein.length, 14); kop.writeUInt32LE(inhoud.length, 18); kop.writeUInt16LE(n.length, 22);
    const staart = Buffer.alloc(14); staart.writeUInt32LE(plek, 10);
    const lokaal = Buffer.concat([Buffer.from('PK\x03\x04'), kop, n, klein]);
    index.push(Buffer.concat([Buffer.from('PK\x01\x02'), Buffer.from([20, 0]), kop, staart.subarray(0, 14), n]));
    stukken.push(lokaal); plek += lokaal.length;
  }
  const dir = Buffer.concat(index), eind = Buffer.alloc(22);
  eind.write('PK\x05\x06', 'latin1'); eind.writeUInt16LE(lijst.length, 8); eind.writeUInt16LE(lijst.length, 10); eind.writeUInt32LE(dir.length, 12); eind.writeUInt32LE(plek, 16);
  return Buffer.concat([...stukken, dir, eind]);
}
function leesZip(b) {
  const e = b.lastIndexOf(Buffer.from('PK\x05\x06')), uit = new Map();
  for (let k = 0, p = b.readUInt32LE(e + 16); k < b.readUInt16LE(e + 10); k++) {
    const n = b.readUInt16LE(p + 28), naam = b.toString('utf8', p + 46, p + 46 + n), q = b.readUInt32LE(p + 42), van = q + 30 + b.readUInt16LE(q + 26) + b.readUInt16LE(q + 28);
    const inhoud = inflateRawSync(b.subarray(van, van + b.readUInt32LE(p + 20)));
    if (crc32(inhoud) !== b.readUInt32LE(p + 16)) throw new Error(`${naam} is beschadigd in de zip`);
    uit.set(naam, inhoud); p += 46 + n + b.readUInt16LE(p + 30) + b.readUInt16LE(p + 32);
  }
  return uit;
}

/** Meet elk bestand uit de zip na en vergelijkt met wat de kaart belooft. */
function meetNa(zip, wensen, g) {
  const inhoud = leesZip(zip), wil = [KAART, ...Object.keys(BELOOFD)];
  meld('inhoud van de zip', [...wil.filter((n) => !inhoud.has(n)).map((n) => `${n} ontbreekt`), ...[...inhoud.keys()].filter((n) => !wil.includes(n)).map((n) => `${n} hoort er niet in`)]);
  for (const [naam, eis] of Object.entries(BELOOFD)) {
    if (!inhoud.has(naam)) continue;
    const f = [], stl = inhoud.get(naam), delen = leesSTL(stl), lo = [1 / 0, 1 / 0, 1 / 0], hi = [-1 / 0, -1 / 0, -1 / 0]; let vol = 0, open = 0;
    for (const d of delen) {
      const rand = new Map();
      for (const t of d.t) {
        const [a, b, c] = t.map((i) => d.p[i]);
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6000;
        for (let k = 0; k < 3; k++) { const s = `${t[k]},${t[(k + 1) % 3]}`; rand.set(s, (rand.get(s) ?? 0) + 1); }
      }
      for (const [s, n] of rand) if (n !== 1 || rand.get(s.split(',').reverse().join()) !== 1) open++;
      for (const p of d.p) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], p[k]); hi[k] = Math.max(hi[k], p[k]); }
    }
    const maat = hi.map((h, k) => h - lo[k]);
    if (delen.length !== eis.delen) f.push(`${delen.length} losse delen in plaats van ${eis.delen}`);
    if (open) f.push(`niet dicht, ${open} randen`);
    if (Math.abs(lo[2]) > 0.02) f.push(`staat op ${lo[2].toFixed(2)} mm, niet op het bed`);
    if (maat.some((m) => m > 180)) f.push('past niet op 180 mm');
    maat.forEach((m, k) => { if (Math.abs(m - eis.maat[k]) > 2) f.push(`maat ${'xyz'[k]} is ${m.toFixed(1)}, was ${eis.maat[k]}: kaart, LEESMIJ en berichten nakijken`); });
    if (Math.abs(vol / eis.inhoud - 1) > 0.08) f.push(`inhoud is ${vol.toFixed(1)} cm3, was ${eis.inhoud}: gewicht en tijd op de kaart kloppen niet meer`);
    let extra = `${delen.length} delen, ${maat.map((m) => m.toFixed(1)).join(' x ')} mm, ${vol.toFixed(1)} cm3 massief`;
    if (wensen[naam]) { // passtuk en kling: speling, uitschuiven, dop, punt en overhang, uit het bestand zelf
      const r = toets(stl, wensen[naam]); f.push(...r.fouten);
      if (r.ok) {
        extra += `, speling ${r.meet.speling.toFixed(2)}, open ${r.meet.lengte.toFixed(0)} mm`;
        const steekt = r.meet.lengte - r.meet.hoogte;
        if (eis.steekt && Math.abs(steekt - eis.steekt) > 0.5) f.push(`kern steekt ${steekt.toFixed(1)} mm uit, de tabel op de kaart rekent met ${eis.steekt}`);
        if (eis.open && Math.abs(r.meet.lengte - eis.open) > 5) f.push(`open ${r.meet.lengte.toFixed(0)} mm, kaart zegt 35 cm`);
      }
    } else {
      const totaal = 350 + maat[2] - g.maten.insteek; extra += `, zwaard samen ${totaal.toFixed(0)} mm`;
      if (totaal < TOTAAL[0] || totaal > TOTAAL[1]) f.push(`zwaard samen ${totaal.toFixed(0)} mm, kaart zegt 47 cm`);
    }
    meld(`${naam} uit de zip`, f, extra);
  }
  meld('testkaart', kaartFouten(inhoud.get(KAART)?.toString('utf8') ?? ''));
}
/** De vier punten van de keuring die een proef laten mislukken, plus de tekens die elk kladblok toont. */
function kaartFouten(t) {
  const plat = t.replace(/\s+/g, ' '), moet = ['set Brim type to "No-brim"', 'stays about 10 mm out', 'Pull on the blade before you flick it', 'SEND IT BACK', 'aged 18 and over', 'not for children under 3', "haven't seen one printed yet"];
  return [...moet.filter((s) => !plat.includes(s)).map((s) => `mist: ${s}`), ...(/[^\x0a\x0d\x20-\x7e]/.test(t) ? ['vreemde tekens'] : []), ...(/\[[A-Z]+\]/.test(t) ? ['nog een open plek tussen haken'] : [])];
}

const bronnen = () => ['kern', 'greep'].flatMap((m) => readdirSync(join(HIER, '..', m)).filter((f) => f.endsWith('.js')).map((f) => join(HIER, '..', m, f)));
const stempel = () => createHash('sha256').update(Buffer.concat(bronnen().map((f) => readFileSync(f)))).digest('hex');

function pakket(echt) {
  const voor = stempel();
  if (echt) {
    const rust = Math.min(...bronnen().map((f) => (Date.now() - statSync(f).mtimeMs) / 60000));
    if (rust < 15) throw new Error(`Kern of greep is ${rust.toFixed(0)} minuten geleden nog veranderd. Wacht tot de bouwers klaar melden (minstens 15 minuten rust).`);
    for (const [map, ...arg] of [['kern'], ['greep', 'ridder']]) {
      console.log(`test van ${map} loopt, dit duurt minuten`);
      const r = spawnSync(process.execPath, ['test.js', ...arg], { cwd: join(HIER, '..', map), encoding: 'utf8', maxBuffer: 1 << 26 });
      meld(`test van ${map}`, r.status === 0 ? [] : [(r.stdout + r.stderr).split('\n').filter((l) => /fout/i.test(l)).slice(-5).join(' | ') || `stopte met ${r.status}`]);
    }
    if (fouten.length) return;
  }
  const klad = mkdtempSync(join(tmpdir(), 'zwaardproef-')), { wensen, greep } = maak(klad, { passtuk: true });
  const namen = Object.keys(BELOOFD), zip = maakZip([[KAART, readFileSync(join(HIER, KAART))], ...namen.map((f) => [f, readFileSync(join(klad, f))])]);
  writeFileSync(join(klad, ZIP), zip);
  meetNa(readFileSync(join(klad, ZIP)), wensen, greep);
  if (stempel() !== voor) fouten.push('kern of greep veranderde tijdens het maken: opnieuw draaien');
  // voor de tweede keuring, los van de kern: py -3.14 ../proef/keur.py <map>
  writeFileSync(join(klad, 'lijst.json'), JSON.stringify({ kern: voor.slice(0, 12), lijst: Object.entries(wensen).map(([f, w]) => ({ id: f.slice(0, -4), stl: f, groep: 'vorm', wens: { ...w, maxHoogte: 180 } })) }));
  console.log(`\nMap: ${klad}\nZip: ${(zip.length / 1024).toFixed(0)} KB, sha256 ${createHash('sha256').update(zip).digest('hex').slice(0, 16)}, stand van kern en greep ${voor.slice(0, 12)}`);
  if (!echt || fouten.length) return;
  mkdirSync(join(HIER, 'stl'), { recursive: true }); mkdirSync(join(HIER, 'pagina'), { recursive: true });
  for (const f of namen) copyFileSync(join(klad, f), join(HIER, 'stl', f));
  for (const doel of [join(HIER, ZIP), join(HIER, 'pagina', ZIP)]) { writeFileSync(`${doel}.nieuw`, zip); renameSync(`${doel}.nieuw`, doel); }
}

const [wat, map, k = '{}', g = '{}'] = process.argv.slice(2);
try {
  if (wat === '--zip' || wat === '--proef') pakket(wat === '--zip');
  else if (!wat || !map || wat.startsWith('-')) { console.log(readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').filter((l) => l.startsWith('//')).slice(0, 8).join('\n')); process.exitCode = 1; }
  else {
    const uit = resolve(map), weg = relative(REPO, uit), kling = JSON.parse(k);
    if (!weg.startsWith('..') && !isAbsolute(weg)) throw new Error('Kies een map buiten de repo: die is openbaar.');
    if (Object.keys(kling).length && !(kling.speling > 0)) throw new Error('Zet de speling van deze tester erbij: A = 0.3, B = 0.4, C = 0.5.');
    maak(uit, { naam: wat, kling, greep: JSON.parse(g) });
  }
} catch (e) { fouten.push(e.message); }
console.log(fouten.length ? `\nNIET VERSTUREN, ${fouten.length} fout:\n- ${fouten.join('\n- ')}` : '\nALLES GOED');
if (fouten.length) process.exitCode = 1;
