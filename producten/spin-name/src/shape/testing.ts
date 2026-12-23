import { expect } from "vitest";
import { checkModel, rotation, turning, type Matrix } from "../check";
import { readSurface } from "../check/mesh";
import { Tree } from "../check/tree";
import { defaultValues, type Part } from "../model";
import { createSpinName, design, type Design, type Gear } from "./index";

/** Hulp voor de tests in deze map. Hoort niet bij het programma. */

/** Eén tot twaalf letters, met accenten, brede en smalle letters en een spatie. */
export const NAMES = ["A", "JO", "ZOË", "EMMA", "WWIIW", "SØREN", "ŁUKASZ", "MARY ANN", "ANNE-FLEUR", "MAXIMILIAAN", "BARTHOLOMEUS"];
export const start = defaultValues(createSpinName("A"));


export const partOf = (made: Design, name: string): Part => made.model.parts.find((part) => part.name === name)!;

export function treeOf(part: Part): Tree {
  const triangles = new Float64Array(part.indices.length * 3);
  part.indices.forEach((point, i) => triangles.set(part.positions.subarray(point * 3, point * 3 + 3), i * 3));
  return new Tree(triangles);
}

export const moved = ([a, b, c, d, e, f, g, h, i, j, k, l]: Matrix, x: number, y: number, z: number): Matrix =>
  [a!, b!, c!, d! + x, e!, f!, g!, h! + y, i!, j!, k!, l! + z];

/** Een tandwiel dat steeds ergens anders neergezet kan worden. */
export class Loose {
  readonly tree: Tree;
  private readonly source: Tree;
  constructor(made: Design, readonly gear: Gear) {
    this.source = treeOf(partOf(made, gear.part));
    this.tree = this.source.clone();
  }
  at(degrees: number, x = 0, y = 0, z = 0): this {
    this.tree.moveFrom(this.source, moved(rotation(this.gear.origin, this.gear.axis, degrees), x, y, z));
    return this;
  }
  distance(other: Loose): number {
    return this.tree.distance(other.tree, 5).distance;
  }
}

/** Elk tandwiel met het tandwiel dat hem aandrijft. */
export function pairs(made: Design): [Loose, Loose][] {
  const all = new Map(made.gears.map((gear) => [gear.part, new Loose(made, gear)]));
  return made.gears.filter((gear) => gear.drivenBy).map((gear) => [all.get(gear.drivenBy!)!, all.get(gear.part)!]);
}

/** Richting van het ene tandwiel naar het andere, met lengte 1. */
export function apart(from: Gear, to: Gear): [number, number] {
  const x = to.origin[0] - from.origin[0], y = to.origin[1] - from.origin[1];
  const length = Math.hypot(x, y);
  return [x / length, y / length];
}

/** Bouwt een naam en controleert hem in elke graad van een hele draai van het wiel. */
export function checkFullTurn(name: string): void {
  const before = performance.now();
  const made = design(name, start);
  expect(performance.now() - before).toBeLessThan(10_000);
  const report = checkModel(made.model, { motions: [turning("Turn", made.gears)] });
  expect(report.issues).toEqual([]);
  expect(report.poses).toBe(361);
  expect(report.clearance).toBeGreaterThan(start.gap! - 0.005);
  // Elk onderdeel is één stuk, ook de lijst.
  for (const part of made.model.parts) {
    expect(readSurface(part, { flatHeight: 1e-4, crackWidth: 1e-3 }).shells, part.name).toHaveLength(1);
  }
  // Alles ligt plat op het bed.
  for (const part of made.model.parts) {
    expect(Math.min(...part.positions.filter((_, i) => i % 3 === 2)), part.name).toBeCloseTo(0, 5);
  }
  expect(made.gears.map((gear) => gear.letter).slice(1).sort()).toEqual([...name].sort());
}

/** Afstand van een punt tot de dichtstbijzijnde lijn van een letter. */
export function distanceToLines([x, y]: [number, number], lines: [number, number][][]): number {
  let least = Infinity;
  for (const line of lines) {
    line.forEach(([ax, ay], i) => {
      const [bx, by] = line[(i + 1) % line.length]!;
      const dx = bx - ax, dy = by - ay;
      const along = Math.min(1, Math.max(0, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)));
      least = Math.min(least, Math.hypot(ax + along * dx - x, ay + along * dy - y));
    });
  }
  return least;
}
