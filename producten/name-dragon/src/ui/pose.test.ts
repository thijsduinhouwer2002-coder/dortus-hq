import { Vector3 } from "three";
import { expect, test } from "vitest";
import { createDragon, poseDragon } from "../shape";
import { defaultValues } from "../model";
import { anglesAt, poseFrom, readingHeading, settle, straightHeading, waveAngles, type Pose } from "./pose";

const generator = createDragon("EMMA");
const dragon = generator.build(defaultValues({ ...generator }));
const { joints } = dragon;
const moments = Array.from({ length: 60 }, (_, i) => i / 10);
const straight = poseFrom(poseDragon(dragon, joints.map(() => 0)));
const heading = straightHeading(dragon, straight);

function poseAt(seconds: number, strength: number): Pose {
  const angles = anglesAt(joints, seconds, strength);
  const pose = poseFrom(poseDragon(dragon, angles));
  const place = settle(dragon, pose, angles, heading, strength);
  for (const matrix of Object.values(pose)) matrix.premultiply(place);
  return pose;
}

const spots = (pose: Pose) => joints.map((j) => new Vector3(...j.origin).applyMatrix4(pose[j.part]!));

test("geen gewricht draait verder dan zijn eigen grens", () => {
  for (const t of moments) {
    waveAngles(joints, t).forEach((angle, i) => {
      expect(angle).toBeGreaterThanOrEqual(joints[i]!.from);
      expect(angle).toBeLessThanOrEqual(joints[i]!.to);
    });
  }
});

test("op stand 0 staat de draak precies in de printstand", () => {
  for (const matrix of Object.values(poseAt(3, 0))) {
    const point = new Vector3(30, 4, 8);
    expect(point.clone().applyMatrix4(matrix).distanceTo(point)).toBeLessThan(1e-6);
  }
});

test("tijdens het kronkelen ligt de kop links en de staart rechts, zonder te tollen", () => {
  for (const t of moments) {
    const line = spots(poseAt(t, 1));
    const along = line.at(-1)!.clone().sub(line[0]!);
    expect(along.x).toBeGreaterThan(0);
    expect(Math.abs(along.y)).toBeLessThan(along.x * 0.35);
  }
});

test("de draak blijft op dezelfde plek", () => {
  const middle = (points: Vector3[]) => points.reduce((sum, p) => sum.add(p), new Vector3()).divideScalar(points.length);
  const home = middle(spots(poseAt(0, 0)));
  for (const t of moments) expect(middle(spots(poseAt(t, 1))).distanceTo(home)).toBeLessThan(1e-6);
});

test("de leesrichting volgt de letters in de printstand", () => {
  const first = joints.find((j) => j.part === "Letter 1")!.origin;
  const last = joints.find((j) => j.part === "Letter 4")!.origin;
  const along = Math.atan2(last[1] - first[1], last[0] - first[0]);
  expect(Math.cos(readingHeading(dragon) - along)).toBeGreaterThan(0.95);
});
