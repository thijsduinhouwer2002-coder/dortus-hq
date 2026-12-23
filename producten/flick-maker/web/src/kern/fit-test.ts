import { naarSTL } from "../../../kern/stl.js";
import { spelingUitTest, teststuk, TESTSPELING } from "../../../kern/teststukjes.js";
import type { Model } from "../model";
import { mendFlat, type Point } from "./mend";
import { toPart } from "./index";

/** Hart op hart, in mm. De buisjes zijn 27 mm breed. */
const APART = 36;

/** Drie buisjes met een kern erin, elk met een andere ruimte. Die print je eerst. */
export function fitTest(): { print: Model; file: () => Uint8Array<ArrayBuffer> } {
  const pieces = TESTSPELING.flatMap((gap: number, i: number) => teststuk(gap, undefined).delen.map((deel, k) => {
    const aside = (i - (TESTSPELING.length - 1) / 2) * APART;
    const moved = new Map<Point, Point>();
    const driehoeken = mendFlat(deel.driehoeken as Point[]).map((p) => {
      if (!moved.has(p)) moved.set(p, [p[0] + aside, p[1], p[2]]);
      return moved.get(p)!;
    });
    return { ...deel, naam: `${k ? "Core" : "Tube"} ${gap}`, driehoeken };
  }));
  return {
    print: { parts: pieces.map((piece) => toPart(piece.naam, piece.naam.startsWith("Core") ? "#ffcd5c" : "#2f3b52", piece.driehoeken)) },
    file: () => naarSTL(pieces),
  };
}

export type TestResult = { gap: number; sure: boolean } | { problem: "nothing-moved" | "printer-off" };

/** `up`: hoeveel mm de kern boven het buisje uitstak. Laat een buisje weg als de kern niet loskwam. */
export function gapFromTest(measured: { gap: number; up: number }[]): TestResult {
  const result = spelingUitTest(measured.map(({ gap, up }) => ({ nominaal: gap, mm: up })), undefined);
  if (result.ok) return { gap: result.speling!, sure: result.zeker! };
  return { problem: result.printerfout === undefined ? "nothing-moved" : "printer-off" };
}
