// Maakt het gratis pakketje van de roos: node speelgoed/gratis-roos/maak.js
// Een vaas en een bloem, en drie stelen met een eigen speling. Het passtuk zegt welke steel bij de printer past.
import { mkdirSync, writeFileSync } from 'node:fs';
import { ontwerp, naarSTL, leesSTL, toets as toetsBuizen, teststuk } from '../../kern/index.js';
import { maakRoos, HAND } from '../roos/index.js';
import { toets, toetsDeel, penOp } from '../roos/toets.js';

const TEKST = 'LOVE', UIT = new URL('./stl/', import.meta.url);
// Deze maat en pen zijn bij alle drie de stelen gelijk, dan past dezelfde vaas en bloem.
const VAST = { maat: 26.5, pen: 5.4 };
const STELEN = { A: 0.3, B: 0.4, C: 0.5 };
const fouten = [];

function schrijf(naam, delen, aantal) {
  const stl = naarSTL(delen), terug = leesSTL(stl), lo = [1 / 0, 1 / 0, 1 / 0], hi = [-1 / 0, -1 / 0, -1 / 0];
  let inhoud = 0;
  for (const { p, t } of terug) {
    for (const q of p) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], q[k]); hi[k] = Math.max(hi[k], q[k]); }
    for (const [i, j, k] of t) { const a = p[i], b = p[j], c = p[k]; inhoud += (a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6000; }
  }
  const maat = hi.map((h, k) => h - lo[k]);
  if (terug.length !== aantal) fouten.push(`${naam}: ${terug.length} losse delen, verwacht ${aantal}`);
  if (Math.abs(lo[2]) > 0.02) fouten.push(`${naam}: staat niet op het bed`);
  if (Math.max(...maat) > 180) fouten.push(`${naam}: past niet op een bed van 180 mm`);
  writeFileSync(new URL(naam, UIT), stl);
  console.log(`${naam}: ${terug.length} delen, ${maat.map((m) => m.toFixed(0)).join(' x ')} mm, ${inhoud.toFixed(0)} cm3 massief, ${(stl.length / 1e6).toFixed(1)} MB`);
}

mkdirSync(UIT, { recursive: true });
for (const s of [0.4, 0.5]) schrijf(`1-fit-test-${s}.stl`, teststuk(s).delen, 2);

const rozen = Object.entries(STELEN).map(([k, speling]) => [k, maakRoos({ naam: TEKST, speling, ...VAST })]);
const [, midden] = rozen[1];
for (const [k, roos] of rozen) {
  const buizen = ontwerp({ vorm: 'rond', lengte: HAND.volwassen.lengte, schalen: 4, naam: '', speling: STELEN[k], maat: VAST.maat });
  fouten.push(...toetsBuizen(naarSTL(buizen.delen), buizen.instellingen).fouten.map((f) => `steel ${k}: ${f}`));
  fouten.push(...toetsBuizen(naarSTL(roos.dopbron.delen), roos.dopbron.instellingen).fouten.map((f) => `dop ${k}: ${f}`));
  // elke steel tegen de ene vaas en bloem die in het pakket zitten
  for (const [deel, { fouten: f }] of Object.entries(toets({ ...roos, vaas: midden.vaas, bloem: midden.bloem, blaadjes: midden.blaadjes }, 'volwassen'))) fouten.push(...f.map((x) => `steel ${k}, ${deel}: ${x}`));
  // de ring van de blaadjes is te laag om de pen erin te meten
  fouten.push(...toetsDeel(midden.blaadjes, { lijn: penOp(roos), van: 0, tot: 2 }).fouten.filter((f) => !/^(koker|wand om de koker)/.test(f)).map((f) => `Leaves: ${f}`));
  const blad = { ...midden.blaadjes, driehoeken: midden.blaadjes.driehoeken.map(([x, y, z]) => [x, y - 48, z]) };
  schrijf(`2-stem-${k}.stl`, [...roos.delen, blad], roos.delen.length + 1);
}
schrijf('3-rose.stl', [midden.bloem], 1);
schrijf('4-vase-love.stl', [midden.vaas], 1);

console.log(fouten.length ? `FOUT\n${fouten.join('\n')}` : 'ALLES GOED (berekend, niets geprint)');
process.exitCode = fouten.length ? 1 : 0;
