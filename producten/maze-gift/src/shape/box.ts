import type { Solid, Vec2, Workshop } from "./kernel";
import { isOpen, type Maze } from "./maze";
import type { Size } from "./size";

/** De doos met het doolhof aan de buitenkant, open aan de bovenkant. */
export function makeBox(shop: Workshop, size: Size, maze: Maze): Solid {
  const { cavity, floor, top } = size;
  const inside = shop.lathe([[0, floor], [cavity, floor], [cavity, top + 1], [0, top + 1]], ROUND);
  return shop.cut(shop.add(makeGrip(shop, size, 0, false), carveMaze(shop, size, maze)), inside);
}

/** Aantal vlakjes in een ronde wand. */
export const ROUND = 144;

/** Een geribbelde rand om vast te pakken, met een schuin kantje aan de buitenste rand. */
export function makeGrip(shop: Workshop, { grip, gripHeight }: Size, bottom: number, upsideDown: boolean): Solid {
  const bevel = 0.8;
  const ridges = 24;
  const outline = Array.from({ length: ridges * 8 }, (_, i): Vec2 => {
    const angle = (i / (ridges * 8)) * 2 * Math.PI;
    const radius = grip - 0.5 + 0.5 * Math.cos(angle * ridges);
    return [radius * Math.cos(angle), radius * Math.sin(angle)];
  });
  const shrink = (grip - bevel) / grip;
  const small = outline.map(([x, y]): Vec2 => [x * shrink, y * shrink]);
  const high = bottom + gripHeight;
  return upsideDown
    ? shop.add(shop.prism(outline, bottom, high - bevel), shop.prism(outline, high - bevel, high, shrink))
    : shop.add(shop.prism(small, bottom, bottom + bevel, 1 / shrink), shop.prism(outline, bottom + bevel, high));
}

/** Een plek in de breedte of hoogte van een vakje: aan welke kant van het midden, en hoort hij bij de groefbodem? */
type Line = { at: number; cell: number; side: -1 | 0 | 1; deep: boolean };

/**
 * Een massieve cilinder met de groeven erin. Het oppervlak is een raster: elke rand van een groef
 * ligt precies op een lijn van het raster, dus de schuine kanten zijn overal zuiver vlak.
 */
export function carveMaze(shop: Workshop, size: Size, maze: Maze): Solid {
  const { outer, depth, grooveFloor, grooveTop, roofFloor, roofTop, columnStep, rowStep, firstRow, front, base, top } = size;
  const { columns, rows } = maze;

  const across: Line[] = [];
  const shallow = grooveTop / outer, deep = grooveFloor / (outer - depth);
  for (let cell = 0; cell < columns; cell++) {
    const middle = front + (cell - maze.start) * columnStep;
    across.push(
      { at: middle - shallow, cell, side: -1, deep: false },
      { at: middle - deep, cell, side: -1, deep: true },
      { at: middle, cell, side: 0, deep: true },
      { at: middle + deep, cell, side: 1, deep: true },
      { at: middle + shallow, cell, side: 1, deep: false },
    );
  }
  const along: Line[] = [{ at: base - 1, cell: 0, side: -1, deep: false }];
  for (let cell = 0; cell < rows; cell++) {
    const middle = firstRow + cell * rowStep;
    along.push(
      { at: middle - grooveTop, cell, side: -1, deep: false },
      { at: middle - grooveFloor, cell, side: -1, deep: true },
      { at: middle + roofFloor, cell, side: 1, deep: true },
      { at: middle + roofTop, cell, side: 1, deep: false },
    );
  }
  along.push({ at: top, cell: rows - 1, side: 1, deep: false });

  const isDeep = (x: Line, z: Line): boolean => {
    const cell = z.cell * columns + x.cell;
    if (x.deep && z.deep) return true;
    if (z.deep) return isOpen(maze, cell, x.side > 0 ? "right" : "left");
    if (!x.deep) return false;
    if (z.side > 0 && z.cell === rows - 1) return x.cell === maze.exit;
    return isOpen(maze, cell, z.side > 0 ? "up" : "down");
  };

  const positions: number[] = [];
  for (const z of along) {
    for (const x of across) {
      const radius = isDeep(x, z) ? outer - depth : outer;
      positions.push(radius * Math.cos(x.at), radius * Math.sin(x.at), z.at);
    }
  }
  const triangles: number[] = [];
  const width = across.length;
  for (let j = 0; j + 1 < along.length; j++) {
    for (let i = 0; i < width; i++) {
      const next = (i + 1) % width;
      const a = j * width + i, b = j * width + next, c = a + width, d = b + width;
      // In een hoek van een groef moet de vouw van de diepe hoek naar de hoge hoek lopen.
      const rising = across[i]!.side + across[next]!.side, climbing = along[j]!.side + along[j + 1]!.side;
      if (rising * climbing >= 0) triangles.push(a, b, d, a, d, c);
      else triangles.push(a, b, c, b, d, c);
    }
  }
  const bottomCenter = positions.length / 3;
  positions.push(0, 0, along[0]!.at, 0, 0, top);
  const last = (along.length - 1) * width;
  for (let i = 0; i < width; i++) {
    const next = (i + 1) % width;
    triangles.push(bottomCenter, next, i, bottomCenter + 1, last + i, last + next);
  }
  return shop.mesh(positions, triangles);
}
