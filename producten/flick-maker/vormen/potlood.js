import { opMaat, rond, GRAAD } from './gereedschap.js';
import { maakGreep } from './greep.js';

const baan = { soort: 'recht' };
const omtrek = (maat = 38) => opMaat(rond(Array.from({ length: 6 }, (_, i) => [Math.cos(60 * i * GRAAD), Math.sin(60 * i * GRAAD), 0.12])), maat, true);
// gum met metalen bandje
const knop = { omtrek: rond([[15, 0], [-15, 0], [-15, -4, 1], [-13.5, -5.5, 1], [-15, -7, 1], [-15, -11, 1], [-13, -11.5, 1], [-13, -26, 7], [13, -26, 7], [13, -11.5, 1], [15, -11, 1], [15, -7, 1], [13.5, -5.5, 1], [15, -4, 1]]), dikte: 16 };

export default {
  id: 'potlood', naam: 'Potlood', en: 'Pencil', kleur: '#f2a541', baan, maat: { min: 30, standaard: 38, max: 70 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [26, 0.28], [34, 0.05]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [3, 0], stootplaat: null, knop }, keuzes),
};
