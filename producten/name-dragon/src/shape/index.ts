import type { Generator, Model, Part, Values } from "../model";
import { rotation } from "../check/motion";
import type { Matrix } from "../check/tree";
import { buildHead, buildTip } from "./ends";
import { MAX_ANGLE } from "./joint";
import { scope, type Solid } from "./kernel";
import { buildLink, linkLength, type Kind, type Point } from "./link";
import { readName } from "./name";
import { tidy, type Tidied } from "./tidy";

export { cleanName, MAX_NAME_LENGTH, readName, type Name } from "./name";
export { MAX_ANGLE } from "./joint";

/** Een gewricht. Alles achter `part` draait mee. */
export type DragonJoint = {
  part: string;
  /** De schakel ervoor, dichter bij de kop. */
  parent: string;
  /** Punt op de as, in de printstand. */
  origin: Point;
  axis: Point;
  /** Uiterste hoeken in graden. 0 is recht. */
  from: number;
  to: number;
  /** De hoek in de printstand. */
  rest: number;
};

export type Dragon = Model & {
  /** Van kop naar staart. */
  joints: DragonJoint[];
  /** Per onderdeel de driehoeken van letters en ogen, als begin en aantal in `indices`. */
  accents: Record<string, [number, number][]>;
  /** Hetzelfde voor stekels, horens, vinnen en poten. */
  trims: Record<string, [number, number][]>;
  /** Breedte, diepte en hoogte in de printstand, in mm. */
  size: Point;
  /** Lengte als hij recht ligt, in mm. */
  length: number;
};

export type DragonGenerator = Omit<Generator, "build"> & { build(values: Values): Dragon };

/** Zoveel mag een gewricht in de printstand gebogen liggen. */
const MAX_REST = 21;
/** Minstens zoveel schakels tussen de voor- en achterpoten, ook bij een korte naam. */
const SHORTEST_BODY = 6;

const BODY = "#2f8f83", HEAD = "#267a70";

type Run = [number, number];
type Mesh = { positions: Float32Array; indices: Uint32Array; accents: Run[]; trims: Run[] };
type Piece = { name: string; color: string; mesh: Mesh; length: number };

const cache = new Map<string, Mesh>();
const CACHE_LIMIT = 300;

function cached(key: string, build: () => { body: Solid; accents: Solid[]; trims: Solid[] }): Mesh {
  const known = cache.get(key);
  if (known) return known;
  const mesh = scope((): Mesh => {
    const { body, accents, trims } = build();
    let clean = finish(body, [accents, trims], 0.01);
    // Blijft er een plat driehoekje over, dan lukt het bijna altijd met iets andere afronding.
    for (const tolerance of [0.006, 0.015, 0.003, 0.02]) {
      if (clean.flat === 0) break;
      const other = finish(body, [accents, trims], tolerance);
      if (other.flat < clean.flat) clean = other;
    }
    const run = (tag: number): Run[] => {
      const first = clean.tags.indexOf(tag);
      return first < 0 ? [] : [[first * 3, (clean.tags.lastIndexOf(tag) - first + 1) * 3]];
    };
    return { positions: clean.positions, indices: clean.indices, accents: run(1), trims: run(2) };
  });
  if (cache.size >= CACHE_LIMIT) cache.delete(cache.keys().next().value!);
  cache.set(key, mesh);
  return mesh;
}

/** Haalt de driehoeken op, met per driehoek 0 voor het lijf en daarna het nummer van de groep plus één. */
function finish(body: Solid, groups: Solid[][], tolerance: number): Tidied {
  const { vertProperties, triVerts, runIndex, runOriginalID } = body.simplify(tolerance).getMesh();
  const tags = new Uint8Array(triVerts.length / 3);
  groups.forEach((group, tag) => {
    const ids = new Set(group.map((solid) => solid.originalID()));
    runOriginalID.forEach((id, i) => {
      if (ids.has(id)) tags.fill(tag + 1, runIndex[i]! / 3, runIndex[i + 1]! / 3);
    });
  });
  // Door afronding kan de onderkant een haartje naast 0 uitkomen. Op het bed moet hij echt vlak zijn.
  for (let i = 2; i < vertProperties.length; i += 3) if (Math.abs(vertProperties[i]!) < 0.02) vertProperties[i] = 0;
  return tidy({ positions: vertProperties, indices: triVerts, tags });
}

/** De schakels tussen kop en staart: nek, voorpoten, naam, achterpoten en staart. */
function plan(links: string[], tail: number): { kind: Kind; name: string; sign?: string }[] {
  const spare = Math.max(0, SHORTEST_BODY - links.length);
  const before = Math.floor(spare / 2);
  const middle = [...Array<string>(before).fill(" "), ...links, ...Array<string>(spare - before).fill(" ")];
  let letters = 0, blanks = 0;
  return [
    { kind: "blank", name: "Neck 1" },
    { kind: "blank", name: "Neck 2" },
    { kind: "legs", name: "Front legs" },
    ...middle.map((sign) => sign === " "
      ? { kind: "blank" as const, name: `Body ${++blanks}` }
      : { kind: "letter" as const, name: `Letter ${++letters}`, sign }),
    { kind: "legs", name: "Back legs" },
    ...Array.from({ length: tail }, (_, i) => ({ kind: "blank" as const, name: `Tail ${i + 1}` })),
  ];
}

/** Legt de gewrichten op een spiraal met de staart binnenin. Geeft de plek van elk gewricht en de richting per stuk. */
function coil(lengths: number[], spacing: number): { pins: [number, number][]; angles: number[] } {
  for (let inner = 20; ; inner += 1) {
    const at = (turn: number): [number, number] => {
      const r = inner + (spacing * turn) / (2 * Math.PI);
      return [r * Math.cos(turn), r * Math.sin(turn)];
    };
    let turn = 0;
    const pins = [at(0)];
    // Van staart naar kop, steeds het punt op de spiraal dat precies één schakel verder ligt.
    for (const length of [...lengths].reverse()) {
      const from = pins[0]!;
      let low = turn, high = turn + 1.5;
      for (let i = 0; i < 50; i++) {
        const middle = (low + high) / 2, [x, y] = at(middle);
        if (Math.hypot(x - from[0], y - from[1]) < length) low = middle;
        else high = middle;
      }
      turn = low;
      pins.unshift(at(turn));
    }
    const angles = lengths.map((_, i) => Math.atan2(pins[i + 1]![1] - pins[i]![1], pins[i + 1]![0] - pins[i]![0]));
    // Kop en staartpunt liggen recht achter hun buurman, met een halve bocht.
    const rests = angles.slice(1).map((angle, i) => bend(angles[i]!, angle));
    if (rests.every((angle) => Math.abs(angle) <= MAX_REST)) return { pins, angles };
  }
}

function bend(from: number, to: number): number {
  const degrees = ((to - from) * 180) / Math.PI;
  return degrees - 360 * Math.round(degrees / 360);
}

export function createDragon(name: string): DragonGenerator {
  return {
    id: "name-dragon",
    name: "Name Dragon",
    settings: [
      { key: "size", label: "Size", min: 80, max: 140, step: 5, default: 100, unit: "%" },
      { key: "tail", label: "Tail length", min: 5, max: 12, step: 1, default: 8 },
      { key: "clearance", label: "Joint gap", min: 0.3, max: 0.6, step: 0.05, default: 0.4, unit: "mm" },
    ],
    build: (values) => build(name, values),
  };
}

function build(text: string, values: Values): Dragon {
  const { links, problem } = readName(text);
  if (problem) throw new Error(problem);
  const scale = values.size! / 100, clearance = values.clearance!, tail = Math.round(values.tail!);
  const middle = plan(links, tail);
  /** De staart loopt taps toe. */
  const sizes = Array.from({ length: middle.length + 1 }, (_, i) => {
    const into = Math.max(0, i - (middle.length - tail)) / tail;
    return Number((scale * (1 - 0.36 * into)).toFixed(4));
  });

  const pieces: Piece[] = [
    { name: "Head", color: HEAD, length: 0, mesh: cached(`head ${sizes[0]} ${clearance}`, () => buildHead(sizes[0]!, clearance)) },
    ...middle.map(({ kind, name, sign }, i): Piece => {
      const front = sizes[i]!, back = sizes[i + 1]!;
      return {
        name, color: BODY, length: linkLength(front, back, clearance),
        mesh: cached(`${kind} ${sign} ${front} ${back} ${clearance}`, () => buildLink({ kind, sign, front, back, clearance })),
      };
    }),
    {
      name: "Tail tip", color: BODY, length: 0,
      mesh: cached(`tip ${sizes.at(-1)} ${clearance}`, () => buildTip(sizes.at(-1)!, clearance)),
    },
  ];

  const { pins, angles } = coil(pieces.slice(1, -1).map((piece) => piece.length), 42 * scale);
  const half = (MAX_REST * Math.PI) / 360;
  const turnAt = (i: number) => (bend(angles[i]!, angles[i + 1]!) >= 0 ? half : -half);
  const headings = [angles[0]! - turnAt(0) * 0.6, ...angles, angles.at(-1)! + turnAt(angles.length - 2)];
  const places = pieces.map((_, i) => pins[Math.max(0, i - 1)]!);

  const placed = pieces.map((piece, i) => place(piece.mesh.positions, headings[i]!, places[i]!));
  const low = [Infinity, Infinity, Infinity], high = [-Infinity, -Infinity, -Infinity];
  for (const positions of placed) {
    for (let i = 0; i < positions.length; i++) {
      const k = i % 3, value = positions[i]!;
      if (value < low[k]!) low[k] = value;
      if (value > high[k]!) high[k] = value;
    }
  }
  const cx = Math.fround((low[0]! + high[0]!) / 2), cy = Math.fround((low[1]! + high[1]!) / 2);

  const parts = pieces.map((piece, i): Part => ({
    name: piece.name,
    color: piece.color,
    positions: place(piece.mesh.positions, headings[i]!, [places[i]![0] - cx, places[i]![1] - cy]),
    indices: piece.mesh.indices.slice(),
  }));
  const joints = pieces.slice(1).map((piece, i): DragonJoint => ({
    part: piece.name,
    parent: pieces[i]!.name,
    origin: [pins[i]![0] - cx, pins[i]![1] - cy, 0],
    axis: [0, 0, 1],
    from: -MAX_ANGLE,
    to: MAX_ANGLE,
    rest: bend(headings[i]!, headings[i + 1]!),
  }));
  return {
    parts,
    joints,
    accents: runsPerPart(pieces, "accents"),
    trims: runsPerPart(pieces, "trims"),
    size: [high[0]! - low[0]!, high[1]! - low[1]!, high[2]! - low[2]!],
    length: pieces.reduce((sum, piece) => sum + piece.length, 0) + extent(pieces[0]!.mesh, -1) + extent(pieces.at(-1)!.mesh, 1),
  };
}

function runsPerPart(pieces: Piece[], kind: "accents" | "trims"): Record<string, Run[]> {
  return Object.fromEntries(pieces.filter((p) => p.mesh[kind].length > 0).map((p) => [p.name, p.mesh[kind].map(([a, b]): Run => [a, b])]));
}

function extent(mesh: Mesh, side: 1 | -1): number {
  let most = 0;
  for (let i = 0; i < mesh.positions.length; i += 3) most = Math.max(most, side * mesh.positions[i]!);
  return most;
}

function place(positions: Float32Array, heading: number, [x, y]: [number, number]): Float32Array {
  const c = Math.cos(heading), s = Math.sin(heading);
  const result = new Float32Array(positions.length);
  for (let i = 0; i < positions.length; i += 3) {
    result[i] = c * positions[i]! - s * positions[i + 1]! + x;
    result[i + 1] = s * positions[i]! + c * positions[i + 1]! + y;
    result[i + 2] = positions[i + 2]!;
  }
  return result;
}

const STILL: Matrix = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];

function multiply(a: Matrix, b: Matrix): Matrix {
  const result: number[] = [];
  for (let row = 0; row < 3; row++) {
    for (let column = 0; column < 4; column++) {
      let sum = column === 3 ? a[row * 4 + 3]! : 0;
      for (let k = 0; k < 3; k++) sum += a[row * 4 + k]! * b[k * 4 + column]!;
      result.push(sum);
    }
  }
  return result;
}

/**
 * Waar elk onderdeel heen gaat bij deze hoeken, één per gewricht van kop naar staart. 0 is recht.
 * Een matrix is drie rijen van vier getallen, vanaf de printstand. De kop blijft liggen.
 */
export function poseDragon(dragon: Dragon, angles: number[]): Record<string, Matrix> {
  const first = dragon.joints[0]!.parent;
  const result: Record<string, Matrix> = { [first]: STILL };
  dragon.joints.forEach((joint, i) => {
    const angle = Math.min(joint.to, Math.max(joint.from, angles[i] ?? 0));
    result[joint.part] = multiply(result[joint.parent]!, rotation(joint.origin, joint.axis, angle - joint.rest));
  });
  return result;
}
