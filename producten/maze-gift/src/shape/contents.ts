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
/** Briefgeld opgerold langs de lange kant. Zo hoog als het breedste gangbare biljet: 77 mm, van 50 euro en hoger. */
export const ROLL = { across: 25, tall: 77 };

export const CONTENTS: Content[] = [
  { id: "cash", label: "Rolled cash", values: { size: 36, height: 80 }, needs: { across: ROLL.across, tall: ROLL.tall } },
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
