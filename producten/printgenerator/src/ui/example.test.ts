import { expect, test } from "vitest";
import { defaultValues, type Part, type Values } from "../model";
import { twistPot } from "./example";

function openEdges(part: Part): number {
  const seen = new Map<string, number>();
  for (let t = 0; t < part.indices.length; t += 3) {
    for (let k = 0; k < 3; k++) {
      const a = part.indices[t + k]!;
      const b = part.indices[t + ((k + 1) % 3)]!;
      seen.set(`${a}>${b}`, (seen.get(`${a}>${b}`) ?? 0) + 1);
    }
  }
  let open = 0;
  for (const [edge, count] of seen) {
    const [a, b] = edge.split(">");
    if (count !== 1 || seen.get(`${b}>${a}`) !== 1) open++;
  }
  return open;
}

function volume({ positions: p, indices }: Part): number {
  let sum = 0;
  for (let t = 0; t < indices.length; t += 3) {
    const [a, b, c] = [indices[t]! * 3, indices[t + 1]! * 3, indices[t + 2]! * 3];
    sum +=
      p[a]! * (p[b + 1]! * p[c + 2]! - p[b + 2]! * p[c + 1]!) -
      p[a + 1]! * (p[b]! * p[c + 2]! - p[b + 2]! * p[c]!) +
      p[a + 2]! * (p[b]! * p[c + 1]! - p[b + 1]! * p[c]!);
  }
  return sum / 6;
}

const extremes = (pick: "min" | "max"): Values =>
  Object.fromEntries(twistPot.settings.map((s) => [s.key, s[pick]]));

test.each([
  ["standaard", defaultValues(twistPot)],
  ["alles klein", extremes("min")],
  ["alles groot", extremes("max")],
])("voorbeeldmodel is dicht en wijst naar buiten: %s", (_name, values) => {
  for (const part of twistPot.build(values).parts) {
    expect(openEdges(part), part.name).toBe(0);
    expect(volume(part), part.name).toBeGreaterThan(0);
  }
});
