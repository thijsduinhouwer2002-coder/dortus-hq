import type { Model, Part } from "../model";

/** Simpele vormen om de controles mee te testen. Ze staan niet op de pagina. */

export function part(name: string, positions: ArrayLike<number>, indices: ArrayLike<number>): Part {
  return { name, color: "#888888", positions: Float32Array.from(positions), indices: Uint32Array.from(indices) };
}

export const model = (...parts: Part[]): Model => ({ parts });

export function box(name: string, size: [number, number, number], center: [number, number, number] = [0, 0, 0]): Part {
  const positions: number[] = [];
  for (let i = 0; i < 8; i++) {
    for (let k = 0; k < 3; k++) positions.push(center[k]! + ((i >> k) & 1 ? 0.5 : -0.5) * size[k]!);
  }
  return part(name, positions, [
    0, 2, 3, 0, 3, 1, 4, 5, 7, 4, 7, 6, 0, 1, 5, 0, 5, 4,
    2, 6, 7, 2, 7, 3, 0, 4, 6, 0, 6, 2, 1, 3, 7, 1, 7, 5,
  ]);
}

/** Een gesloten lijn van [straal, hoogte] rondgedraaid om de z-as. Begint en eindigt hij op de as, dan is hij massief. */
export function lathe(name: string, profile: [number, number][], segments = 64): Part {
  const solid = profile[0]![0] === 0 && profile.at(-1)![0] === 0;
  const positions: number[] = [];
  const rows = profile.map(([radius, z]) => {
    const start = positions.length / 3;
    if (radius === 0) {
      positions.push(0, 0, z);
      return () => start;
    }
    for (let i = 0; i < segments; i++) {
      const angle = (i / segments) * Math.PI * 2;
      positions.push(radius * Math.cos(angle), radius * Math.sin(angle), z);
    }
    return (i: number) => start + (i % segments);
  });
  const indices: number[] = [];
  for (let row = 0; row < rows.length - (solid ? 1 : 0); row++) {
    const low = rows[row]!, high = rows[(row + 1) % rows.length]!;
    for (let i = 0; i < segments; i++) {
      if (low(i) !== low(i + 1)) indices.push(low(i), low(i + 1), high(i + 1));
      if (high(i) !== high(i + 1)) indices.push(low(i), high(i + 1), high(i));
    }
  }
  return part(name, positions, indices);
}

export function sphere(name: string, radius: number, segments = 48): Part {
  const rows = segments / 2;
  return lathe(name, Array.from({ length: rows + 1 }, (_, i) => {
    const angle = (i / rows) * Math.PI;
    return [i === 0 || i === rows ? 0 : radius * Math.sin(angle), -radius * Math.cos(angle)];
  }), segments);
}

/** Een blokje met een ronde holte, open aan de bovenkant: de kom van een kogelgewricht. */
export function socket(name: string, inside: number, outside: number, segments = 48, opening = 0.6): Part {
  const rows = 24;
  const arc = (radius: number): [number, number][] => {
    const end = Math.PI - Math.asin(opening * (inside / radius));
    return Array.from({ length: rows + 1 }, (_, i) => {
      const angle = (i / rows) * end;
      return [i === 0 ? 0 : radius * Math.sin(angle), -radius * Math.cos(angle)];
    });
  };
  return lathe(name, [...arc(outside), ...arc(inside).reverse()], segments);
}

/** Een recht tandwiel met schuine tanden. */
export function gear(name: string, teeth: number, pitch: number, thickness: number, center: [number, number], turn = 0): Part {
  const outline: [number, number][] = [];
  const height = (Math.PI * pitch) / teeth;
  for (let i = 0; i < teeth; i++) {
    for (const [at, radius] of [[-0.31, pitch - height * 0.75], [-0.1, pitch + height * 0.5], [0.1, pitch + height * 0.5], [0.31, pitch - height * 0.75]] as const) {
      const angle = ((i + at) / teeth) * Math.PI * 2 + turn;
      outline.push([center[0] + radius * Math.cos(angle), center[1] + radius * Math.sin(angle)]);
    }
  }
  const n = outline.length;
  const positions = [
    ...outline.flatMap(([x, y]) => [x, y, 0]),
    ...outline.flatMap(([x, y]) => [x, y, thickness]),
    ...center, 0, ...center, thickness,
  ];
  const indices: number[] = [];
  for (let i = 0; i < n; i++) {
    const next = (i + 1) % n;
    indices.push(i, next, n + next, i, n + next, n + i, 2 * n, next, i, 2 * n + 1, n + i, n + next);
  }
  return part(name, positions, indices);
}

export function move(source: Part, x: number, y: number, z: number, name = source.name): Part {
  const by = [x, y, z];
  return { ...source, name, positions: source.positions.map((value, i) => value + by[i % 3]!) };
}

/** Keert elke driehoek om, zodat de binnenkant buiten zit. */
export function flip(source: Part): Part {
  const indices = source.indices.slice();
  for (let i = 0; i < indices.length; i += 3) [indices[i], indices[i + 1]] = [indices[i + 1]!, indices[i]!];
  return { ...source, indices };
}

/** Zet meerdere vormen samen in één onderdeel. */
export function join(name: string, ...parts: Part[]): Part {
  const positions: number[] = [], indices: number[] = [];
  for (const p of parts) {
    const start = positions.length / 3;
    positions.push(...p.positions);
    for (const i of p.indices) indices.push(start + i);
  }
  return part(name, positions, indices);
}
