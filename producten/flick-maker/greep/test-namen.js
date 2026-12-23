// node test-namen.js [grepen of greep,hand,naam ...]   twintig gewone namen op elke greep, volwassen en kind, op volle kwaliteit. Een regel per model.
import { ontwerp, naarSTL } from '../kern/index.js';
import { doorsnede } from '../kern/toetsen.js';
import { leesSTL } from '../kern/stl.js';
import { maakGreep, kokerUit, STIJLEN } from './index.js';
import { toets } from './toets.js';

export const NAMEN = ['Bo', 'Jip', 'Sem', 'Mia', 'Noor', 'Emma', 'Daan', 'Lucas', 'Fleur', 'Sanne', 'Zoë', 'Chloé', 'Renée', 'Björn', 'Jürgen', 'Charlotte', 'Alexander', 'Christiaan', 'Maximiliaan', 'Anne-Sophie'];
const args = process.argv.slice(2), los = args.filter((a) => a.includes(',')), kies = args.filter((a) => STIJLEN.includes(a)).concat(STIJLEN.filter((s) => los.some((q) => q.startsWith(`${s},`))));
let goed = 0, fout = 0, geweigerd = 0;
for (const stijl of kies.length ? kies : STIJLEN) for (const [hand, lengte, schalen] of [['volwassen', 600, 5], ['kind', 450, 4]]) {
  const o = ontwerp({ vorm: 'kling', lengte, schalen, naam: '' }), koker = kokerUit(o), net = leesSTL(naarSTL([o.delen[0]]))[0];
  for (const naam of NAMEN) {
    if (los.length && !los.includes(`${stijl},${hand},${naam}`)) continue;
    let g;
    try { g = maakGreep({ stijl, hand, naam, koker }); } catch (e) { geweigerd++; console.log(`GEWEIGERD | ${stijl} | ${hand} | ${naam} | ${e.message}`); continue; }
    const om = g.stand === 'omgekeerd', lijn = doorsnede(net, 1.1).lussen[0].map(([x, y]) => [x - koker.midden[0], (y - koker.midden[1]) * (om ? -1 : 1)]);
    if (om) lijn.reverse();
    const z = [0, g.maten.handruimte].map((q) => g.naarPrint([0, 0, q])[2]).sort((a, b) => a - b);
    const r = toets(naarSTL(g.delen), { koker: { lijn, van: g.koker.van, tot: g.koker.tot }, hand, handvat: z }), m = r.metingen;
    r.fouten.length ? fout++ : goed++;
    console.log(`${r.fouten.length ? 'FOUT' : 'GOED'} | ${stijl} | ${hand} | ${naam} | letter ${g.maten.letter.toFixed(1)} mm | touwtje ${m.omtrek?.toFixed(1)} | letterrand ${m.randjes?.toFixed(1)} | ${r.fouten.join('; ')}`);
  }
}
console.log(`${goed} goed, ${fout} fout, ${geweigerd} geweigerd; ${(process.memoryUsage().rss / 1e6).toFixed(0)} MB`);
