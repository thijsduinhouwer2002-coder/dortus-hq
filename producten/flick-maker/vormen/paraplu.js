import { opMaat, polair, streep, TAU, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// scherm van boven gezien: acht baleinen met een holle rand ertussen
const omtrek = (maat = 48) => opMaat(polair((a) => {
  const v = ((a / (TAU / 8)) % 1 + 1) % 1; // 0 en 1 op een balein, 0,5 ertussen
  return 1 - 0.15 * Math.pow(Math.sin(Math.PI * v), 0.9);
}, 160), maat, true);
// gebogen handvat
const pad = [[0, 2], [0, -8], [0, -20], ...Array.from({ length: 15 }, (_, i) => { const h = Math.PI + (Math.PI * 1.05 * i) / 14; return [15 + 15 * Math.cos(h), -30 + 15 * Math.sin(h)]; })];
const knop = { omtrek: onder(streep(pad, 11)), dikte: 11 };

export default {
  id: 'paraplu', naam: 'Paraplu', en: 'Umbrella', kleur: '#2a9d8f', baan, maat: { min: 34, standaard: 48, max: 80 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [16, 0.25], [18, 0.16], [30, 0.12]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: golf(8, 1.5, 3), knop }, keuzes),
};
