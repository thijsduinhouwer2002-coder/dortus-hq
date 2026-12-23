// Keurt de losse delen van de roos, alleen uit het STL-bestand: dicht, een stuk, op het bed, geen steun nodig,
// wand dik genoeg, en de buis of pen past erin. De regels en grenzen zijn die van de grepen.
import { naarSTL, leesSTL } from '../../kern/index.js';
import { DOPMATEN } from '../../kern/ontwerp.js';
import { afstand3D } from '../../kern/toetsen.js';
import { snede, toets as greepToets } from '../../greep/toets.js';

/** `hand` en `handvat` alleen voor de vaas: daar houd je hem vast. */
export function toetsDeel(deel, { lijn, van, tot }, vast) {
  const { fouten, metingen } = greepToets(naarSTL([deel]), { koker: { lijn, van, tot }, hand: vast?.hand ?? 'volwassen', handvat: vast?.handvat ?? [van, tot] });
  return { fouten: vast ? fouten : fouten.filter((f) => !f.startsWith('handvat')), metingen };
}

/** Buitenlijn van een deel op een hoogte, uit het bestand gelezen. */
export const lijnOp = (deel, z) => snede(leesSTL(naarSTL([deel]))[0], z).filter((q) => q.opp > 0)[0].l;

/** De ronde pen boven op de binnenste buis, om de as van de roos. */
export const penOp = ({ delen, steel, maten }) => lijnOp(delen.findLast((d) => d.soort !== 'dop'), steel.maten.schaalLengte + maten.rust + 6);

/** De binnenste buis met zijn pen. Zijn voet is smal: hij staat tussen de andere buizen in, dus daar kijken we niet naar. */
export function toetsTop(delen) {
  const { fouten, metingen } = toetsDeel(delen.findLast((d) => d.soort !== 'dop'), { lijn: [[1, 0], [0, 1], [-1, 0], [0, -1]], van: 1, tot: 5 });
  return { fouten: fouten.filter((f) => !/^(koker|wand om de koker)|op het bed$/.test(f)), metingen };
}

const zet = (d, [dx, dy, dz]) => ({ p: d.p.map(([x, y, z]) => [x + dx, y + dy, z + dz]), t: d.t });
const midden = (d, k) => { let lo = Infinity, hi = -Infinity; for (const p of d.p) { lo = Math.min(lo, p[k]); hi = Math.max(hi, p[k]); } return (lo + hi) / 2; };

/** Kleinste afstand als `b` h mm omhoog gaat. Kijkt alleen naar driehoeken op dezelfde hoogte; ver weg telt niet. */
function afstand(a, b, h) {
  const hoger = zet(b, [0, 0, h]), hoogte = (d, t) => t.map((i) => d.p[i][2]), eind = (d) => { let lo = Infinity, hi = -Infinity; for (const p of d.p) { lo = Math.min(lo, p[2]); hi = Math.max(hi, p[2]); } return [lo - 2, hi + 2]; };
  const naast = (d, [lo, hi]) => ({ p: d.p, t: d.t.filter((t) => { const z = hoogte(d, t); return Math.max(...z) >= lo && Math.min(...z) <= hi; }) });
  return afstand3D(naast(a, eind(hoger)), naast(hoger, eind(a)));
}

/** Dicht: rust elke binnenste buis echt op de dop, op `DOPMATEN.pen` hoog, en blijven blaadjes en bloem dan vrij van de vaas?
 *  Gemeten in het bestand: iets hoger is er een haar ruimte, iets lager raakt hij de dop. */
export function toetsDicht({ delen, vaas, bloem, blaadjes }) {
  const fouten = [], metingen = {};
  const lees = (d) => leesSTL(naarSTL([d]))[0], opPlek = (d) => zet(lees(d), [0, 0, d.stand[11]]);
  const buizen = delen.filter((d) => d.soort !== 'dop').map(lees);
  const los = lees(delen.find((d) => d.soort === 'dop')), dop = zet(los, [-midden(los, 0), -midden(los, 1), -DOPMATEN.voet]);
  buizen.slice(1).forEach((buis, i) => {
    const boven = afstand(dop, buis, DOPMATEN.pen + 0.02), onder = afstand(dop, buis, DOPMATEN.pen - 0.02);
    if (!(boven > 0 && boven < 0.05)) fouten.push(`buis ${i + 2} rust dicht niet op de dop, ${boven.toFixed(2)} mm ruimte`);
    if (onder > 0.03) fouten.push(`buis ${i + 2} zakt dicht door de dop`);
  });
  const vast = opPlek(vaas);
  metingen.blaadjes = afstand(vast, opPlek(blaadjes), DOPMATEN.pen);
  metingen.bloem = afstand(vast, opPlek(bloem), DOPMATEN.pen);
  for (const [wat, d] of Object.entries(metingen)) if (d < 0.15) fouten.push(`${wat} rusten dicht op de vaas: ${d.toFixed(2)} mm ruimte`);
  return { fouten, metingen };
}

/** Alle delen. De hals van de vaas is het handvat. */
export function toets(roos, hand) {
  const { vaas, bloem, steel, maten } = roos;
  const penlijn = penOp(roos);
  return {
    Vase: toetsDeel(vaas, { lijn: lijnOp(steel.delen[0], 1.1), van: vaas.koker.van, tot: vaas.koker.tot }, { hand, handvat: maten.handvat }),
    Rose: toetsDeel(bloem, { lijn: penlijn, van: 0, tot: 13 }),
    Tip: toetsTop(roos.delen),
    Dicht: toetsDicht(roos),
  };
}
