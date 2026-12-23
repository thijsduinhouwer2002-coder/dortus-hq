import { Vector3 } from "three";
import { expect, test } from "vitest";
import type { Link } from "../dragon";
import { poseLinks, waveAngles } from "./pose";

const links: Link[] = Array.from({ length: 20 }, (_, i) => ({
  parts: [i],
  pivot: [i * 14, 0, 5],
  axis: [0, 0, 1],
  maxAngle: i === 0 ? 0 : 0.42,
}));
const moments = Array.from({ length: 60 }, (_, i) => i / 10);

test("geen schakel draait verder dan zijn eigen grens", () => {
  for (const t of moments) {
    waveAngles(links, t, 1).forEach((angle, i) => expect(Math.abs(angle)).toBeLessThanOrEqual(links[i]!.maxAngle));
  }
});

test("buren blijven tijdens het kronkelen op hun draaipunt aan elkaar", () => {
  for (const t of moments) {
    const pose = poseLinks(links, waveAngles(links, t, 1));
    for (let i = 1; i < links.length; i++) {
      const before = new Vector3(...links[i]!.pivot).applyMatrix4(pose[i - 1]!);
      const after = new Vector3(...links[i]!.pivot).applyMatrix4(pose[i]!);
      expect(before.distanceTo(after)).toBeLessThan(1e-6);
    }
  }
});

test("zonder kracht staat de draak precies in de printstand", () => {
  const pose = poseLinks(links, waveAngles(links, 3, 0));
  for (const matrix of pose) {
    const point = new Vector3(30, 4, 8);
    expect(point.clone().applyMatrix4(matrix).distanceTo(point)).toBeLessThan(1e-9);
  }
});

test("bochten blijven uit elkaar: schakels die geen buren zijn komen niet bij elkaar", () => {
  for (const t of moments) {
    const spots = poseLinks(links, waveAngles(links, t, 1)).map((m, i) =>
      new Vector3(...links[i]!.pivot).applyMatrix4(m),
    );
    for (let a = 0; a < spots.length; a++) {
      for (let b = a + 2; b < spots.length; b++) expect(spots[a]!.distanceTo(spots[b]!)).toBeGreaterThan(24);
    }
  }
});
