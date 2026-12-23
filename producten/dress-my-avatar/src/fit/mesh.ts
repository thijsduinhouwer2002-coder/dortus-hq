import type { Bone, Figure, Kind } from "../model";

/** Alle vlakken van een soort als een geheel. Punten op dezelfde plek zijn een punt, ook over naden heen. */
export type Mesh = {
  count: number;
  positions: Float64Array;
  normals: Float64Array;
  /** Oppervlak dat bij elk punt hoort. */
  areas: Float64Array;
  indices: Uint32Array;
  joints: Uint16Array;
  weights: Float64Array;
  /** Buren van punt i: `links[from[i]]` tot `links[from[i + 1]]`. */
  from: Uint32Array;
  links: Uint32Array;
  /** Per vlak (nummer in `figure.surfaces`) het punt hier voor elk punt daar, -1 als geen driehoek het gebruikt. */
  origin: { surface: number; map: Int32Array }[];
};

export function gather(figure: Figure, kinds: readonly Kind[]): Mesh {
  const seen = new Map<string, number>();
  const positions: number[] = [];
  const joints: number[] = [];
  const weights: number[] = [];
  const indices: number[] = [];
  const origin: Mesh["origin"] = [];
  figure.surfaces.forEach((surface, number) => {
    if (!kinds.includes(surface.kind)) return;
    const map = new Int32Array(surface.positions.length / 3).fill(-1);
    const p = surface.positions;
    for (let t = 0; t + 2 < surface.indices.length; t += 3) {
      const corner = [0, 0, 0];
      for (let c = 0; c < 3; c++) {
        const i = surface.indices[t + c];
        if (map[i] < 0) {
          const key = `${Math.round(p[i * 3] * 2e4)},${Math.round(p[i * 3 + 1] * 2e4)},${Math.round(p[i * 3 + 2] * 2e4)}`;
          let at = seen.get(key);
          if (at === undefined) {
            at = positions.length / 3;
            seen.set(key, at);
            positions.push(p[i * 3], p[i * 3 + 1], p[i * 3 + 2]);
            let sum = 0;
            for (let k = 0; k < 4; k++) sum += surface.weights[i * 4 + k] || 0;
            for (let k = 0; k < 4; k++) {
              joints.push(surface.joints[i * 4 + k] || 0);
              weights.push(sum > 0 ? (surface.weights[i * 4 + k] || 0) / sum : 0);
            }
          }
          map[i] = at;
        }
        corner[c] = map[i];
      }
      if (corner[0] !== corner[1] && corner[1] !== corner[2] && corner[0] !== corner[2]) indices.push(...corner);
    }
    origin.push({ surface: number, map });
  });
  const count = positions.length / 3;
  const mesh: Mesh = {
    count,
    positions: Float64Array.from(positions),
    normals: new Float64Array(count * 3),
    areas: new Float64Array(count),
    indices: Uint32Array.from(indices),
    joints: Uint16Array.from(joints),
    weights: Float64Array.from(weights),
    ...neighbours(count, indices),
    origin,
  };
  normalsOf(mesh.positions, mesh.indices, mesh.normals, mesh.areas);
  return mesh;
}

function neighbours(count: number, indices: number[]): { from: Uint32Array; links: Uint32Array } {
  const sets: Set<number>[] = Array.from({ length: count }, () => new Set());
  for (let t = 0; t < indices.length; t += 3)
    for (let c = 0; c < 3; c++) {
      const a = indices[t + c];
      const b = indices[t + ((c + 1) % 3)];
      sets[a].add(b);
      sets[b].add(a);
    }
  const from = new Uint32Array(count + 1);
  for (let i = 0; i < count; i++) from[i + 1] = from[i] + sets[i].size;
  const links = new Uint32Array(from[count]);
  sets.forEach((set, i) => {
    let at = from[i];
    for (const j of set) links[at++] = j;
  });
  return { from, links };
}

/** Gladde normalen, gewogen naar oppervlak. */
export function normalsOf(p: ArrayLike<number>, indices: ArrayLike<number>, out: Float64Array, areas?: Float64Array): void {
  out.fill(0);
  areas?.fill(0);
  for (let t = 0; t < indices.length; t += 3) {
    const a = indices[t] * 3;
    const b = indices[t + 1] * 3;
    const c = indices[t + 2] * 3;
    const ux = p[b] - p[a];
    const uy = p[b + 1] - p[a + 1];
    const uz = p[b + 2] - p[a + 2];
    const vx = p[c] - p[a];
    const vy = p[c + 1] - p[a + 1];
    const vz = p[c + 2] - p[a + 2];
    const x = uy * vz - uz * vy;
    const y = uz * vx - ux * vz;
    const z = ux * vy - uy * vx;
    const area = Math.sqrt(x * x + y * y + z * z) / 6;
    for (const i of [a, b, c]) {
      out[i] += x;
      out[i + 1] += y;
      out[i + 2] += z;
      if (areas) areas[i / 3] += area;
    }
  }
  for (let i = 0; i < out.length; i += 3) {
    const l = Math.hypot(out[i], out[i + 1], out[i + 2]) || 1;
    out[i] /= l;
    out[i + 1] /= l;
    out[i + 2] /= l;
  }
}

/** Voor elk bot het dichtstbijzijnde menselijke bot, zelf of hoger in de boom. -1 als er geen is. */
export function humanOf(bones: Bone[], known: (human: string) => boolean = () => true): Int32Array {
  const out = new Int32Array(bones.length).fill(-1);
  bones.forEach((bone, i) => {
    out[i] = bone.human && known(bone.human) ? i : bone.parent >= 0 ? out[bone.parent] : -1;
  });
  return out;
}

export const LEFT_ARM = 1;
export const RIGHT_ARM = 2;
export const NO_ARM = 4;
export const LEFT_LEG = 8;
export const RIGHT_LEG = 16;

const ARM = /^(left|right)(UpperArm|LowerArm|Hand|Thumb|Index|Middle|Ring|Little)/;
const LEG = /^(left|right)(UpperLeg|LowerLeg|Foot|Toes)/;

/** Bij welk lichaamsdeel elk punt duidelijk hoort, als bits. Twijfelgevallen krijgen geen bit. */
export function partsOf(mesh: Mesh, bones: Bone[]): Uint8Array {
  const human = humanOf(bones);
  const part = bones.map((_, i) => {
    const name = human[i] >= 0 ? (bones[human[i]].human ?? "") : "";
    const arm = ARM.exec(name);
    if (arm) return arm[1] === "left" ? 1 : 2;
    const leg = LEG.exec(name);
    if (leg) return leg[1] === "left" ? 3 : 4;
    return 0;
  });
  const out = new Uint8Array(mesh.count);
  const mass = [0, 0, 0, 0, 0];
  for (let i = 0; i < mesh.count; i++) {
    mass.fill(0);
    for (let k = 0; k < 4; k++) mass[part[mesh.joints[i * 4 + k]] ?? 0] += mesh.weights[i * 4 + k];
    const total = mass[0] + mass[1] + mass[2] + mass[3] + mass[4];
    if (total < 0.5) continue;
    if (mass[1] > 0.6) out[i] |= LEFT_ARM;
    if (mass[2] > 0.6) out[i] |= RIGHT_ARM;
    if (mass[1] + mass[2] < 0.1) out[i] |= NO_ARM;
    if (mass[3] > 0.6) out[i] |= LEFT_LEG;
    if (mass[4] > 0.6) out[i] |= RIGHT_LEG;
  }
  return out;
}

/** Welke delen van het lijf niet bij een stuk stof met deze bits kunnen horen. */
export function unlike(bits: number): number {
  let skip = 0;
  if (bits & LEFT_ARM) skip |= RIGHT_ARM | NO_ARM;
  if (bits & RIGHT_ARM) skip |= LEFT_ARM | NO_ARM;
  if (bits & NO_ARM) skip |= LEFT_ARM | RIGHT_ARM;
  if (bits & LEFT_LEG) skip |= RIGHT_LEG;
  if (bits & RIGHT_LEG) skip |= LEFT_LEG;
  return skip;
}

/** Bits die alle drie de hoeken van een driehoek hebben. */
export function triangleParts(mesh: Mesh, parts: Uint8Array): Uint8Array {
  const out = new Uint8Array(mesh.indices.length / 3);
  for (let t = 0; t < out.length; t++)
    out[t] = parts[mesh.indices[t * 3]] & parts[mesh.indices[t * 3 + 1]] & parts[mesh.indices[t * 3 + 2]];
  return out;
}
