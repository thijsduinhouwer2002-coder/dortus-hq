import { Lijf } from "./kern";

/**
 * Een staand draaigewricht dat in elkaar geprint wordt.
 *
 * Het achterste deel heeft een knop die in het midden dikker is dan onder en boven. Het voorste deel
 * heeft een kom met dezelfde vorm eromheen, met naar achteren een gleuf voor de hals van de knop.
 * De gleuf is smaller dan de knop, dus hij kan er niet achteruit uit, en door de dikke buik ook niet
 * omhoog of omlaag. Alle schuine wanden zijn steiler dan 45 graden en beide delen staan op het bed.
 */
export const RUIMTE = 0.35;
export const WAND = 1.6;
/** De gleuf laat iets meer toe dan de 20 graden die nodig zijn. */
export const GRENSHOEK = 23;
const RONDJES = 64;

export function maten(s: number) {
  const buik = 4.2 * s;
  return {
    s, buik,
    voet: 2.5 * s,
    onder: 2.4 * s,
    boven: 4.4 * s,
    top: 6.8 * s,
    hoog: 7.8 * s,
    hals: 1.6 * s,
    /** Buitenkant van de kom. */
    kom: buik + RUIMTE * 1.3 + WAND,
  };
}
export type Maten = ReturnType<typeof maten>;

function draai(punten: [number, number][]) {
  return Lijf.revolve([punten], RONDJES);
}

/** Knop met hals, om de as door x = 0. De hals wijst naar -x. */
export function knop(m: Maten): Lijf {
  const bol = draai([
    [0, 0], [m.voet - 0.3, 0], [m.voet, 0.4], [m.buik, m.onder], [m.buik, m.boven], [m.voet, m.top],
    [m.voet * 0.85, m.top + 1.2 * m.s], [m.voet * 0.45, m.top + 2.1 * m.s], [0, m.top + 2.4 * m.s],
  ]);
  const lengte = m.kom + RUIMTE + 1.5;
  const hals = Lijf.cube([lengte, 2 * m.hals, m.top]).translate([-lengte, -m.hals, 0]);
  return Lijf.union([bol, hals]);
}

/** Wat uit het voorste deel weg moet: de holte en de gleuf. */
export function holte(m: Maten): Lijf {
  // Haaks op de schuine wand precies RUIMTE, en iets erbij omdat de cirkel uit rechte stukjes bestaat.
  const schuin = Math.hypot(1, (m.buik - m.voet) / (m.onder - 0.4));
  const extra = (r: number) => (r + RUIMTE * schuin) / Math.cos(Math.PI / RONDJES);
  const ruim = draai([
    [0, -1], [extra(m.voet), -1], [extra(m.voet), 0.4], [extra(m.buik), m.onder],
    [extra(m.buik), m.boven], [extra(m.voet), m.top], [extra(m.voet), 40], [0, 40],
  ]);
  const ver = (m.kom + 1.5) / Math.cos((GRENSHOEK * Math.PI) / 180);
  const breed = m.hals + RUIMTE;
  const strook = Lijf.cube([ver, 2 * breed, 41]).translate([-ver, -breed, -1]);
  const gleuf = Lijf.hull([strook.rotate([0, 0, GRENSHOEK]), strook.rotate([0, 0, -GRENSHOEK])]);
  return Lijf.union([ruim, gleuf]);
}

/** Ruimte om de kom heen die het achterste deel vrij moet laten. */
export function rondom(m: Maten): Lijf {
  return Lijf.cylinder(60, m.kom + RUIMTE + 0.1, m.kom + RUIMTE + 0.1, RONDJES).translate([0, 0, -1]);
}
