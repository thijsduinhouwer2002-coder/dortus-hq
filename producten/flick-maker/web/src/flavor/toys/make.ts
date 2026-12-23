import { build, type Options } from "../../kern/toys";
import { Failed, fileName, viewOf, type Made, type View } from "../result";
import { about } from "./words";

/** De toverstaf draait terwijl hij uitschiet. */
const STEPS = 40;

export const preview = (options: Options): View => viewOf(build(options), { steps: STEPS });

/** Hier is niets eerder klaar dan de rest. */
export const early = (_options: Options): View | undefined => undefined;

export function files(options: Options): Made {
  const toy = build(options, true);
  const faults = toy.faults();
  if (faults.length) throw new Failed("check", faults);
  return {
    files: toy.files().map(({ what, bytes }) => {
      const shared = what !== about[options.shape]!.nameOn;
      return { name: `${fileName(what, shared ? "" : options.text)}.stl`, bytes, shared };
    }),
    view: viewOf(toy, { steps: STEPS }),
  };
}
