// Maakt voor elk model in films.json losse STL's uit de echte rekenkern (kern en greep), elk deel apart, plus model.json met de maten.
//   node delen.mjs <werkmap> [film of alles] [cel]      cel 0.5 = echte kwaliteit, 1 = snelle proef
// Alles staat daarna in handstand: hoogte 0 is de onderkant van het handvat, de naam zit voor (y negatief). Verandert de kern, dan rekent hij opnieuw.
import { mkdirSync, writeFileSync, readFileSync, existsSync, readdirSync, renameSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { ontwerp, naarSTL } from '../kern/index.js';
import { naamStreken } from '../kern/letters.js';
import { maakGreep, kokerUit, HAND } from '../greep/index.js';
import { vorm } from '../vormen/index.js';

const hier = fileURLToPath(new URL('.', import.meta.url)), [werk, film = 'alles', celTekst = '0.5'] = process.argv.slice(2), cel = Number(celTekst);
if (!werk || !(cel >= 0.4 && cel <= 1.5)) { console.error('gebruik: node delen.mjs <werkmap> [1|2|3|alles] [cel 0.5 tot 1]'); process.exit(2); }
const L = JSON.parse(readFileSync(join(hier, 'films.json'), 'utf8'));
if (film !== 'alles' && !L.films[film]) { console.error(`onbekende film: ${film}`); process.exit(2); }
const ids = [...new Set((film === 'alles' ? Object.values(L.films) : [L.films[film]]).flatMap((f) => f.modellen))];
// vingerafdruk van alle rekenbestanden: een nieuwe kern geeft vanzelf nieuwe delen
const kern = createHash('sha1');
for (const map of ['kern', 'greep', 'vormen']) for (const f of readdirSync(join(hier, '..', map)).filter((x) => x.endsWith('.js')).sort()) kern.update(readFileSync(join(hier, '..', map, f)));
kern.update(readFileSync(fileURLToPath(import.meta.url))); const kernStempel = kern.digest('hex').slice(0, 12);

// kling zoals greep/maak-overzicht.js en LEESMIJ.md hem gebruiken
const KLING = { vorm: 'kling', lengte: 600, schalen: 5, naam: '' };
const verplaats = (d, [x, y, z]) => d.map((p) => [p[0] + x, p[1] + y, p[2] + z]);
const kader = (d) => [0, 1, 2].flatMap((k) => { let a = Infinity, b = -Infinity; for (const p of d) { a = Math.min(a, p[k]); b = Math.max(b, p[k]); } return [a, b]; }); // x0 x1 y0 y1 z0 z1
let zwaard = null;

function metGreep(m) {
  zwaard ??= ontwerp(KLING);
  const koker = kokerUit(zwaard), hand = 'volwassen', g = maakGreep({ stijl: m.greep, hand, naam: m.naam, koker, cel });
  const kokers = zwaard.delen.filter((d) => d.soort === 'schaal').map((d) => verplaats(d.driehoeken, [-koker.midden[0], -koker.midden[1], g.bodem]));
  // waar de letters liggen: zelfde rekensom als naamPlan in greep/index.js, uit de maten die maakGreep teruggeeft
  const s = naamStreken(m.naam), h = g.maten.letter, k = h / 10, H = g.maten.handruimte;
  // per letter: waar hij begint en eindigt langs de greep
  const letters = [...m.naam].map((_, i) => { const tot = naamStreken(m.naam.slice(0, i + 1)).breedte; return H / 2 - (s.breedte * k) / 2 + tot * k; });
  const naam = { tekst: m.naam, hoogte: h, half: Math.max(0.8, 0.1 * h), diep: g.instellingen.letterDiepte, z0: H / 2 - (s.breedte * k) / 2, z1: H / 2 + (s.breedte * k) / 2, om: ((s.boven + s.onder) / 2) * k, k, streken: s.streken, eindes: letters };
  return { greep: g.delen[0].driehoeken.map(g.naarHand), kokers, naam, midden: H / 2, slag: zwaard.maten.slag, lengte: zwaard.maten.totaal };
}

function gewoonDing(m) {
  // de omtrek uit vormen/ door de gewone ingang voor eigen tekeningen van de kern; 45 punten is genoeg, de kern maakt er een vloeiende lijn van
  const v = vorm(m.ding); if (!v) throw new Error(`onbekende vorm: ${m.ding}`);
  if (v.baan.soort !== 'recht') throw new Error(`${m.ding} is niet recht en kan nog niet in de kern`);
  const o = v.omtrek(), DIK = { ...KLING, schalen: 6 }; // zes kokers: dikker, dus meer een echt ding
  // de kern weigert sommige puntverdelingen van dezelfde omtrek (gezien 23 dec bij de wortel): dan een andere verdeling, de vorm blijft gelijk
  let z = null, reden = '';
  if (m.ding === 'potlood') z = ontwerp({ ...DIK, vorm: 'zeshoek' });
  else for (const n of [36, 30, 16]) { try { z = ontwerp({ ...DIK, vorm: 'tekening', punten: Array.from({ length: n }, (_, i) => o[Math.floor((i * o.length) / n)]) }); break; } catch (e) { reden = e.message; } }
  if (!z) throw new Error(reden);
  const p = z.aansluiting.omtrek, xs = p.map((q) => q[0]), ys = p.map((q) => q[1]), mx = (Math.min(...xs) + Math.max(...xs)) / 2, my = (Math.min(...ys) + Math.max(...ys)) / 2;
  const kokers = z.delen.filter((d) => d.soort === 'schaal').map((d) => verplaats(d.driehoeken, [-mx, -my, 0]));
  const dop = z.delen.find((d) => d.soort === 'dop'), dopDelen = dop ? verplaats(dop.driehoeken, [-mx - z.dopVerschuiving[0], -my - z.dopVerschuiving[1], -3]) : null;
  // blad, gum of handvat: platte omtrek uit vormen/, op schaal gebracht met de echte breedte van deze koker
  const g = v.greep(v.maat.standaard), k = z.maten.breed / v.maat.standaard;
  const knop = g.knop && { omtrek: g.knop.omtrek.map(([x, y]) => [x * k, y * k]), dikte: Math.min(g.knop.dikte * k, z.maten.diep * 0.6), op: dop ? -3 : 0 };
  return { greep: null, dop: dopDelen, kokers, knop, naam: null, midden: 40, slag: z.maten.slag, lengte: z.maten.totaal };
}

let fout = 0;
for (const id of ids) {
  const m = L.modellen[id], map = join(werk, 'delen', id), stempel = createHash('sha1').update(kernStempel + cel + JSON.stringify([m.greep, m.ding, m.naam])).digest('hex').slice(0, 12);
  if (existsSync(join(map, 'model.json')) && JSON.parse(readFileSync(join(map, 'model.json'), 'utf8')).stempel === stempel) { console.log(`[delen] ${id}: staat er al`); continue; }
  const t0 = Date.now();
  try {
    const r = m.greep ? metGreep(m) : gewoonDing(m);
    mkdirSync(map, { recursive: true });
    const bewaar = (naam, driehoeken) => { writeFileSync(join(map, `${naam}.stl`), naarSTL([{ driehoeken }])); return { naam, kader: kader(driehoeken) }; };
    const delen = [...(r.greep ? [bewaar('greep', r.greep)] : []), ...(r.dop ? [bewaar('dop', r.dop)] : []), ...r.kokers.map((d, i) => bewaar(`koker${i}`, d))];
    if (r.kokers.length < 3 || !(r.slag > 20)) throw new Error('te weinig kokers of geen slag');
    writeFileSync(join(map, 'model.deel.json'), JSON.stringify({ stempel, id, cel, aantal: r.kokers.length, slag: r.slag, lengte: r.lengte, midden: r.midden, naam: r.naam, knop: r.knop ?? null, delen }));
    renameSync(join(map, 'model.deel.json'), join(map, 'model.json')); // pas geldig als alles er staat
    console.log(`[delen] ${id}: ${delen.length} delen, slag ${r.slag.toFixed(1)} mm, uitgeschoven ${r.lengte.toFixed(0)} mm, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  } catch (e) { fout++; console.error(`[delen] FOUT ${id}: ${e.message}`); }
}
process.exit(fout ? 1 : 0);
