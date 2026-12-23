// Waarom hij klemt, in formules. Alle maten in mm, krachten in newton.
//
// Vaste stop: onderaan elk deel zit een dikkere rand, bovenaan in de holte eromheen een nauwere hals,
// allebei even schuin (1 mm op 50 mm). Schuift het binnendeel ver genoeg, dan ligt de rand rondom
// tegen de hals en loopt hij vast. Is de speling 0,1 mm groter, dan is dat maar 5 mm verder.
// Verder kan alleen als de wand oprekt. Terugzakken gaat niet vanzelf zolang de helling (0,02) kleiner is
// dan de wrijving (kunststof op kunststof rond 0,2, aanname).
// Met een eigen conus is er geen stop: dan is de hele wand het klemvlak en geldt slag = speling / helling.
import { slagBij } from './ontwerp.js';

export const schuif = (speling, helling) => speling / helling;

/** Lengte per printer: wat gebeurt er als de speling in het echt anders uitvalt. */
export function gevoeligheid(maten, i, afwijkingen = [-0.2, -0.1, -0.05, 0, 0.05, 0.1, 0.15, 0.2, 0.3]) {
  return afwijkingen.map((a) => {
    const slag = slagBij(maten, i.speling + a), overlap = maten.schaalLengte - slag;
    return { speling: i.speling + a, slag, overlap, lengte: overlap > 0 ? maten.schaalLengte + (maten.hoger ?? 0) + (i.schalen - 1) * slag : null, valt: overlap <= 0 };
  });
}

/** Schatting (bovengrens): normaalkracht als het binnendeel x mm voorbij het eerste contact komt.
 *  Rek van een gesloten wand met omtrek P die rondom d mm uitzet: 2 * pi * d / P; beide wanden nemen de helft.
 *  Stijfheid en wrijving zijn aannames, geen metingen. Bij hart en ster buigen de wanden mee: dan is het minder. */
export function kracht({ helling, overlap, omtrek, wand, x, stijfheid = 2000, wrijving = 0.2 }) {
  const rek = (2 * Math.PI * (helling * x)) / 2 / omtrek;
  const normaal = 2 * Math.PI * stijfheid * wand * rek * Math.max(0, overlap - x);
  return { rek, normaal, losduwen: normaal * Math.max(0, wrijving - helling), doortrekken: normaal * (wrijving + helling) };
}
export function doortrekKracht(o) {
  let top = 0;
  for (let x = 0; x <= o.overlap; x += 0.5) top = Math.max(top, kracht({ ...o, x }).doortrekken);
  return top;
}
