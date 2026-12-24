import type { Vec2 } from "./kernel";

/** Tegenoverliggende randen tellen als lijn als ze hooguit zo'n 18 graden scheef staan. Een punt heeft geen dikte. */
const PARALLEL = 0.95;
/** Zo ver liggen de meetpunten op een rand uit elkaar, bij lettergrootte 1. */
const GRID = 0.015;
const NUDGE = 5e-5;

type Edge = { x: number; y: number; dx: number; dy: number; length: number };

/** De dunste lijn van een teken bij lettergrootte 1. Omtrekken die over elkaar heen vallen, tellen als één vorm. */
export function thinnestStroke(outlines: Vec2[][]): number {
  const edges: Edge[] = [];
  for (const outline of outlines) {
    outline.forEach(([x, y], i) => {
      const [u, v] = outline[(i + 1) % outline.length]!, length = Math.hypot(u - x, v - y);
      if (length > 0) edges.push({ x, y, dx: (u - x) / length, dy: (v - y) / length, length });
    });
  }
  const inside = (x: number, y: number) => {
    let winding = 0;
    for (const e of edges) {
      const below = e.y <= y;
      if (below === e.y + e.dy * e.length <= y) continue;
      const side = e.dx * (y - e.y) - (x - e.x) * e.dy;
      if (below && side > 0) winding++;
      else if (!below && side < 0) winding--;
    }
    return winding !== 0;
  };

  let thinnest = Infinity;
  for (const e of edges) {
    const spots = Math.ceil(e.length / GRID);
    for (let k = 0; k < spots; k++) {
      const along = ((k + 0.5) / spots) * e.length;
      const x = e.x + e.dx * along, y = e.y + e.dy * along;
      for (const side of [1, -1]) {
        const nx = -e.dy * side, ny = e.dx * side;
        if (!inside(x + nx * NUDGE, y + ny * NUDGE) || inside(x - nx * NUDGE, y - ny * NUDGE)) continue;
        // De eerste rand waar je de letter aan de overkant weer uit komt.
        const crossings = edges.flatMap((f) => {
          const facing = nx * f.dy - ny * f.dx;
          if (Math.abs(facing) < 1e-9) return [];
          const away = ((f.x - x) * f.dy - (f.y - y) * f.dx) / facing;
          const at = ((f.x - x) * ny - (f.y - y) * nx) / facing;
          return away > NUDGE && away < thinnest && at >= 0 && at <= f.length ? [{ away, facing: Math.abs(facing) }] : [];
        }).sort((a, b) => a.away - b.away);
        const exit = crossings.find(({ away }) => !inside(x + nx * (away + NUDGE), y + ny * (away + NUDGE)));
        if (exit && exit.facing >= PARALLEL) thinnest = exit.away;
      }
    }
  }
  return thinnest;
}
