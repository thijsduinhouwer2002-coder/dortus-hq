// Drie kleine passtukjes met een steilere conus: elke 5 mm uitschuiven is 0,1 mm speling.
// Zo leest iemand met een gewone liniaal de echte speling van zijn printer af.
import { ontwerp } from './ontwerp.js';

export const HELLING = 1 / 50;
export const TESTSPELING = [0.3, 0.4, 0.5];

export function teststuk(speling, extra) {
  return ontwerp({
    vorm: 'rond', schalen: 2, speling, naam: speling.toFixed(1), dop: false, overlap: 10, maat: 26,
    conus: (Math.atan(HELLING) * 180) / Math.PI, lengte: 40 + speling / HELLING,
  }, extra);
}

/** metingen: [{nominaal: 0.4, mm: 17}, ...] van de stukjes die loskwamen. gewenst: speling in het echt. */
export function spelingUitTest(metingen, gewenst = 0.4) {
  const goed = metingen.filter((m) => Number.isFinite(m.mm) && m.mm > 0 && m.mm < 40);
  if (!goed.length) return { ok: false, reden: 'Geen enkel stukje kwam los of bleef klemmen. Print eerst langzamer of met minder materiaal per lijn.' };
  const fout = goed.map((m) => m.mm * HELLING - m.nominaal);
  const gem = fout.reduce((a, b) => a + b, 0) / fout.length, spreiding = Math.max(...fout) - Math.min(...fout);
  const advies = Math.round((gewenst - gem) * 100) / 100;
  if (advies < 0.2 || advies > 0.7) return { ok: false, reden: 'Deze printer wijkt te veel af. Stel eerst de materiaalstroom bij.', printerfout: gem };
  return { ok: true, speling: advies, printerfout: gem, spreiding, zeker: goed.length >= 2 && spreiding <= 0.08 };
}
