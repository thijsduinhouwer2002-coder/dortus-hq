import type { DragonGenerator, DragonModel, Link } from "../dragon";
import type { Part } from "../model";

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

export const dragon: DragonGenerator = {
  id: "name-dragon",
  name: "Name Dragon",
  settings: [{ key: "size", label: "Size", min: 80, max: 140, step: 5, default: 100, unit: "%" }],
  build: (values) => dragon.buildNamed("EMMA", values),
  buildNamed(text, values): DragonModel {
    const name = cleanName(text).trim();
    const s = (values["size"] ?? 100) / 100;
    const count = name.length + 12;
    const parts: Part[] = [];
    const links: Link[] = [];
    for (let i = 0; i < count; i++) {
      const x = i * 13 * s;
      const w = (i === 0 ? 11 : i < name.length + 3 ? 9 : 9 * (1 - (i - name.length - 2) / 12)) * s;
      const own = [parts.push(boxes("Body", "#2f8f6b", [[x, x + 11 * s, -w, w, 0, 9 * s]])) - 1];
      const cells = FONT[name[i - 2] ?? ""];
      if (cells) {
        const c = 2 * s;
        const list = [...cells].flatMap((on, n): Box[] => {
          if (on === "0") return [];
          const cx = x + 2.5 * s + (n % 3) * c;
          const cy = (2.5 - Math.floor(n / 3)) * c;
          return [[cx, cx + c, cy - c, cy, 9 * s, 10.5 * s]];
        });
        own.push(parts.push(boxes("Letters", "#f3c64b", list)) - 1);
      }
      links.push({ parts: own, pivot: [x - s, 0, 4 * s], axis: [0, 0, 1], maxAngle: i ? 0.4 : 0 });
    }
    return { parts, links };
  },
};
