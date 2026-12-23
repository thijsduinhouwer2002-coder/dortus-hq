import type { Shape } from "./types";

type Points = [number, number][];

/** Een doorsnede om mee te schuiven, in mm. De voorkant (waar de naam komt) ligt aan de kant van -y. */
export type Section = Shape & {
  outline: Points;
  /** Kleur van de buitenste en de binnenste koker op het scherm. */
  colors: [string, string];
  /** Hoeveel delen er in het handvat passen. */
  pieces: number;
  /** Breedte van het naamplaatje. */
  plate: number;
  /** Een zwaard krijgt een stootplaat en een punt, de rest een vlakke bovenkant. */
  sword?: boolean;
};

const TURN = Math.PI * 2;

function around(count: number, at: (angle: number) => [number, number]): Points {
  return Array.from({ length: count }, (_, i) => at((i / count) * TURN));
}

/** Kling: twee bogen die links en rechts in een snede uitkomen. */
function blade(width: number, thick: number): Points {
  const steps = 20;
  const edge = (sign: number): Points =>
    Array.from({ length: steps }, (_, i) => {
      const t = -1 + (2 * i) / steps;
      return [(-sign * t * width) / 2, (sign * thick * (1 - Math.abs(t) ** 1.7)) / 2];
    });
  return [...edge(1), ...edge(-1)];
}

/** Twee cirkels naast elkaar en van daaruit rechte zijden naar de punt. */
function heart(radius: number, apart: number, point: number): Points {
  // De zijden raken de cirkels, de cirkels snijden elkaar boven in de kuil.
  const end = Math.atan2(-point, -apart) + Math.acos(radius / Math.hypot(apart, point));
  const start = Math.PI - Math.acos(apart / radius);
  const steps = 36;
  const right = Array.from({ length: steps + 1 }, (_, i): [number, number] => {
    const a = end + ((start - end) * i) / steps;
    return [apart + radius * Math.cos(a), radius * Math.sin(a)];
  });
  const left = right.slice(0, -1).reverse().map(([x, y]): [number, number] => [-x, y]);
  return [[0, -point], ...right, ...left];
}

function star(points: number, outer: number, inner: number): Points {
  // Met een kuil vooraan ligt het naamplaatje mooi tussen twee punten in.
  return Array.from({ length: points * 2 }, (_, i) => {
    const r = i % 2 ? inner : outer;
    const a = (i / (points * 2)) * TURN + Math.PI / 2;
    return [r * Math.cos(a), r * Math.sin(a)];
  });
}

export const sections: Section[] = [
  {
    id: "sword",
    name: "Sword",
    icon: "M12 1.5 14.6 5v9.5h4v2.6h-4.8V22h-3.6v-4.9H5.4v-2.6h4V5z",
    colors: ["#f06a3a", "#ffcd5c"],
    outline: blade(50, 25),
    pieces: 6,
    plate: 17,
    sword: true,
  },
  {
    id: "staff",
    name: "Staff",
    icon: "M12 2a4 4 0 0 1 2 7.5V22h-4V9.5A4 4 0 0 1 12 2z",
    colors: ["#2f7de0", "#8fe3f2"],
    outline: around(96, (a) => [14 * Math.cos(a), 14 * Math.sin(a)]),
    pieces: 6,
    plate: 15,
  },
  {
    id: "heart",
    name: "Heart",
    icon: "M12 21.5C5 16 2 12.6 2 8.6 2 5.500 4.400 3.200 7.300 3.200c1.900 0 3.700 1 4.700 2.700 1-1.700 2.800-2.700 4.700-2.700C19.600 3.200 22 5.500 22 8.600c0 4-3 7.400-10 12.900z",
    colors: ["#d81e4e", "#ff9db4"],
    outline: heart(14, 9.5, 26),
    showEnd: true,
    pieces: 6,
    plate: 15,
  },
  {
    id: "star",
    name: "Star",
    icon: "M12 1.800l3.100 6.600 7.100.900-5.200 5 1.300 7.100L12 17.900l-6.300 3.500L7 14.300l-5.200-5 7.100-.900z",
    colors: ["#7a3fe0", "#ffc94d"],
    outline: star(5, 27, 16),
    showEnd: true,
    pieces: 6,
    plate: 16,
  },
];
