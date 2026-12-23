import { beforeAll, expect, test } from "vitest";
import { checkModel, type Motion } from "../check";
import type { Part } from "../model";
import { ready } from "../shape";
import { place, reach } from "../shape/probe";
import { FIT_GAPS } from "./gaps";
import { fitTest, POSTS, RING, ringOnPost } from "./index";

beforeAll(() => ready);

test("het passtuk bestaat uit twee dichte, losse delen die plat op het bed liggen", () => {
  const model = fitTest();
  expect(model.parts.map((part) => part.name)).toEqual([POSTS, RING]);
  expect(checkModel(model).issues).toEqual([]);
  for (const { positions } of model.parts) {
    expect(Math.min(...positions.filter((_, i) => i % 3 === 2))).toBeCloseTo(0, 4);
  }
});

test("het passtuk is klein genoeg voor een bed van 180 mm", () => {
  const all = fitTest().parts.map(({ positions }) => positions);
  for (const axis of [0, 1]) {
    const values = all.flatMap((positions) => [...positions.filter((_, i) => i % 3 === axis)]);
    expect(Math.max(...values) - Math.min(...values)).toBeLessThan(170);
  }
});

test.each(FIT_GAPS.map((gap, index) => [gap, index]))(
  "paaltje %f: de ring zakt erop, draait helemaal rond en houdt overal die speling",
  { timeout: 60_000 },
  (gap, index) => {
    const poses: Motion["poses"] = [];
    for (let lift = 14; lift > 0; lift -= 0.5) poses.push({ label: `${lift} mm`, parts: { [RING]: ringOnPost(index, 0, lift) } });
    for (let degrees = 0; degrees <= 360; degrees += 3) {
      poses.push({ label: `${degrees}°`, parts: { [RING]: ringOnPost(index, (degrees * Math.PI) / 180, 0) } });
    }
    const { issues } = checkModel(fitTest(), { motions: [{ name: "Turning", poses }], minClearance: gap - 0.03 });
    expect(issues.filter((issue) => issue.motion).map((issue) => issue.message)).toEqual([]);
    // Meer ruimte dan er op het paaltje staat mag ook niet, anders kiest iemand de verkeerde speling.
    const loose = checkModel(fitTest(), {
      motions: [{ name: "Resting", poses: poses.slice(-120) }], minClearance: gap + 0.03,
    });
    expect(loose.issues.find((issue) => issue.motion)?.motion?.failed).toBe(120);
  },
);

test("de ring kan van geen enkel paaltje af, behalve bij de opening", () => {
  const model = fitTest();
  const [posts, ring] = [model.parts[0]!, model.parts[1]!];
  const [cx, cy] = center(ring);
  let pinReach = Infinity;
  for (let i = 0; i < ring.positions.length; i += 3) {
    pinReach = Math.min(pinReach, Math.hypot(ring.positions[i]! - cx, ring.positions[i + 1]! - cy));
  }
  expect(pinReach).toBeGreaterThan(5);
  FIT_GAPS.forEach((gap, index) => {
    const m = ringOnPost(index, 0, 0);
    const [x, y] = [m[3]! + cx, m[7]! + cy];
    const post = place(posts, [1, 0, 0, -x, 0, 1, 0, -y, 0, 0, 1, 0]);
    // Een halve millimeter onder de bovenkant. Verder dan 13 mm van de as staan de andere paaltjes.
    const top = Math.max(...post.positions.filter((_, i) => i % 3 === 2)) - 0.5;
    const near = withinRadius(post, 13);
    const { far } = reach(near, 720, [top - 0.1, top]);
    const open = far.slice(0, 720).filter((r) => r < pinReach + gap);
    // De opening is ongeveer 5 mm breed op een omtrek van ruim 70 mm.
    expect(open.length).toBeGreaterThan(5);
    expect(open.length).toBeLessThan(60);
  });
});

/** Midden van de ring op het bed. De punt aan de voorkant telt niet mee, dus kijk naar links, rechts en achter. */
function center({ positions }: { positions: Float32Array }): [number, number] {
  const xs = positions.filter((_, i) => i % 3 === 0), ys = positions.filter((_, i) => i % 3 === 1);
  const left = Math.min(...xs), right = Math.max(...xs);
  return [(left + right) / 2, Math.max(...ys) - (right - left) / 2];
}

function withinRadius(part: Part, radius: number): Part {
  const { positions: p } = part;
  const close = (i: number) => Math.hypot(p[i * 3]!, p[i * 3 + 1]!) < radius;
  const indices = part.indices.filter((_, i) => [0, 1, 2].every((k) => close(part.indices[i - (i % 3) + k]!)));
  return { ...part, indices };
}
