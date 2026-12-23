// node maak-voorbeelden.js : schrijft de vier voorbeelden en de drie teststukjes als STL.
import { mkdirSync, writeFileSync } from 'node:fs';
import { ontwerp, naarSTL, toets, teststuk, TESTSPELING } from './index.js';

const map = new URL('../voorbeelden/', import.meta.url);
mkdirSync(map, { recursive: true });
const schrijf = (naam, o) => {
  const stl = naarSTL(o.delen), r = toets(stl, o.instellingen);
  if (!r.ok) throw new Error(`${naam}: ${r.fouten.join('; ')}`);
  writeFileSync(new URL(naam, map), stl);
  console.log(naam, `${o.maten.breed.toFixed(0)} x ${o.maten.diep.toFixed(0)} x ${o.maten.schaalLengte.toFixed(0)} mm, uitgeschoven ${r.meet.lengte.toFixed(0)} mm, ${(r.meet.inhoud / 1000).toFixed(0)} cm3, ${(stl.length / 1e6).toFixed(1)} MB`);
};
schrijf('kling-emma.stl', ontwerp({ vorm: 'kling', naam: 'EMMA' }));
schrijf('hart-noor.stl', ontwerp({ vorm: 'hart', naam: 'NOOR ♥' }));
schrijf('ster-sam.stl', ontwerp({ vorm: 'ster', naam: 'SAM' }));
schrijf('rond-jan.stl', ontwerp({ vorm: 'rond', naam: 'JAN' }));
for (const g of TESTSPELING) schrijf(`teststuk-${g.toFixed(1)}.stl`, teststuk(g));
