import { maakGreep } from "../../../greep/index.js";
import { toets } from "../../../greep/toets.js";
import { DOPMATEN } from "../../../kern/ontwerp.js";
import { leesSTL, naarSTL } from "../../../kern/stl.js";
import { doorsnede } from "../../../kern/toetsen.js";
import { toPart } from "./index";
import type { Point } from "./mend";
import type { GripJob, MadeGrip } from "./types";

/** Zo ver blijft de dop op het scherm boven de bodem van de greep, in mm. Die bodem is door het rekenen niet helemaal vlak. */
const AIR = 0.15;
/** Iets dikker dan de standaard van 1,8 mm. Daarmee komen er meer grepen door de keuring. */
const WALL = 2.1;

/** `fine` is voor het bestand en wordt gekeurd. Anders is het een grover voorbeeld voor het scherm. */
export function makeGrip(job: GripJob, fine: boolean): MadeGrip {
  const made = maakGreep({ stijl: job.style, hand: job.hand, naam: job.name, koker: job.tube, wand: WALL, cel: fine ? 0.5 : 1 });
  const file = naarSTL(made.delen);
  const part = toPart("Grip", job.color, made.delen[0]!.driehoeken as Point[]);
  const upsideDown = made.stand === "omgekeerd";

  // De koker rust met de dop eronder op de bodem van de bus.
  const [x, y] = job.tube.midden as [number, number];
  const seat = -DOPMATEN.voet - 0.05 - AIR;
  const pose = upsideDown
    ? [1, 0, 0, x, 0, -1, 0, y, 0, 0, -1, seat + made.koker.tot]
    : [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, seat - made.koker.van];
  const below = upsideDown ? made.maten.hoog - made.koker.tot : made.koker.van;
  return { part, pose, below, file, faults: fine ? inspect(job, made, file) : [] };
}

/** De keuring die bij de grepen hoort. Hij leest alleen de twee bestanden. */
function inspect(job: GripJob, made: ReturnType<typeof maakGreep>, file: Uint8Array): string[] {
  const upsideDown = made.stand === "omgekeerd";
  const [x, y] = job.tube.midden as [number, number];
  const outline = (doorsnede(leesSTL(job.handle)[0]!, 1.1).lussen[0] as Point[]).map((p) => [p[0] - x, (p[1] - y) * (upsideDown ? -1 : 1)]);
  if (upsideDown) outline.reverse();
  const held = [0, made.maten.handruimte].map((z) => made.naarPrint([0, 0, z])[2] as number).sort((a, b) => a - b);
  return toets(file, { koker: { lijn: outline, van: made.koker.van, tot: made.koker.tot }, hand: job.hand, handvat: held }).fouten;
}
