import type { Figure, Fit, Fitted, Measured, Pose, Surface } from "../model";
import { Cloth, type Crossing } from "./crossings";
import { at, dot, join, minus, plus, size, type Vec } from "./cloth";
import { moves, NEEDED, posesFor, skin } from "./poses";

/** Vaste grenzen uit het opdrachtblad. Niet aanpassen om iets te laten slagen. */
export const LIMITS = { through: 0.01, milliseconds: 60_000 } as const;

export type Report = Measured & {
  /** Aantal lijfpunten dat onder de kleding hoort. Daarvan is `through` een deel. */
  covered: number;
  /** Per houding, in dezelfde volgorde als `poses`. */
  details: {
    /** Zelfde telling, maar midden op de driehoeken van het lijf. Vangt stof die alleen bij de punten goed zit. */
    between: number;
    /** Deel dat bloot is komen te liggen zonder door de stof te gaan, bijvoorbeeld een opgekropen mouw. */
    bare: number;
    /** Aantal doorgestoken punten per bot. */
    where: Record<string, number>;
    /** Plek van elk doorgestoken punt in deze houding, om aan te wijzen. */
    spots: [number, number, number][];
  }[];
  /** Zo rekt 99 van de 100 randen hooguit. Zegt meer dan de ene slechtste rand. */
  stretch99: number;
  /**
   * Tweede getal naast de officiële telling, nog niet goedgekeurd en zonder invloed op `passed`. Een plooi in de
   * knieholte telt hier niet als een bot dat door de stof naar buiten komt. Zie "Bekende fout" in LEESMIJ.md.
   */
  repaired: { poses: { name: string; through: number }[]; passed: boolean };
  /** Waarom afgekeurd. Leeg als alles goed is. */
  reasons: string[];
};

/** Zover kijken we in de ruststand of er stof over een punt hangt, in meter. */
const REACH = 0.5;
/** Voering en buitenkant, of een omgeslagen zoom, liggen dichter op elkaar dan dit. Een been of arm is altijd dikker. */
const LAYER = 0.03;
/** Kortere randen zeggen niets over rek. */
const SHORTEST = 0.0005;

const move = (m: Float64Array, bone: number, p: Vec): Vec => {
  const o = bone * 16;
  return [0, 1, 2].map((a) => m[o + a]! * p[0] + m[o + 4 + a]! * p[1] + m[o + 8 + a]! * p[2] + m[o + 12 + a]!) as Vec;
};

/** Punten die dubbel in het bestand staan (naden in de textuur) tellen een keer. */
function unique(points: Float32Array): number[] {
  const seen = new Set<string>();
  const out: number[] = [];
  for (let i = 0; i < points.length / 3; i++) {
    const key = at(points, i).map((v) => Math.round(v * 1e5)).join();
    if (!seen.has(key)) {
      seen.add(key);
      out.push(i);
    }
  }
  return out;
}

function broken(surfaces: Surface[], bones: number): string | undefined {
  for (const s of surfaces) {
    const n = s.positions.length / 3;
    if (s.joints.length !== n * 4 || s.weights.length !== n * 4) return `${s.name}: joints or weights are missing`;
    if (s.positions.some((v) => !Number.isFinite(v))) return `${s.name}: positions are not numbers`;
    if (s.indices.some((i) => i >= n)) return `${s.name}: a triangle points outside the surface`;
    for (let i = 0; i < n; i++) {
      let sum = 0;
      for (let k = 0; k < 4; k++) {
        const w = s.weights[i * 4 + k]!;
        if (w !== 0 && s.joints[i * 4 + k]! >= bones) return `${s.name}: a weight points to a missing bone`;
        sum += w;
      }
      if (!(Math.abs(sum - 1) < 0.02)) return `${s.name}: weights do not add up to 1`;
    }
  }
  return undefined;
}

/** Een te toetsen plek op het lijf, met een vast punt op het bot eronder. */
type Spot = {
  /** Een punt van het lijf, of drie voor het midden van een driehoek. */
  of: number[];
  bone: number;
  /** Plek op het bot, in de ruststand. */
  core: Vec;
  rest: Vec;
  /** Tot hoever van de plek in de ruststand een stuk stof bij deze plek hoort. */
  own: number;
};

type State = "covered" | "through" | "bare";

export function measure(avatar: Figure, garment: Figure, fitted: Fitted, poses: Pose[] = posesFor(avatar)): Report {
  const reasons: string[] = [];
  const failed = (reason: string): Report => ({
    poses: poses.map(({ name }) => ({ name, through: 1 })),
    stretch: { worst: Infinity, median: Infinity },
    milliseconds: fitted.milliseconds,
    passed: false,
    covered: 0,
    details: poses.map(() => ({ between: 1, bare: 0, where: {}, spots: [] })),
    stretch99: Infinity,
    repaired: { poses: poses.map(({ name }) => ({ name, through: 1 })), passed: false },
    reasons: [reason, ...reasons],
  });

  const { bones } = avatar;
  const missing = NEEDED.filter((name) => !bones.some((bone) => bone.human === name));
  if (missing.length) return failed(`avatar has no ${missing.join(", ")}`);
  const skinOnly = avatar.surfaces.filter((s) => s.kind === "body");
  if (!skinOnly.length) return failed("avatar has no body surface");
  if (!fitted.surfaces.some((s) => s.indices.length)) return failed("no clothes to measure");
  const wrong = broken(skinOnly, bones.length) ?? broken(fitted.surfaces, bones.length);
  if (wrong) return failed(wrong);

  const body = join(skinOnly);
  const cloth = join(fitted.surfaces);
  const mesh = new Cloth(cloth.points, cloth.triangles);

  // Het geraamte als lijnen: van elk menselijk bot naar elk menselijk bot eronder.
  const joint = (b: number): Vec => [bones[b]!.rest[12]!, bones[b]!.rest[13]!, bones[b]!.rest[14]!];
  const above = bones.map((bone) => {
    let p = bone.parent;
    while (p >= 0 && !bones[p]!.human) p = bones[p]!.parent;
    return p;
  });
  const human = bones.map((bone, b) => (bone.human ? b : above[b]!));
  const below = new Map<number, number[]>();
  bones.forEach((bone, b) => {
    if (bone.human && above[b]! >= 0) below.set(above[b]!, [...(below.get(above[b]!) ?? []), b]);
  });
  const nearest = (p: Vec, bone: number): Vec => {
    const a = joint(bone);
    let best = a;
    for (const child of below.get(bone) ?? []) {
      const d = minus(joint(child), a);
      const t = Math.min(1, Math.max(0, dot(minus(p, a), d) / (dot(d, d) || 1)));
      const c = plus(a, d, t);
      if (size(minus(p, c)) < size(minus(p, best))) best = c;
    }
    return best;
  };

  const spot = (of: number[]): Spot => {
    const rest = of.reduce<Vec>((sum, i) => plus(sum, at(body.points, i), 1 / of.length), [0, 0, 0]);
    let bone = -1;
    let core = rest;
    let least = Infinity;
    for (const i of of)
      for (let k = 0; k < 4; k++) {
        const b = human[body.joints[i * 4 + k]!]!;
        if (body.weights[i * 4 + k]! < 0.2 || b < 0) continue;
        const c = nearest(rest, b);
        const d = size(minus(rest, c));
        if (d < least) {
          least = d;
          core = c;
          bone = b;
        }
      }
    return { of, bone, core, rest, own: 0 };
  };

  // Middelpunt en straal van elke driehoek stof in de ruststand.
  const triangles = cloth.triangles.length / 3;
  const middles = new Float32Array(triangles * 3);
  const radii = new Float32Array(triangles);
  for (let t = 0; t < triangles; t++) {
    const corners = [0, 1, 2].map((k) => at(cloth.points, cloth.triangles[t * 3 + k]!));
    const middle = corners.reduce<Vec>((sum, c) => plus(sum, c, 1 / 3), [0, 0, 0]);
    middles.set(middle, t * 3);
    radii[t] = Math.max(...corners.map((c) => size(minus(c, middle))));
  }

  /** Hangt er stof over de plek? Geeft de afstand, of niets. */
  const cover = (from: Vec, outward: Vec, belongs: (t: number) => boolean): number | undefined => {
    const long = size(outward);
    if (long < 1e-6) return undefined;
    const hits = mesh.along(from, outward.map((v) => (v / long) * REACH)).filter((hit) => belongs(hit.triangle));
    const first = hits[0];
    if (!first) return undefined;
    if (first.out) return first.t * REACH;
    // Eerst van buiten naar binnen: een ander kledingdeel (het andere been), of de voering van dezelfde jas.
    const next = hits.find((hit) => hit.out);
    return next && (next.t - first.t) * REACH <= LAYER ? next.t * REACH : undefined;
  };
  const leaves = (hits: Crossing[]) => hits.some((hit) => hit.out);
  /**
   * Alleen voor het tweede getal. Erin en er verderop weer uit heft elkaar op, zoals bij een plooi. Twee kruisingen vlak
   * na elkaar zijn een voering met buitenkant: samen een wand, in de richting van de laatste.
   */
  const staysOut = (hits: Crossing[], long: number) => {
    let sum = 0;
    for (let i = 0; i < hits.length; i++) {
      const next = hits[i + 1];
      if (next && next.out !== hits[i]!.out && (next.t - hits[i]!.t) * long <= LAYER) i++;
      sum += hits[i]!.out ? 1 : -1;
    }
    return sum > 0;
  };

  /**
   * Welke botten komen in deze houding door de stof naar buiten, geteld vanaf de heupen? Gaat een bot in de ruststand al
   * door de stof, dan is dat een dichte zoom of kraag en telt het niet.
   */
  const outside = (matrices: Float64Array, crosses: (hits: Crossing[], long: number) => boolean, normal?: boolean[]): boolean[] => {
    const out: boolean[] = [];
    bones.forEach((bone, b) => {
      const p = above[b]!;
      if (!bone.human || p < 0) return void (out[b] = false);
      const from = move(matrices, p, joint(p));
      const line = minus(move(matrices, b, joint(b)), from);
      out[b] = crosses(mesh.along(from, line), size(line));
    });
    if (normal)
      bones.forEach((_, b) => {
        out[b] = (out[b]! && !normal[b]) || (above[b]! >= 0 && out[above[b]!]!);
      });
    return out;
  };

  const look = (s: Spot, posed: Float32Array, matrices: Float64Array, out: boolean[], anyCloth: boolean) => {
    const point = s.of.reduce<Vec>((sum, i) => plus(sum, at(posed, i), 1 / s.of.length), [0, 0, 0]);
    const core = move(matrices, s.bone, s.core);
    const outward = minus(point, core);
    const distance = cover(point, outward, (t) => anyCloth || size(minus(at(middles, t), s.rest)) - radii[t]! <= s.own);
    if (distance !== undefined) return { state: "covered" as State, distance, point };
    // Ligt er stof onder de huid die naar deze kant wijst? Kijk bij armen en benen tot aan de andere kant, want bij een
    // scheve mouw kan de wand voorbij het bot liggen.
    const back = /Arm|Leg/.test(bones[s.bone]!.human!) ? 1 : 0;
    const through = out[s.bone]! || leaves(mesh.along(plus(core, outward, -back), plus([0, 0, 0], outward, 1 + back)));
    return { state: (through ? "through" : "bare") as State, distance: 0, point };
  };

  // Welke plekken horen onder de kleding? Dat staat vast vanaf de ruststand.
  const still = moves(bones, {});
  const closed = outside(still, leaves);
  const closedRepaired = outside(still, staysOut);
  const nowhere = bones.map(() => false);
  const belongs = (s: Spot): boolean => {
    if (s.bone < 0) return false;
    const { state, distance } = look(s, body.points, still, nowhere, true);
    if (state === "bare") return false;
    s.own = Math.max(0.1, distance * 1.5 + 0.05);
    return true;
  };
  const spots = unique(body.points).map((i) => spot([i])).filter(belongs);
  const between: Spot[] = [];
  for (let t = 0; t < body.triangles.length; t += 3) between.push(spot([...body.triangles.subarray(t, t + 3)]));
  const covered = between.filter(belongs);
  if (!spots.length || !covered.length) return failed("the clothes cover no part of the body, or are inside out");

  // Rek: elke rand van de stof tegen dezelfde rand in het kledingstuk zoals het gemaakt is.
  const original = garment.surfaces.filter((s) => s.kind === "clothes");
  const source = join(original);
  const same =
    source.triangles.length === cloth.triangles.length &&
    source.points.length === cloth.points.length &&
    source.triangles.every((v, i) => v === cloth.triangles[i]);
  if (!same) reasons.push("the fitted clothes do not have the same points and triangles as the garment");
  const edges: [number, number, number][] = [];
  if (same) {
    const seen = new Set<number>();
    const n = source.points.length / 3;
    for (let i = 0; i < source.triangles.length; i++) {
      const a = source.triangles[i]!;
      const b = source.triangles[i % 3 === 2 ? i - 2 : i + 1]!;
      const key = Math.min(a, b) * n + Math.max(a, b);
      const long = size(minus(at(source.points, a), at(source.points, b)));
      if (seen.has(key) || long < SHORTEST) continue;
      seen.add(key);
      edges.push([a, b, long]);
    }
  }
  const ratios = new Float32Array(edges.length * poses.length);

  const results = poses.map(({ name, turns }, p) => {
    const matrices = moves(bones, turns);
    const posed = skin(body.points, body.joints, body.weights, matrices);
    const stuff = skin(cloth.points, cloth.joints, cloth.weights, matrices);
    mesh.move(stuff);
    edges.forEach(([a, b, long], e) => {
      ratios[p * edges.length + e] = size(minus(at(stuff, a), at(stuff, b))) / long;
    });
    const out = outside(matrices, leaves, closed);
    const outRepaired = outside(matrices, staysOut, closedRepaired);
    const count = (list: Spot[]) => {
      const where: Record<string, number> = {};
      const found: Vec[] = [];
      const n = { covered: 0, through: 0, bare: 0 };
      for (const s of list) {
        const { state, point } = look(s, posed, matrices, out, false);
        n[state]++;
        const bone = bones[s.bone]!.human!;
        if (state !== "through") continue;
        where[bone] = (where[bone] ?? 0) + 1;
        found.push(point);
      }
      return { through: n.through / list.length, bare: n.bare / list.length, where, spots: found };
    };
    const points = count(spots);
    const repaired = spots.filter((s) => look(s, posed, matrices, outRepaired, false).state === "through").length / spots.length;
    return { name, through: points.through, repaired, detail: { between: count(covered).through, bare: points.bare, where: points.where, spots: points.spots } };
  });

  ratios.sort();
  const stretch = (part: number) => (ratios.length ? ratios[Math.floor((ratios.length - 1) * part)]! : Infinity);
  const time = fitted.milliseconds;
  if (!(time >= 0 && time < LIMITS.milliseconds)) reasons.push(`fitting took ${(time / 1000).toFixed(1)} seconds`);
  const others = reasons.length;
  for (const { name, through } of results)
    if (!(through < LIMITS.through)) reasons.push(`${name}: ${(through * 100).toFixed(1)}% of the covered body is through the cloth`);

  return {
    poses: results.map(({ name, through }) => ({ name, through })),
    stretch: { worst: stretch(1), median: stretch(0.5) },
    milliseconds: time,
    passed: reasons.length === 0,
    covered: spots.length,
    details: results.map(({ detail }) => detail),
    stretch99: stretch(0.99),
    repaired: {
      poses: results.map(({ name, repaired }) => ({ name, through: repaired })),
      passed: others === 0 && results.every(({ repaired }) => repaired < LIMITS.through),
    },
    reasons,
  };
}

/** Laat het passen draaien met een eigen klok, zodat de tijd niet van het passen zelf hoeft te komen. */
export function trial(fit: Fit, avatar: Figure, garment: Figure, poses?: Pose[]): Report & { fitted: Fitted } {
  const start = performance.now();
  const result = fit(avatar, garment);
  const fitted = { ...result, milliseconds: Math.max(performance.now() - start, result.milliseconds) };
  return { ...measure(avatar, garment, fitted, poses), fitted };
}
