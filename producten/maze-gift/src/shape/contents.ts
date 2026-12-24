import type { Values } from "../model";
import { ROUND } from "./box";
import { measure } from "./size";

/** Een cadeau waar het doosje op past. Alle maten in mm. */
export type Content = {
  id: string;
  label: string;
  /** Binnenmaten van het doosje dat erbij hoort. */
  values: { size: number; height: number };
  /** Hoeveel ruimte het cadeau rechtop nodig heeft. */
  needs: { across: number; tall: number };
};

/** Een bankpas en de meeste cadeaukaarten: 85,60 bij 53,98 mm (ISO/IEC 7810, ID-1). Een dikte tot 2 mm telt mee. */
export const CARD = { width: 53.98, tall: 85.6, thick: 2 };
/**
 * Briefgeld, opgerold vanaf de korte kant. De rol is dan zo hoog als het biljet breed is. De oude biljetten
 * van 100 en 200 euro zijn het breedst: 82 mm. De nieuwe zijn 77 mm, een dollarbiljet 66,3 mm.
 */
export const ROLL = { across: 25, tall: 82 };

export const CONTENTS: Content[] = [
  { id: "cash", label: "Cash", values: { size: 36, height: 85 }, needs: { across: ROLL.across, tall: ROLL.tall } },
  {
    id: "card", label: "Gift card", values: { size: 56, height: 90 },
    needs: { across: Math.hypot(CARD.width, CARD.thick), tall: CARD.tall },
  },
];

/** Speling rond het cadeau, aan elke kant en in de hoogte. */
export const ROOM = 0.5;

/** Welke cadeaus in een doosje met deze maten passen. */
export function whatFits(values: Values): Content[] {
  const { cavity, floor, top } = measure(values);
  // De ronde wand bestaat uit vlakjes. In het midden van een vlakje is het gat het smalst.
  const across = 2 * (cavity * Math.cos(Math.PI / ROUND) - ROOM);
  return CONTENTS.filter(({ needs }) => needs.across <= across && needs.tall + ROOM <= top - floor);
}
