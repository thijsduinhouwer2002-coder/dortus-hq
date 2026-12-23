import { expect, test } from "vitest";
import { shade } from "./normals";

test("haakse hoeken blijven scherp en richtingen hebben lengte 1", () => {
  // Twee vlakken die haaks op elkaar staan en een rand delen.
  const part = {
    name: "hoek", color: "#000000",
    positions: new Float32Array([0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1]),
    indices: new Uint32Array([0, 1, 2, 0, 2, 3]),
  };
  const { normals, positions } = shade(part, Math.PI / 6);
  expect([...normals.slice(0, 9)]).toEqual([0, 0, 1, 0, 0, 1, 0, 0, 1]);
  expect([...normals.slice(9)]).toEqual([1, 0, 0, 1, 0, 0, 1, 0, 0]);
  expect(positions.length).toBe(18);
});
