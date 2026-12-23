// Greep rond een kling: omtrek, lengteprofiel, naamvlak, stootplaat en knop.
// De greep is de buitenste koker. De holte is de omtrek van de kling plus `speling`.
import { kader, polair, rond, ruimeOmhulling, omhulling, netjes } from './gereedschap.js';

export const STANDAARD = {
  speling: 0.5,   // per kant, uit onderzoek.md
  wand: 2.4,      // dikte van de greep op de dunste plek
  lengte: 150,    // zelfde lengte als de kokers
  naamBreedte: 16, // vlakke strook, dwars op de greep
  naamDiepte: 0.6, // letters verzonken; er blijft 1,8 mm wand achter
};

/** stijl: { ringen: [aantal onder, aantal boven], stootplaat: (g) => omtrek of null, knop: { omtrek, dikte } of null } */
export function maakGreep(kling, baan, stijl, keuzes = {}) {
  const k = { ...STANDAARD, ...keuzes };
  // een gedraaide kling neemt in een rechte greep de hele cirkel in
  const kern = baan.soort === 'schroef' ? (() => { const r = Math.max(...kling.map(([x, y]) => Math.hypot(x, y))) / Math.cos(Math.PI / 72); return polair(() => r, 72); })() : kling;
  const ruim = ruimeOmhulling(kern, k.speling + k.wand), vlakY = kader(ruim).y0;
  // vlakke strook onderaan (kant -y): daar komt de naam
  const mx = (kader(ruim).x0 + kader(ruim).x1) / 2, b = k.naamBreedte / 2;
  const omtrek = netjes(omhulling([...ruim, [mx - b, vlakY], [mx + b, vlakY]]), 0.01);
  const g = kader(omtrek), rmax = Math.max(...omtrek.map(([x, y]) => Math.hypot(x - mx, y - (g.y0 + g.y1) / 2)));
  const midden = [mx, (g.y0 + g.y1) / 2], maat = { rx: (g.x1 - g.x0) / 2, ry: (g.y1 - g.y0) / 2, rmax };

  const rand = 22, kraag = k.lengte - 10; // naam blijft tussen `rand` en `kraag - 6`
  const profiel = [[0, 0]], [onder, boven] = stijl.ringen || [2, 1];
  const ring = (z, h, br) => profiel.push([z, 0], [z + h, h], [z + br - h, h], [z + br, 0]);
  for (let i = 0; i < onder; i++) ring(3 + (i * 17) / onder, 1.2, Math.min(5, 15 / onder));
  for (let i = 0; i < boven; i++) ring(kraag - (boven - 1 - i) * 5, 1.6, 4.4);
  profiel.push([k.lengte, 0]);

  const naamHoogte = kraag - (boven - 1) * 5 - 4 - rand, letterMax = k.naamBreedte - 4;
  const plaat = stijl.stootplaat ? netjes(stijl.stootplaat(maat).map(([x, y]) => [x + midden[0], y + midden[1]])) : null;
  return {
    omtrek, lengte: k.lengte, wand: k.wand, speling: k.speling, baan, holteBaan: baan,
    // buitenkant volgt een boog wel, een schroef niet
    buitenBaan: baan.soort === 'schroef' ? { soort: 'recht' } : baan,
    profiel, // [hoogte langs de greep, extra mm naar buiten]; nergens steiler dan 45 graden
    naamvlak: {
      midden: [mx, vlakY], normaal: [0, -1], breedte: k.naamBreedte, van: rand, tot: rand + naamHoogte,
      diepte: k.naamDiepte, letterMax, // tekst loopt in de lengte van de greep
    },
    stootplaat: plaat && { omtrek: plaat, dikte: 4, op: k.lengte - 5.6, gat: 0.25 }, // los onderdeel, schuift van boven op de kraag
    knop: stijl.knop || null, // los plat onderdeel: omtrek in [x, z] met z <= 0, zit onder de greep
  };
}

/** Letterhoogte waarmee een naam past, of null als hij te lang is (kleiner dan 5 mm wordt onleesbaar). */
export function letterhoogte(greep, naam, breedtePerLetter = 0.8) {
  const n = [...naam].length, v = greep.naamvlak;
  if (!n) return null;
  const h = Math.min(v.letterMax, (v.tot - v.van) / (n * breedtePerLetter));
  return h >= 5 ? h : null;
}

// Stootplaten. g = { rx, ry, rmax } van de greep.
export const staaf = (extra = 18, dik = 4) => (g) => rond([[g.rx + extra, -g.ry * 0.55, 3], [g.rx + extra, g.ry * 0.55, 3], [g.rx, g.ry + dik, 4], [-g.rx, g.ry + dik, 4], [-g.rx - extra, g.ry * 0.55, 3], [-g.rx - extra, -g.ry * 0.55, 3], [-g.rx, -g.ry - dik, 4], [g.rx, -g.ry - dik, 4]]);
export const golf = (n, hoog = 2, extra = 3, start = 0) => (g) => polair((a) => g.rmax + extra + hoog * (1 + Math.cos(n * a + start)), 180);
export const ovaal = (extra = 6) => (g) => polair((a) => {
  const c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a)), A = g.rx + extra, B = g.ry + extra;
  return Math.pow(Math.pow(c / A, 3) + Math.pow(s / B, 3), -1 / 3);
}, 120);
