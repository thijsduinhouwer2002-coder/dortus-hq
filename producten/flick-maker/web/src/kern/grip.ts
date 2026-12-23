import { maakGreep } from "../../../greep/index.js";
import { toets } from "../../../greep/toets.js";
import { afstandTotStreken, naamStreken } from "../../../kern/letters.js";
import { DOPMATEN } from "../../../kern/ontwerp.js";
import { leesSTL, naarSTL } from "../../../kern/stl.js";
import { doorsnede } from "../../../kern/toetsen.js";
import { checkModel } from "../check";
import type { Part } from "../model";
import { toPart } from "./index";
import type { Point } from "./mend";
import type { GripJob, MadeGrip } from "./types";

/** Zo ver blijft de dop op het scherm boven de bodem van de greep, in mm. Die bodem is door het rekenen niet helemaal vlak. */
const AIR = 0.15;
/** Iets dikker dan de standaard van 1,8 mm. Daarmee komen er meer grepen door de keuring. */
const WALL = 2.1;
/** Fijnheid van het rekenrooster in mm. Heel soms vouwt het net ergens over zichzelf; een iets ander rooster heeft dat dan niet. */
const ROUGH = [1];
const FINE = [0.5, 0.47, 0.44];

/** `fine` is voor het bestand en wordt gekeurd. Anders is het een grover voorbeeld voor het scherm. */
export function makeGrip(job: GripJob, fine: boolean): MadeGrip {
  let grip: MadeGrip | undefined;
  for (const grid of fine ? FINE : ROUGH) {
    grip = makeOnce(job, grid, fine);
    // Een verkeerde handmaat wordt met een ander rooster niet beter.
    if (!grip.faults.length || grip.faults.some((fault) => fault.startsWith("handvat"))) break;
  }
  return grip!;
}

function makeOnce(job: GripJob, grid: number, checked: boolean): MadeGrip {
  const made = maakGreep({ stijl: job.style, hand: job.hand, naam: job.name, koker: job.tube, wand: WALL, cel: grid });
  const file = naarSTL(made.delen);
  const { corners, from } = lettersLast(job, made);
  const part = toPart("Grip", job.color, corners);
  part.accent = from < corners.length ? [[from, corners.length]] : [];
  part.accentColor = isLight(job.color) ? "#2b2140" : "#ffd76a";
  const upsideDown = made.stand === "omgekeerd";

  // De koker rust met de dop eronder op de bodem van de bus.
  const [x, y] = job.tube.midden as [number, number];
  const seat = -DOPMATEN.voet - 0.05 - AIR;
  const pose = upsideDown
    ? [1, 0, 0, x, 0, -1, 0, y, 0, 0, -1, seat + made.koker.tot]
    : [1, 0, 0, x, 0, 1, 0, y, 0, 0, 1, seat - made.koker.van];
  const below = upsideDown ? made.maten.hoog - made.koker.tot : made.koker.van;
  return { part, pose, below, file, faults: checked ? [...inspect(job, made, file), ...ownCheck(part)] : [] };
}

/**
 * Zet de driehoeken van de naam achteraan, zodat ze op het scherm een eigen kleur krijgen. De greep geeft zelf niet door
 * waar de letters zitten. Daarom leggen we de streken hier net zo neer als `naamPlan` in `greep/index.js`.
 */
function lettersLast(job: GripJob, made: ReturnType<typeof maakGreep>): { corners: Point[]; from: number } {
  const all = made.delen[0]!.driehoeken as Point[];
  const { letter, handruimte } = made.maten;
  if (!letter) return { corners: all, from: all.length };
  const { streken, breedte, boven, onder } = naamStreken(job.name.trim());
  const scale = letter / 10;
  const start = handruimte / 2 - (breedte * scale) / 2, middle = ((boven + onder) / 2) * scale;
  const reach = Math.max(0.8, 0.1 * letter) + (made.instellingen.letterDiepte * (job.hand === "kind" ? 0.85 : 1)) / 2;
  const plain: Point[] = [], marked: Point[] = [];
  for (let t = 0; t < all.length; t += 3) {
    const [a, b, c] = [all[t]!, all[t + 1]!, all[t + 2]!];
    const [x, y, z] = made.naarHand([0, 1, 2].map((k) => (a[k]! + b[k]! + c[k]!) / 3) as Point) as Point;
    const away = afstandTotStreken(streken, (z - start) / scale, ((y < 0 ? -x : x) + middle) / scale) * scale;
    (away < reach ? marked : plain).push(a, b, c);
  }
  return { corners: [...plain, ...marked], from: plain.length };
}

function isLight(color: string): boolean {
  const [r, g, b] = [1, 3, 5].map((at) => parseInt(color.slice(at, at + 2), 16)) as Point;
  return 0.3 * r + 0.59 * g + 0.11 * b > 125;
}

/** Onze eigen controle ziet ook een vlak dat door een ander vlak heen loopt. */
const ownCheck = (part: Part): string[] =>
  checkModel({ parts: [part] }).issues.filter(({ severity }) => severity === "error").map(({ message }) => message);

/** De keuring die bij de grepen hoort. Hij leest alleen de twee bestanden. */
function inspect(job: GripJob, made: ReturnType<typeof maakGreep>, file: Uint8Array): string[] {
  const upsideDown = made.stand === "omgekeerd";
  const [x, y] = job.tube.midden as [number, number];
  const outline = (doorsnede(leesSTL(job.handle)[0]!, 1.1).lussen[0] as Point[]).map((p) => [p[0] - x, (p[1] - y) * (upsideDown ? -1 : 1)]);
  if (upsideDown) outline.reverse();
  const held = [0, made.maten.handruimte].map((z) => made.naarPrint([0, 0, z])[2] as number).sort((a, b) => a - b);
  return toets(file, { koker: { lijn: outline, van: made.koker.van, tot: made.koker.tot }, hand: job.hand, handvat: held }).fouten;
}
