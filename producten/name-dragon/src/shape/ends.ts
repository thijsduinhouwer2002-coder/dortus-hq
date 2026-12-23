import { joint, pin, pocket, ring, sweptOutline, tailOutline } from "./joint";
import { gem, pair, rib } from "./link";
import { Solid } from "./kernel";

/** De kop. De pen van het eerste gewricht zit op x = 0, de neus wijst naar links. */
export function buildHead(size: number, clearance: number): { body: Solid; accents: Solid[]; trims: Solid[] } {
  const j = joint(size, clearance), s = size, h = j.half;
  // Achterkant met het gewricht.
  const collar = gem(...rib(-14 * s, j, s), ...rib(0, j, s), ...rib(j.round + 1, j, s))
    .intersect(tailOutline(j, 20 * s).extrude(60).translate(0, 0, -1));
  const skull = gem(
    [-9 * s, h - 1, 0], [-9 * s, h, 5 * s], [-9 * s, 6.5 * s, j.top + 2 * s],
    [-17 * s, 13 * s, 0], [-17 * s, 14 * s, 6 * s], [-16 * s, 7 * s, 16 * s], [-22 * s, 6 * s, 16.5 * s],
    [-27 * s, 11 * s, 0], [-27 * s, 11 * s, 6 * s], [-29 * s, 5 * s, 13 * s],
  );
  const jaw = gem(
    [-24 * s, 10.5 * s, 0], [-24 * s, 11 * s, 3.6 * s], [-43 * s, 5.4 * s, 0], [-44 * s, 5.4 * s, 3.6 * s], [-47.6 * s, 2.8 * s, 0], [-49 * s, 2.8 * s, 3.4 * s],
  );
  const snout = gem(
    [-24 * s, 10.5 * s, 4.6 * s], [-24 * s, 5.5 * s, 14.5 * s], [-24 * s, 9 * s, 3 * s], [-40 * s, 5 * s, 3 * s],
    [-43 * s, 5.9 * s, 3.9 * s], [-49.2 * s, 2.7 * s, 3.4 * s], [-42 * s, 4.6 * s, 10.5 * s], [-48 * s, 2.2 * s, 9.6 * s], [-36 * s, 3 * s, 10.6 * s],
  );
  const nostrils = pair(
    [-41 * s, 1.4 * s, 9.6 * s], [-41 * s, 4.8 * s, 9 * s], [-46.5 * s, 1.4 * s, 9 * s], [-46.5 * s, 3.4 * s, 8.6 * s], [-43.5 * s, 3 * s, 12.6 * s],
  );
  const brows = pair(
    [-33 * s, 3.2 * s, 11 * s], [-31 * s, 7.6 * s, 11 * s], [-17 * s, 6 * s, 15 * s], [-17 * s, 12.2 * s, 12 * s],
    [-31 * s, 5 * s, 7.5 * s], [-17 * s, 8.5 * s, 7.5 * s], [-30 * s, 6 * s, 14.2 * s], [-15 * s, 10.5 * s, 19.5 * s], [-17 * s, 7 * s, 18 * s],
  );
  const horns = Solid.union([
    pair(
      [-20 * s, 4 * s, 15 * s], [-19 * s, 8.6 * s, 14 * s], [-12 * s, 4.4 * s, 13 * s], [-12 * s, 8 * s, 12 * s],
      [-10 * s, 7 * s, 23.5 * s], [-9 * s, 9.6 * s, 23 * s], [-6 * s, 8 * s, 21.5 * s],
    ),
    pair(
      [-10 * s, 7 * s, 23.5 * s], [-9 * s, 9.6 * s, 23 * s], [-6 * s, 8 * s, 21.5 * s],
      [2.4 * s, 10 * s, 34 * s], [3.2 * s, 10.8 * s, 33.6 * s], [3.6 * s, 10 * s, 33.2 * s],
    ),
  ]);
  const spike = (x: number, y: number, tx: number, ty: number, tall: number) => pair(
    [(x - 4) * s, y * s, 0], [(x + 4) * s, y * s, 0], [(x - 3) * s, y * s, tall * s], [(x + 3) * s, y * s, tall * s],
    [tx * s, ty * s, 0], [tx * s, ty * s, 1.2], [(tx - 1.2) * s, (ty - 0.4) * s, 0],
  );
  const cheeks = Solid.union([
    spike(-13, 10.5, -1, 20, 7), spike(-20, 11, -9.5, 22.5, 7.5), spike(-27, 9, -19, 19.5, 5.5),
  ]);
  const crest = Solid.union([
    gem([-30 * s, 0, 11 * s], [-24 * s, 1.8 * s, 14 * s], [-18 * s, 0, 15 * s], [-19 * s, 0, 22 * s]),
    gem([-20 * s, 0, 14 * s], [-14 * s, 1.8 * s, 14 * s], [-9 * s, 0, 12 * s], [-9.5 * s, 0, 20.5 * s]),
    gem([-11 * s, 0, 10 * s], [-5 * s, 1.8 * s, j.top - 1], [1 * s, 0, j.top - 1], [0.5 * s, 0, 16 * s]),
  ]);
  const eyes = pair(
    [-27.6 * s, 7.4 * s, 8.6 * s], [-20.4 * s, 9.2 * s, 7.8 * s], [-26 * s, 6.6 * s, 11.6 * s], [-20 * s, 8 * s, 12.6 * s],
    [-24.6 * s, 11.7 * s, 9.6 * s], [-25 * s, 10.8 * s, 7 * s], [-23 * s, 10 * s, 12 * s],
  ).asOriginal();
  const trims = [Solid.union([horns, cheeks, crest]).asOriginal()];
  const body = Solid.union([collar, skull, jaw, snout, nostrils, brows, ...trims, eyes])
    .subtract(pocket(j)).add(pin(j));
  return { body, accents: [eyes], trims };
}

/** De staartpunt: een plat blad met weerhaken. */
export function buildTip(size: number, clearance: number): { body: Solid; accents: Solid[]; trims: Solid[] } {
  const j = joint(size, clearance), s = size, lead = j.round + j.gap;
  const stem = gem(...rib(0, j, s), [lead + 13 * s, 2.6 * s, 0], [lead + 13 * s, 2.6 * s, 3 * s], [lead + 12 * s, 0, 5.5 * s])
    .subtract(sweptOutline(j, 30).extrude(60).translate(0, 0, -5));
  const at = lead + 9 * s;
  const blade = Solid.union([
    gem([at, 0, 0], [at + 9 * s, 9 * s, 0], [at + 28 * s, 0.4, 0], [at + 9 * s, 8.6 * s, 1.4], [at + 27 * s, 0, 1.2], [at + 1 * s, 0, 5 * s], [at + 10 * s, 0, 6.5 * s]),
    pair([at + 3 * s, 1, 0], [at + 11 * s, 5 * s, 0], [at + 1 * s, 14 * s, 0], [at + 3 * s, 1, 3.4 * s], [at + 10 * s, 4 * s, 3.4 * s], [at + 1.4 * s, 13.4 * s, 1.1]),
  ]).asOriginal();
  return { body: Solid.union([stem, blade, ring(j, lead + 2)]), accents: [], trims: [blade] };
}
