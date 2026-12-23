import type { Figure, Fitted, Pose } from "../model";
import { at, dot, join, minus, plus, size, type Joined, type Vec } from "./cloth";
import { Cloth } from "./crossings";
import { moves, posesFor, SEATED, skin } from "./poses";

/** Wat een klant lelijk vindt, los van huid die door de stof steekt. Steeds een deel van 0 tot 1. */
export type Looks = {
  /** Zittend: deel van de rok dat plat of omhoog staat zonder been eronder. Leeg als er geen rok is. */
  board?: number;
  /** Deel van de stof rond de schouders dat veel meer rekt dan de rest van het kledingstuk, in de slechtste houding. */
  pull: number;
  /** Deel van de stof dat door andere stof steekt en dat in het origineel niet deed, in de slechtste houding. */
  self: number;
  /** De houding waarin `pull` en `self` het slechtst zijn. */
  pose: { pull: string; self: string };
};

/**
 * Vaste grenzen, vastgelegd voordat er gepaste kleding mee gemeten is. Niet aanpassen om iets te laten slagen.
 * De regel: de slechtste originele outfit op zijn eigen lijf die er met het oog goed uitziet, maal 1,25, naar boven
 * afgerond op een heel procent. Rok 14,9 (Sendagaya), schouder 15,7 (HairSample_Female), stof door stof 9,5 (Sendagaya).
 * De jurken van Victoria (45,8) en HairSample_Female (44,0) tellen bij de rok niet mee als voorbeeld: die staan ook op
 * hun eigen lijf zichtbaar als een bord omhoog.
 */
export const LOOKS_LIMITS = { board: 0.19, pull: 0.2, self: 0.12 } as const;

/** Wat er lelijk is. Leeg als het er goed uitziet. */
export function ugly(l: Looks): string[] {
  const found: string[] = [];
  if (!(l.board === undefined || l.board < LOOKS_LIMITS.board)) found.push("rok");
  if (!(l.pull < LOOKS_LIMITS.pull)) found.push("schouder");
  if (!(l.self < LOOKS_LIMITS.self)) found.push("stof door stof");
  return found;
}

/** Stof die minder dan 30 graden omlaag loopt, hangt niet. */
const FLAT = 0.5;
/** Verder dan dit van het lijf ligt de stof nergens op, in meter. */
const LOOSE = 0.05;
/** Kleiner dan dit is het geen rok maar een zoom, in vierkante meter. */
const SKIRT = 0.03;
/** Zoveel keer meer gerekt dan de rest van het kledingstuk is met het oog te zien. */
const TIGHT = 1.5;

const cross = (a: Vec, b: Vec): Vec => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const corners = (points: Float32Array, triangles: Uint32Array, t: number) =>
  [at(points, triangles[t * 3]!), at(points, triangles[t * 3 + 1]!), at(points, triangles[t * 3 + 2]!)] as const;
const middle = ([a, b, c]: readonly [Vec, Vec, Vec]): Vec => plus(plus(plus([0, 0, 0], a, 1 / 3), b, 1 / 3), c, 1 / 3);
const area = ([a, b, c]: readonly [Vec, Vec, Vec]) => size(cross(minus(b, a), minus(c, a))) / 2;

/** Hoe een driehoek vervormt: de grootste rek, en wat er met een richting in het vlak gebeurt. */
function change(from: readonly [Vec, Vec, Vec], to: readonly [Vec, Vec, Vec]) {
  const u = minus(from[1], from[0]);
  const v = minus(from[2], from[0]);
  const long = size(u);
  const x = plus([0, 0, 0], u, 1 / long);
  const vx = dot(v, x);
  const rest = plus(v, x, -vx);
  const vy = size(rest);
  if (!(long > 1e-6 && vy > 1e-6)) return undefined;
  const y = plus([0, 0, 0], rest, 1 / vy);
  // Waar gaan de assen x en y van het vlak heen?
  const toX = plus([0, 0, 0], minus(to[1], to[0]), 1 / long);
  const toY = plus(plus([0, 0, 0], minus(to[2], to[0]), 1 / vy), toX, -vx / vy);
  const xx = dot(toX, toX);
  const yy = dot(toY, toY);
  const xy = dot(toX, toY);
  const most = Math.sqrt((xx + yy) / 2 + Math.sqrt(((xx - yy) / 2) ** 2 + xy * xy));
  return { most, carry: (d: Vec): Vec => plus(plus([0, 0, 0], toX, dot(d, x)), toY, dot(d, y)) };
}

/** Welke driehoeken om allebei de benen samen heen hangen, zoals een rok of een lange jas. Broekspijpen horen er niet bij. */
function skirt(cloth: Joined, mesh: Cloth, figure: Figure): number[] {
  const joint = (name: string) => figure.bones.find((bone) => bone.human === name)?.rest;
  const [left, right] = [joint("leftUpperLeg"), joint("rightUpperLeg")];
  if (!left || !right) return [];
  const found: number[] = [];
  for (let t = 0; t < cloth.triangles.length / 3; t++) {
    const m = middle(corners(cloth.points, cloth.triangles, t));
    if (m[1] > Math.min(left[13]!, right[13]!) - 0.03) continue;
    // Vanaf het midden tussen de benen naar buiten. Bij een pijp gaat de lijn er eerst in en dan pas uit.
    const from: Vec = [(left[12]! + right[12]!) / 2, m[1], (left[14]! + right[14]!) / 2];
    let inside = 0;
    for (const hit of mesh.along(from, plus([0, 0, 0], minus(m, from), 1.001))) inside += hit.out ? 1 : -1;
    if (inside >= 1) found.push(t);
  }
  return found;
}

export function looks(avatar: Figure, garment: Figure, fitted: Fitted, poses: Pose[] = posesFor(avatar)): Looks {
  const cloth = join(fitted.surfaces);
  const source = join(garment.surfaces.filter((s) => s.kind === "clothes"));
  const same = source.points.length === cloth.points.length && source.triangles.length === cloth.triangles.length;
  if (!same || !source.triangles.every((v, i) => v === cloth.triangles[i]))
    throw new Error("the fitted clothes do not have the same points and triangles as the garment");
  const count = cloth.triangles.length / 3;
  const mesh = new Cloth(cloth.points, cloth.triangles);
  const made = Array.from({ length: count }, (_, t) => corners(source.points, source.triangles, t));

  // Een groter lijf maakt alle stof groter. Dat is geen trekken, dus rek telt ten opzichte van de middelste driehoek.
  const sizes = made
    .map((from, t) => Math.sqrt(area(corners(cloth.points, cloth.triangles, t)) / area(from)))
    .filter(Number.isFinite)
    .sort((a, b) => a - b);
  const scale = sizes[sizes.length >> 1] ?? 1;

  // Rond de schouder: tot 0,6 keer de bovenarm vanaf het gewricht.
  const joint = (name: string): Vec | undefined => {
    const bone = avatar.bones.find((b) => b.human === name);
    return bone && [bone.rest[12]!, bone.rest[13]!, bone.rest[14]!];
  };
  const shoulder: number[] = [];
  for (const side of ["left", "right"]) {
    const top = joint(`${side}UpperArm`);
    const elbow = joint(`${side}LowerArm`);
    if (!top || !elbow) continue;
    const reach = 0.6 * size(minus(elbow, top));
    for (let t = 0; t < count; t++)
      if (size(minus(middle(corners(cloth.points, cloth.triangles, t)), top)) < reach) shoulder.push(t);
  }
  const hanging = skirt(cloth, mesh, avatar);
  const surfaceOf = (list: number[]) => list.reduce((sum, t) => sum + area(corners(cloth.points, cloth.triangles, t)), 0);
  // Boven het kruis zit ook een broek nog om beide benen. Pas wat 5 cm daaronder doorloopt maakt het een rok.
  const body = join(avatar.surfaces.filter((s) => s.kind === "body"));
  const [left, right] = [joint("leftUpperLeg"), joint("rightUpperLeg")];
  let crotch = left && right ? Math.min(left[1], right[1]) - 0.03 : 0;
  if (left && right)
    for (let i = 0; i < body.points.length / 3; i++) {
      const [x, y] = at(body.points, i);
      if (Math.abs(x - (left[0] + right[0]) / 2) < 0.005) crotch = Math.min(crotch, y);
    }
  const isSkirt = surfaceOf(hanging.filter((t) => middle(corners(cloth.points, cloth.triangles, t))[1] < crotch - 0.05)) > SKIRT;

  // Elke rand een keer. Punten op dezelfde plek zijn dezelfde punten, anders steekt elke naad door zijn buur.
  const spots = new Map<string, number>();
  const spot = new Uint32Array(source.points.length / 3);
  for (let i = 0; i < spot.length; i++) {
    const key = at(source.points, i).map((v) => Math.round(v * 1e5)).join();
    if (!spots.has(key)) spots.set(key, spots.size);
    spot[i] = spots.get(key)!;
  }
  const edges = new Map<number, [number, number, number]>();
  for (let i = 0; i < source.triangles.length; i++) {
    const a = source.triangles[i]!;
    const b = source.triangles[i % 3 === 2 ? i - 2 : i + 1]!;
    const key = Math.min(spot[a]!, spot[b]!) * spots.size + Math.max(spot[a]!, spot[b]!);
    if (spot[a] !== spot[b] && !edges.has(key)) edges.set(key, [a, b, size(minus(at(source.points, a), at(source.points, b)))]);
  }
  const crossing = (points: Float32Array, [a, b]: [number, number, number]) => {
    const from = at(points, a);
    return mesh.along(from, minus(at(points, b), from)).some(({ triangle }) =>
      [0, 1, 2].every((k) => {
        const c = spot[cloth.triangles[triangle * 3 + k]!];
        return c !== spot[a] && c !== spot[b];
      }),
    );
  };
  // Knopen en lagen die de maker zelf al in elkaar heeft gezet, tellen niet mee.
  mesh.move(source.points);
  const free = [...edges.values()].filter((edge) => !crossing(source.points, edge));
  const all = free.reduce((sum, edge) => sum + edge[2], 0);

  const result: Looks = { pull: 0, self: 0, pose: { pull: "", self: "" } };
  for (const { name, turns } of poses) {
    const matrices = moves(avatar.bones, turns);
    const points = skin(cloth.points, cloth.joints, cloth.weights, matrices);

    let tight = 0;
    let total = 0;
    for (const t of shoulder) {
      const now = change(made[t]!, corners(points, cloth.triangles, t));
      if (!now) continue;
      const weight = area(made[t]!);
      total += weight;
      if (now.most / scale > TIGHT) tight += weight;
    }
    if (total && tight / total >= result.pull) {
      result.pull = tight / total;
      result.pose.pull = name;
    }

    mesh.move(points);
    const self = free.reduce((sum, edge) => sum + (crossing(points, edge) ? edge[2] : 0), 0) / (all || 1);
    if (self >= result.self) {
      result.self = self;
      result.pose.self = name;
    }

    if (!SEATED.includes(name) || !isSkirt) continue;
    const posed = skin(body.points, body.joints, body.weights, matrices);
    const nearBody = (p: Vec) => {
      for (let i = 0; i < posed.length; i += 3)
        if ((posed[i]! - p[0]) ** 2 + (posed[i + 1]! - p[1]) ** 2 + (posed[i + 2]! - p[2]) ** 2 < LOOSE * LOOSE) return true;
      return false;
    };
    const stiff = hanging.filter((t) => {
      const rest = corners(cloth.points, cloth.triangles, t);
      const now = corners(points, cloth.triangles, t);
      const down = change(rest, now)?.carry([0, -1, 0]);
      return down && size(down) > 0 && down[1] / size(down) > -FLAT && !nearBody(middle(now));
    });
    result.board = Math.max(result.board ?? 0, surfaceOf(stiff) / surfaceOf(hanging));
  }
  return result;
}
