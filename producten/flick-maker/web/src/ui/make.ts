import { early, files, preview } from "#flavor";
import { checkModel } from "../check";
import { Failed, type Failure, type Made, type View } from "../flavor/result";
import { GAP, NameTooLong } from "../kern/core";
import { fitTest } from "../kern/fit-test";
import type { Options } from "../kern/types";

/** Al het rekenwerk voor het scherm. Draait in een Worker. */

export const makeView = (options: Options): { view: View } | { failure: Failure } => attempt(() => ({ view: preview(options) }));

/** Een eerste stuk van het beeld, als dat er veel eerder is. Lukt het niet, dan zegt `makeView` wel waarom. */
export function makeEarly(options: Options): View | undefined {
  try {
    return early(options);
  } catch {
    return undefined;
  }
}

/** De printbestanden. Komt een deel niet door de keuring, dan is er geen bestand. */
export const makeFiles = (options: Options): { made: Made } | { failure: Failure } => attempt(() => ({ made: files(options) }));

/** De drie buisjes die je eerst print. */
export const makeTest = (): { made: Made } | { failure: Failure } => attempt(() => {
  const test = fitTest();
  const report = checkModel(test.print, { minClearance: GAP.tight - 0.002 });
  if (!report.ok) throw new Failed("check", report.issues);
  return { made: { files: [{ name: "print-this-first.stl", bytes: test.file(), shared: true }] } };
});

function attempt<T>(work: () => T): T | { failure: Failure } {
  try {
    return work();
  } catch (error) {
    if (error instanceof NameTooLong) return { failure: "name" };
    console.warn(error instanceof Failed ? error.details : error);
    return { failure: error instanceof Failed ? error.failure : "shape" };
  }
}
