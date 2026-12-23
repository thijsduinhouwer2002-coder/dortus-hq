import { TriangleTree } from "../fit/bvh";
import { moves, posesFor, skin } from "../measure/poses";
import type { Bone, Figure, Hidden, Material, Pose, Surface } from "../model";
import { solidity, type Solid } from "./alpha";

/** Zo ver onder een zoom, mouw of kraag blijft de huid staan, in meters. */
const RIM = 0.015;
/** Zo diep onder de huid zoeken we naar stof waar de huid doorheen steekt. */
const DEEP = 0.03;
/** Huid en stof die op dezelfde plek liggen tellen als stof buiten huid. */
const SLACK = 0.0005;
/** Zo hoog mag huid boven de stof liggen om er vlak op te liggen. */
const SKIM = 0.006;
const FAR = 5;

type V = [number, number, number];
/** Kleding met de materialen erbij. */
export type Layer = { surfaces: Surface[]; materials: Material[] };

/** De kleding die een figuur in zijn eigen bestand al aan heeft. */
export const ownClothes = ({ surfaces, materials }: Figure): Layer => ({ surfaces: surfaces.filter((s) => s.kind === "clothes"), materials });

/** Dezelfde oppervlakken zonder de weggelaten driehoeken, om te tonen. */
export function without(surfaces: Surface[], { triangles }: Hidden): Surface[] {
  return surfaces.map((surface, number) => {
    const gone = new Set(triangles.get(number));
    return gone.size ? { ...surface, indices: surface.indices.filter((_, i) => !gone.has(Math.floor(i / 3))) } : surface;
  });
}

/**
 * Zoekt welke huid je nooit hoort te zien: in elke houding bedekt door stof, of er alleen per ongeluk doorheen gestoken.
 * Huid die in een van de tien houdingen gewoon te zien is, blijft altijd staan. `worn` is alles wat het figuur aan heeft,
 * met de materialen erbij: door kant en scheuren heen kun je kijken.
 */
export async function hide(avatar: Figure, worn: Layer[]): Promise<Hidden> {
  const begin = performance.now();
  const warnings: string[] = [];
  const cloth = await gatherCloth(worn, warnings);
  const triangles = new Map<number, Uint32Array>();
  const done = (): Hidden => ({ triangles, milliseconds: performance.now() - begin, warnings });
  if (cloth.indices.length === 0) return done();

  const near = kinship(avatar.bones);
  const head = below(avatar.bones, "head");
  const limbs = limbsOf(avatar.bones);
  const classes = Uint8Array.from({ length: cloth.indices.length / 3 }, (_, t) => limbs.own[cloth.bone[cloth.indices[t * 3]!]!]!);
  const skins = avatar.surfaces.flatMap((surface, number) => (surface.kind === "body" ? [new Skin(surface, number, head)] : []));
  const bodyIndices = joinIndices(avatar.surfaces.filter((s) => s.kind === "body"));

  for (const pose of tenPoses(avatar)) {
    const matrices = moves(avatar.bones, pose.turns);
    const placed = skin(cloth.points, cloth.joints, cloth.weights, matrices);
    const clothTree = new TriangleTree(placed, cloth.indices, classes);
    for (const s of skins) s.pose(matrices);
    const bodyTree = new TriangleTree(join(skins.map((s) => s.points)), bodyIndices);
    const look = new Look(clothTree, bodyTree, placed, cloth, near, limbs.skip);
    for (const s of skins) {
      for (let i = 0; i < s.seen.length; i++) {
        if (s.seen[i]) continue;
        const state = look.at(s.point(i), s.normal(i), s.bone[i]!);
        if (state === "seen") s.seen[i] = 1;
        if (state === "poking") s.poked[i] = 1;
      }
    }
  }

  const rim = new Near(RIM);
  for (const s of skins) s.eachSeen((p) => rim.add(p));
  for (const s of skins) {
    const gone = s.unseen(rim);
    if (gone.length) triangles.set(s.number, Uint32Array.from(gone));
  }
  return done();
}

/** Tien houdingen: de ruststand, de acht van het meten, en een met gebogen polsen, enkels en nek. */
function tenPoses(avatar: Figure): Pose[] {
  const turn = (axis: 0 | 1 | 2, degrees: number): [number, number, number, number] => {
    const q: [number, number, number, number] = [0, 0, 0, Math.cos((degrees * Math.PI) / 360)];
    q[axis] = Math.sin((degrees * Math.PI) / 360);
    return q;
  };
  return [
    { name: "rest", turns: {} },
    ...posesFor(avatar),
    { name: "bent-joints", turns: {
      neck: turn(1, 35), leftHand: turn(2, -50), rightHand: turn(2, 50), leftFoot: turn(0, 35), rightFoot: turn(0, 35), leftToes: turn(0, -30), rightToes: turn(0, -30),
    } },
  ];
}

/** Een huidoppervlak: eerst alle punten, daarna het midden van elke driehoek. */
class Skin {
  readonly seen: Uint8Array;
  /** Stak in minstens een houding door de stof. Die huid mag tot aan de zoom weg, want er ligt stof vlak onder. */
  readonly poked: Uint8Array;
  /** Het bot dat het hardst aan de plek trekt. */
  readonly bone: Uint16Array;
  points = new Float32Array();
  private tips = new Float32Array();
  private readonly raised: Float32Array;
  private readonly count: number;

  constructor(private readonly surface: Surface, readonly number: number, head: Uint8Array) {
    const { positions, normals, indices, joints, weights } = surface;
    this.count = positions.length / 3;
    this.raised = positions.map((value, i) => value + normals[i]! * 0.01);
    this.seen = new Uint8Array(this.count + indices.length / 3);
    this.poked = new Uint8Array(this.seen.length);
    this.bone = new Uint16Array(this.seen.length);
    for (let i = 0; i < this.count; i++) {
      let best = 0, onHead = 0;
      for (let k = 0; k < 4; k++) {
        if (weights[i * 4 + k]! > weights[i * 4 + best]!) best = k;
        if (head[joints[i * 4 + k]!]) onHead += weights[i * 4 + k]!;
      }
      this.bone[i] = joints[i * 4 + best]!;
      // Aan het gezicht komen we nooit, ook niet als het bij het lijf hoort.
      if (onHead > 0.5) this.seen[i] = 1;
    }
    for (let t = 0; t < indices.length / 3; t++) {
      const corners = this.corners(t);
      this.bone[this.count + t] = this.bone[corners[0]]!;
      if (corners.some((i) => this.seen[i])) this.seen[this.count + t] = 1;
    }
  }

  private corners(t: number): V {
    const { indices } = this.surface;
    return [indices[t * 3]!, indices[t * 3 + 1]!, indices[t * 3 + 2]!];
  }

  pose(matrices: Float64Array): void {
    this.points = skin(this.surface.positions, this.surface.joints, this.surface.weights, matrices);
    this.tips = skin(this.raised, this.surface.joints, this.surface.weights, matrices);
  }

  point(i: number): V {
    return this.middle(this.points, i);
  }

  normal(i: number): V {
    const p = this.point(i), tip = this.middle(this.tips, i);
    return unit([tip[0] - p[0], tip[1] - p[1], tip[2] - p[2]]);
  }

  private middle(list: Float32Array, i: number): V {
    if (i < this.count) return [list[i * 3]!, list[i * 3 + 1]!, list[i * 3 + 2]!];
    const out: V = [0, 0, 0];
    for (const c of this.corners(i - this.count)) for (let k = 0; k < 3; k++) out[k]! += list[c * 3 + k]! / 3;
    return out;
  }

  eachSeen(tell: (p: V) => void): void {
    for (let i = 0; i < this.seen.length; i++) if (this.seen[i]) tell(this.middle(this.surface.positions, i));
  }

  unseen(rim: Near): number[] {
    const out: number[] = [];
    for (let t = 0; t < this.surface.indices.length / 3; t++) {
      const spots = [...this.corners(t), this.count + t];
      if (spots.every((i) => !this.seen[i] && (this.poked[i] || !rim.has(this.middle(this.surface.positions, i))))) out.push(t);
    }
    return out;
  }
}

/** Rechtuit, en vier kringen eromheen, tot bijna langs de huid: ook door een wijde kraag kijk je schuin naar binnen. */
const FAN: V[] = [[0, 0, 1], ...ring(25, 6), ...ring(48, 10), ...ring(68, 14), ...ring(83, 16)];
const NARROW: V[] = [[0, 0, 1], ...ring(45, 8)];

class Look {
  constructor(
    private readonly cloth: TriangleTree,
    private readonly body: TriangleTree,
    private readonly placed: Float32Array,
    private readonly made: Cloth,
    private readonly near: (a: number, b: number) => boolean,
    private readonly skip: Uint8Array,
  ) {}

  /** Is deze plek bedekt, hoort hij te zien te zijn, of steekt hij per ongeluk door de stof? */
  at(p: V, n: V, bone: number): "covered" | "seen" | "poking" {
    const [side, up] = across(n);
    const start: V = [p[0] - n[0] * SLACK, p[1] - n[1] * SLACK, p[2] - n[2] * SLACK];
    const above: V = [p[0] + n[0] * SLACK, p[1] + n[1] * SLACK, p[2] + n[2] * SLACK];
    const open = FAN.some((f) => {
      const d = mix(f, side, up, n);
      // Zit er een ander stuk lijf voor, dan zie je dat en niet deze plek.
      return this.stopped(start, d, FAR) < 0 && this.body.ray(...above, ...d, FAR) < 0;
    });
    // Huid die gelijk ligt met de stof telt als bedekt, maar prikt er in beeld wel doorheen.
    if (this.resting(p, n, bone)) return "poking";
    if (!open) return "covered";
    return this.pokes(p, n, side, up, bone) ? "poking" : "seen";
  }

  /** Steekt de huid hier door de stof? Dan ligt er vlak onder de huid stof van hetzelfde lichaamsdeel, naar alle kanten. */
  private pokes(p: V, n: V, side: V, up: V, bone: number): boolean {
    const start: V = [p[0] + n[0] * SLACK, p[1] + n[1] * SLACK, p[2] + n[2] * SLACK];
    const inside: V = [p[0] - n[0] * SLACK, p[1] - n[1] * SLACK, p[2] - n[2] * SLACK];
    const down: V = [-n[0], -n[1], -n[2]];
    return NARROW.every((f) => {
      const d = mix(f, side, up, down);
      const reach = this.stopped(start, d, DEEP, bone);
      if (reach < 0) return false;
      // Komt de straal eerst aan de andere kant het lijf uit, dan is het stof van iets anders.
      const out = this.body.ray(...inside, ...d, DEEP);
      return out < 0 || reach < out + 2 * SLACK;
    });
  }

  /**
   * Ligt de huid vlak boven op de stof? Nodig bij vingertoppen en plooien, waar een schuine straal het lijf al uit is
   * voor hij de stof raakt. Naast een zoom ligt de dichtste stof opzij en niet eronder, dus die huid telt niet mee.
   */
  private resting(p: V, n: V, bone: number): boolean {
    const hit = this.cloth.closest(...p, SKIM, this.skip[bone]);
    if (!hit) return false;
    const { made, placed } = this;
    const { doubleSided, solid, first } = made.parts[made.part[hit.tri]!]!;
    const corners = [0, 1, 2].map((k) => made.indices[hit.tri * 3 + k]!);
    if (!this.near(bone, made.bone[corners[0]!]!) || (solid !== "solid" && !solid(hit.tri - first, hit.v, hit.w))) return false;
    const [a, b, c] = corners.map((i): V => [placed[i * 3]!, placed[i * 3 + 1]!, placed[i * 3 + 2]!]) as [V, V, V];
    const front = unit(cross(minus(b, a), minus(c, a)));
    const up = unit(minus(p, [hit.x, hit.y, hit.z]));
    const lean = dot(up, front);
    // Dubbelzijdige stof kan met de binnenkant naar buiten getekend zijn; dan beslist de huid wat boven is.
    const above = dot(up, n);
    // Stof met een zichtbare kant die naar binnen kijkt laat niets zien als de huid weg is.
    if (!doubleSided && lean <= 0) return false;
    return above > 0.7 || (above > 0.2 && Math.abs(lean) > 0.7);
  }

  /** Afstand tot de eerste stof die het zicht echt tegenhoudt, of -1. */
  private stopped(from: V, d: V, reach: number, bone?: number): number {
    const { cloth, placed, made } = this;
    let gone = 0;
    for (let tries = 0; tries < 40 && gone < reach; tries++) {
      const distance = cloth.ray(from[0] + d[0] * gone, from[1] + d[1] * gone, from[2] + d[2] * gone, ...d, reach - gone);
      if (distance < 0) return -1;
      const { tri, v, w } = cloth.struck;
      gone += distance;
      if (this.solid(tri, v, w, d, bone === undefined ? 1 : -1, placed) && (bone === undefined || this.near(bone, made.bone[made.indices[tri * 3]!]!))) return gone;
      gone += 1e-5;
    }
    return -1;
  }

  /** `way` is 1 als de straal naar de kijker toe gaat en -1 als hij van de kijker af gaat. */
  private solid(tri: number, v: number, w: number, d: V, way: number, p: Float32Array): boolean {
    const { made } = this;
    const part = made.part[tri]!;
    const { doubleSided, solid, first } = made.parts[part]!;
    if (!doubleSided) {
      const [a, b, c] = [made.indices[tri * 3]! * 3, made.indices[tri * 3 + 1]! * 3, made.indices[tri * 3 + 2]! * 3] as V;
      const e: V = [p[b]! - p[a]!, p[b + 1]! - p[a + 1]!, p[b + 2]! - p[a + 2]!];
      const f: V = [p[c]! - p[a]!, p[c + 1]! - p[a + 1]!, p[c + 2]! - p[a + 2]!];
      // Van stof met maar een zichtbare kant zie je de achterkant niet.
      if ((dot(cross(e, f), d)) * way <= 0) return false;
    }
    return solid === "solid" || solid(tri - first, v, w);
  }
}

type Cloth = {
  points: Float32Array;
  joints: Uint16Array;
  weights: Float32Array;
  indices: Uint32Array;
  bone: Uint16Array;
  /** Per driehoek het nummer in `parts`. */
  part: Uint16Array;
  parts: { doubleSided: boolean; solid: Solid | "solid"; first: number }[];
};

async function gatherCloth(worn: Layer[], warnings: string[]): Promise<Cloth> {
  const masks = new Map();
  const used: Surface[] = [];
  const parts: Cloth["parts"] = [];
  let first = 0;
  for (const { surfaces, materials } of worn) {
    for (const surface of surfaces) {
      const material = materials[surface.material]!;
      const solid = await solidity(surface, material, masks);
      if (solid === "unknown") {
        warnings.push(`We could not read the picture of ${material.name}, so the skin under it stays.`);
        continue;
      }
      used.push(surface);
      parts.push({ doubleSided: material.doubleSided, solid, first });
      first += surface.indices.length / 3;
    }
  }
  const joints = join(used.map((s) => s.joints), Uint16Array), weights = join(used.map((s) => s.weights));
  const bone = new Uint16Array(joints.length / 4);
  for (let i = 0; i < bone.length; i++) {
    let best = 0;
    for (let k = 1; k < 4; k++) if (weights[i * 4 + k]! > weights[i * 4 + best]!) best = k;
    bone[i] = joints[i * 4 + best]!;
  }
  const part = new Uint16Array(first);
  parts.forEach((p, i) => part.fill(i, p.first));
  return { points: join(used.map((s) => s.positions)), joints, weights, indices: joinIndices(used), bone, part, parts };
}

function join(lists: Float32Array[]): Float32Array;
function join(lists: Uint16Array[], kind: Uint16ArrayConstructor): Uint16Array;
function join(lists: (Float32Array | Uint16Array)[], kind: Float32ArrayConstructor | Uint16ArrayConstructor = Float32Array): Float32Array | Uint16Array {
  const out = new kind(lists.reduce((sum, list) => sum + list.length, 0));
  let at = 0;
  for (const list of lists) {
    out.set(list, at);
    at += list.length;
  }
  return out;
}

function joinIndices(surfaces: Surface[]): Uint32Array {
  const out = new Uint32Array(surfaces.reduce((sum, s) => sum + s.indices.length, 0));
  let at = 0, points = 0;
  for (const { indices, positions } of surfaces) {
    for (const i of indices) out[at++] = i + points;
    points += positions.length / 3;
  }
  return out;
}

/** Horen twee botten bij hetzelfde lichaamsdeel? Zo telt een hand op een broek niet als huid die door de broek steekt. */
function kinship(bones: Bone[]): (a: number, b: number) => boolean {
  // Vingers, tenen, haar en rokbotten tellen als het lichaamsdeel waar ze aan vastzitten.
  const main = bones.map((_, i) => i);
  bones.forEach(({ human, parent }, i) => {
    if (parent >= 0 && (!human || /Thumb|Index|Middle|Ring|Little|Toes|Eye|jaw/.test(human))) main[i] = main[parent]!;
  });
  const above = main.map((m) => (bones[m]!.parent < 0 ? -1 : main[bones[m]!.parent]!));
  return (a, b) => main[a] === main[b] || above[a] === main[b] || above[b] === main[a];
}

/**
 * Handen raken elkaar, een hand ligt op een heup en voeten staan tegen elkaar. De dichtste stof is dan van iets anders.
 * `own` zegt bij welke arm of welk been een bot hoort, `skip` welke stof een onderarm of onderbeen overslaat.
 */
function limbsOf(bones: Bone[]): { own: Uint8Array; skip: Uint8Array } {
  const own = new Uint8Array(bones.length).fill(16), skip = new Uint8Array(bones.length);
  const limb = (upper: string, lower: string, mine: number, others: number) => {
    below(bones, upper).forEach((yes, i) => yes && (own[i] = mine));
    below(bones, lower).forEach((yes, i) => yes && (skip[i] = others));
  };
  limb("leftUpperArm", "leftLowerArm", 1, 2 + 4 + 8 + 16);
  limb("rightUpperArm", "rightLowerArm", 2, 1 + 4 + 8 + 16);
  // Over een onderbeen kan ook een rok of jas hangen, dus die stof telt daar wel mee.
  limb("leftUpperLeg", "leftLowerLeg", 4, 1 + 2 + 8);
  limb("rightUpperLeg", "rightLowerLeg", 8, 1 + 2 + 4);
  return { own, skip };
}

/** Welke botten zijn het genoemde bot, of hangen eronder? */
function below(bones: Bone[], name: string): Uint8Array {
  const out = new Uint8Array(bones.length);
  bones.forEach(({ human, parent }, i) => (out[i] = human === name || (parent >= 0 && out[parent]) ? 1 : 0));
  return out;
}

/** Ligt er binnen een vaste afstand een punt? */
class Near {
  private readonly cells = new Map<string, V[]>();
  constructor(private readonly reach: number) {}

  private cell = (p: V) => p.map((value) => Math.floor(value / this.reach)) as V;

  add(p: V): void {
    const key = this.cell(p).join();
    const list = this.cells.get(key);
    if (list) list.push(p);
    else this.cells.set(key, [p]);
  }

  has(p: V): boolean {
    const [x, y, z] = this.cell(p);
    for (let i = x - 1; i <= x + 1; i++)
      for (let j = y - 1; j <= y + 1; j++)
        for (let k = z - 1; k <= z + 1; k++)
          if (this.cells.get(`${i},${j},${k}`)?.some((q) => Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]) < this.reach)) return true;
    return false;
  }
}

function ring(degrees: number, count: number): V[] {
  const angle = (degrees * Math.PI) / 180;
  return Array.from({ length: count }, (_, i) => {
    const round = (i / count) * 2 * Math.PI;
    return [Math.sin(angle) * Math.cos(round), Math.sin(angle) * Math.sin(round), Math.cos(angle)];
  });
}

const minus = (a: V, b: V): V => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a: V, b: V) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a: V, b: V): V => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = (v: V): V => {
  const length = Math.hypot(...v) || 1;
  return [v[0] / length, v[1] / length, v[2] / length];
};
const across = (n: V): [V, V] => {
  const side = unit(cross(Math.abs(n[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0], n));
  return [side, cross(n, side)];
};
const mix = (f: V, side: V, up: V, n: V): V => [
  side[0] * f[0] + up[0] * f[1] + n[0] * f[2],
  side[1] * f[0] + up[1] * f[1] + n[1] * f[2],
  side[2] * f[0] + up[2] * f[1] + n[2] * f[2],
];
