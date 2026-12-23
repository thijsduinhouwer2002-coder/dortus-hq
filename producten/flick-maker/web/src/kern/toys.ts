import { maakRoos, NaamTeLang } from "../../../speelgoed/roos/index.js";
import { toets } from "../../../speelgoed/roos/toets.js";
import { naarSTL } from "../../../kern/stl.js";
import { checkModel, type Matrix } from "../check";
import { assemble, colorLast, GAP, NameTooLong, readable, toPart, type Point } from "./core";
import type { Flick, Options, Shape } from "./types";

export { GAP, NameTooLong } from "./core";
export { fitTest, gapFromTest } from "./fit-test";
export * from "./types";

/**
 * Het speelgoed dat uit zijn houder schiet. De vormen zelf staan in `producten/flick-maker/speelgoed`.
 * Dit bestand mag niets uit `index.ts` of de map met grepen halen, want dat hoort niet in de speelgoedpagina.
 */
export const shapes: Shape[] = [
  {
    id: "rose", name: "Rose",
    icon: "M12 2.5c3.6 0 6 2 6 4.6 0 3-2.6 5.2-5.3 5.5v2.6l3.4-1.9c.2 2.2-1.1 3.6-3.4 3.9V22h-1.4v-4.8c-2.3-.3-3.6-1.7-3.4-3.9l3.4 1.9v-2.6C8.6 12.3 6 10.1 6 7.1c0-2.6 2.4-4.6 6-4.6z",
  },
];

export type ToyFile = { what: string; bytes: Uint8Array<ArrayBuffer> };
export type Toy = Flick & {
  /** Per kleur een bestand. */
  files(): ToyFile[];
  /** Wat de keuring vindt. Is de lijst niet leeg, dan geven we geen bestand. Kost een paar seconden. */
  faults(): string[];
};

/** Fijnheid van het rekenrooster in mm, voor het bestand en voor het voorbeeld op het scherm. */
const FINE = 0.5, ROUGH = 0.8;
/** Hier liggen de losse delen op het printbed, met de buizen in het midden. */
const PLACE: Record<string, [number, number]> = { Vase: [-54, 0], Rose: [0, 58], Pin: [0, -30] };
/** De bloem en de pen zitten met deze ruimte op de steel, in mm per kant. Daar komt lijm tussen. */
const GLUE = 0.15;

/** `size` telt niet mee: de maat volgt uit de hand. */
export function build({ shape, text, second = "", fit, hand = "volwassen", gap = GAP[fit] }: Options, fine = false): Toy {
  if (shape !== "rose") throw new Error(`Unknown shape: ${shape}`);
  const first = readable(text), under = readable(second);
  const skipped = [...new Set([...first.skipped, ...under.skipped])];
  const made = makeRose(first.name, under.name, hand, gap, fine ? FINE : ROUGH);

  const stem = assemble(made.steel, { colors: ["#2c7a3f", "#5cbf62"], named: false, skipped });
  // De letters krijgen op het scherm een eigen kleur, daarvoor staan ze achteraan.
  const seen = colorLast(made.vaas.driehoeken as Point[], made.vaas.opLetter as (p: Point) => number, !fine);
  const loose = [
    { deel: made.vaas, color: "#f3efe6" },
    { deel: made.bloem, color: "#d3203f" },
    { deel: made.pen, color: "#5cbf62" },
  ].map(({ deel, color }) => {
    const [x, y] = PLACE[deel.naam]!;
    return { deel, x, y, part: toPart(deel.naam, color, moved(deel === made.vaas ? seen.corners : deel.driehoeken as Point[], x, y)) };
  });
  const [vase, rose, pin] = loose as [typeof loose[0], typeof loose[0], typeof loose[0]];
  if (seen.from < seen.corners.length) vase.part.accent = [[seen.from, seen.corners.length]];
  vase.part.accentColor = "#c2183a";

  const top = made.steel.maten.schaalLengte + made.maten.rust + made.maten.bloem;
  const below = -(made.vaas.stand[11] as number);
  const parts = [...stem.print.parts, ...loose.map(({ part }) => part)];
  const file = (...delen: { naam: string; driehoeken: Point[] }[]) => naarSTL(delen) as Uint8Array<ArrayBuffer>;
  const tubes = () => made.steel.delen as { naam: string; driehoeken: Point[] }[];
  const placed = ({ deel, x, y }: typeof vase) => ({ naam: deel.naam, driehoeken: moved(deel.driehoeken as Point[], x, y) });

  const toy: Toy = {
    ...stem,
    print: { parts },
    pose(extended) {
      const result = stem.pose(extended), up = result.Tip![11]!;
      for (const { deel, x, y } of loose) {
        result[deel.naam] = fromPlate(deel.stand as Matrix, x, y, deel === made.vaas ? 0 : up);
      }
      return result;
    },
    file: () => file(...tubes(), ...loose.map(placed)),
    files: () => [
      { what: "stem", bytes: file(...tubes(), placed(pin)) },
      { what: "vase", bytes: file(placed(vase)) },
      { what: "rose", bytes: file(placed(rose)) },
    ],
    faults() {
      const own = checkModel({ parts }, { minClearance: Math.min(gap - 0.002, GLUE) });
      return [
        ...Object.entries(toets(made, hand)).flatMap(([part, { fouten }]) => fouten.map((fault) => `${part}: ${fault}`)),
        ...own.issues.filter(({ severity }) => severity === "error").map(({ message }) => message),
      ];
    },
    closedLength: below + tipUp(stem.pose(0)) + top,
    openLength: below + tipUp(stem.pose(1)) + top,
  };
  return toy;
}

const tipUp = (pose: Record<string, Matrix>): number => pose.Tip![11]!;

function makeRose(naam: string, onder: string, hand: "volwassen" | "kind", speling: number, cel: number) {
  try {
    return maakRoos({ naam, onder, hand, speling, cel });
  } catch (error) {
    if (error instanceof NaamTeLang) throw new NameTooLong(error.message);
    throw error;
  }
}

/** Zelfde hoekpunten blijven zelfde hoekpunten, anders vallen de driehoeken los van elkaar. */
function moved(corners: Point[], x: number, y: number): Point[] {
  const seen = new Map<Point, Point>();
  return corners.map((p) => seen.get(p) ?? (seen.set(p, [p[0] + x, p[1] + y, p[2]]), seen.get(p)!));
}

/** Eerst terug van zijn plek op het bed naar het midden, dan de stand, dan omhoog. */
function fromPlate(m: Matrix, x: number, y: number, up: number): Matrix {
  const at = (row: number) => m[row + 3]! - m[row]! * x - m[row + 1]! * y;
  return [m[0]!, m[1]!, m[2]!, at(0), m[4]!, m[5]!, m[6]!, at(4), m[8]!, m[9]!, m[10]!, at(8) + up];
}
