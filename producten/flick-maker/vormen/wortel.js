import { opMaat, polair, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// onregelmatig rond met ondiepe groeven. Bijna rond: let bij de printproef op of de kokers om hun as draaien
const omtrek = (maat = 40) => opMaat(polair((a) => 1 + 0.05 * Math.cos(3 * a + 0.4) + 0.035 * Math.cos(5 * a + 1.7) + 0.025 * Math.cos(8 * a), 180), maat, true);
// bos loof: vijf blaadjes vanuit een steel, als straal per hoek vanaf het midden bovenaan
const loof = [];
for (let i = 0; i <= 120; i++) {
  const t = i / 120, a = Math.PI + Math.PI * t, r = 17 + 17 * Math.pow(Math.sin(5 * Math.PI * t), 2) * (0.6 + 0.4 * Math.sin(Math.PI * t));
  loof.push([r * Math.cos(a) * 0.8, r * Math.sin(a)]);
}
const knop = { omtrek: onder(loof), dikte: 9 };

export default {
  id: 'wortel', naam: 'Wortel', en: 'Carrot', kleur: '#ee7b30', baan, maat: { min: 30, standaard: 40, max: 70 }, omtrek,
  punt: { soort: 'schaal', naar: [0, 0], profiel: [[0, 1], [10, 0.8], [22, 0.42], [30, 0.16], [36, 0.05]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [2, 1], stootplaat: golf(5, 1.5, 2.5), knop }, keuzes),
};
