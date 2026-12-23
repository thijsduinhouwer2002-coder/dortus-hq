import { expect, test } from "vitest";
import type { Figure, Surface } from "../model";
import { replaced } from "./regions";

const bones = ["hips", "chest", "leftUpperLeg", "leftFoot"].map((human, i) => ({ name: human, human, parent: i - 1, rest: new Float32Array(16) }));
const piece = (name: string, ...on: number[]): Surface => ({
  name, kind: "clothes", material: 0, positions: new Float32Array(on.length * 3), normals: new Float32Array(on.length * 3), uvs: new Float32Array(),
  indices: new Uint32Array(), joints: Uint16Array.from(on.flatMap((j) => [j, 0, 0, 0])), weights: Float32Array.from(on.flatMap(() => [1, 0, 0, 0])),
});
const figure = (...surfaces: Surface[]): Figure => ({ name: "", format: "glb", bones, materials: [], surfaces });

test("alleen wat op dezelfde plek zit, gaat uit", () => {
  const avatar = figure(piece("shirt", 1, 1, 1), piece("pants", 0, 2, 2), piece("shoes", 3, 3));
  expect([...replaced(avatar, figure(piece("jacket", 1, 1, 1, 1, 1, 1, 0)))]).toEqual([0]);
  expect([...replaced(avatar, figure(piece("dress", 1, 1, 2, 2)))]).toEqual([0, 1]);
  expect([...replaced(avatar, figure(piece("boots", 3, 3, 2)))]).toEqual([1, 2]);
});
