import type { Figure, Pose } from "../model";
import { humanOf, type Mesh } from "./mesh";

type Vec = [number, number, number];

/** Waar een bot naartoe wijst: het eerste bot uit de rij dat er is. */
const TOWARDS: Record<string, string[]> = {
  hips: ["spine", "chest"],
  spine: ["chest", "upperChest", "neck"],
  chest: ["upperChest", "neck", "head"],
  upperChest: ["neck", "head"],
  neck: ["head"],
};
for (const side of ["left", "right"]) {
  TOWARDS[`${side}Shoulder`] = [`${side}UpperArm`];
  TOWARDS[`${side}UpperArm`] = [`${side}LowerArm`];
  TOWARDS[`${side}LowerArm`] = [`${side}Hand`];
  TOWARDS[`${side}Hand`] = [`${side}MiddleProximal`, `${side}IndexProximal`];
  TOWARDS[`${side}UpperLeg`] = [`${side}LowerLeg`];
  TOWARDS[`${side}LowerLeg`] = [`${side}Foot`];
  TOWARDS[`${side}Foot`] = [`${side}Toes`];
  for (const finger of ["Index", "Middle", "Ring", "Little"]) {
    TOWARDS[`${side}${finger}Proximal`] = [`${side}${finger}Intermediate`];
    TOWARDS[`${side}${finger}Intermediate`] = [`${side}${finger}Distal`];
  }
  TOWARDS[`${side}ThumbMetacarpal`] = [`${side}ThumbProximal`];
  TOWARDS[`${side}ThumbProximal`] = [`${side}ThumbDistal`];
}

export function jointsOf(figure: Figure): Map<string, Vec> {
  const out = new Map<string, Vec>();
  for (const bone of figure.bones)
    if (bone.human && !out.has(bone.human)) out.set(bone.human, [bone.rest[12], bone.rest[13], bone.rest[14]]);
  return out;
}

const minus = (a: Vec, b: Vec): Vec => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const size = (a: Vec) => Math.hypot(a[0], a[1], a[2]);

/** Verhouding tussen de figuren, uit de botten die ze allebei hebben. */
export function scaleBetween(from: Map<string, Vec>, to: Map<string, Vec>): number {
  let a = 0;
  let b = 0;
  for (const [name, targets] of Object.entries(TOWARDS)) {
    if (/Hand|Thumb|Index|Middle|Ring|Little|Toes|Foot|Shoulder/.test(name)) continue;
    const next = targets.find((t) => from.has(t) && to.has(t));
    if (!next || !from.has(name) || !to.has(name)) continue;
    a += size(minus(from.get(next)!, from.get(name)!));
    b += size(minus(to.get(next)!, to.get(name)!));
  }
  return a > 0 && b > 0 ? b / a : 1;
}

/**
 * Per bot van de kleding de verplaatsing (3 bij 4, rij voor rij) die het op het bot van de avatar legt:
 * draaien naar dezelfde richting, in de lengte rekken tot het even lang is, in de dikte schalen met het geheel.
 */
export function boneMoves(garment: Figure, avatar: Figure): { moves: Float64Array; missing: string[]; scale: number } {
  const from = jointsOf(garment);
  const to = jointsOf(avatar);
  const scale = scaleBetween(from, to);
  const both = (name: string) => from.has(name) && to.has(name);
  const human = humanOf(garment.bones, both);
  const moves = new Float64Array(garment.bones.length * 12);
  const missing = [...from.keys()].filter((name) => !to.has(name));

  const widthRatio = (left: string, right: string): number => {
    if (!both(left) || !both(right)) return scale;
    const a = size(minus(from.get(left)!, from.get(right)!));
    const b = size(minus(to.get(left)!, to.get(right)!));
    return a > 1e-4 && b > 1e-4 ? b / a : scale;
  };
  const chestWidth = widthRatio("leftUpperArm", "rightUpperArm");
  const hipWidth = widthRatio("leftUpperLeg", "rightUpperLeg");

  const byName = new Map<string, Float64Array>();
  for (const name of from.keys()) {
    if (!both(name)) continue;
    const a = from.get(name)!;
    const b = to.get(name)!;
    let turn = [1, 0, 0, 0, 1, 0, 0, 0, 1];
    let axis: Vec = [0, 1, 0];
    let along = scale;
    let width = scale;
    const next = TOWARDS[name]?.find(both);
    if (next) {
      const u = minus(from.get(next)!, a);
      const v = minus(to.get(next)!, b);
      const lu = size(u);
      const lv = size(v);
      if (lu > 1e-4 && lv > 1e-4) {
        axis = [u[0] / lu, u[1] / lu, u[2] / lu];
        const goal: Vec = [v[0] / lv, v[1] / lv, v[2] / lv];
        along = Math.min(Math.max(lv / lu, scale * 0.5), scale * 2);
        // De romp blijft rechtop: een iets andere kromming van de rug is geen andere houding.
        if (/Arm|Leg|Shoulder|Hand|Thumb|Index|Middle|Ring|Little/.test(name)) turn = between(axis, goal);
      }
    }
    if (name === "chest" || name === "upperChest" || name === "spine") width = Math.sqrt(chestWidth * scale);
    if (name === "hips") width = Math.sqrt(hipWidth * scale);
    // Hand en voet niet uitrekken.
    if (/Hand|Foot|Toes/.test(name)) along = scale;
    // schaal = breedte + (lengte - breedte) langs de as
    const s: number[] = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) s.push((r === c ? width : 0) + (along - width) * axis[r] * axis[c]);
    const m = new Float64Array(12);
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++)
        m[r * 4 + c] = turn[r * 3] * s[c] + turn[r * 3 + 1] * s[3 + c] + turn[r * 3 + 2] * s[6 + c];
      m[r * 4 + 3] = b[r] - (m[r * 4] * a[0] + m[r * 4 + 1] * a[1] + m[r * 4 + 2] * a[2]);
    }
    byName.set(name, m);
  }
  const base = byName.get("hips") ?? wholeMove(scale);
  garment.bones.forEach((_, i) => {
    const h = human[i];
    moves.set((h >= 0 ? byName.get(garment.bones[h].human!) : undefined) ?? base, i * 12);
  });
  return { moves, missing, scale };
}

function wholeMove(scale: number): Float64Array {
  return Float64Array.from([scale, 0, 0, 0, 0, scale, 0, 0, 0, 0, scale, 0]);
}

/** Kortste draaiing van richting a naar richting b. */
function between(a: Vec, b: Vec): number[] {
  const x = a[1] * b[2] - a[2] * b[1];
  const y = a[2] * b[0] - a[0] * b[2];
  const z = a[0] * b[1] - a[1] * b[0];
  const c = a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  if (c < -0.999) return [-1, 0, 0, 0, -1, 0, 0, 0, 1];
  const k = 1 / (1 + c);
  return [x * x * k + c, x * y * k - z, x * z * k + y, x * y * k + z, y * y * k + c, y * z * k - x, x * z * k - y, y * z * k + x, z * z * k + c];
}

/** Verplaatst punten met gewogen botbewegingen. Punten zonder gewicht volgen bot 0. */
export function skin(
  positions: ArrayLike<number>,
  joints: ArrayLike<number>,
  weights: ArrayLike<number>,
  moves: Float64Array,
  out: Float64Array,
): void {
  for (let i = 0; i * 3 < positions.length; i++) {
    const x = positions[i * 3];
    const y = positions[i * 3 + 1];
    const z = positions[i * 3 + 2];
    let ax = 0;
    let ay = 0;
    let az = 0;
    let sum = 0;
    for (let k = 0; k < 4; k++) {
      let w = weights[i * 4 + k];
      if (k === 3 && sum === 0 && w === 0) w = 1;
      if (w === 0) continue;
      sum += w;
      const m = joints[i * 4 + k] * 12;
      ax += w * (moves[m] * x + moves[m + 1] * y + moves[m + 2] * z + moves[m + 3]);
      ay += w * (moves[m + 4] * x + moves[m + 5] * y + moves[m + 6] * z + moves[m + 7]);
      az += w * (moves[m + 8] * x + moves[m + 9] * y + moves[m + 10] * z + moves[m + 11]);
    }
    out[i * 3] = ax / sum;
    out[i * 3 + 1] = ay / sum;
    out[i * 3 + 2] = az / sum;
  }
}

/** Botbewegingen voor een houding, zoals `Pose` in model.ts het afspreekt. */
export function poseMoves(figure: Figure, pose: Pose): Float64Array {
  const out = new Float64Array(figure.bones.length * 12);
  figure.bones.forEach((bone, i) => {
    const [x, y, z, w] = (bone.human && pose.turns[bone.human]) || [0, 0, 0, 1];
    const r = [
      1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w),
      2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w),
      2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y),
    ];
    const p = [bone.rest[12], bone.rest[13], bone.rest[14]];
    const own = new Float64Array(12);
    for (let a = 0; a < 3; a++) {
      own.set([r[a * 3], r[a * 3 + 1], r[a * 3 + 2]], a * 4);
      own[a * 4 + 3] = p[a] - (r[a * 3] * p[0] + r[a * 3 + 1] * p[1] + r[a * 3 + 2] * p[2]);
    }
    if (bone.parent < 0) {
      out.set(own, i * 12);
      return;
    }
    const q = bone.parent * 12;
    for (let a = 0; a < 3; a++)
      for (let c = 0; c < 4; c++)
        out[i * 12 + a * 4 + c] =
          out[q + a * 4] * own[c] + out[q + a * 4 + 1] * own[4 + c] + out[q + a * 4 + 2] * own[8 + c] + (c === 3 ? out[q + a * 4 + 3] : 0);
  });
  return out;
}

/** Zorgt dat punten zonder gewicht het gewicht van een bot krijgen. */
export function fillWeights(mesh: Mesh, bone: number): void {
  for (let i = 0; i < mesh.count; i++) {
    let sum = 0;
    for (let k = 0; k < 4; k++) sum += mesh.weights[i * 4 + k];
    if (sum > 0) continue;
    mesh.joints.fill(bone, i * 4, i * 4 + 4);
    mesh.weights.set([1, 0, 0, 0], i * 4);
  }
}
