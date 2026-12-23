import { opMaat, rond, GRAAD, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// zes brede armen met een dwarstak; een echte dunne vlok heeft geen plek voor een holle koker
export function vloklijn() {
  const uit = [], w = 0.21;
  for (let i = 0; i < 6; i++) {
    const a = (90 + 60 * i) * GRAAD, c = Math.cos(a), s = Math.sin(a);
    for (const [l, d, r] of [[0.54, -w, 0.04], [0.64, -0.31, 0.04], [0.82, -0.31, 0.04], [0.82, -w, 0.03], [1, -0.1, 0.06], [1, 0.1, 0.06], [0.82, w, 0.03], [0.82, 0.31, 0.04], [0.64, 0.31, 0.04], [0.54, w, 0.04]]) uit.push([l * c - d * s, l * s + d * c, r]);
  }
  return rond(uit, 30);
}
const omtrek = (maat = 64) => opMaat(vloklijn(), maat, true);
const knop = { omtrek: onder(opMaat(vloklijn(), 36, true).map(([x, y]) => [x, y - 12])), dikte: 9 };

export default {
  id: 'sneeuwvlok', naam: 'Sneeuwvlok', en: 'Snowflake', kleur: '#5fa8d3', baan, maat: { min: 48, standaard: 64, max: 95 }, omtrek,
  punt: { soort: 'krimp', profiel: [[0, 0], [2, 1.4]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: golf(6, 2, 3), knop }, keuzes),
};
