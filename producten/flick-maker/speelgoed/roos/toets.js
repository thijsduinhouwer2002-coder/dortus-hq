// Keurt de losse delen van de roos, alleen uit het STL-bestand: dicht, een stuk, op het bed, geen steun nodig,
// wand dik genoeg, en de buis of pen past erin. De regels en grenzen zijn die van de grepen.
import { naarSTL, leesSTL } from '../../kern/index.js';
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

/** Alle delen. De hals van de vaas is het handvat. */
export function toets(roos, hand) {
  const { vaas, bloem, steel, maten } = roos;
  const penlijn = penOp(roos);
  return {
    Vase: toetsDeel(vaas, { lijn: lijnOp(steel.delen[0], 1.1), van: vaas.koker.van, tot: vaas.koker.tot }, { hand, handvat: maten.handvat }),
    Rose: toetsDeel(bloem, { lijn: penlijn, van: 0, tot: 13 }),
    Tip: toetsTop(roos.delen),
  };
}
