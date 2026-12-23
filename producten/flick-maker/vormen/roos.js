import { opMaat, polair, rond } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

// vijf bloembladen die in een langzame draai omhoog lopen
const baan = { soort: 'schroef', spoed: 420 };
const rand = (a) => 0.8 + 0.2 * Math.pow(Math.abs(Math.sin((5 * a) / 2 + 0.35 * Math.sin(5 * a))), 0.75);
const omtrek = (maat = 44) => opMaat(polair(rand, 200), maat, true);
// steel met twee blaadjes
const knop = { omtrek: rond([[5, 0], [-5, 0], [-5, -9, 2], [-22, -4, 2], [-19, -17, 7], [-5, -21, 3], [-4, -34, 3], [4, -34, 3], [5, -25, 3], [20, -21, 7], [22, -8, 2], [5, -14, 2]]), dikte: 9 };

export default {
  id: 'roos', naam: 'Roos', en: 'Rose', kleur: '#b8336a', baan, maat: { min: 34, standaard: 44, max: 70 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [5, 0.9], [11, 0.65], [15, 0.35]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [1, 1], stootplaat: golf(5, 3, 2.5), knop }, keuzes),
};
