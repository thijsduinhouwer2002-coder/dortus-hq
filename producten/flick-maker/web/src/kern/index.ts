import { kokerUit } from "../../../greep/index.js";
import { naarSTL } from "../../../kern/stl.js";
import { assemble, design, GAP, outline, readable, type Vorm } from "./core";
import { mendFlat, type Point } from "./mend";
import { grips } from "./grips";
import type { Flick, MadeGrip, Options, Shape, SizeId } from "./types";

export { GAP, NameTooLong, toPart } from "./core";
export { fitTest, gapFromTest } from "./fit-test";
export { gripFits, grips, shapeFits } from "./grips";
export * from "./types";

/**
 * De zwaarden: vormen, maten en losse grepen. De buizen zelf komen uit `core.ts`.
 */

type Source = Shape & { vorm: Vorm; colors: [string, string]; extra?: { maat: number; letterDiepte?: number } };

/** Alleen vormen met een greep die in een hand past. Poot, bliksem en boom worden 7 tot 11 cm breed. */
const sources: Source[] = [
  {
    id: "blade", name: "Blade", vorm: "kling", colors: ["#f06a3a", "#ffcd5c"], icon: outline("kling"),
  },
  {
    id: "staff", name: "Staff", vorm: "rond", colors: ["#2f7de0", "#8fe3f2"], icon: outline("rond"),
  },
  { id: "heart", name: "Heart", vorm: "hart", colors: ["#d81e4e", "#ff9db4"], icon: outline("hart"), showEnd: true, extra: { maat: 50 } },
  {
    id: "star", name: "Star", vorm: "ster", colors: ["#7a3fe0", "#ffc94d"], icon: outline("ster"), showEnd: true,
    // Op de standaardmaat lopen de letters in de kuil tussen twee punten door elkaar.
    extra: { maat: 52, letterDiepte: 0.6 },
  },
  { id: "clover", name: "Clover", vorm: "klaver", colors: ["#1f8f4d", "#b5e868"], icon: outline("klaver"), showEnd: true, extra: { maat: 50 } },
  { id: "crystal", name: "Crystal", vorm: "zeshoek", colors: ["#1aa3a3", "#d3b8ff"], icon: outline("zeshoek") },
];
export const shapes: Shape[] = sources;

const LENGTH: Record<SizeId, number> = { small: 470, medium: 600, large: 770 };
const PIECES = 6;
/**
 * Met zes delen blijft er van een hart, ster of klaver in het midden alleen een streepje over.
 * Met vier delen is de punt nog echt een hartje. Hij wordt wel korter: elk deel past net op een bed van 180 mm.
 */
const SHORT_LENGTH: Record<SizeId, number> = { small: 350, medium: 450, large: 540 };
const SHORT_PIECES = 4;

const HANDLE = "#2f3b52";

export function build({ shape, text, size, fit, grip, hand = "volwassen", gap = GAP[fit] }: Options): Flick {
  const source = sources.find((s) => s.id === shape);
  if (!source) throw new Error(`Unknown shape: ${shape}`);
  const handleKind = grips.find((g) => g.id === grip);
  if (!handleKind) throw new Error(`Unknown grip: ${grip}`);
  const { name, skipped } = readable(text);
  // Een losse greep voor een kinderhand krijgt een smallere kling: korter en met minder delen.
  const short = source.showEnd || (handleKind.style !== undefined && hand === "kind");
  const made = design({
    vorm: source.vorm, naam: handleKind.style ? "" : name, lengte: (short ? SHORT_LENGTH : LENGTH)[size],
    schalen: short ? SHORT_PIECES : PIECES, speling: gap, ...source.extra,
  });
  // Met een losse greep hoort de koker bij de kling. Zonder is hij zelf het handvat.
  const flick = assemble(made, {
    colors: source.colors, handleColor: handleKind.style ? undefined : HANDLE, named: Boolean(name) && !handleKind.style, skipped,
  });
  if (!handleKind.style) return flick;
  const handle = naarSTL([{ ...made.delen[0]!, driehoeken: mendFlat(made.delen[0]!.driehoeken as Point[]) }]);
  return { ...flick, grip: { style: handleKind.style, hand, name, tube: kokerUit(made), color: handleKind.color, handle } };
}

/** Voegt de losse greep toe aan wat er op het scherm staat. In het bestand van de kling komt hij niet. */
export function withGrip(flick: Flick, { part, pose, below }: MadeGrip): Flick {
  return {
    ...flick,
    print: { parts: [...flick.print.parts, part] },
    pose: (extended) => ({ ...flick.pose(extended), [part.name]: pose }),
    closedLength: flick.closedLength + below,
    openLength: flick.openLength + below,
  };
}
