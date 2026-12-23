import { maakRoos, NaamTeLang } from "../../../speelgoed/roos/index.js";
import { lijnOp, penOp, toetsDeel, toetsDicht, toetsTop } from "../../../speelgoed/roos/toets.js";
import { maakToverstaf, NaamTeLang as StafNaamTeLang } from "../../../speelgoed/toverstaf/index.js";
import { houding } from "../../../kern/spiraal.js";
import { DOPMATEN } from "../../../kern/ontwerp.js";
import { naarSTL } from "../../../kern/stl.js";
import { checkModel, type Matrix } from "../check";
import type { Part } from "../model";
import { ALMOST, assemble, colorLast, GAP, mix, NameTooLong, readable, toPart, type Design, type Point } from "./core";
import type { Flick, HandId, Options, Shape } from "./types";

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
  {
    id: "wand", name: "Magic wand",
    icon: "M15.5 2.5l1.7 3.4 3.8.55-2.75 2.7.65 3.8-3.4-1.8-3.4 1.8.65-3.8-2.75-2.7 3.8-.55zM11 11.5l1.5 1.5-8 8-1.5-1.5z",
  },
];

export type Palette = {
  id: string;
  name: string;
  /** Vaas of handvat, de naam daarop, en de bloem of ster. */
  holder: string; letters: string; top: string;
  /** Van de buitenste naar de binnenste buis. */
  stem: [string, string];
};
/** Per ding een paar kleurensets. De eerste is de standaard. */
export const palettes: Record<string, Palette[]> = {
  rose: [
    { id: "classic", name: "Classic red", holder: "#f6efdf", letters: "#c2183a", top: "#d3203f", stem: ["#2c7a3f", "#5cbf62"] },
    { id: "blush", name: "Blush", holder: "#ffffff", letters: "#e0558a", top: "#f48fb1", stem: ["#3f8f5a", "#86cf8f"] },
    { id: "midnight", name: "Midnight", holder: "#23263a", letters: "#f3c969", top: "#b0122f", stem: ["#1f5a34", "#3f9a58"] },
    { id: "sunny", name: "Sunny", holder: "#7cc4e8", letters: "#ffffff", top: "#ffc62e", stem: ["#2c7a3f", "#5cbf62"] },
    { id: "lilac", name: "Lilac", holder: "#efe6fb", letters: "#7a3fc0", top: "#a368e0", stem: ["#3f8f5a", "#86cf8f"] },
  ],
  wand: [
    { id: "magic", name: "Magic", holder: "#6a3fc0", letters: "#ffd76a", top: "#ffc62e", stem: ["#e0a93b", "#fff0b8"] },
    { id: "candy", name: "Candy", holder: "#f48fb1", letters: "#ffffff", top: "#ffe066", stem: ["#ffffff", "#ffd1e0"] },
    { id: "ocean", name: "Ocean", holder: "#1f7fbf", letters: "#ffffff", top: "#7fe0d8", stem: ["#8fd3f4", "#e6f8ff"] },
    { id: "forest", name: "Forest", holder: "#2f6b45", letters: "#ffe9a3", top: "#ffb347", stem: ["#8a5a33", "#c99a66"] },
  ],
};

/** Geeft de onderdelen hun kleur. Dat kan ook als ze al op het scherm staan: er wordt niets uitgerekend. */
export function paint(parts: Part[], { holder, letters, top, stem }: Palette): void {
  const tubes = parts.filter(({ name }) => /^(Tube|Tip|Piece \d+)$/.test(name));
  for (const part of parts) {
    const at = tubes.indexOf(part);
    if (at >= 0) part.color = part.accentColor = mix(stem, at / (tubes.length - 1));
    else if (part.name === "Vase" || part.name === "Handle") [part.color, part.accentColor] = [holder, letters];
    else if (part.name === "Rose" || part.name === "Star") part.color = top;
    else part.color = part.name === "Cap" ? stem[0] : stem[1];
  }
}

export type ToyFile = { what: string; bytes: Uint8Array<ArrayBuffer> };
export type Toy = Flick & {
  /** Per kleur een bestand. */
  files(): ToyFile[];
  /** Wat de keuring vindt. Is de lijst niet leeg, dan geven we geen bestand. Kost een paar seconden. */
  faults(): string[];
};

/** Fijnheid van het rekenrooster in mm, voor het bestand en voor het voorbeeld op het scherm. */
const FINE = 0.5, ROUGH = 0.8;
/** Wat je lijmt, heeft deze ruimte per kant. */
const GLUE = 0.15;

type Solid = { naam: string; driehoeken: Point[] };
/** Een los deel naast de buizen. */
type Loose = {
  deel: Solid & { stand: Matrix };
  /** Hier ligt hij op het printbed, met de buizen in het midden. */
  at: [number, number];
  /** Gaat mee omhoog met de binnenste buis. */
  moves: boolean;
  /** Komt in hetzelfde bestand als de buizen. */
  withStem?: boolean;
  /** Negatief waar een letter zit. */
  letters?: (p: Point) => number;
};
/** Alles waarin het ene speelgoed van het andere verschilt. */
type Plan = {
  tubes: Design;
  /** Van printstand naar de plek in het speelgoed, voor alle buizen. */
  stand: Matrix;
  loose: Loose[];
  /** Hoever buis `k` omhoog staat en gedraaid is. */
  place(k: number, extended: number): { up: number; spin: number };
  /** Hoogte als hij dicht is, in mm. */
  closed: number;
  faults(): string[];
};

const STILL: Matrix = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];

/** `size` en `grip` tellen niet mee: de maat volgt uit de hand. */
export function build({ shape, text, second = "", palette, fit, hand = "volwassen", gap = GAP[fit] }: Options, fine = false): Toy {
  const plan = plans[shape];
  if (!plan) throw new Error(`Unknown shape: ${shape}`);
  const name = readable(text), under = readable(shape === "rose" ? second : "");
  const made = named(() => plan(name.name, under.name, hand, gap, fine ? FINE : ROUGH));

  const stem = assemble(made.tubes, { colors: ["#888888", "#888888"], named: false, skipped: [...new Set([...name.skipped, ...under.skipped])] });
  // Hier is de buitenste buis geen handvat maar gewoon een buis. Elke naam mag maar een keer voorkomen.
  const [outer] = stem.print.parts;
  outer!.name = "Tube";
  const loose = made.loose.map((one) => {
    const { deel, at, letters } = one;
    const solid = { naam: deel.naam, driehoeken: moved(deel.driehoeken, ...at) };
    // De letters krijgen op het scherm een eigen kleur, daarvoor staan ze achteraan.
    const seen = letters ? colorLast(deel.driehoeken, letters, !fine) : undefined;
    const part = toPart(deel.naam, "#888888", seen ? moved(seen.corners, ...at) : solid.driehoeken);
    if (seen && seen.from < seen.corners.length) part.accent = [[seen.from, seen.corners.length]];
    return { ...one, solid, part };
  });
  const tubes = made.tubes.delen as Solid[], tubeNames = stem.print.parts.map((part) => part.name).filter((part) => part !== "Cap");
  const parts = [...stem.print.parts, ...loose.map(({ part }) => part)];
  const sets = palettes[shape]!;
  paint(parts, sets.find(({ id }) => id === palette) ?? sets[0]!);
  const file = (delen: Solid[]) => naarSTL(delen) as Uint8Array<ArrayBuffer>;
  const capped = tubeNames.length < stem.print.parts.length;
  const inner = tubeNames.length - 1;

  return {
    ...stem,
    print: { parts },
    pose(extended) {
      const result: Record<string, Matrix> = capped ? { Cap: stem.pose(extended).Cap! } : {};
      tubeNames.forEach((part, k) => { result[part] = placed(made.stand, [0, 0], made.place(k, extended)); });
      for (const { deel, at, moves } of loose) result[deel.naam] = placed(deel.stand, at, moves ? made.place(inner, extended) : { up: 0, spin: 0 });
      return result;
    },
    file: () => file([...tubes, ...loose.map(({ solid }) => solid)]),
    files: () => [
      { what: "stem", bytes: file([...tubes, ...loose.filter(({ withStem }) => withStem).map(({ solid }) => solid)]) },
      ...loose.filter(({ withStem }) => !withStem).map(({ solid }) => ({ what: solid.naam.toLowerCase(), bytes: file([solid]) })),
    ],
    faults() {
      const own = checkModel({ parts }, { minClearance: Math.min(gap - 0.002, GLUE) });
      // In elkaar gezet mag niets elkaar raken: dicht niet, halverwege niet en open niet.
      const poses = [0, 0.5, 1].map((at) => ({ label: `${at}`, parts: this.pose(at) }));
      const together = checkModel({ parts }, { minClearance: 0.01, motions: [{ name: "Popping out", poses }] });
      return [...made.faults(), ...[...own.issues, ...together.issues].filter(({ severity }) => severity === "error").map(({ message }) => message)];
    },
    closedLength: made.closed,
    openLength: made.closed + made.place(inner, 1).up - made.place(inner, 0).up,
  };
}

const plans: Record<string, (naam: string, onder: string, hand: HandId, speling: number, cel: number) => Plan> = {
  rose(naam, onder, hand, speling, cel) {
    const roos = maakRoos({ naam, onder, hand, speling, cel });
    const { steel, vaas, bloem, blaadjes, delen, maten } = roos;
    // Dicht staan de binnenste buizen op de lippen en het blokje van de dop. `toetsDicht` meet dat na in het bestand.
    const peg = penOp({ delen, steel, maten });
    const lift = DOPMATEN.pen + 0.05, slide = steel.maten.slag - ALMOST / steel.maten.helling;
    return {
      tubes: { ...steel, delen }, stand: STILL,
      loose: [
        { deel: vaas as Loose["deel"], at: [-60, 0], moves: false, letters: vaas.opLetter as Loose["letters"] },
        { deel: bloem as Loose["deel"], at: [0, 58], moves: true },
        { deel: blaadjes as Loose["deel"], at: [0, -48], moves: true, withStem: true },
      ],
      place: (k, extended) => ({ up: k ? lift + extended * (k * slide - lift) : 0, spin: 0 }),
      closed: lift + steel.maten.schaalLengte + maten.rust + maten.bloem - vaas.stand[11]!,
      faults: () => [
        ...inspect(vaas, { lijn: lijnOp(steel.delen[0], 1.1), van: vaas.koker.van, tot: vaas.koker.tot }, { hand, handvat: maten.handvat }),
        ...inspect(bloem, { lijn: peg, van: 0, tot: 13 }),
        // De ring is te laag om de pen erin te meten. Of hij past, ziet de controle van het hele model.
        ...inspect(blaadjes, { lijn: peg, van: 0, tot: 2 }).filter((fault) => !/: (koker|wand om de koker)/.test(fault)),
        ...toetsTop(delen).fouten.map((fault) => `Tip: ${fault}`),
        ...toetsDicht(roos).fouten.map((fault) => `Closed: ${fault}`),
      ],
    };
  },
  wand(naam, _onder, hand, speling, cel) {
    const { steel, buizen, handvat, ster, delen, maten } = maakToverstaf({ naam, hand, speling, cel });
    // Gedraaide buizen lopen ook met hun ribben op elkaar, vandaar twee keer zoveel ruimte tot het klemmen.
    const most = 1 - (2 * ALMOST) / steel.maten.helling / steel.maten.slag;
    const round = Array.from({ length: 72 }, (_, i) => [maten.buis * Math.cos((i * Math.PI) / 36), maten.buis * Math.sin((i * Math.PI) / 36)]);
    return {
      tubes: { ...steel, delen }, stand: buizen.stand as Matrix,
      loose: [
        { deel: handvat as Loose["deel"], at: [-50, 0], moves: false, letters: handvat.opLetter as Loose["letters"] },
        { deel: ster as Loose["deel"], at: [0, 60], moves: true },
      ],
      place(k, extended) {
        const { omhoog, draai } = houding(steel, k, extended * most);
        return { up: omhoog, spin: draai };
      },
      closed: maten.hoogDicht,
      faults: () => [
        ...inspect(handvat, { lijn: round, van: 22, tot: maten.top }, { hand, handvat: maten.handvat }),
        // De ster heeft geen rechte koker. Of hij past, ziet de controle van het hele model.
        ...inspect(ster, { lijn: round, van: 1, tot: 5 }).filter((fault) => !/: (koker|wand om de koker)/.test(fault)),
        ...toetsTop(delen).fouten.map((fault) => `Tip: ${fault}`),
      ],
    };
  },
};

function inspect(deel: { naam: string }, koker: { lijn: number[][]; van: number; tot: number }, held?: { hand: HandId; handvat: number[] }): string[] {
  return toetsDeel(deel, koker, held).fouten.map((fault) => `${deel.naam}: ${fault}`);
}

function named<T>(work: () => T): T {
  try {
    return work();
  } catch (error) {
    if (error instanceof NaamTeLang || error instanceof StafNaamTeLang) throw new NameTooLong(error.message);
    throw error;
  }
}

/** Zelfde hoekpunten blijven zelfde hoekpunten, anders vallen de driehoeken los van elkaar. */
function moved(corners: Point[], x: number, y: number): Point[] {
  const seen = new Map<Point, Point>();
  return corners.map((p) => seen.get(p) ?? (seen.set(p, [p[0] + x, p[1] + y, p[2]]), seen.get(p)!));
}

/** Eerst terug van zijn plek op het bed naar het midden, dan de stand, dan draaien om het midden en omhoog. */
function placed(m: Matrix, [x, y]: [number, number], { up, spin }: { up: number; spin: number }): Matrix {
  const c = Math.cos(spin), s = Math.sin(spin);
  const row = (at: number) => [m[at]!, m[at + 1]!, m[at + 2]!, m[at + 3]! - m[at]! * x - m[at + 1]! * y];
  const [u, v, w] = [row(0), row(4), row(8)] as [number[], number[], number[]];
  return [...u.map((a, k) => a * c - v[k]! * s), ...u.map((a, k) => a * s + v[k]! * c), w[0]!, w[1]!, w[2]!, w[3]! + up];
}
