import type { Generator, Part } from "../model";

const SEGMENTS = 144;

type Ring = { z: number; radius: (angle: number) => number };

/**
 * Maakt een dicht lichaam van gestapelde ringen, van onder langs de buitenkant omhoog
 * en langs de binnenkant terug. "caps" sluit begin en eind met een punt op de as,
 * "loop" verbindt de laatste ring weer met de eerste.
 */
function sweep(name: string, color: string, rings: Ring[], ends: "caps" | "loop"): Part {
  const positions: number[] = [];
  const indices: number[] = [];

  for (const ring of rings) {
    for (let i = 0; i < SEGMENTS; i++) {
      const angle = (i / SEGMENTS) * Math.PI * 2;
      const r = ring.radius(angle);
      positions.push(r * Math.cos(angle), r * Math.sin(angle), ring.z);
    }
  }

  const bands = ends === "loop" ? rings.length : rings.length - 1;
  for (let band = 0; band < bands; band++) {
    const low = band * SEGMENTS;
    const high = ((band + 1) % rings.length) * SEGMENTS;
    for (let i = 0; i < SEGMENTS; i++) {
      const next = (i + 1) % SEGMENTS;
      indices.push(low + i, low + next, high + next, low + i, high + next, high + i);
    }
  }

  if (ends === "caps") {
    const first = positions.length / 3;
    const lastRing = (rings.length - 1) * SEGMENTS;
    positions.push(0, 0, rings[0]!.z, 0, 0, rings[rings.length - 1]!.z);
    for (let i = 0; i < SEGMENTS; i++) {
      const next = (i + 1) % SEGMENTS;
      indices.push(first, next, i, first + 1, lastRing + i, lastRing + next);
    }
  }

  return { name, color, positions: new Float32Array(positions), indices: new Uint32Array(indices) };
}

/** Voorbeeld: een gedraaid potje met een losse ring eromheen. */
export const twistPot: Generator = {
  id: "twist-pot",
  name: "Twisted pot",
  settings: [
    { key: "height", label: "Height", min: 30, max: 140, step: 1, default: 80, unit: "mm" },
    { key: "width", label: "Width", min: 40, max: 120, step: 1, default: 70, unit: "mm" },
    { key: "waves", label: "Waves", min: 3, max: 12, step: 1, default: 7 },
    { key: "twist", label: "Twist", min: -180, max: 180, step: 5, default: 75, unit: "°" },
    { key: "gap", label: "Space around ring", min: 0.2, max: 2, step: 0.1, default: 0.6, unit: "mm" },
  ],
  build({ height, width, waves, twist, gap }) {
    const wall = 2.4;
    const outer = width! / 2;
    const wave = outer * 0.06;
    const middle = outer - wave;
    const inner = middle - wave - wall;
    const layers = 48;

    const pot: Ring[] = [];
    for (let i = 0; i <= layers; i++) {
      const turn = ((twist! * Math.PI) / 180) * (i / layers);
      pot.push({
        z: height! * (i / layers),
        radius: (angle) => middle + wave * Math.cos(waves! * (angle - turn)),
      });
    }
    pot.push({ z: height!, radius: () => inner }, { z: wall, radius: () => inner });

    const ringInside = outer + gap!;
    const ringOutside = ringInside + 4;
    const ring: Ring[] = [
      { z: 0, radius: () => ringInside },
      { z: 0, radius: () => ringOutside },
      { z: 8, radius: () => ringOutside },
      { z: 8, radius: () => ringInside },
    ];

    return {
      parts: [
        sweep("Pot", "#2f7f86", pot, "caps"),
        sweep("Ring", "#f2a541", ring, "loop"),
      ],
    };
  },
};
