import { checkModel, type Matrix } from "../check";
import { build, flavor, makeGrip, withGrip } from "#flavor";
import { fitTest, GAP, NameTooLong, type Flick, type MadeGrip, type Options } from "../kern";
import type { Part } from "../model";

/**
 * Al het rekenwerk voor het scherm. Draait in een Worker, dus alles wat eruit komt is gewoon gegevens,
 * zonder functies erin.
 */

/** Wat het 3D-beeld nodig heeft. */
export type View = {
  parts: Part[];
  /** Plek van elk onderdeel, ingeschoven en uitgeschoven. Daartussen gaat het in een rechte lijn. */
  closed: Record<string, Matrix>;
  open: Record<string, Matrix>;
  turn: number;
  closedLength: number;
  openLength: number;
  /** Letters die niet kunnen. */
  skipped: string[];
  /** De naam is te lang voor deze greep. De greep is dan leeg. */
  nameless: boolean;
};

export type MadeFile = { name: string; bytes: Uint8Array<ArrayBuffer> };
/** `view` is er bij een losse greep: hetzelfde beeld, maar met de fijne greep uit het bestand. */
export type Made = { files: MadeFile[]; view?: View };
export type Failure = "name" | "shape" | "grip" | "check" | "misfit";

/** Zo ver ligt de greep in het bestand naast de kling, in mm. Open je ze samen, dan liggen ze niet door elkaar. */
const ASIDE = 128;

export function makeView(options: Options): { view: View } | { failure: Failure } {
  return attempt(() => {
    const flick = build(options);
    const { made, nameless } = gripFor(flick, false);
    const shown = made ? withGrip(flick, made) : flick;
    return { view: viewOf(shown, nameless) };
  });
}

function viewOf(flick: Flick, nameless: boolean): View {
  return {
    parts: flick.print.parts, closed: flick.pose(0), open: flick.pose(1), turn: flick.turn,
    closedLength: flick.closedLength, openLength: flick.openLength, skipped: flick.skipped, nameless,
  };
}

/** De printbestanden. Komt een deel niet door de keuring, dan is er geen bestand. */
export function makeFiles(options: Options): { made: Made } | { failure: Failure } {
  return attempt(() => {
    const flick = build(options);
    const report = checkModel(flick.print, { minClearance: flick.clearance - 0.002 });
    if (!report.ok) {
      console.warn(report.issues);
      return { failure: "check" };
    }
    const { made: grip, nameless } = gripFor(flick, true);
    if (grip?.faults.length) {
      console.warn(grip.faults);
      // Ligt het aan de naam, dan helpt het om dat te zeggen.
      const named = flick.grip!.name !== "" && !nameless;
      return { failure: named && !makeGrip({ ...flick.grip!, name: "" }, true).faults.length ? "misfit" : "check" };
    }
    const name = plain(options.text);
    const file = (what: string[], bytes: Uint8Array<ArrayBuffer>) =>
      ({ name: `${[...what, name].filter(Boolean).join("-")}.stl`, bytes });
    if (!grip) return { made: { files: [file(["flick", options.shape], flick.file())] } };
    return {
      made: {
        files: [
          { name: `${[...new Set([flavor.partFile, options.shape])].join("-")}.stl`, bytes: flick.file() },
          file(["handle", options.grip], aside(grip.file)),
        ],
        view: viewOf(withGrip(flick, grip), nameless),
      },
    };
  });
}

/** De drie buisjes die je eerst print. */
export function makeTest(): { made: Made } | { failure: Failure } {
  return attempt(() => {
    const test = fitTest();
    if (!checkModel(test.print, { minClearance: GAP.tight - 0.002 }).ok) return { failure: "check" };
    return { made: { files: [{ name: "print-this-first.stl", bytes: test.file() }] } };
  });
}

/** Alleen gewone letters en cijfers, voor een bestandsnaam. */
export function plain(text: string): string {
  return text.normalize("NFD").replace(/[^a-z0-9]+/gi, "").toLowerCase();
}

function gripFor(flick: Flick, fine: boolean): { made?: MadeGrip; nameless: boolean } {
  if (!flick.grip) return { nameless: false };
  try {
    return { made: makeGrip(flick.grip, fine), nameless: false };
  } catch (error) {
    if (flick.grip.name && error instanceof Error && error.message.startsWith("De naam")) {
      return { ...gripFor({ ...flick, grip: { ...flick.grip, name: "" } }, fine), nameless: true };
    }
    throw new GripFailed(String(error));
  }
}

class GripFailed extends Error {}

function attempt<T>(work: () => T | { failure: Failure }): T | { failure: Failure } {
  try {
    return work();
  } catch (error) {
    if (error instanceof NameTooLong) return { failure: "name" };
    console.warn(error);
    return { failure: error instanceof GripFailed ? "grip" : "shape" };
  }
}

/** Schuift een STL opzij. */
function aside(stl: Uint8Array<ArrayBuffer>): Uint8Array<ArrayBuffer> {
  const moved = stl.slice(), view = new DataView(moved.buffer);
  for (let at = 84; at < moved.length; at += 50) {
    for (const corner of [12, 24, 36]) view.setFloat32(at + corner, view.getFloat32(at + corner, true) + ASIDE, true);
  }
  return moved;
}
