import { checkModel, rotation } from "../check";
import { readSurface } from "../check/mesh";
import { Tree } from "../check/tree";
import type { Part, Values } from "../model";
import { design, FRAME, type Design } from "./index";

/** Afronding die we nog goed vinden bij het meten van de ruimte, in mm. */
const ROUNDING = 0.005;
/** Zo ver omhoog of omlaag moet een tandwiel tegen de lijst komen, in mm. Anders valt het eruit. */
const LIFT = 2;

/**
 * Keurt een naam zoals hij in het bestand komt. Een lege lijst is goed, anders staat er per fout een regel.
 *
 * `step` is hoeveel graden het aandrijvende tandwiel draait per gemeten stand. Fijnere stappen voor alle
 * stellen tandwielen staan in every-name.test.ts.
 * Dit zegt alleen iets over de vorm in de computer. Of een print echt draait, hangt ook af van de printer.
 */
export function inspect(made: Design, step = 1): string[] {
  const work = inspection(made, step);
  for (;;) {
    const { done, value } = work.next();
    if (done) return value;
  }
}

/** Dezelfde keuring in stukjes, zodat de rekenaar tussendoor kan zien of er al een nieuwe naam is. */
export function* inspection(made: Design, step = 1): Generator<undefined, string[], undefined> {
  const { model, gears, gap } = made;
  const { issues } = checkModel(model, { minClearance: gap - ROUNDING });
  // Ook een waarschuwing telt: de vorm hoort helemaal schoon te zijn.
  const wrong = issues.map((issue) => issue.message);
  if (wrong.length > 0) return wrong;
  yield;

  for (const part of model.parts) {
    const pieces = readSurface(part, { flatHeight: 1e-4, crackWidth: 1e-3 }).shells.length;
    if (pieces !== 1) wrong.push(`${part.name} is in ${pieces} pieces.`);
  }

  const trees = new Map(model.parts.map((part) => [part.name, treeOf(part)]));
  const frame = trees.get(FRAME)!;
  const byName = new Map(gears.map((gear) => [gear.part, gear]));
  for (const gear of gears) {
    yield;
    const still = trees.get(gear.part)!, copy = still.clone();
    // Ook als het tandwiel helemaal naar een kant geschoven is.
    const falls = [LIFT, -LIFT].some((lift) => Array.from({ length: 9 }, (_, i) => i).some((i) => {
      const shift = i === 8 ? 0 : gap, angle = (i / 8) * 2 * Math.PI;
      copy.moveFrom(still, [1, 0, 0, shift * Math.cos(angle), 0, 1, 0, shift * Math.sin(angle), 0, 0, 1, lift]);
      return frame.distance(copy, 0.01).distance > 0;
    }));
    if (falls) wrong.push(`${gear.part} can fall out of the frame.`);
    if (!gear.drivenBy) continue;

    // Na één tand herhaalt de stand van een stel zich, dus daarmee is de hele draai gemeten.
    const driver = byName.get(gear.drivenBy)!;
    const driverStill = trees.get(driver.part)!, driverCopy = driverStill.clone();
    const steps = Math.ceil(360 / driver.teeth / step);
    let least = Infinity;
    for (let i = 0; i < steps; i++) {
      const degrees = (i / steps) * (360 / driver.teeth);
      driverCopy.moveFrom(driverStill, rotation(driver.origin, driver.axis, degrees));
      copy.moveFrom(still, rotation(gear.origin, gear.axis, -degrees * driver.teeth / gear.teeth));
      least = Math.min(least, driverCopy.distance(copy, 1).distance);
    }
    if (least < gap - ROUNDING) wrong.push(`${driver.part} and ${gear.part} come within ${least.toFixed(3)} mm while turning.`);
  }
  return wrong;
}

/** Als `design`, maar geeft alleen een naam terug die door de keuring komt. */
export function designChecked(name: string, values: Values): Design {
  let reasons: string[] = [];
  try {
    return design(name, values, (made) => (reasons = inspect(made)).length === 0);
  } catch (error) {
    if (reasons.length === 0) throw error;
    throw new Error(reasons.join(" "), { cause: error });
  }
}

export function treeOf(part: Part): Tree {
  const triangles = new Float64Array(part.indices.length * 3);
  part.indices.forEach((point, i) => triangles.set(part.positions.subarray(point * 3, point * 3 + 3), i * 3));
  return new Tree(triangles);
}
