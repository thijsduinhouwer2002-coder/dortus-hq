import { opMaat, rond, boog, onder } from './gereedschap.js';
import { maakGreep, staaf } from './greep.js';

const baan = { soort: 'recht' };
// zeshoekige kling met een ondiepe geul aan beide kanten
const omtrek = (maat = 46) => opMaat(rond([
  [1, 0, 0.05], [0.52, 0.47, 0.08], [0.3, 0.47, 0.05], [0.17, 0.4, 0.05], [-0.17, 0.4, 0.05], [-0.3, 0.47, 0.05], [-0.52, 0.47, 0.08],
  [-1, 0, 0.05], [-0.52, -0.47, 0.08], [-0.3, -0.47, 0.05], [-0.17, -0.4, 0.05], [0.17, -0.4, 0.05], [0.3, -0.47, 0.05], [0.52, -0.47, 0.08],
]), maat);
const knop = { omtrek: onder(boog(0, -10, 13, 0, 354, 12)), dikte: 14 };

export default {
  id: 'rechte-kling', naam: 'Rechte kling', en: 'Straight blade', kleur: '#6f8fae', baan, maat: { min: 40, standaard: 46, max: 80 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [26, 0.06]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: staaf(20), knop }, keuzes),
};
