// Welke bewegingen laten kokers langs elkaar schuiven?
// Twee stijve kokers houden alleen overal dezelfde speling als de hartlijn op zichzelf past
// wanneer je hem opschuift. Dat kan bij drie lijnen: recht, cirkelboog en schroef.
//   recht:   { soort: 'recht' }
//   boog:    { soort: 'boog', straal }   middelpunt op x = -straal, snede van de kling op +x
//   schroef: { soort: 'schroef', spoed } een hele slag per `spoed` mm, om de as x = y = 0
import { TAU } from './gereedschap.js';

/** Punt x,y van de doorsnede op lengte s langs de hartlijn, naar de ruimte. */
export function naarRuimte(baan, [x, y], s) {
  if (baan.soort === 'boog') {
    const h = s / baan.straal, r = baan.straal + x;
    return [r * Math.cos(h) - baan.straal, y, r * Math.sin(h)];
  }
  if (baan.soort === 'schroef') {
    const h = (TAU * s) / baan.spoed;
    return [x * Math.cos(h) - y * Math.sin(h), x * Math.sin(h) + y * Math.cos(h), s];
  }
  return [x, y, s];
}

/** Terug: punt in de ruimte naar [x, y, s]. */
export function naarDoorsnede(baan, [X, Y, Z]) {
  if (baan.soort === 'boog') return [Math.hypot(X + baan.straal, Z) - baan.straal, Y, Math.atan2(Z, X + baan.straal) * baan.straal];
  if (baan.soort === 'schroef') {
    const h = (-TAU * Z) / baan.spoed;
    return [X * Math.cos(h) - Y * Math.sin(h), X * Math.sin(h) + Y * Math.cos(h), Z];
  }
  return [X, Y, Z];
}

/** Stijve verplaatsing die een koker u mm uitschuift. */
export function schuif(baan, [X, Y, Z], u) {
  if (baan.soort === 'boog') {
    const h = u / baan.straal, a = X + baan.straal;
    return [a * Math.cos(h) - Z * Math.sin(h) - baan.straal, Y, a * Math.sin(h) + Z * Math.cos(h)];
  }
  if (baan.soort === 'schroef') {
    const h = (TAU * u) / baan.spoed;
    return [X * Math.cos(h) - Y * Math.sin(h), X * Math.sin(h) + Y * Math.cos(h), Z + u];
  }
  return [X, Y, Z + u];
}

/** Hoeveel mm een koker klemt of ruimte mist als de kromming langs de kling verandert.
 *  kromming(s) in 1/mm. Zoekt per uitschuifstand de gunstigste stijve ligging.
 *  Uitslag: grootste afwijking tussen de hartlijnen; mag niet boven de speling per kant komen. */
export function misfit(kromming, lengte, uitschuif) {
  const n = 80;
  const lijn = (van, l) => {
    let h = 0, y = 0;
    const uit = [0], ds = l / n;
    for (let i = 0; i < n; i++) { const m = h + (kromming(van + (i + 0.5) * ds) * ds) / 2; y += Math.sin(m) * ds; h += kromming(van + (i + 0.5) * ds) * ds; uit.push(y); }
    return uit;
  };
  let ergst = 0;
  for (let k = 1; k <= 20; k++) {
    const u = (uitschuif * k) / 20, l = lengte - u, a = lijn(0, l), b = lijn(u, l);
    const v = a.map((y, i) => y - b[i]);
    // kleinste band rond v met een rechte lijn erdoor (kantelen en verschuiven mag)
    const band = (h) => { const w = v.map((y, i) => y - (h * i) / n); return Math.max(...w) - Math.min(...w); };
    const g = Math.max(...v.map(Math.abs)) * 4 + 1e-9;
    let lo = -g, hi = g;
    for (let q = 0; q < 80; q++) { const p1 = lo + (hi - lo) / 3, p2 = hi - (hi - lo) / 3; if (band(p1) < band(p2)) hi = p2; else lo = p1; }
    ergst = Math.max(ergst, band((lo + hi) / 2) / 2);
  }
  return ergst;
}

/** Schuinste overhang (graden) die de baan zelf geeft als je de kokers rechtop print. */
export function overhang(baan, straalVorm, lengte) {
  if (baan.soort === 'boog') return ((lengte / baan.straal) * 360) / TAU;
  if (baan.soort === 'schroef') return (Math.atan((TAU * straalVorm) / baan.spoed) * 360) / TAU;
  return 0;
}
