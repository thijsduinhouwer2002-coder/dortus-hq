import { describe, expect, test } from "vitest";
import { checkModel } from "../check";
import { createDragon, poseDragon } from "./index";
import { EXTREMES, label, swing } from "./testing";

const MIN_CLEARANCE = 0.25;

describe.concurrent.each(EXTREMES.map((values) => [label(values), values] as const))("%s", (_label, values) => {
  const dragon = createDragon("Wim Åse").build(values);

  test("ligt los en dicht klaar om te printen, plat op het bed", { timeout: 60_000 }, () => {
    const report = checkModel(dragon, { minClearance: values.clearance! - 0.01 });
    expect(report.issues).toEqual([]);
    for (const part of dragon.parts) {
      let low = Infinity;
      for (let i = 2; i < part.positions.length; i += 3) low = Math.min(low, part.positions[i]!);
      expect(Math.abs(low), part.name).toBeLessThan(0.001);
    }
  });

  test("elke schakel draait per graad vrij langs zijn buren", { timeout: 60_000 }, () => {
    for (let i = 1; i < dragon.parts.length; i++) {
      const parts = dragon.parts.slice(i - 1, i + 1);
      const motions = [swing(dragon, "Bend", parts.map((p) => p.name), 1, () => 1)];
      expect(checkModel({ parts }, { minClearance: MIN_CLEARANCE, motions }).issues).toEqual([]);
    }
  });

  test("ook schakels verderop raken elkaar niet als alles tegelijk buigt", { timeout: 60_000 }, () => {
    for (let i = 0; i + 5 <= dragon.parts.length; i += 2) {
      const parts = dragon.parts.slice(i, i + 5), names = parts.map((p) => p.name);
      const attached = names.slice(1).map((name, k): [string, string] => [names[k]!, name]);
      const motions = [
        swing(dragon, "Curl", names, 5, () => 1),
        swing(dragon, "Zigzag", names, 5, (joint) => (joint % 2 ? 1 : -1)),
        swing(dragon, "Snake", names, 5, (joint) => (joint % 4 < 2 ? 1 : -1)),
      ];
      expect(checkModel({ parts }, { minClearance: MIN_CLEARANCE, motions, attached }).issues).toEqual([]);
    }
  });
});

test("de controle ziet het als een schakel te ver draait", () => {
  const dragon = createDragon("Emma").build(EXTREMES[0]!);
  const parts = dragon.parts.slice(4, 6), joint = dragon.joints[4]!;
  joint.to = 40;
  const angles = dragon.joints.map((_, i) => (i === 4 ? 40 : 0));
  const pose = poseDragon(dragon, angles);
  const motions = [{ name: "Too far", poses: [{ label: "40°", parts: Object.fromEntries(parts.map((p) => [p.name, pose[p.name]!])) }] }];
  expect(checkModel({ parts }, { motions }).ok).toBe(false);
});

test("rechtgelegd ligt elke schakel precies achter de vorige", () => {
  const dragon = createDragon("Emma").build(EXTREMES[0]!);
  const pose = poseDragon(dragon, dragon.joints.map(() => 0));
  const spots = dragon.joints.map(({ part, origin }) => {
    const m = pose[part]!;
    return [0, 4].map((r) => m[r]! * origin[0] + m[r + 1]! * origin[1] + m[r + 3]!) as [number, number];
  });
  const [ax, ay] = spots[0]!, [bx, by] = spots.at(-1)!;
  const total = Math.hypot(bx - ax, by - ay);
  for (const [x, y] of spots) {
    expect(Math.abs((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / total).toBeLessThan(0.001);
  }
});
