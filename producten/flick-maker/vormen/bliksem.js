import { opMaat, rond, onder } from './gereedschap.js';
import { maakGreep, staaf } from './greep.js';

const baan = { soort: 'recht' };
// brede bliksemschicht met een knik; de knik is extra dik zodat de binnenste kokers niet in tweeen vallen
export const bliksemlijn = () => rond([
  [-0.1, 1.3, 0.06], [-0.78, -0.12, 0.06], [-0.3, -0.12, 0.05], [-0.42, -1.3, 0.05], [0.78, 0.22, 0.06], [0.32, 0.22, 0.05], [0.72, 1.3, 0.06],
]);
const omtrek = (maat = 62) => opMaat(bliksemlijn(), maat);
const knop = { omtrek: onder(opMaat(bliksemlijn(), 40).map(([x, y]) => [x - 2, y - 14])), dikte: 10 };

export default {
  id: 'bliksem', naam: 'Bliksem', en: 'Lightning', kleur: '#e3b505', baan, maat: { min: 52, standaard: 62, max: 95 }, omtrek,
  punt: { soort: 'krimp', profiel: [[0, 0], [3, 2]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: staaf(12), knop }, keuzes),
};
