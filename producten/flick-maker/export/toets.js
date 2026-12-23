import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { ontwerp } from '../kern/ontwerp.js';
import { VORMEN } from '../kern/vormen.js';
import { naarSTL, naarSTLPerDeel, leesSTL, naar3MF, lees3MF, schoonNet, keurNet, ExportFout } from './index.js';
import { leesZip } from './zip.js';
import { omvang, inhoud } from './net.js';
import { VOORBEELD, KLEUREN, inKleur } from './maak-voorbeelden.js';

let goed = 0, mis = 0;
async function toets(naam, f) {
  try { await f(); goed++; console.log(`ok   ${naam}`); } catch (e) { mis++; console.log(`FOUT ${naam}\n     ${e.message.split('\n').slice(0, 4).join('\n     ')}`); }
}
const rond = (d) => d.map((p) => p.map((x) => { const f = Math.fround(x); return Math.abs(f) < 1e-6 ? 0 : f; }));
const maat = (d) => { const { lo, hi } = omvang(d); return hi.map((x, i) => x - lo[i]); };
const volume = (d) => inhoud(d, Array.from({ length: d.length / 3 }, (_, i) => [3 * i, 3 * i + 1, 3 * i + 2]));
const bijna = (a, b, m, tekst) => assert.ok(Math.abs(a - b) <= m, `${tekst}: ${a} tegen ${b}`);

/** Blok met hoeken 0..x, 0..y, 0..z; twaalf driehoeken, naar buiten. */
function blok([x, y, z], [a, b, c] = [0, 0, 0]) {
  const h = (i) => [a + (i & 1 ? x : 0), b + (i & 2 ? y : 0), c + (i & 4 ? z : 0)];
  return [[0, 2, 3], [0, 3, 1], [4, 5, 7], [4, 7, 6], [0, 1, 5], [0, 5, 4], [2, 6, 7], [2, 7, 3], [0, 4, 6], [0, 6, 2], [1, 3, 7], [1, 7, 5]].flat().map(h);
}

/** Zo wijzen de slicers filamenten toe. Nagemaakt uit hun broncode (zie LEESMIJ.md), het zijn niet de programma's zelf. */
function alsSlicer(model, soort) {
  const perKleur = new Map(), perGroep = new Map();
  for (const g of [...new Set(model.delen.map((d) => d.groep))].sort((a, b) => a - b)) {
    const k = model.delen.find((d) => d.groep === g).kleur;
    if (!perKleur.has(k)) perKleur.set(k, perKleur.size + 1);
    perGroep.set(g, perKleur.get(k));
  }
  return model.delen.map((d) => (soort === 'orca' ? d.filament : perGroep.get(d.groep)));
}

/** hersteld: de bron bevatte platte driehoeken, dan mogen de driehoeken anders liggen (vorm, maat en inhoud niet). */
async function heenEnTerug(delen, opties, hersteld = false) {
  const b = await naar3MF(delen, opties), m = await lees3MF(b);
  assert.equal(m.eenheid, 'millimeter');
  assert.equal(m.delen.length, delen.length);
  m.delen.forEach((d, i) => {
    const bron = rond(delen[i].driehoeken), k = keurNet(schoonNet(d));
    assert.deepEqual(k.fouten, []);
    assert.equal(d.naam, d.naamInstelling, 'naam in model en instellingen');
    if (!hersteld) assert.deepEqual(d.driehoeken, bron, 'elke driehoek gelijk');
    maat(bron).forEach((x, a) => bijna(maat(d.driehoeken)[a], x, 1e-4, `maat ${'xyz'[a]} van ${d.naam}`));
    bijna(volume(d.driehoeken), volume(delen[i].driehoeken), 1e-3 * Math.abs(volume(delen[i].driehoeken)), 'inhoud');
  });
  assert.deepEqual(alsSlicer(m, 'orca'), alsSlicer(m, 'bambu'), 'zelfde filamentnummers in beide slicers');
  return { b, m };
}

const { delen } = ontwerp(VOORBEELD), kleurig = inKleur(delen);

await toets('3MF van het voorbeeld: elk deel dicht, driehoeken, namen en maten gelijk na teruglezen', async () => {
  const { m } = await heenEnTerug(kleurig, { titel: 'Flick Emma' });
  assert.equal(m.titel, 'Flick Emma');
  assert.deepEqual(m.delen.map((d) => d.naam), delen.map((d) => d.naam));
  m.delen.forEach((d, i) => assert.equal(d.driehoeken.length, delen[i].driehoeken.length));
});
await toets('kleuren per deel: greep en dop filament 1, schalen 2 en 3', async () => {
  const m = await lees3MF(await naar3MF(kleurig));
  assert.deepEqual(m.delen.map((d) => d.kleur), kleurig.map((d) => d.kleur));
  assert.deepEqual(m.delen.map((d) => d.filament), kleurig.map((d) => KLEUREN.indexOf(d.kleur) + 1));
});
await toets('OrcaSlicer: elke kleurgroep heeft precies een kleur, en het geheel zelf heeft geen kleur', async () => {
  const x = (await leesZip(await naar3MF(kleurig))).get('3D/3dmodel.model');
  assert.ok([...x.matchAll(/<m:colorgroup[^>]*>(.*?)<\/m:colorgroup>/g)].every((g) => g[1].match(/<m:color /g).length === 1));
  assert.doesNotMatch(x.match(/<object [^>]*>\s*<components>/)[0], /pid|pindex/);
});
await toets('bestand doet zich niet voor als dat van een ander programma', async () => {
  const z = await leesZip(await naar3MF(kleurig));
  assert.ok(![...z.values()].some((t) => /BambuStudio|OrcaSlicer|PrusaSlicer|Slic3r/i.test(t)));
  assert.deepEqual([...z.keys()], ['[Content_Types].xml', '_rels/.rels', '3D/3dmodel.model', 'Metadata/model_settings.config']);
});
await toets('op de plaat: onderkant op 0, niets onder nul', async () => {
  const m = await lees3MF(await naar3MF(kleurig)), { lo } = omvang(m.delen.flatMap((d) => d.driehoeken));
  assert.deepEqual(m.plek.map((p, i) => Math.round((lo[i] + p) * 1000) / 1000), [10, 10, 0]);
});
await toets('hetzelfde ontwerp geeft precies hetzelfde bestand', async () => assert.deepEqual(await naar3MF(kleurig), await naar3MF(kleurig)));
for (const vorm of Object.keys(VORMEN)) await toets(`vorm ${vorm}: 3MF en STL heen en terug`, async () => {
  const d = ontwerp({ vorm }).delen;
  await heenEnTerug(d);
  assert.deepEqual(leesSTL(naarSTL(d)), rond(d.flatMap((q) => q.driehoeken)));
});
await toets('STL: lengte klopt, kop begint niet met solid, normalen lengte 1 en naar buiten', () => {
  const b = naarSTL(delen), v = new DataView(b.buffer), n = v.getUint32(80, true), t = leesSTL(b);
  assert.equal(b.length, 84 + 50 * n);
  assert.notEqual(new TextDecoder().decode(b.subarray(0, 5)), 'solid');
  for (let i = 0; i < n; i++) {
    const q = [0, 4, 8].map((o) => v.getFloat32(84 + 50 * i + o, true)), [a, c, d] = t.slice(3 * i, 3 * i + 3);
    bijna(Math.hypot(...q), 1, 1e-5, 'normaal');
    const u = c.map((x, k) => x - a[k]), w = d.map((x, k) => x - a[k]);
    assert.ok(q[0] * (u[1] * w[2] - u[2] * w[1]) + q[1] * (u[2] * w[0] - u[0] * w[2]) + q[2] * (u[0] * w[1] - u[1] * w[0]) > 0);
  }
});
await toets('STL per deel: samen gelijk aan de hele STL', () => {
  const los = naarSTLPerDeel(delen);
  assert.deepEqual(los.map((d) => d.naam), delen.map((d) => d.naam));
  assert.deepEqual(los.flatMap((d) => leesSTL(d.bytes)), leesSTL(naarSTL(delen)));
});
await toets('rare namen, dubbele namen en tekens uit andere talen komen heel terug', async () => {
  const namen = ['Şükrü & <Łukasz> "x"', 'さくら', 'deel', 'deel', '  ', 'a\u0000\nb'];
  const m = await lees3MF(await naar3MF(namen.map((naam, i) => ({ naam, driehoeken: blok([5, 5, 5], [i * 10, 0, 0]) }))));
  assert.deepEqual(m.delen.map((d) => d.naam), ['Şükrü & <Łukasz> "x"', 'さくら', 'deel', 'deel 2', 'deel 5', 'a b']);
});

// ---------- expres foute modellen ----------
await toets('platte driehoek (de bekende 3MF-fout) wordt weggewerkt zonder gat en met gelijke maat', async () => {
  const d = blok([30, 20, 10]), m = [15, 0, 0];                    // punt midden op rand (0,0,0)-(30,0,0)
  // vlak 4 is [0,1,5] langs die rand: het punt zit er alleen aan de voorkant in, met een platte driehoek ertussen
  const a = d[12], b = d[13], c = d[14];
  const fout = [...d.slice(0, 12), a, m, c, m, b, c, ...d.slice(15), a, b, m];
  const ruw = { naam: 'blok', punten: [], vlakken: [] }, nr = new Map();
  for (let i = 0; i < fout.length; i += 3) ruw.vlakken.push(fout.slice(i, i + 3).map((p) => { const s = p.join(); if (!nr.has(s)) { nr.set(s, ruw.punten.length); ruw.punten.push(p); } return nr.get(s); }));
  assert.match(keurNet(ruw).fouten.join(), /zonder oppervlak/, 'de fout moet er eerst in zitten');
  const { m: terug } = await heenEnTerug([{ naam: 'blok', driehoeken: fout }], {}, true);
  assert.equal(terug.delen[0].driehoeken.length, fout.length);
  bijna(volume(terug.delen[0].driehoeken), 6000, 1e-6, 'inhoud');
});
await toets('driehoek die pas door afronden plat wordt, gaat ook weg', async () => {
  const d = blok([200, 20, 10]), a = d[12], b = d[13], c = d[14], m = [100, 1e-7, 0];
  await heenEnTerug([{ naam: 'blok', driehoeken: [...d.slice(0, 12), a, m, c, m, b, c, ...d.slice(15), a, b, m] }], {}, true);
});
await toets('twee punten op 0,00001 mm van elkaar worden een punt', async () => {
  const d = blok([30, 20, 10]), a = d[12], b = d[13], c = d[14], m = [1e-5, 0, 0];
  const { m: t } = await heenEnTerug([{ naam: 'blok', driehoeken: [...d.slice(0, 12), a, m, c, m, b, c, ...d.slice(15), a, b, m] }], {}, true);
  assert.equal(t.delen[0].driehoeken.length, 36);
});
const weigert = (naam, driehoeken, reden) => toets(`weigert: ${naam}`, async () => {
  for (const f of [naarSTL, naar3MF]) await assert.rejects(async () => f([{ naam: 'fout', driehoeken }]), (e) => e instanceof ExportFout && reden.test(e.message));
});
const B = blok([10, 10, 10]);
await weigert('gat', B.slice(3), /open randen/);
await weigert('een vlak omgekeerd', [B[0], B[2], B[1], ...B.slice(3)], /omgedraaid/);
await weigert('dubbel vlak', [...B, ...B.slice(0, 3)], /dubbele vlakken/);
await weigert('vlak met zijn spiegelbeeld eraan', [...B, B[0], B[1], B[2], B[0], B[2], B[1]], /spiegelbeeld/);
await weigert('alles binnenstebuiten', B.flatMap((_, i) => (i % 3 ? [] : [B[i], B[i + 2], B[i + 1]])), /binnenstebuiten/);
await weigert('geen getal', [[NaN, 0, 0], ...B.slice(1)], /geldige maat/);
await weigert('leeg', [], /driehoeken/);
await toets('holte in een blok mag wel', () => heenEnTerug([{ naam: 'hol', driehoeken: [...blok([20, 20, 20]), ...blok([5, 5, 5], [6, 6, 6]).flatMap((_, i, d) => (i % 3 ? [] : [d[i], d[i + 2], d[i + 1]]))] }]));
await toets('weigert een foute kleur en meer dan 16 kleuren', async () => {
  await assert.rejects(naar3MF([{ naam: 'x', kleur: 'rood', driehoeken: B }]), /RRGGBB/);
  const veel = Array.from({ length: 17 }, (_, i) => ({ naam: `d${i}`, kleur: `#0000${(16 + i).toString(16)}`, driehoeken: blok([5, 5, 5], [i * 10, 0, 0]) }));
  await assert.rejects(naar3MF(veel), /Hooguit 16/);
  await heenEnTerug(veel.slice(1));
});
await toets('beschadigd bestand wordt bij teruglezen herkend', async () => {
  const b = await naar3MF(kleurig); b[Math.floor(b.length / 2)] ^= 255;
  await assert.rejects(lees3MF(b));
});
await toets('de twee voorbeeldbestanden zijn van deze code', async () => {
  const lees = (n) => new Uint8Array(readFileSync(new URL(`./voorbeelden/${n}`, import.meta.url)));
  assert.deepEqual(lees('flick-emma.stl'), naarSTL(delen));
  const terug = await lees3MF(lees('flick-emma-3-kleuren.3mf')), nu = await lees3MF(await naar3MF(kleurig, { titel: 'Flick Emma' }));
  assert.deepEqual(terug, nu);
});

console.log(`\n${goed} goed, ${mis} fout`);
process.exitCode = mis ? 1 : 0;
