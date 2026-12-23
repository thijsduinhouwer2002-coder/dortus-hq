import { opMaat, cirkelrand, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';
import { sterlijn } from './ster.js';

// drie dikke strengen die als touw om elkaar draaien
const baan = { soort: 'schroef', spoed: 360 };
const omtrek = (maat = 38) => opMaat(cirkelrand([0, 1, 2].map((i) => [0.48 * Math.cos((i * 2 * Math.PI) / 3), 0.48 * Math.sin((i * 2 * Math.PI) / 3), 0.6]), 180), maat, true);
const knop = { omtrek: onder(opMaat(sterlijn(4, 0.5, 0.06), 36, true).map(([x, y]) => [x, y - 10])), dikte: 10 };

export default {
  id: 'toverstaf', naam: 'Toverstaf', en: 'Magic staff', kleur: '#7353ba', baan, maat: { min: 30, standaard: 38, max: 65 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [8, 0.8], [18, 0.35], [24, 0.08]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [3, 1], stootplaat: golf(3, 2.5, 2.5), knop }, keuzes),
};
