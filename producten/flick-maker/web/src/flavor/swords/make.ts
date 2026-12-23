import { checkModel } from "../../check";
import { build, withGrip, type Flick, type MadeGrip, type Options } from "../../kern";
import { makeGrip } from "../../kern/grip";
import { Failed, fileName, viewOf, type Made, type MadeFile, type View } from "../result";

/** Zo ver ligt de greep in het bestand naast de kling, in mm. Open je ze samen, dan liggen ze niet door elkaar. */
const ASIDE = 128;

export function preview(options: Options): View {
  const flick = build(options);
  const { made, nameless } = gripFor(flick, false);
  return viewOf(made ? withGrip(flick, made) : flick, { nameless });
}

/** Alleen de kling, die is er meteen. Zonder losse greep is dat al alles, dan hoeft het niet apart. */
export function early(options: Options): View | undefined {
  const flick = build(options);
  return flick.grip ? viewOf(flick) : undefined;
}

export function files(options: Options): Made {
  const flick = build(options);
  const report = checkModel(flick.print, { minClearance: flick.clearance - 0.002 });
  if (!report.ok) throw new Failed("check", report.issues);
  const { made: grip, nameless } = gripFor(flick, true);
  const file = (name: string, bytes: MadeFile["bytes"], shared: boolean) => ({ name: `${name}.stl`, bytes, shared });
  if (!grip) return { files: [file(fileName("flick", options.shape, options.text), flick.file(), false)] };
  if (grip.faults.length) {
    // Ligt het aan de naam, dan helpt het om dat te zeggen.
    const named = flick.grip!.name !== "" && !nameless;
    throw new Failed(named && !makeGrip({ ...flick.grip!, name: "" }, true).faults.length ? "misfit" : "check", grip.faults);
  }
  return {
    files: [
      file(fileName("blade", options.shape), flick.file(), true),
      file(fileName("handle", options.grip, options.text), aside(grip.file), false),
    ],
    view: viewOf(withGrip(flick, grip), { nameless }),
  };
}

function gripFor(flick: Flick, fine: boolean): { made?: MadeGrip; nameless: boolean } {
  if (!flick.grip) return { nameless: false };
  try {
    return { made: makeGrip(flick.grip, fine), nameless: false };
  } catch (error) {
    if (flick.grip.name && error instanceof Error && error.message.startsWith("De naam")) {
      return { ...gripFor({ ...flick, grip: { ...flick.grip, name: "" } }, fine), nameless: true };
    }
    throw new Failed("grip", error);
  }
}

/** Schuift een STL opzij. */
function aside(stl: MadeFile["bytes"]): MadeFile["bytes"] {
  const moved = stl.slice(), view = new DataView(moved.buffer);
  for (let at = 84; at < moved.length; at += 50) {
    for (const corner of [12, 24, 36]) view.setFloat32(at + corner, view.getFloat32(at + corner, true) + ASIDE, true);
  }
  return moved;
}
