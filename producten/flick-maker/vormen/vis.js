import { opMaat, rond, netjes } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// ronde vis van opzij met een dikke staartwortel
const lijf = [];
for (let i = 0; i <= 40; i++) { const a = -2.62 + (5.24 * i) / 40; lijf.push([Math.cos(a) * (Math.cos(a) > 0 ? 0.78 : 0.7), 0.56 * Math.sin(a) * (1 - 0.06 * Math.cos(a))]); }
const staart = rond([[-0.6065, 0.2939], [-0.8, 0.3, 0.05], [-1.14, 0.52, 0.07], [-1.04, 0, 0.12], [-1.14, -0.52, 0.07], [-0.8, -0.3, 0.05], [-0.6065, -0.2939]]).slice(1, -1);
const omtrek = (maat = 60) => opMaat([...lijf, ...staart], maat);
// brede staartvin
const knop = { omtrek: netjes(rond([[7, 0], [-7, 0], [-9, -8, 5], [-21, -30, 4], [0, -22, 9], [21, -30, 4], [9, -8, 5]])), dikte: 9 };

export default {
  id: 'vis', naam: 'Vis', en: 'Fish', kleur: '#3d7ea6', baan, maat: { min: 46, standaard: 60, max: 95 }, omtrek,
  punt: { soort: 'krimp', profiel: [[0, 0], [1, 0.6], [3, 1.6]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [3, 1], stootplaat: golf(7, 1.5, 3), knop }, keuzes),
};
