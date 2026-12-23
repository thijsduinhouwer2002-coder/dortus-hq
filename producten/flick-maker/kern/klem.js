// Waarom hij klemt, in formules. Alle maten in mm, krachten in newton.
//
// Holte en binnendeel lopen even schuin toe (helling t = mm per mm hoogte) en staan overal
// evenwijdig, met speling g. Schuift het binnendeel h omhoog, dan wordt de spleet g - t * h.
// Bij h = g / t is hij nul, rondom en over de hele overlap tegelijk: daar loopt hij vast.
// Verder kan alleen als de wand oprekt. Terugzakken gaat niet vanzelf zolang t kleiner is dan
// de wrijving (kunststof op kunststof rond 0,2; onze t is rond 0,003).

export const schuif = (speling, helling) => speling / helling;

/** Lengte per printer: wat gebeurt er als de speling in het echt anders uitvalt. */
export function gevoeligheid(maten, i, afwijkingen = [-0.2, -0.1, -0.05, 0, 0.05, 0.1, 0.15, 0.2]) {
  return afwijkingen.map((a) => {
    const slag = Math.max(0, (i.speling + a) / maten.helling), overlap = maten.schaalLengte - slag;
    return { speling: i.speling + a, slag, overlap, lengte: overlap > 0 ? maten.schaalLengte + (i.schalen - 1) * slag : null, valt: overlap <= 0 };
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
