import type { Model } from "../model";
import { invalidReason, readSurface, type Point, type Shell } from "./mesh";
import { relative, type Motion } from "./motion";
import { Tree } from "./tree";

export { rotation, turning, type Motion, type Pose, type Turning } from "./motion";
export type { Point } from "./mesh";
export type { Matrix } from "./tree";

export type Options = {
  /** Kleinste ruimte tussen losse delen, in mm. */
  minClearance?: number;
  /** Bewegingen waarbij de delen ook vrij moeten blijven. */
  motions?: Motion[];
  /** Onderdelen die juist aan elkaar vast horen, zoals een naam in een andere kleur op een plaat. */
  attached?: [string, string][];
};

export type Problem =
  /** Onbruikbare getallen of een leeg onderdeel. */
  | "invalid"
  /** Er zit een gat in. */
  | "hole"
  /** Punten die op dezelfde plek horen, liggen er net naast. */
  | "crack"
  /** Een deel van de driehoeken wijst de verkeerde kant op. */
  | "flipped"
  /** Het hele onderdeel staat binnenstebuiten. */
  | "inside-out"
  /** Driehoeken zonder oppervlak. */
  | "flat-triangles"
  /** Een onderdeel gaat door zichzelf heen. */
  | "self-crossing"
  /** Op een rand komen meer dan twee driehoeken samen. */
  | "shared-edge"
  /** Twee delen raken elkaar of zitten in elkaar. */
  | "touching"
  /** Een deel zit helemaal in het materiaal van een ander deel. */
  | "enclosed"
  /** Te weinig ruimte. */
  | "clearance";

export type Issue = {
  problem: Problem;
  /** Bij "error" is het bestand niet goed, bij "warning" kan het meestal wel geprint worden. */
  severity: "error" | "warning";
  parts: string[];
  /** Uitleg voor op de pagina. */
  message: string;
  /** Een plek waar het misgaat, in mm. Bij een beweging: in de beginstand van het eerste onderdeel. */
  at?: Point;
  /** Gemeten ruimte in mm, 0 bij raken. */
  distance?: number;
  /** Bij een beweging: welke, in hoeveel standen het misgaat en de eerste daarvan. */
  motion?: { name: string; failed: number; first: string };
};

export type Report = {
  /** Geen fouten. Waarschuwingen mogen. */
  ok: boolean;
  issues: Issue[];
  /** Kleinste ruimte tussen losse delen zonder beweging, in mm. Leeg als die 5 mm of meer is. */
  clearance?: number;
  /** Aantal geteste standen, zonder de beginstand. */
  poses: number;
};

export const DEFAULT_CLEARANCE = 0.25;

/** Verder dan dit meten we de ruimte niet na. */
const FAR = 5;
/** Afronding die geen fout is: 0,2499 mm telt als 0,25. */
const ROUNDING = 0.001;
/** Lager dan dit is een driehoek plat. */
const FLAT_HEIGHT = 1e-4;
/** Punten die dichter bij elkaar liggen dan dit, horen waarschijnlijk op dezelfde plek. */
const CRACK_WIDTH = 0.001;

/** Een los stuk materiaal: een buitenhuid met de holtes die erin zitten. */
type Body = { part: number; name: string; tree: Tree };

/** Controleert of een model als printbestand klopt. Werkt in de tests en in de browser. */
export function checkModel(model: Model, options: Options = {}): Report {
  const minClearance = options.minClearance ?? DEFAULT_CLEARANCE;
  if (!(minClearance >= 0)) throw new Error("The minimum clearance must be zero or more.");
  const motions = options.motions ?? [];
  const names = new Set(model.parts.map((part) => part.name));
  const mentioned = [...(options.attached ?? []).flat(), ...motions.flatMap((m) => m.poses.flatMap((p) => Object.keys(p.parts)))];
  for (const name of mentioned) if (!names.has(name)) throw new Error(`There is no part called "${name}".`);

  const issues: Issue[] = [];
  const bodies: Body[] = [];
  if (model.parts.length === 0) {
    issues.push({ problem: "invalid", severity: "error", parts: [], message: "The model is empty." });
  }
  model.parts.forEach((part, index) => {
    const reason = invalidReason(part);
    if (reason) {
      issues.push({ problem: "invalid", severity: "error", parts: [part.name], message: `${part.name} ${reason}.` });
      return;
    }
    const surface = readSurface(part, { flatHeight: FLAT_HEIGHT, crackWidth: CRACK_WIDTH });
    const add = (problem: Problem, severity: Issue["severity"], message: string, at?: Point) =>
      issues.push({ problem, severity, parts: [part.name], message: `${part.name} ${message}`, at });
    if (surface.holes > 0) add("hole", "error", `is not closed: ${count(surface.holes, "open edge")}.`, surface.holeAt);
    if (surface.cracks > 0) add("crack", "error", `has a hairline crack: ${count(surface.cracks, "edge")} not joined.`, surface.holeAt);
    if (surface.flipped > 0) add("flipped", "error", `has triangles facing the wrong way at ${count(surface.flipped, "edge")}.`, surface.flippedAt);
    if (surface.flat > 0) add("flat-triangles", "error", `has ${count(surface.flat, "triangle")} without any area.`, surface.flatAt);
    if (surface.shared > 0) add("shared-edge", "warning", `has ${count(surface.shared, "edge")} shared by more than two triangles.`, surface.sharedAt);

    const { found, insideOut } = groupShells(surface.shells);
    if (insideOut) add("inside-out", "error", "is inside out.", corner(insideOut.triangles, 0));
    for (const { triangles, corners } of found) {
      const tree = new Tree(triangles);
      const crossing = tree.crossesItself(corners);
      if (crossing !== undefined) add("self-crossing", "error", "passes through itself.", corner(tree.triangles, crossing));
      bodies.push({ part: index, name: part.name, tree });
    }
  });

  let clearance = FAR;
  const tooClose = minClearance - ROUNDING;
  const attached = new Set((options.attached ?? []).flatMap(([a, b]) => [`${a}\n${b}`, `${b}\n${a}`]));
  for (let i = 0; i < bodies.length; i++) {
    for (let j = i + 1; j < bodies.length; j++) {
      const a = bodies[i]!, b = bodies[j]!;
      if (attached.has(`${a.name}\n${b.name}`)) continue;
      const samePart = a.part === b.part;
      const still = compare(a.tree, b.tree, Math.max(clearance, minClearance));
      if (still.kind === "free") {
        if (still.distance < clearance) clearance = still.distance;
      } else if (!samePart) {
        clearance = 0;
      }
      const issue = describe(a, b, still, tooClose, minClearance);
      if (issue) {
        // Binnen één onderdeel smelten stukken die in elkaar zitten gewoon samen.
        if (samePart && still.kind !== "free") issue.severity = "warning";
        issues.push(issue);
      }
      if (samePart || still.kind !== "free") continue;
      for (const motion of motions) {
        const moved = checkMotion(a, b, motion, tooClose, minClearance);
        // Te weinig ruimte in de beginstand is al gemeld, tenzij het tijdens de beweging erger wordt.
        if (moved && (!issue || moved.distance! < still.distance - ROUNDING)) issues.push(moved);
      }
    }
  }

  return {
    ok: issues.every((issue) => issue.severity !== "error"),
    issues,
    clearance: clearance < FAR ? clearance : undefined,
    poses: motions.reduce((sum, motion) => sum + motion.poses.length, 0),
  };
}

type Comparison = { kind: "free" | "touching" | "enclosed"; distance: number; at: Point };

function compare(a: Tree, b: Tree, limit: number): Comparison {
  const { distance, at } = a.distance(b, limit);
  if (distance === 0) return { kind: "touching", distance, at: corner(a.triangles, at) };
  const pointA = corner(a.triangles, 0), pointB = corner(b.triangles, 0);
  if (b.contains(...pointA)) return { kind: "enclosed", distance: 0, at: pointA };
  if (a.contains(...pointB)) return { kind: "enclosed", distance: 0, at: pointB };
  return { kind: "free", distance, at: corner(a.triangles, at) };
}

function describe(a: Body, b: Body, found: Comparison, tooClose: number, minClearance: number): Issue | undefined {
  if (found.kind === "free" && found.distance >= tooClose) return undefined;
  const parts = a.part === b.part ? [a.name] : [a.name, b.name];
  const who = a.part === b.part ? `Two pieces of ${a.name}` : `${a.name} and ${b.name}`;
  const base = { severity: "error", parts, at: found.at, distance: found.distance } as const;
  if (found.kind === "touching") return { ...base, problem: "touching", message: `${who} touch or overlap.` };
  if (found.kind === "enclosed") return { ...base, problem: "enclosed", message: `${who}: one sits completely inside the other.` };
  return {
    ...base,
    problem: "clearance",
    message: `${who} are ${found.distance.toFixed(2)} mm apart, at least ${minClearance.toFixed(2)} mm is needed.`,
  };
}

function checkMotion(a: Body, b: Body, motion: Motion, tooClose: number, minClearance: number): Issue | undefined {
  // Het kleinste deel verplaatsen scheelt rekenwerk.
  const swap = b.tree.count > a.tree.count;
  const fixed = swap ? b : a, mover = swap ? a : b;
  let copy: Tree | undefined;
  let worst: Comparison | undefined;
  let first = "";
  let failed = 0;
  for (const pose of motion.poses) {
    const matrix = relative(pose.parts[fixed.name], pose.parts[mover.name]);
    if (!matrix) continue;
    copy ??= mover.tree.clone();
    copy.moveFrom(mover.tree, matrix);
    const found = compare(fixed.tree, copy, minClearance);
    if (found.kind === "free" && found.distance >= tooClose) continue;
    if (failed++ === 0) first = pose.label;
    if (!worst || found.distance < worst.distance) worst = found;
  }
  if (!worst) return undefined;
  const issue = describe(fixed, mover, worst, tooClose, minClearance)!;
  return {
    ...issue,
    message: `${motion.name}, from ${first}: ${issue.message}`,
    motion: { name: motion.name, failed, first },
  };
}

/** Voegt elke holte bij het stuk materiaal waar die in zit. */
function groupShells(shells: Shell[]): { found: Pick<Shell, "triangles" | "corners">[]; insideOut?: Shell } {
  const outer = shells.filter((shell) => shell.volume >= 0 || !shell.closed);
  const groups = new Map(outer.map((shell) => [shell, [shell]]));
  let insideOut: Shell | undefined;
  const cavities = shells.filter((shell) => !groups.has(shell));
  const trees = cavities.length > 0 ? new Map(outer.map((shell) => [shell, new Tree(shell.triangles)])) : undefined;
  for (const cavity of cavities) {
    const home = outer
      .filter((shell) => shell.volume > -cavity.volume && trees!.get(shell)!.contains(...corner(cavity.triangles, 0)))
      .sort((a, b) => a.volume - b.volume)[0];
    if (home) {
      groups.get(home)!.push(cavity);
    } else {
      insideOut ??= cavity;
      groups.set(cavity, [cavity]);
    }
  }
  const found = [...groups.values()].map((group) => {
    if (group.length === 1) return group[0]!;
    const triangles = new Float64Array(group.reduce((sum, shell) => sum + shell.triangles.length, 0));
    const corners = new Uint32Array(triangles.length / 3);
    let offset = 0;
    for (const shell of group) {
      triangles.set(shell.triangles, offset);
      corners.set(shell.corners, offset / 3);
      offset += shell.triangles.length;
    }
    return { triangles, corners };
  });
  return { found, insideOut };
}

function corner(triangles: Float64Array, at: number): Point {
  return [triangles[at]!, triangles[at + 1]!, triangles[at + 2]!];
}

function count(amount: number, what: string): string {
  return `${amount} ${what}${amount === 1 ? "" : "s"}`;
}
