import type { Matrix, Motion } from "../check";
import type { Part } from "../model";
import { BOX, COVER, type Assembly, type Step } from "./index";

/** Hulp voor de tests: alles hier meet aan de driehoeken zelf, niet aan de maten waarmee ze gemaakt zijn. */

export function place(part: Part, m: readonly number[]): Part {
  const positions = new Float32Array(part.positions.length);
  for (let i = 0; i < positions.length; i += 3) {
    const x = part.positions[i]!, y = part.positions[i + 1]!, z = part.positions[i + 2]!;
    for (let row = 0; row < 3; row++) {
      positions[i + row] = m[row * 4]! * x + m[row * 4 + 1]! * y + m[row * 4 + 2]! * z + m[row * 4 + 3]!;
    }
  }
  return { ...part, positions };
}

/** De stand van de deksel op het printbed, zo gedraaid en opgetild vanaf dicht. */
export function coverPose(assembly: Assembly, { turn, lift }: Step): Matrix {
  const m = assembly.closed[COVER]!;
  const c = Math.cos(turn), s = Math.sin(turn);
  return [0, 1, 2, 3].map((k) => c * m[k]! - s * m[k + 4]!)
    .concat([0, 1, 2, 3].map((k) => s * m[k]! + c * m[k + 4]!))
    .concat([0, 1, 2, 3].map((k) => m[k + 8]! + (k === 3 ? lift : 0)));
}

/** De hele weg van dicht naar los, in stappen van hooguit `degrees` graden en `mm` millimeter. */
export function openingMotion(assembly: Assembly, degrees: number, mm: number): Motion {
  const { path } = assembly;
  const poses: Motion["poses"] = [];
  const add = (step: Step) => poses.push({
    label: `${((step.turn * 180) / Math.PI).toFixed(1)}°, ${step.lift.toFixed(1)} mm`,
    parts: { [BOX]: assembly.closed[BOX]!, [COVER]: coverPose(assembly, step) },
  });
  add(path[0]!);
  for (let i = 1; i < path.length; i++) {
    const from = path[i - 1]!, to = path[i]!;
    const turn = to.turn - from.turn, lift = to.lift - from.lift;
    const count = Math.ceil(Math.max((Math.abs(turn) * 180) / Math.PI / degrees, Math.abs(lift) / mm));
    for (let k = 1; k <= count; k++) add({ turn: from.turn + (turn * k) / count, lift: from.lift + (lift * k) / count });
  }
  return { name: "Opening", poses };
}

/**
 * Hoe ver een onderdeel reikt vanaf de as, op een raster van hoeken en hoogtes. Per rasterpunt gaat
 * er een lijn recht van de as naar buiten. `far` is de buitenste wand, `near` de binnenste, 0 is niets.
 */
export function reach(part: Part, angles: number, heights: number[]): { near: Float64Array; far: Float64Array } {
  const near = new Float64Array(angles * heights.length), far = new Float64Array(angles * heights.length);
  const { positions: p, indices } = part;
  for (let t = 0; t < indices.length; t += 3) {
    const corners = [0, 1, 2].map((k) => {
      const i = indices[t + k]! * 3;
      return [p[i]!, p[i + 1]!, p[i + 2]!] as const;
    });
    const [a, b, c] = corners as [readonly [number, number, number], readonly [number, number, number], readonly [number, number, number]];
    const low = Math.min(a[2], b[2], c[2]), high = Math.max(a[2], b[2], c[2]);
    if (high <= heights[0]! || low >= heights[heights.length - 1]!) continue;
    const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]] as const, v = [c[0] - a[0], c[1] - a[1], c[2] - a[2]] as const;
    const nx = u[1] * v[2] - u[2] * v[1], ny = u[2] * v[0] - u[0] * v[2], nz = u[0] * v[1] - u[1] * v[0];
    // Hoeken gemeten vanaf de eerste hoek, zodat een driehoek over de naad goed gaat.
    const first = Math.atan2(a[1], a[0]);
    const offsets = corners.map(([x, y]) => {
      const d = Math.atan2(y, x) - first;
      return d - 2 * Math.PI * Math.round(d / (2 * Math.PI));
    });
    const step = (2 * Math.PI) / angles;
    // Iets ruimer dan de driehoek: een lijn precies op een rand mag niet door afronding wegvallen. `inside` beslist.
    const from = Math.ceil((first + Math.min(...offsets)) / step - 1e-3), to = Math.floor((first + Math.max(...offsets)) / step + 1e-3);
    for (let j = 0; j < heights.length; j++) {
      const z = heights[j]!;
      if (z < low || z > high) continue;
      for (let i = from; i <= to; i++) {
        const dx = Math.cos(i * step), dy = Math.sin(i * step);
        const down = nx * dx + ny * dy;
        if (Math.abs(down) < 1e-9) continue;
        const r = (nx * a[0] + ny * a[1] + nz * (a[2] - z)) / down;
        if (r <= 0 || !inside([dx * r, dy * r, z], a, b, c, [nx, ny, nz])) continue;
        const at = j * angles + (((i % angles) + angles) % angles);
        if (r > far[at]!) far[at] = r;
        if (near[at] === 0 || r < near[at]!) near[at] = r;
      }
    }
  }
  return { near, far };
}

type Point = readonly [number, number, number];

function inside(p: Point, a: Point, b: Point, c: Point, n: Point): boolean {
  const slack = -1e-6 * (n[0] * n[0] + n[1] * n[1] + n[2] * n[2]);
  const side = (s: Point, e: Point) => {
    const ux = e[0] - s[0], uy = e[1] - s[1], uz = e[2] - s[2];
    const vx = p[0] - s[0], vy = p[1] - s[1], vz = p[2] - s[2];
    return n[0] * (uy * vz - uz * vy) + n[1] * (uz * vx - ux * vz) + n[2] * (ux * vy - uy * vx) >= slack;
  };
  return side(a, b) && side(b, c) && side(c, a);
}

/** Het punt van de deksel dat het dichtst bij de as komt, onder het dak: de punt van de pen. */
export function findPin(cover: Part): { radius: number; angle: number; height: number } {
  let roof = -Infinity;
  for (let i = 2; i < cover.positions.length; i += 3) roof = Math.max(roof, cover.positions[i]!);
  let radius = Infinity;
  const { positions: p } = cover;
  for (let i = 0; i < p.length; i += 3) if (p[i + 2]! < roof - 9) radius = Math.min(radius, Math.hypot(p[i]!, p[i + 1]!));
  let x = 0, y = 0, z = 0, count = 0;
  for (let i = 0; i < p.length; i += 3) {
    if (p[i + 2]! >= roof - 9 || Math.hypot(p[i]!, p[i + 1]!) > radius + 0.1) continue;
    x += p[i]!;
    y += p[i + 1]!;
    z += p[i + 2]!;
    count++;
  }
  return { radius, angle: Math.atan2(y, x), height: z / count };
}
