import { opMaat, rond } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

// flauwe cirkelboog, een snede, hoge zijribbe en dakvormige rug
const baan = { soort: 'boog', straal: 1400 };
const omtrek = (maat = 44) => opMaat(rond([
  [1, 0, 0.04], [-0.1, 0.5, 0.05], [-0.8, 0.38, 0.06], [-1, 0, 0.06], [-0.8, -0.38, 0.06], [-0.1, -0.5, 0.05],
]), maat);
const knop = { omtrek: rond([[15, 0], [-15, 0], [-16, -7, 3], [-12, -12, 4], [12, -12, 4], [16, -7, 3]]), dikte: 16 };

export default {
  id: 'boogkling', naam: 'Slanke boogkling', en: 'Slim curved blade', kleur: '#4f5d75', baan, maat: { min: 40, standaard: 44, max: 80 }, omtrek,
  punt: { soort: 'schaal', naar: [-0.15, 0], profiel: [[0, 1], [12, 0.8], [24, 0.42], [31, 0.06]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [3, 1], stootplaat: golf(4, 1.5, 3), knop }, keuzes),
};
