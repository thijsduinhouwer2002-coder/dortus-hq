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

/** Alle delen. De hals van de vaas is het handvat. */
export function toets(roos, hand) {
  const { vaas, bloem, pen, steel, maten } = roos;
  const penlijn = lijnOp(pen, 6);
  return {
    Vase: toetsDeel(vaas, { lijn: lijnOp(steel.delen[0], 1.1), van: vaas.koker.van, tot: vaas.koker.tot }, { hand, handvat: maten.handvat }),
    Rose: toetsDeel(bloem, { lijn: penlijn, van: 0, tot: 13 }),
  };
}
