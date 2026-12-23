import { Matrix4, Vector3 } from "three";
import type { Dragon, Joint, Matrix12 } from "../dragon";
import type { Generator, Part } from "../model";

/** Tijdelijke blokkendraak, zodat het scherm werkt tot de echte vorm er is. */
export const MAX_NAME_LENGTH = 12;

export const cleanName = (text: string) =>
  text.toUpperCase().replace(/[^A-Z ]/g, "").replace(/\s+/g, " ").trimStart().slice(0, MAX_NAME_LENGTH);

// Letters van 3 breed en 5 hoog, rij voor rij.
const FONT: Record<string, string> = {
  A: "010101111101101", B: "110101110101110", C: "011100100100011", D: "110101101101110", E: "111100110100111",
  F: "111100110100100", G: "011100101101011", H: "101101111101101", I: "111010010010111", J: "001001001101010",
  K: "101101110101101", L: "100100100100111", M: "101111111101101", N: "110101101101101", O: "010101101101010",
  P: "110101110100100", Q: "010101101011001", R: "110101110101101", S: "011100010001110", T: "111010010010010",
  U: "101101101101111", V: "101101101101010", W: "101101111111101", X: "101101010101101", Y: "101101010010010",
  Z: "111001010100111",
};

type Box = [number, number, number, number, number, number];
const FACES = [0, 2, 1, 0, 3, 2, 4, 5, 6, 4, 6, 7, 0, 1, 5, 0, 5, 4, 1, 2, 6, 1, 6, 5, 2, 3, 7, 2, 7, 6, 3, 0, 4, 3, 4, 7];

function boxes(name: string, color: string, list: Box[]): Part {
  const positions: number[] = [];
  const indices: number[] = [];
  for (const [x0, x1, y0, y1, z0, z1] of list) {
    const first = positions.length / 3;
    for (const z of [z0, z1]) positions.push(x0, y0, z, x1, y0, z, x1, y1, z, x0, y1, z);
    indices.push(...FACES.map((i) => first + i));
  }
  return { name, color, positions: new Float32Array(positions), indices: new Uint32Array(indices) };
}

export type NameCheck = { links: string[]; unsupported: string[]; problem?: string };

export function readName(text: string): NameCheck {
  return { links: [...cleanName(text).trim()], unsupported: [...new Set(text.toUpperCase().replace(/[A-Z\s]/g, ""))] };
}

export type DragonGenerator = Omit<Generator, "build"> & { build(values: Record<string, number>): Dragon };

export function createDragon(text: string): DragonGenerator {
  return {
    id: "name-dragon",
    name: "Name Dragon",
    settings: [{ key: "size", label: "Size", min: 80, max: 140, step: 5, default: 100, unit: "%" }],
    build(values) {
      const name = cleanName(text).trim();
      const s = (values["size"] ?? 100) / 100;
      const parts: Part[] = [];
      const joints: Joint[] = [];
      const accents: Dragon["accents"] = {};
      for (let i = 0; i < name.length + 12; i++) {
        const x = i * 13 * s;
        const w = (i === 0 ? 11 : i < name.length + 3 ? 9 : 9 * (1 - (i - name.length - 2) / 12)) * s;
        const list: Box[] = [[x, x + 11 * s, -w, w, 0, 9 * s]];
        const c = 2 * s;
        [...(FONT[name[i - 2] ?? ""] ?? "")].forEach((on, n) => {
          if (on === "0") return;
          const cx = x + 2.5 * s + (n % 3) * c;
          const cy = (2.5 - Math.floor(n / 3)) * c;
          list.push([cx, cx + c, cy - c, cy, 9 * s, 10.5 * s]);
        });
        const part = boxes(`Link ${i}`, "#2f8f6b", list);
        accents[part.name] = [[36, part.indices.length - 36]];
        parts.push(part);
        if (i) joints.push({ part: i, parent: i - 1, origin: [x - s, 0, 4 * s], axis: [0, 0, 1], from: -25, to: 25, rest: 0 });
      }
      return { parts, joints, accents };
    },
  };
}

export function poseDragon(dragon: Dragon, angles: number[]): Matrix12[] {
  const pose = dragon.parts.map(() => new Matrix4());
  dragon.joints.forEach(({ part, parent, origin: [x, y, z], axis, rest }, i) => {
    pose[part]!
      .copy(pose[parent]!)
      .multiply(new Matrix4().makeTranslation(x, y, z))
      .multiply(new Matrix4().makeRotationAxis(new Vector3(...axis), ((angles[i]! - rest) * Math.PI) / 180))
      .multiply(new Matrix4().makeTranslation(-x, -y, -z));
  });
  return pose.map((m) => m.transpose().elements.slice(0, 12));
}
