import { build, NameTooLong, type Options } from "../../kern/toys";
import { Failed, fileName, viewOf, type Made, type View } from "../result";
import { about } from "./words";

/** De toverstaf draait terwijl hij uitschiet. En de naam staat hier altijd op iets ronds. */
const TOY = { steps: 40, round: true };

/** Past de tekst niet, dan zie je hem zonder tekst, en niet met de vorige naam er nog op. */
export function preview(options: Options): View {
  try {
    return viewOf(build(options), { ...TOY });
  } catch (error) {
    if (!(error instanceof NameTooLong)) throw error;
    return viewOf(build({ ...options, text: "", second: "" }), { ...TOY, nameless: true });
  }
}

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
    view: viewOf(toy, { ...TOY }),
  };
}
