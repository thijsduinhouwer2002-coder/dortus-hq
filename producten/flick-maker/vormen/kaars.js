import { opMaat, polair, streep, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

// gedraaide dinerkaars met acht bolle ribben, bovenop een vlam
const baan = { soort: 'schroef', spoed: 300 };
const omtrek = (maat = 34) => opMaat(polair((a) => 0.88 + 0.12 * Math.pow(Math.abs(Math.sin(4 * a)), 0.7), 192), maat, true);
// oor van een kandelaar
const pad = [[0, 2], [0, -5], ...Array.from({ length: 19 }, (_, i) => { const h = Math.PI - 0.2 + (Math.PI * 1.45 * i) / 18; return [13 + 13 * Math.cos(h), -18 + 13 * Math.sin(h)]; })];
const knop = { omtrek: onder(streep(pad, 9)), dikte: 9 };

export default {
  id: 'kaars', naam: 'Kaars', en: 'Candle', kleur: '#d8a47f', baan, maat: { min: 28, standaard: 34, max: 60 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [2, 0.86], [5, 0.34], [7, 0.34], [13, 0.72], [17, 0.66], [26, 0.25], [31, 0.05]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [1, 1], stootplaat: golf(1, 0, 9), knop }, keuzes),
};
