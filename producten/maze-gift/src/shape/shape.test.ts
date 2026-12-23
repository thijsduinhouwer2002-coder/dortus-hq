import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { defaultValues, type Generator, type Part, type Values } from "../model";
import { assembly, BOX, COVER, mazeGift, ready } from "./index";
import { place, reach } from "./probe";

const empty = { name: "", message: "" };
const start = defaultValues(mazeGift(empty));

beforeAll(() => ready);

function problems(generator: Generator, values: Values): string[] {
  const model = generator.build(values);
  const lowest = model.parts.map(({ positions }) => positions.reduce((low, z, i) => (i % 3 === 2 ? Math.min(low, z) : low), Infinity));
  const wrong = checkModel(model).issues.map((issue) => issue.message);
  lowest.forEach((z, i) => {
    if (Math.abs(z) > 1e-4) wrong.push(`${model.parts[i]!.name} floats at ${z}`);
  });
  return wrong.map((message) => `${JSON.stringify(values)}: ${message}`);
}

test.each(mazeGift(empty).settings.map((s) => [s.key, s] as const))(
  "elke stand van %s geeft twee dichte, losse delen",
  { timeout: 120_000 },
  (key, { min, max, step }) => {
    const generator = mazeGift({ name: "Emma", message: "Open me ♥" });
    const steps = Math.round((max - min) / step);
    const wrong: string[] = [];
    for (const i of new Set(Array.from({ length: 9 }, (_, k) => Math.round((k / 8) * steps)))) {
      wrong.push(...problems(generator, { ...start, [key]: Number((min + i * step).toFixed(6)) }));
    }
    expect(wrong).toEqual([]);
  },
);

test("ook alle uiterste standen samen kloppen", { timeout: 120_000 }, () => {
  const generator = mazeGift({ name: "Zoë", message: "Hi" });
  const wrong: string[] = [];
  for (let i = 0; i < 32; i++) {
    const values = Object.fromEntries(generator.settings.map((s, k) => [s.key, (i >> k) & 1 ? s.max : s.min]));
    wrong.push(...problems(generator, values));
  }
  expect(wrong).toEqual([]);
});

/** De steilste naar beneden gerichte kant, als hoek met de verticaal in graden. Het bed telt niet mee. */
function worstOverhang({ positions: p, indices }: Part): number {
  let worst = 0;
  for (let t = 0; t < indices.length; t += 3) {
    const [a, b, c] = [indices[t]! * 3, indices[t + 1]! * 3, indices[t + 2]! * 3] as [number, number, number];
    if (p[a + 2]! < 0.01 && p[b + 2]! < 0.01 && p[c + 2]! < 0.01) continue;
    const ux = p[b]! - p[a]!, uy = p[b + 1]! - p[a + 1]!, uz = p[b + 2]! - p[a + 2]!;
    const vx = p[c]! - p[a]!, vy = p[c + 1]! - p[a + 1]!, vz = p[c + 2]! - p[a + 2]!;
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const area = Math.hypot(nx, ny, nz);
    // Kruimels kleiner dan een honderdste mm² merkt een printer niet.
    if (area > 0.02) worst = Math.max(worst, (Math.asin(Math.max(0, -nz / area)) * 180) / Math.PI);
  }
  return worst;
}

test("ook met een naam hangt niets verder over dan 60 graden, dus er is geen steun nodig", () => {
  const named = { name: "Emma & Zoë", message: "" };
  for (const values of [start, { ...start, size: 60, gap: 0.6 }, { ...start, size: 30, gap: 0.3 }]) {
    for (const part of mazeGift(named).build(values).parts) expect(worstOverhang(part), part.name).toBeLessThan(60);
  }
});

test("de wanden zijn overal minstens 1,3 mm dik", () => {
  for (const values of [start, { ...start, size: 60, gap: 0.6 }, { ...start, size: 30, gap: 0.3 }]) {
    const model = mazeGift(empty).build(values);
    const { closed } = assembly(empty, values);
    for (const name of [BOX, COVER]) {
      const part = place(model.parts.find((p) => p.name === name)!, closed[name]!);
      const { near, far } = reach(part, 500, Array.from({ length: 150 }, (_, i) => 12.013 + i * 0.45));
      const thinnest = far.reduce((low, r, i) => Math.min(low, r - near[i]!), Infinity);
      expect(thinnest, name).toBeGreaterThan(1.3);
    }
  }
});

test("een getal buiten de schuif geeft geen kapot model", () => {
  expect(mazeGift(empty).build({ ...start, size: 5, height: 1e6 })).toEqual(mazeGift(empty).build({ ...start, size: 30, height: 120 }));
  expect(() => mazeGift(empty).build({ ...start, size: NaN })).toThrow("needs a number");
});
