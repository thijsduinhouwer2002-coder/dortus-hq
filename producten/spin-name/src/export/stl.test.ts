import { expect, test } from "vitest";
import { modelToStl } from "./stl";

const positions = new Float32Array([0, 0, 0, 10, 0, 0, 0, 10, 0, 0, 0, 10]);
const indices = new Uint32Array([0, 2, 1, 0, 1, 3, 1, 2, 3, 2, 0, 3]);
const part = (name: string) => ({ name, color: "#ffffff", positions, indices });

test("alle onderdelen staan in één binaire STL, met normalen naar buiten", async () => {
  const data = await modelToStl({ parts: [part("A"), part("B")] }).arrayBuffer();
  const view = new DataView(data);
  expect(view.getUint32(80, true)).toBe(8);
  expect(data.byteLength).toBe(84 + 8 * 50);
  // De eerste driehoek is de bodem en wijst dus naar beneden.
  expect(view.getFloat32(84 + 8, true)).toBe(-1);
});

test("een leeg model geeft geen bestand", () => {
  expect(() => modelToStl({ parts: [] })).toThrow();
});
