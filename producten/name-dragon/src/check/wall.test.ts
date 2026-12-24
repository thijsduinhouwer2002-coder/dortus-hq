import { expect, test } from "vitest";
import type { Part } from "../model";
import { thinnestWall } from "./wall";

/** Een blok waarvan de bovenkant kan aflopen: links `left` hoog, rechts `right`. */
function block(left: number, right: number): Part {
  const positions: number[] = [], indices: number[] = [];
  for (const x of [0, 20]) for (const y of [0, 10]) for (const z of [0, x === 0 ? left : right]) positions.push(x, y, z);
  for (const [a, b, c, d] of [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]) indices.push(a!, b!, c!, a!, c!, d!);
  return { name: "Block", color: "#808080", positions: new Float32Array(positions), indices: new Uint32Array(indices) };
}

test("meet de dikte van een plaat", () => {
  expect(thinnestWall(block(1.3, 1.3))!.thickness).toBeCloseTo(1.3, 3);
  expect(thinnestWall(block(0.5, 0.5))!.thickness).toBeCloseTo(0.5, 3);
});

test("vindt de dunne kant van een plaat die schuin afloopt", () => {
  const { thickness, at } = thinnestWall(block(3, 0.6))!;
  expect(thickness).toBeLessThan(0.7);
  expect(at[0]).toBeGreaterThan(18);
});

test("een open vorm wordt geweigerd", () => {
  const open = block(1, 1);
  open.indices = open.indices.slice(3);
  expect(() => thinnestWall(open)).toThrow("not closed");
});
