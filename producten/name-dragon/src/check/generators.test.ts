import { describe, expect, test } from "vitest";
import { defaultValues, type Generator, type Values } from "../model";
import { createDragon } from "../shape";
import { checkModel, type Motion } from "./index";

/** Een model met bewegende delen geeft ook op welke bewegingen vrij moeten zijn. */
type Moving = Generator & { motions?(values: Values): Motion[] };

const generators: Generator[] = [createDragon("Emma")];

const STOPS = 9;

/** Elke schuif in gelijke stappen van laag naar hoog, plus combinaties van uiterste standen. */
function combinations(generator: Generator): Values[] {
  const start = defaultValues(generator);
  const list = [start];
  for (const { key, min, max, step } of generator.settings) {
    const steps = Math.floor((max - min) / step + 1e-9);
    const stops = new Set(Array.from({ length: STOPS }, (_, i) => Math.round((i / (STOPS - 1)) * steps)));
    for (const stop of stops) list.push({ ...start, [key]: Number((min + stop * step).toFixed(6)) });
  }
  const corners = 2 ** generator.settings.length;
  // Bij veel schuiven gelijk verdeeld kiezen. 37 is oneven, dus alle schuiven wisselen af.
  for (let i = 0; i < Math.min(corners, 32); i++) {
    const pick = corners <= 32 ? i : i === 1 ? corners - 1 : (i * 37) % corners;
    list.push(Object.fromEntries(generator.settings.map((s, k) => [s.key, (pick >> k) & 1 ? s.max : s.min])));
  }
  return list;
}

describe.each(generators.map((g) => [g.id, g] as const))("%s", (_id, generator: Moving) => {
  test("geeft over elke schuif een goed printbestand", { timeout: 120_000 }, () => {
    const wrong: string[] = [];
    for (const values of combinations(generator)) {
      const { issues } = checkModel(generator.build(values), { motions: generator.motions?.(values) });
      for (const issue of issues) {
        if (issue.severity === "error") wrong.push(`${JSON.stringify(values)}: ${issue.message}`);
      }
    }
    expect(wrong).toEqual([]);
  });
});
