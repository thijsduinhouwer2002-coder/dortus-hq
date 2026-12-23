// Maakt voor elk model in films.json losse STL's uit de echte rekenkern (kern en greep), elk deel apart, plus model.json met de maten.
//   node delen.mjs <werkmap> [film of alles] [cel]      cel 0.5 = echte kwaliteit, 1 = snelle proef
// Alles staat daarna in handstand: hoogte 0 is de onderkant van het handvat, de naam zit voor (y negatief). Verandert de kern, dan rekent hij opnieuw.
import { mkdirSync, writeFileSync, readFileSync, existsSync, readdirSync, renameSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';
import { ontwerp, naarSTL, leesSTL } from '../kern/index.js';
import { naamStreken } from '../kern/letters.js';
import { maakGreep, kokerUit, HAND } from '../greep/index.js';
import { vorm } from '../vormen/index.js';

const hier = fileURLToPath(new URL('.', import.meta.url)), [werk, film = 'alles', celTekst = '0.5'] = process.argv.slice(2), cel = Number(celTekst);
if (!werk || !(cel >= 0.4 && cel <= 1.5)) { console.error('gebruik: node delen.mjs <werkmap> [filmnummer|alles] [cel 0.5 tot 1]'); process.exit(2); }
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

/** De roos in het vaasje staat nog op de tak printprogramma en verandert daar vaak. We werken altijd met een kopie in de werkmap, van de tak of (als hij daar ooit staat) van ../speelgoed.
 *  In die kopie krijgt de roos een regel erbij die ook het letterplan teruggeeft: zo liggen kleur en letters ook na een aanpassing vanzelf goed. De tak zelf blijft zoals hij is. */
const TAK = process.env.FLICK_TAK ?? 'origin/printprogramma', PAD = 'producten/flick-maker', MAPPEN = ['kern', 'greep', 'speelgoed', 'vormen'];
let roosBron = null;
function zoekRoos() {
  if (roosBron) return roosBron;
  const naast = !process.env.FLICK_TAK && existsSync(join(hier, '..', 'speelgoed', 'roos', 'index.js')), repo = join(hier, '..', '..', '..'), git = (...a) => execFileSync('git', ['-C', repo, ...a], { maxBuffer: 1 << 29 });
  const lijst = naast ? MAPPEN.flatMap((m) => readdirSync(join(hier, '..', m), { recursive: true }).map((f) => `${m}/${String(f).replaceAll('\\', '/')}`)) : git('ls-tree', '-r', '--name-only', TAK, '--', ...MAPPEN.map((m) => `${PAD}/${m}`)).toString().split('\n').map((f) => f.trim().slice(PAD.length + 1));
  const lees = (f) => (naast ? readFileSync(join(hier, '..', f)) : git('show', `${TAK}:${PAD}/${f}`)), inhoud = lijst.filter((f) => /\.(js|json)$/.test(f)).map((f) => [f, lees(f)]);
  const h = createHash('sha1'); for (const [f, d] of inhoud) h.update(f).update(d);
  const code = h.digest('hex').slice(0, 12), map = join(werk, 'roosbron', code);
  if (!existsSync(join(map, 'klaar'))) {
    for (const [f, d] of inhoud) { mkdirSync(join(map, f, '..'), { recursive: true }); writeFileSync(join(map, f), d); }
    const bron = readFileSync(join(map, 'speelgoed', 'roos', 'index.js'), 'utf8'), haak = 'steel, delen, naamhoogte:';
    if (bron.split(haak).length !== 2 || !/function streken\(/.test(bron) || !/const LETTERTOP = /.test(bron)) throw new Error('maakRoos is anders opgebouwd; pas zoekRoos() in delen.mjs aan');
    writeFileSync(join(map, 'speelgoed', 'roos', 'film.js'), bron.replace(haak, `steel, regels, ${haak.slice(7)}`) + '\nexport { streken as filmStreken, LETTERTOP as FILMTOP };\n');
    writeFileSync(join(map, 'klaar'), '');
  }
  console.log(`[delen] roos: ${naast ? 'speelgoed/roos naast deze map' : `${TAK} ${git('log', '-1', '--format=%h van %ci', TAK, '--', `${PAD}/speelgoed/roos`).toString().trim()}`}`);
  return (roosBron = { map, code });
}
async function roosVaas(m) {
  const haal = (...p) => import(pathToFileURL(join(zoekRoos().map, ...p))), { maakRoos, HAND: RH, filmStreken, FILMTOP } = await haal('speelgoed', 'roos', 'film.js'), { snede } = await haal('greep', 'toets.js'), { DOPMATEN } = await haal('kern', 'ontwerp.js');
  const r = maakRoos({ naam: m.naam, onder: m.onder ?? '', cel }), leg = ({ driehoeken: d, stand: q }) => d.map(([x, y, z]) => [0, 4, 8].map((i) => q[i] * x + q[i + 1] * y + q[i + 2] * z + q[i + 3]));
  const buik = RH.volwassen.buik, dz = r.vaas.stand[11];
  const regels = r.regels.map((q, i) => {                      // letterlijnen in mm: X langs de buik, Y omhoog
    const tekst = [...(i ? m.onder : m.naam).trim().normalize('NFC')], eind = tekst.map((_, j) => filmStreken(tekst.slice(0, j + 1).join('')).breedte);
    return { tekst: tekst.join(''), h: q.h, half: q.half, lijnen: q.streken.map((l) => l.map(([a, b]) => [(a - q.breedte / 2) * q.k, dz + q.z + (b - (q.boven + q.onder) / 2) * q.k])), grenzen: eind.map((e) => (e + 2.15 - q.breedte / 2) * q.k) };
  });
  // liggen de lijnen echt op de letters? opLetter komt van de roos zelf
  const weg = (X, Y) => Math.min(...regels.flatMap((q) => q.lijnen.flatMap((l) => l.slice(1).map((b, i) => { const a = l[i], vx = b[0] - a[0], vy = b[1] - a[1], t = Math.max(0, Math.min(1, ((X - a[0]) * vx + (Y - a[1]) * vy) / (vx * vx + vy * vy || 1))); return Math.hypot(X - a[0] - t * vx, Y - a[1] - t * vy) - q.half; }))));
  let op = 0, mis = 0; for (const p of r.vaas.driehoeken) if (p[1] < 0 && r.vaas.opLetter(p) < -0.2) { op++; if (weg(Math.atan2(p[0], -p[1]) * buik, p[2] + dz) > 1.2) mis++; }
  if (op < 200 || mis / op > 0.03) throw new Error(`de letters op de vaas liggen anders dan verwacht (${mis} van ${op}); kijk naar maakRoos`);
  const profiel = []; for (let z = 2; z < FILMTOP - 0.1; z += 0.5) profiel.push([z + dz, r.vaas.opLetter([0, -1, z]) + 1 - 0.48]); // gladde buitenkant van de vaas, zodat een letter eruit kan groeien
  const hoogte = Math.max(...regels[0].lijnen.flat().map((p) => p[1])) - Math.min(...regels[0].lijnen.flat().map((p) => p[1]));
  const extra = [['vaas', leg(r.vaas)], ...[['bloem', r.bloem], ['blad', r.blaadjes], ['pen', r.pen]].filter(([, d]) => d).map(([n, d]) => [n, leg(d)])], z0 = Math.min(...extra[0][1].map((p) => p[2]));
  // dicht rusten de binnenste buizen op de pen van de dop, net als op het scherm van het programma (web/src/kern/toys.ts). Raken bloem of blaadjes de vaasrand nog eerder, dan rusten ze daar: nooit door elkaar heen
  const opDop = DOPMATEN.pen + 0.2;
  const net = (d) => leesSTL(naarSTL([{ driehoeken: d }]))[0], vn = net(extra[0][1]), hoogst = Math.max(...vn.p.map((p) => p[2])), stap = 0.4;
  const straal = (n, z, binnen) => { const l = snede(n, z).filter((q) => (binnen ? q.opp < 0 : q.opp > 0)); return l.length ? (binnen ? Math.min : Math.max)(...l.flatMap((q) => q.l.map(([x, y]) => Math.hypot(x, y)))) : null; };
  const binnen = []; for (let h = 0.2; h < 30; h += stap) binnen.push(straal(vn, hoogst - h, true) ?? 99);
  let rust = 0; const wie = [];
  for (const [n, d] of extra.filter(([n]) => n === 'bloem' || n === 'blad')) {
    const q = net(d), laag = Math.min(...q.p.map((p) => p[2])), punten = []; for (let z = laag + 0.2; z < hoogst; z += stap) punten.push([z, straal(q, z, false) ?? 0]);
    let op_ = 0; while (op_ < 30 && punten.some(([z, s]) => { const h = hoogst - z - op_; return h > 0.2 && s > binnen[Math.min(binnen.length - 1, Math.round((h - 0.2) / stap))]; })) op_ += 0.2;
    wie.push(`${n} ${op_.toFixed(1)} mm`); rust = Math.max(rust, op_);
  }
  const klem = Math.max(0, rust - opDop);
  console.log(`[delen] ${m.naam}: dicht staan de binnenste buizen ${opDop.toFixed(1)} mm omhoog op de dop; nodig om vrij te blijven van de vaasrand: ${wie.join(', ')}`);
  if (klem > 0) console.log(`[delen] LET OP ${m.naam}: bloem of blaadjes raken de vaasrand ${klem.toFixed(1)} mm te vroeg; meld dit aan de maker van de roos`);
  return { rust: [opDop, klem], extra, kokers: r.delen.filter((d) => d.soort === 'schaal').map((d) => d.driehoeken), naam: { soort: 'vaas', tekst: m.naam, buik, hoogte, half: regels[0].half, regels, profiel }, midden: z0, slag: r.steel.maten.slag, lengte: r.steel.maten.totaal + r.maten.bloem + (r.maten.rust ?? 0) - z0 };
}

let fout = 0;
for (const id of ids) {
  const m = L.modellen[id], map = join(werk, 'delen', id), stempel = createHash('sha1').update(kernStempel + cel + JSON.stringify([m.greep, m.ding, m.naam, m.onder, m.roos && zoekRoos().code])).digest('hex').slice(0, 12);
  if (existsSync(join(map, 'model.json')) && JSON.parse(readFileSync(join(map, 'model.json'), 'utf8')).stempel === stempel) { console.log(`[delen] ${id}: staat er al`); continue; }
  const t0 = Date.now();
  try {
    const r = m.roos ? await roosVaas(m) : m.greep ? metGreep(m) : gewoonDing(m);
    mkdirSync(map, { recursive: true });
    const bewaar = (naam, driehoeken) => { writeFileSync(join(map, `${naam}.stl`), naarSTL([{ driehoeken }])); return { naam, kader: kader(driehoeken) }; };
    const delen = [...(r.greep ? [bewaar('greep', r.greep)] : []), ...(r.dop ? [bewaar('dop', r.dop)] : []), ...(r.extra ?? []).map(([n, d]) => bewaar(n, d)), ...r.kokers.map((d, i) => bewaar(`koker${i}`, d))];
    if (r.kokers.length < 3 || !(r.slag > 20)) throw new Error('te weinig kokers of geen slag');
    writeFileSync(join(map, 'model.deel.json'), JSON.stringify({ stempel, id, cel, aantal: r.kokers.length, slag: r.slag, lengte: r.lengte, midden: r.midden, rust: r.rust ?? [0, 0], naam: r.naam, knop: r.knop ?? null, delen }));
    renameSync(join(map, 'model.deel.json'), join(map, 'model.json')); // pas geldig als alles er staat
    console.log(`[delen] ${id}: ${delen.length} delen, slag ${r.slag.toFixed(1)} mm, uitgeschoven ${r.lengte.toFixed(0)} mm, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  } catch (e) { fout++; console.error(`[delen] FOUT ${id}: ${e.message}`); }
}
process.exit(fout ? 1 : 0);
