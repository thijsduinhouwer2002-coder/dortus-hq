import type { Generator, Part, Values } from "../model";
import type { Assembly, GiftText } from "./contract";

/** Tijdelijke vorm om het scherm mee te bouwen, tot src/shape er is. Niet om te printen. */
const N = 180;
type Ring = { z: number; r: (angle: number) => number };

function lathe(name: string, color: string, rings: Ring[], x = 0): Part {
  const positions: number[] = [];
  const indices: number[] = [];
  for (const ring of rings) {
    for (let i = 0; i < N; i++) {
      const a = (i / N) * Math.PI * 2;
      const r = ring.r(a);
      positions.push(x + r * Math.cos(a), r * Math.sin(a), ring.z);
    }
  }
  for (let b = 0; b < rings.length - 1; b++) {
    for (let i = 0; i < N; i++) {
      const j = (i + 1) % N;
      const lo = b * N, hi = lo + N;
      indices.push(lo + i, lo + j, hi + j, lo + i, hi + j, hi + i);
    }
  }
  const c = positions.length / 3;
  const last = (rings.length - 1) * N;
  positions.push(x, 0, rings[0]!.z, x, 0, rings.at(-1)!.z);
  for (let i = 0; i < N; i++) {
    const j = (i + 1) % N;
    indices.push(c, j, i, c + 1, last + i, last + j);
  }
  return { name, color, positions: new Float32Array(positions), indices: new Uint32Array(indices) };
}

function route(values: Values): { turn: number; lift: number }[] {
  const path = [{ turn: 0, lift: 0 }];
  let seed = values.seed! * 7919 + 13;
  const next = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
  const steps = 3 + values.difficulty! * 2;
  let turn = 0;
  for (let i = 1; i <= steps; i++) {
    turn += (next() > 0.5 ? 1 : -1) * (0.5 + next() * 1.6);
    path.push({ turn, lift: path.at(-1)!.lift });
    path.push({ turn, lift: ((values.height! - 6) * i) / steps });
  }
  path.push({ turn, lift: values.height! + 18 });
  return path;
}

export const ready = Promise.resolve();
export const maxName = 12;
export const maxMessage = 24;

export function mazeGift(_text: GiftText): Generator {
  return {
    id: "maze-gift",
    name: "Maze Gift",
    settings: [
      { key: "size", label: "Room inside, width", min: 25, max: 60, step: 1, default: 34, unit: "mm" },
      { key: "height", label: "Room inside, height", min: 40, max: 110, step: 1, default: 65, unit: "mm" },
      { key: "gap", label: "Space between the parts", min: 0.3, max: 0.7, step: 0.05, default: 0.4, unit: "mm" },
      { key: "difficulty", label: "Difficulty", min: 1, max: 3, step: 1, default: 2 },
      { key: "seed", label: "Maze", min: 1, max: 9999, step: 1, default: 1 },
    ],
    build(values) {
      const inside = values.size! / 2;
      const wall = inside + 4;
      const h = values.height! + 3;
      const path = route(values);
      const groove = (z: number) => (a: number) => {
        let best = 9;
        for (let i = 1; i < path.length; i++) {
          const p = path[i - 1]!, q = path[i]!;
          for (let s = 0; s <= 8; s++) {
            const t = p.turn + ((q.turn - p.turn) * s) / 8;
            const l = 8 + p.lift + ((q.lift - p.lift) * s) / 8;
            const da = Math.atan2(Math.sin(a - t), Math.cos(a - t)) * wall;
            best = Math.min(best, Math.hypot(da, z - l));
          }
        }
        return best < 2 ? wall - 1.8 : wall;
      };
      const flat = (r: number) => () => r;
      const rings: Ring[] = [
        { z: 0, r: flat(wall + 5) },
        { z: 5, r: flat(wall + 5) },
        { z: 5, r: flat(wall) },
      ];
      for (let z = 5.7; z < h; z += 0.8) rings.push({ z, r: groove(z) });
      rings.push({ z: h, r: flat(inside) }, { z: 3, r: flat(inside) });
      const lidIn = wall + values.gap!;
      const x = 2 * wall + 18;
      const lid = lathe("Cover", "#c62f4f", [
        { z: 0, r: flat(lidIn + 4) },
        { z: h, r: flat(lidIn + 4) },
        { z: h, r: flat(lidIn) },
        { z: 3, r: flat(lidIn) },
      ], x);
      return { parts: [lathe("Box", "#f3e3c3", rings), lid] };
    },
  };
}

export function assembly(_text: GiftText, values: Values): Assembly {
  const h = values.height! + 3;
  const x = 2 * (values.size! / 2 + 4) + 18;
  return {
    closed: {
      Box: [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0],
      Cover: [1, 0, 0, -x, 0, -1, 0, 0, 0, 0, -1, h + 5 + 3.4],
    },
    moving: ["Cover"],
    path: route(values),
  };
}
