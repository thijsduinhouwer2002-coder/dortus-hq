import { expect, test, vi } from "vitest";
import { files as alone } from "../flavor/toys";
import { makeBatch, runTask, type BatchOptions } from "./make";
import { readNames } from "./names";

vi.mock("#flavor", () => import("../flavor/toys"));

const options: BatchOptions = { shape: "rose", size: "medium", fit: "normal", grip: "smooth", hand: "volwassen" };
const same = (a: Uint8Array, b: Uint8Array) => a.length === b.length && a.every((byte, i) => byte === b[i]);

test("the toys list makes a vase for each name, and the stem and rose once", async () => {
  const results = new Map(["Emma", "Zoë"].map((name) => [name, runTask({ name, options })]));
  const { made, skipped } = await makeBatch(["Emma", "Zoë"], options, undefined, ({ name }) => results.get(name)!);
  expect([made, skipped]).toEqual([2, []]);
  const [emma, zoe] = [...results.values()].map((result) => ("files" in result ? result.files : []));
  expect(emma!.map(({ name, shared }) => [name, shared])).toEqual([["stem.stl", true], ["vase-emma.stl", false], ["rose.stl", true]]);
  // Eén keer in de zip mag alleen als het echt voor elke naam hetzelfde is.
  for (const i of [0, 2]) expect(same(emma![i]!.bytes, zoe![i]!.bytes)).toBe(true);
  expect(same(emma![1]!.bytes, zoe![1]!.bytes)).toBe(false);
  expect(same(zoe![1]!.bytes, alone({ ...options, text: "Zoë" }).files[1]!.bytes)).toBe(true);
}, 180_000);

test("the reasons fit a toy", () => {
  expect(runTask({ name: "W".repeat(40), options })).toEqual({ reason: "Too long for this toy" });
  expect(readNames("Liam 😀")[0]!.problem).toBe("😀 can't go on the vase");
}, 60_000);
