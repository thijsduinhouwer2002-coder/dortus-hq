import { build, type Options } from "../../kern/toys";
import { Failed, fileName, viewOf, type Made, type View } from "../result";

export const preview = (options: Options): View => viewOf(build(options));

export function files(options: Options): Made {
  const toy = build(options, true);
  const faults = toy.faults();
  if (faults.length) throw new Failed("check", faults);
  return {
    // Alleen op de vaas staat de naam.
    files: toy.files().map(({ what, bytes }) => {
      const shared = what !== "vase";
      return { name: `${fileName(what, shared ? "" : options.text)}.stl`, bytes, shared };
    }),
    view: viewOf(toy),
  };
}
