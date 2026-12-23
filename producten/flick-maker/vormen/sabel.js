import { opMaat, rond } from './gereedschap.js';
import { maakGreep, ovaal } from './greep.js';

// gebogen in een zuivere cirkelboog: alleen dan past elke koker overal in de volgende
const baan = { soort: 'boog', straal: 600 };
// een snede (kant +x, de bolle kant van de boog), dikke rug met een brede geul
const omtrek = (maat = 46) => opMaat(rond([
  [1, 0, 0.05], [0.42, 0.42, 0.25], [-0.02, 0.5, 0.08], [-0.16, 0.43, 0.06], [-0.44, 0.43, 0.06], [-0.58, 0.5, 0.08], [-0.86, 0.4, 0.14],
  [-0.86, -0.4, 0.14], [-0.58, -0.5, 0.08], [-0.44, -0.43, 0.06], [-0.16, -0.43, 0.06], [-0.02, -0.5, 0.08], [0.42, -0.42, 0.25],
]), maat);
const knop = { omtrek: rond([[13, 0], [-13, 0], [-15, -10, 5], [-6, -20, 7], [16, -24, 5], [21, -14, 5]]), dikte: 14 };

export default {
  id: 'sabel', naam: 'Gebogen sabel', en: 'Curved saber', kleur: '#8a7f9e', baan, maat: { min: 40, standaard: 46, max: 80 }, omtrek,
  punt: { soort: 'schaal', naar: [-0.12, 0], profiel: [[0, 1], [10, 0.86], [20, 0.6], [28, 0.3], [32, 0.06]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [3, 1], stootplaat: ovaal(8), knop }, keuzes),
};
