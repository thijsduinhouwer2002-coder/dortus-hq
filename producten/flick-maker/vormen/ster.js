import { opMaat, rond, GRAAD, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// dikke ster: bij smalle punten vallen de binnenste kokers al na twee stappen rond uit
export const sterlijn = (punten = 5, binnen = 0.6, straal = 0.07) => rond(Array.from({ length: punten * 2 }, (_, i) => {
  const a = (90 + (180 * i) / punten) * GRAAD, r = i % 2 ? binnen : 1;
  return [r * Math.cos(a), r * Math.sin(a), straal];
}));
const omtrek = (maat = 54) => opMaat(sterlijn(), maat, true);
const knop = { omtrek: onder(opMaat(sterlijn(5, 0.55), 32, true).map(([x, y]) => [x, -y - 9])), dikte: 10 };

export default {
  id: 'ster', naam: 'Ster', en: 'Star', kleur: '#e0a526', baan, maat: { min: 40, standaard: 54, max: 90 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [14, 0.08]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [1, 1], stootplaat: golf(5, 2.5, 3, Math.PI), knop }, keuzes),
};
