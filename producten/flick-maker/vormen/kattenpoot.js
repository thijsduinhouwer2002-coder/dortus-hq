import { opMaat, cirkelrand, streep, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// grote zool met vier tenen, alles aan elkaar zodat het een koker blijft
const omtrek = (maat = 50) => opMaat(cirkelrand([
  [0, -0.2, 0.76], [-0.34, -0.3, 0.6], [0.34, -0.3, 0.6],
  [-0.76, 0.46, 0.35], [-0.29, 0.8, 0.35], [0.29, 0.8, 0.35], [0.76, 0.46, 0.35],
]), maat);
// krullende staart
const pad = Array.from({ length: 25 }, (_, i) => { const t = i / 24; return [24 * Math.sin(t * 4.6) * t, 4 - 46 * t + 6 * t * t]; });
const knop = { omtrek: onder(streep(pad, (t) => 12 - 3 * t)), dikte: 9 };

export default {
  id: 'kattenpoot', naam: 'Kattenpoot', en: 'Cat paw', kleur: '#c98b6b', baan, maat: { min: 40, standaard: 50, max: 85 }, omtrek,
  punt: { soort: 'krimp', profiel: [[0, 0], [1, 0.6], [3, 1.6]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: golf(4, 2, 3, Math.PI), knop }, keuzes),
};
