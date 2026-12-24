import { checkModel, rotation } from "../check";
import { readSurface } from "../check/mesh";
import { Tree, type Matrix } from "../check/tree";
import { wallMeter } from "../check/wall";
import { readStl } from "../export/readStl";
import type { Part, Values } from "../model";
import type { Dragon } from "./index";

/** Twee lijnen van een spuitmond van 0,4 mm. Dunner is geen stevige wand. */
export const MIN_WALL = 0.8;
/** Kleinste ruimte in elke stand van het gewricht, gelijk aan de grens in motion.test.ts. */
export const MIN_MOVING_CLEARANCE = 0.25;
/** Om de zoveel graden wordt elk gewricht nagemeten, van uiterst links naar uiterst rechts. */
const BEND_STEP = 5;
/** Binnen 1,5 mm schuiven moet een schakel tegen zijn buurman stuiten. Bij 0,6 is het bijna altijd raak. */
const STOPS = [0.6, 0.9, 1.2, 1.5, 0.3];

export type Inspection = {
  /** Alles in orde. Zonder dit geeft de pagina geen bestand mee. */
  ok: boolean;
  problems: string[];
  /** Losse lichamen in het bestand, en hoeveel het er horen te zijn. */
  bodies: number;
  expected: number;
  /** Dunste wand van het lijf en van de letters, in mm. */
  wall?: number;
  letterWall?: number;
  /** Kleinste ruimte tussen losse delen zoals geprint, in mm. */
  clearance?: number;
  /** Zoveel ruimte is er minstens over de hele buiging. Meer dan de grens wordt niet nagemeten. */
  movingClearance: number;
  triangles: number;
};

/**
 * Keurt de bytes die de gebruiker krijgt, niet het model waar ze uit komen. Dit is rekenwerk aan de vorm:
 * of een print ook echt beweegt, hangt af van printer en materiaal en is hiermee niet bewezen.
 */
export function inspectFile(bytes: ArrayBuffer, dragon: Dragon, values: Values): Inspection {
  const problems: string[] = [];
  const whole = readStl(bytes);
  const surface = readSurface(whole, { flatHeight: 1e-4, crackWidth: 0.001 });
  const result: Inspection = {
    ok: false, problems, bodies: surface.shells.length, expected: dragon.parts.length,
    movingClearance: MIN_MOVING_CLEARANCE, triangles: whole.indices.length / 3,
  };
  if (surface.shells.length !== dragon.parts.length) {
    problems.push(`The file has ${surface.shells.length} separate bodies, ${dragon.parts.length} were expected.`);
    return result;
  }
  // De delen staan in het bestand in dezelfde volgorde als in het model.
  const parts = surface.shells.map((shell, i): Part => ({
    name: dragon.parts[i]!.name, color: dragon.parts[i]!.color,
    positions: Float32Array.from(shell.triangles), indices: Uint32Array.from({ length: shell.triangles.length / 3 }, (_, k) => k),
  }));
  const still = checkModel({ parts }, { minClearance: values.clearance! - 0.01 });
  problems.push(...still.issues.map((issue) => issue.message));
  result.clearance = still.clearance;
  if (!still.ok) return result;

  parts.forEach((part, i) => {
    let low = Infinity;
    for (let k = 2; k < part.positions.length; k += 3) low = Math.min(low, part.positions[k]!);
    if (Math.abs(low) >= 0.001) problems.push(`${part.name} does not lie flat on the bed.`);
    const isLetter = letterTriangles(dragon, i, part), thinnest = wallMeter(part);
    const wall = thinnest((t) => !isLetter(t));
    const letter = part.name.startsWith("Letter") ? thinnest(isLetter) : undefined;
    result.wall = least(result.wall, wall?.thickness);
    result.letterWall = least(result.letterWall, letter?.thickness);
    for (const found of [wall, letter]) {
      if (found && found.thickness < MIN_WALL) problems.push(`${part.name} has a wall of only ${found.thickness.toFixed(2)} mm.`);
    }
  });

  const trees = parts.map((part) => new Tree(Float64Array.from(part.positions)));
  dragon.joints.forEach((joint, i) => {
    const holder = trees[i]!, loose = trees[i + 1]!, copy = loose.clone();
    for (let angle = joint.from; angle <= joint.to; angle += BEND_STEP) {
      copy.moveFrom(loose, rotation(joint.origin, joint.axis, angle - joint.rest));
      // Alleen zoeken binnen de grens. Precies meten hoeveel ruimte er over is, kost twee keer zoveel tijd als al het andere samen.
      const { distance } = holder.distance(copy, MIN_MOVING_CLEARANCE);
      result.movingClearance = Math.min(result.movingClearance, distance);
      if (distance < MIN_MOVING_CLEARANCE - 0.001) problems.push(`${joint.parent} and ${joint.part} are ${distance.toFixed(2)} mm apart when bent ${angle}°.`);
    }
    // Schuift hij recht opzij, omhoog of omlaag weg zonder iets te raken, dan zit hij niet vast.
    // Alleen de vlakken rond het gewricht: minder vlakken kan het vasthouden nooit beter laten lijken.
    const reach = 9 * (values.size! / 100);
    const grip = around(parts[i]!, joint.origin, reach), core = around(parts[i + 1]!, joint.origin, reach), near = core.clone();
    const ways = [...Array.from({ length: 8 }, (_, k) => [Math.cos((k * Math.PI) / 4), Math.sin((k * Math.PI) / 4), 0]), [0, 0, 1], [0, 0, -1]];
    for (const [x, y, z] of ways) {
      const held = STOPS.some((away) => {
        near.moveFrom(core, [1, 0, 0, x! * away, 0, 1, 0, y! * away, 0, 0, 1, z! * away] satisfies Matrix);
        return grip.distance(near, 0.01).distance === 0;
      });
      if (!held) {
        problems.push(`${joint.part} is not held by ${joint.parent}.`);
        break;
      }
    }
  });
  result.ok = problems.length === 0;
  return result;
}

function around(part: Part, [x, y]: readonly number[], reach: number): Tree {
  const { positions: p } = part, kept: number[] = [];
  for (let t = 0; t < p.length; t += 9) {
    const far = [x!, y!].some((middle, k) => {
      const values = [p[t + k]! - middle, p[t + 3 + k]! - middle, p[t + 6 + k]! - middle];
      return Math.min(...values) > reach || Math.max(...values) < -reach;
    });
    if (!far) for (let k = 0; k < 9; k++) kept.push(p[t + k]!);
  }
  return new Tree(Float64Array.from(kept));
}

const least = (a: number | undefined, b: number | undefined) => (a === undefined ? b : b === undefined ? a : Math.min(a, b));

/** Welke driehoeken uit het bestand bij de letter horen. Het bestand kan er een paar minder hebben, dus op plek zoeken. */
function letterTriangles(dragon: Dragon, index: number, part: Part): (triangle: number) => boolean {
  const { name, positions, indices } = dragon.parts[index]!;
  const key = (x: number, y: number, z: number) => `${Math.round(x * 500)},${Math.round(y * 500)},${Math.round(z * 500)}`;
  const middle = (p: Float32Array, a: number, b: number, c: number) =>
    key(...([0, 1, 2].map((k) => (p[a * 3 + k]! + p[b * 3 + k]! + p[c * 3 + k]!) / 3) as [number, number, number]));
  const letter = new Set<string>();
  for (const [start, count] of dragon.accents[name] ?? []) {
    for (let i = start; i < start + count; i += 3) letter.add(middle(positions, indices[i]!, indices[i + 1]!, indices[i + 2]!));
  }
  return (t) => letter.has(middle(part.positions, t * 3, t * 3 + 1, t * 3 + 2));
}
