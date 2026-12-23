// Maakt het gratis pakketje van het zwaard: node gratis-zwaard/maak.js
// Klingen en passtuk zijn dezelfde als in testpakket: wat testers daar vinden, geldt dan ook voor dit pakketje.
import { mkdirSync, writeFileSync } from 'node:fs';
import { ontwerp, naarSTL, leesSTL, toets, teststuk } from '../kern/index.js';
import { doorsnede } from '../kern/toetsen.js';
import { maakGreep, kokerUit } from '../greep/index.js';
import { toets as toetsGreep } from '../greep/toets.js';

const TEKST = 'HERO', UIT = new URL('./stl/', import.meta.url);
const KLING = { vorm: 'kling', lengte: 350, schalen: 4, naam: '', maat: 45 };
const SPELING = { A: 0.3, B: 0.4, C: 0.5 };
const fouten = [];

function schrijf(naam, stl, aantal) {
  const terug = leesSTL(stl), lo = [1 / 0, 1 / 0, 1 / 0], hi = [-1 / 0, -1 / 0, -1 / 0];
  for (const { p } of terug) for (const q of p) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], q[k]); hi[k] = Math.max(hi[k], q[k]); }
  const maat = hi.map((h, k) => h - lo[k]);
  if (terug.length !== aantal) fouten.push(`${naam}: ${terug.length} losse delen, verwacht ${aantal}`);
  if (Math.abs(lo[2]) > 0.02) fouten.push(`${naam}: staat niet op het bed`);
  if (Math.max(...maat) > 180) fouten.push(`${naam}: past niet op een bed van 180 mm`);
  writeFileSync(new URL(naam, UIT), stl);
  console.log(`${naam}: ${terug.length} delen, ${maat.map((m) => m.toFixed(0)).join(' x ')} mm, ${(stl.length / 1e6).toFixed(1)} MB`);
  return maat;
}

mkdirSync(UIT, { recursive: true });
for (const s of [0.4, 0.5]) schrijf(`1-fit-test-${s}.stl`, naarSTL(teststuk(s).delen), 2);

const klingen = Object.entries(SPELING).map(([k, speling]) => [k, ontwerp({ ...KLING, speling })]);
const greep = maakGreep({ stijl: 'ridder', hand: 'kind', naam: TEKST, koker: kokerUit(klingen[1][1]), passing: 0.3 });
const greepStl = naarSTL(greep.delen);
const handvat = [0, greep.maten.handruimte].map((z) => greep.naarPrint([0, 0, z])[2]).sort((a, b) => a - b);

for (const [k, kling] of klingen) {
  const stl = naarSTL(kling.delen), uitslag = toets(stl, kling.instellingen), midden = kokerUit(kling).midden;
  fouten.push(...uitslag.fouten.map((f) => `kling ${k}: ${f}`));
  // de greep staat op zijn kop op het bed, dus de lijn van de koker is gespiegeld
  const lijn = doorsnede(leesSTL(stl)[0], 1.1).lussen[0].map(([x, y]) => [x - midden[0], midden[1] - y]).reverse();
  const past = toetsGreep(greepStl, { koker: { lijn, van: greep.koker.van, tot: greep.koker.tot }, hand: 'kind', handvat });
  fouten.push(...past.fouten.map((f) => `greep op kling ${k}: ${f}`));
  schrijf(`2-blade-${k}.stl`, stl, kling.delen.length);
}
const hoog = schrijf('3-grip-hero.stl', greepStl, 1)[2];
console.log(`Samen open ${(KLING.lengte + hoog - greep.maten.insteek).toFixed(0)} mm`);

console.log(fouten.length ? `FOUT\n${fouten.join('\n')}` : 'ALLES GOED (berekend, niets geprint)');
process.exitCode = fouten.length ? 1 : 0;
