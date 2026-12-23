export type Point = [number, number, number];

/** Zo plat rekent `src/check` een driehoek als leeg, in mm. */
const FLAT = 1e-4;

/**
 * De kern laat soms een driehoek zonder oppervlak achter, waarvan een punt precies op de rand ertegenover ligt.
 * Samen met de buur aan die rand leggen we de schuine lijn andersom. De vorm blijft gelijk en dicht.
 */
export function mendFlat(corners: Point[]): Point[] {
  const out = [...corners];
  for (let t = 0; t < out.length; t += 3) {
    const flat = flattest(out[t]!, out[t + 1]!, out[t + 2]!);
    if (flat === undefined) continue;
    const top = out[t + flat]!, from = out[t + ((flat + 1) % 3)]!, to = out[t + ((flat + 2) % 3)]!;
    // De buur loopt over dezelfde rand de andere kant op.
    for (let o = 0; o < out.length; o += 3) {
      const at = [0, 1, 2].find((k) => out[o + k] === to && out[o + ((k + 1) % 3)] === from);
      if (o === t || at === undefined) continue;
      const far = out[o + ((at + 2) % 3)]!;
      out.splice(t, 3, top, from, far);
      out.splice(o, 3, top, far, to);
      break;
    }
  }
  return out;
}

/** Welke hoek van een lege driehoek tegenover de langste rand ligt. */
function flattest(...p: [Point, Point, Point]): number | undefined {
  const sides = [0, 1, 2].map((k) => {
    const a = p[(k + 1) % 3]!, b = p[(k + 2) % 3]!;
    return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  });
  const longest = sides.indexOf(Math.max(...sides));
  const [a, b, c] = p;
  const u = b.map((v, k) => v - a[k]!), w = c.map((v, k) => v - a[k]!);
  const twice = Math.hypot(u[1]! * w[2]! - u[2]! * w[1]!, u[2]! * w[0]! - u[0]! * w[2]!, u[0]! * w[1]! - u[1]! * w[0]!);
  return twice / sides[longest]! < FLAT ? longest : undefined;
}
