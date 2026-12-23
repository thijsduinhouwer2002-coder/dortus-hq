import { opMaat, boog, GRAAD, onder } from './gereedschap.js';
import { maakGreep, golf } from './greep.js';

const baan = { soort: 'recht' };
// twee cirkels met rechte flanken die eraan raken; onderpunt licht afgerond
export function hartlijn() {
  const c = 0.5, r = 0.58, py = -1.1, afstand = Math.hypot(c, py), raak = Math.sqrt(afstand * afstand - r * r);
  const h = Math.atan2(-py, c) - Math.asin(r / afstand); // richting van de rechterflank vanuit de punt
  const a0 = h / GRAAD - 90, inkeping = 180 - Math.acos(c / r) / GRAAD;
  const rechts = boog(c, 0, r, a0, inkeping), links = rechts.slice(0, -1).reverse().map(([x, y]) => [-x, y]);
  const t = raak * 0.12, half = Math.PI / 2 - h, s = t * Math.tan(half), my = py + t / Math.cos(half);
  const p0 = [-Math.cos(h) * t, py + Math.sin(h) * t], van = Math.atan2(p0[1] - my, p0[0]) / GRAAD;
  return [...boog(0, my, s, van, -180 - van, 12), ...rechts, ...links];
}
const omtrek = (maat = 46) => opMaat(hartlijn(), maat);
const knop = { omtrek: onder(opMaat(hartlijn(), 30).map(([x, y]) => [x, -y - 7])), dikte: 10 };

export default {
  id: 'hart', naam: 'Hart', en: 'Heart', kleur: '#d1495b', baan, maat: { min: 34, standaard: 46, max: 80 }, omtrek,
  punt: { soort: 'krimp', profiel: [[0, 0], [3, 2]] },
  greep: (maat, keuzes) => maakGreep(omtrek(maat), baan, { ringen: [1, 1], stootplaat: golf(2, 3, 3), knop }, keuzes),
};
