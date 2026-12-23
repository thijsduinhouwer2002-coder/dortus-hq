import { describe, expect, test } from "vitest";
import type { Part } from "../model";
import { createDragon } from "./index";
import { Flat, scope, Solid, solidFrom } from "./kernel";
import { EXTREMES, label } from "./testing";

const LAYER = 0.2;
/** Zoveel mag een laag over de vorige heen steken. Dat is één draadje van een nozzle van 0,4 mm. */
const REACH = 0.42;
/** Smaller dan dit vult de printer het met één los draadje, dat hoeft niet te hangen. */
const NARROW = 0.5;

type Hang = { height: number; area: number };

/** Plekken waar een printlaag in de lucht begint, van onder naar boven. */
function hanging(solid: Solid): Hang[] {
  const { min, max } = solid.boundingBox();
  const found: Hang[] = [];
  let below = solid.slice(min[2] + LAYER / 2);
  for (let z = min[2] + LAYER * 1.5; z < max[2]; z += LAYER) {
    const layer = solid.slice(z);
    const loose = layer.subtract(below.offset(REACH, "Round", 2, 16)).offset(-NARROW / 2, "Round", 2, 8);
    if (loose.area() > 0.01) found.push({ height: Number((z - min[2]).toFixed(1)), area: loose.area() });
    below = layer;
  }
  return found;
}

/**
 * Hoe stevig een los stukje op het bed staat: het weerstandsmoment van zijn voet, gedeeld door de hoogte
 * waarop het vastgroeit aan de rest. Hoe kleiner, hoe makkelijker de printkop het omstoot.
 */
function footing(solid: Solid): number {
  const { min, max } = solid.boundingBox();
  const feet = solid.slice(min[2] + LAYER / 2).decompose();
  if (feet.length < 2) return Infinity;
  for (let z = min[2] + LAYER * 1.5; z < max[2]; z += LAYER) {
    if (solid.slice(z).decompose().length > 1) continue;
    const radius = Math.sqrt(Math.min(...feet.map((foot) => foot.area())) / Math.PI);
    return (Math.PI * radius ** 3) / 4 / (z - min[2]);
  }
  return 0;
}

const solidOf = (part: Part) => solidFrom(part.positions, part.indices);

describe.each(EXTREMES.map((values) => [label(values), values] as const))("%s", (_label, values) => {
  const { parts } = createDragon("Lucky").build(values);

  test("geen laag begint in de lucht", { timeout: 60_000 }, () => {
    for (const part of parts) scope(() => expect(hanging(solidOf(part)), part.name).toEqual([]));
  });

  test("de pen staat stevig genoeg tot hij aan de schakel vastzit", { timeout: 60_000 }, () => {
    // Bij minder dan 7 waarschuwt een slicer dat hij van het bed kan komen.
    for (const part of parts) scope(() => expect(footing(solidOf(part)), part.name).toBeGreaterThan(7));
  });
});

test("de controle ziet een plat dak en een pen met een te smalle voet", () => {
  scope(() => {
    // Zo zat het gewricht eerst in elkaar: een plat dak van 6 mm hoog rond een pen met een voet van 3,4 mm.
    const wall = new Flat([[[7.2, 0], [9, 0], [9, 10], [0, 10], [0, 0], [3.4, 0], [2.5, 2], [2.5, 6], [7.2, 6]]]).revolve(64);
    expect(hanging(wall).map((hang) => hang.height)).toContain(6.1);
    expect(footing(wall)).toBeLessThan(7);
  });
});
