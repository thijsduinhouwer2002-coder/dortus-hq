import { afterEach, expect, test } from "vitest";
import { defaultValues, type Part, type Values } from "../model";
import type { Motion, MovingGenerator } from "./motion";
import { type Solid, toSolid, type Vec3 } from "./kernel";

/** Afronding naar het bestandsformaat mag een fractie schelen, meer niet. */
export const ROUNDING = 0.001;

/**
 * De standaardstand gaat altijd per graad. De uiterste schuifstanden gaan per 5 graden, want alles
 * per graad duurt minuten. Met VITE_EVERY_DEGREE=1 gaat elke stand per graad.
 */
const everyDegree = Boolean(import.meta.env.VITE_EVERY_DEGREE);

let solids: Solid[] = [];
const keep = (solid: Solid) => (solids.push(solid), solid);
afterEach(() => {
  for (const solid of solids) solid.delete();
  solids = [];
});

/** De standaardstand plus elke combinatie van kleinste en grootste schuifstanden. */
export function extremes(generator: MovingGenerator): Values[] {
  let all: Values[] = [{}];
  for (const { key, min, max } of generator.settings) {
    all = all.flatMap((values) => [{ ...values, [key]: min }, { ...values, [key]: max }]);
  }
  return [defaultValues(generator), ...all];
}

export function transform(motion: Motion, degrees: number) {
  const [x, y, z] = motion.axis;
  const [px, py, pz] = motion.pivot;
  const a = (degrees * Math.PI) / 180;
  const c = Math.cos(a);
  const s = Math.sin(a);
  const t = 1 - c;
  const r = [
    [t * x * x + c, t * x * y - s * z, t * x * z + s * y],
    [t * x * y + s * z, t * y * y + c, t * y * z - s * x],
    [t * x * z - s * y, t * y * z + s * x, t * z * z + c],
  ] as const;
  const shift = r.map((row, i) => [px, py, pz][i]! - row[0] * px - row[1] * py - row[2] * pz);
  return (solid: Solid) =>
    keep(
      solid.transform([
        r[0][0], r[1][0], r[2][0], 0,
        r[0][1], r[1][1], r[2][1], 0,
        r[0][2], r[1][2], r[2][2], 0,
        shift[0]!, shift[1]!, shift[2]!, 1,
      ]),
    );
}

export function load(generator: MovingGenerator, values: Values) {
  const { parts } = generator.build(values);
  expect(parts).toHaveLength(2);
  const [still, moving] = parts.map((part) => keep(toSolid(part))) as [Solid, Solid];
  return { parts, still, moving, motions: generator.motions(values) };
}

export const steps = (min: number, max: number, size: number) => {
  const list = [];
  for (let value = min; value < max; value += size) list.push(value);
  return [...list, max];
};

/**
 * Zoekt een richting waarin het deel verder kan schuiven dan de speling toelaat.
 * Leeg betekent: in alle 26 richtingen botst het, dus het zit vast.
 */
export function escape(still: Solid, posed: Solid, clearance: number): string {
  const play = clearance * 2 + 0.3;
  for (const x of [-1, 0, 1]) {
    for (const y of [-1, 0, 1]) {
      for (const z of [-1, 0, 1]) {
        const length = Math.hypot(x, y, z);
        if (length === 0) continue;
        const by = [x, y, z].map((v) => (v / length) * play) as Vec3;
        if (keep(still.intersect(keep(posed.translate(by)))).volume() <= 0) return `${x} ${y} ${z}`;
      }
    }
  }
  return "";
}

/** Elke rand hoort precies één keer heen en één keer terug te lopen, ook na samenvoegen op plek. */
function openEdges({ positions, indices }: Part): number {
  const ids = new Map<string, number>();
  const id = (i: number) => {
    const key = `${positions[i * 3]},${positions[i * 3 + 1]},${positions[i * 3 + 2]}`;
    if (!ids.has(key)) ids.set(key, ids.size);
    return ids.get(key)!;
  };
  const edges = new Map<string, number>();
  for (let i = 0; i < indices.length; i += 3) {
    const corner = [id(indices[i]!), id(indices[i + 1]!), id(indices[i + 2]!)];
    for (let j = 0; j < 3; j++) {
      const from = corner[j]!;
      const to = corner[(j + 1) % 3]!;
      const key = from < to ? `${from}-${to}` : `${to}-${from}`;
      edges.set(key, (edges.get(key) ?? 0) + (from < to ? 1 : 1001));
    }
  }
  return [...edges.values()].filter((count) => count !== 1002).length;
}

/** Steilste overhang in graden, gemeten vanaf rechtop. Vlakken op het bed tellen niet mee. */
function overhang({ positions, indices }: Part): number {
  let worst = 0;
  for (let i = 0; i < indices.length; i += 3) {
    const [a, b, c] = [0, 1, 2].map((j) => {
      const at = indices[i + j]! * 3;
      return [positions[at]!, positions[at + 1]!, positions[at + 2]!] as Vec3;
    }) as [Vec3, Vec3, Vec3];
    const u = b.map((v, k) => v - a[k]!) as Vec3;
    const v = c.map((w, k) => w - a[k]!) as Vec3;
    const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    const area = Math.hypot(...n) / 2;
    if (area < 1e-4 || Math.max(a[2], b[2], c[2]) < 0.01) continue;
    worst = Math.max(worst, (Math.asin(-n[2]! / (2 * area)) * 180) / Math.PI);
  }
  return worst;
}

// Hieronder de vaste keuring voor elk bewegend onderdeel. Een nieuw soort gewricht krijgt dezelfde.
// Elke keuring heeft per gewricht een eigen testbestand, zodat ze tegelijk draaien.

export function checkPrintable(generator: MovingGenerator): void {
  test.each(extremes(generator))("is printbaar: %o", (values) => {
    const { parts, still, moving, motions } = load(generator, values);
    for (const part of parts) {
      expect(openEdges(part)).toBe(0);
      expect(overhang(part)).toBeLessThan(46);
    }
    for (const solid of [still, moving]) {
      expect(solid.volume()).toBeGreaterThan(0);
      expect(solid.boundingBox().min[2]).toBeCloseTo(0, 4);
      // Eén geheel, geen losse brokjes.
      const pieces = solid.decompose().map(keep);
      expect(pieces).toHaveLength(1);
    }
    const names = parts.map((part) => part.name);
    for (const motion of motions) {
      expect(Math.hypot(...motion.axis)).toBeCloseTo(1);
      for (const name of motion.parts) expect(names).toContain(name);
    }
  });

  test("weigert waarden buiten de schuif", () => {
    for (const { key, min, max } of generator.settings) {
      expect(() => generator.build({ [key]: min - 1 })).toThrow();
      expect(() => generator.build({ [key]: max + 1 })).toThrow();
    }
    expect(() => generator.build({ size: Number.NaN })).toThrow();
  });
}

export function checkClearance(generator: MovingGenerator): void {
  const extremeList = extremes(generator);
  test.each(extremeList)("houdt ruimte tijdens het bewegen: %o", (values) => {
    const size = everyDegree || values === extremeList[0] ? 1 : 5;
    const { still, moving, motions } = load(generator, values);
    for (const motion of motions) {
      for (const degrees of steps(motion.min, motion.max, size)) {
        const gap = still.minGap(transform(motion, degrees)(moving), values.clearance!);
        expect(gap, `${motion.label} ${degrees}°`).toBeGreaterThan(values.clearance! - ROUNDING);
      }
    }
  }, 120_000);

  test("de ruimte blijft gelijk als het gewricht groter wordt", () => {
    const { min, max } = generator.settings.find(({ key }) => key === "size")!;
    for (const size of [min, max]) {
      const { still, moving } = load(generator, { ...defaultValues(generator), size });
      expect(Math.abs(still.minGap(moving, 2) - 0.35)).toBeLessThan(0.03);
    }
  });
}

export function checkGrip(generator: MovingGenerator): void {
  test.each(extremes(generator))("valt niet uit elkaar: %o", (values) => {
    const { still, moving, motions } = load(generator, values);
    for (const motion of motions) {
      for (const degrees of [motion.min, motion.min / 2, 0, motion.max / 2, motion.max]) {
        expect(escape(still, transform(motion, degrees)(moving), values.clearance!), `${motion.label} ${degrees}°`).toBe("");
      }
    }
  }, 120_000);
}
