import { joint, pin, pocket, ring, sweptOutline, tailOutline, type Joint } from "./joint";
import { Flat, Solid } from "./kernel";
import { outline } from "./name";

export type Kind = "letter" | "blank" | "legs";

export type LinkShape = {
  kind: Kind;
  /** Maat van het gewricht vooraan en achteraan, 1 is normaal. */
  front: number;
  back: number;
  clearance: number;
  sign?: string;
};

export type Point = [number, number, number];

/** Hoe ver de letters boven de rug uitsteken. */
export const LETTER_HEIGHT = 1;

/** Een lichaam met platte vlakken om alle punten heen, links en rechts gelijk. */
export function gem(...points: Point[]): Solid {
  return Solid.hull(points.flatMap(([x, y, z]): Point[] => (y === 0 ? [[x, 0, z]] : [[x, y, z], [x, -y, z]])));
}

/** Hetzelfde lichaam aan beide kanten. */
export function pair(...points: Point[]): Solid {
  const one = Solid.hull(points);
  return one.add(one.mirror([0, 1, 0]));
}

/** Afstand tussen de twee gewrichten van een schakel. */
export function linkLength(front: number, back: number, clearance: number): number {
  const a = joint(front, clearance), b = joint(back, clearance);
  // Tussen de voorkant en de holte achterin blijft een stevige dwarsbalk over.
  return a.round + a.gap + Math.max(1.7, 1.9 * back) + b.ring + b.clearance;
}

/** Doorsnede van het lijf op één plek: smal onderaan, breed op een derde, schuin naar de rug. */
export function rib(x: number, j: Joint, size: number): Point[] {
  return [
    [x, j.half - 1.6 * size, 0],
    [x, j.half, j.top * 0.38],
    [x, j.half - 0.4 * size, j.top * 0.55],
    [x, j.half - 3 * size, j.top],
  ];
}

export function buildLink(shape: LinkShape): { body: Solid; accents: Solid[]; trims: Solid[]; length: number } {
  const { front, back, clearance, kind } = shape;
  const a = joint(front, clearance), b = joint(back, clearance);
  const length = linkLength(front, back, clearance);
  const mid = (front + back) / 2;
  const start = 0, end = length + b.round + 1;

  let body = gem(...rib(start, a, front), ...rib(length, b, back), ...rib(end, b, back));
  body = body.intersect(tailOutline(b, length + 5).translate([length, 0]).extrude(40).translate(0, 0, -1));
  // Vooraan loopt de rug iets af, zodat de rand van de vorige schakel eroverheen lijkt te liggen.
  const lead = a.round + a.gap;
  const before = sweptOutline(a, 30).extrude(80).translate(0, 0, -5);
  body = body.trimByPlane([0.42, 0, -1], 0.42 * (lead - 0.2) - (a.top - 1.1 * front));

  const trim: Solid[] = [];
  // Stekels langs de schouders.
  const y = (j: Joint, s: number) => j.half - 2.2 * s;
  const thorn = length + b.round * 0.12;
  trim.push(pair(
    [thorn - 7.5 * mid, y(b, back) - 0.7 * mid, b.top - 1.5], [thorn - 7.5 * mid, y(b, back) + 1.6 * mid, b.top * 0.6],
    [thorn - 1.5 * mid, y(b, back) - 1.6 * mid, b.top - 1.5], [thorn - 1.5 * mid, y(b, back) + 1.5 * mid, b.top * 0.6],
    [thorn + 0.6 * mid, y(b, back) + 0.4 * mid, b.top + 3.4 * back],
  ).intersect(tailOutline(b, length + 5).translate([length, 0]).extrude(80)));
  if (kind === "legs") {
    trim.push(leg(length, b, mid));
  } else {
    // Vinnen plat op het bed, die geven de draak zijn gekartelde rand.
    const root = b.half - 1.8 * mid, x = length - 9.5 * mid;
    trim.push(pair(
      [x, root, 0], [x + 6 * mid, root, 0], [x + 8.6 * mid, b.half + 5 * back, 0],
      [x + 0.6 * mid, root, 3.6 * mid], [x + 5.6 * mid, root, 3.6 * mid], [x + 8.2 * mid, b.half + 4.4 * back, 1.2],
    ));
  }
  if (kind !== "letter") {
    // Een kam midden op de rug.
    const from = lead + 1.2 * front, to = length + b.round * 0.8;
    trim.push(gem(
      [from, 0, b.top - 1.2], [(from + to) / 2, 1.9 * mid, b.top - 0.6], [to, 0, b.top - 1],
      [to - 1.2 * mid, 0, b.top + 5.4 * back], [to - 2.6 * mid, 0, b.top + 5 * back],
    ));
  }
  const accents = kind === "letter" && shape.sign ? [letter(shape.sign, length, a, b, back)] : [];
  const trims = [Solid.union(trim).asOriginal()];
  body = Solid.union([body, ...trims, ...accents]).subtract(before)
    .subtract(pocket(b).translate(length, 0, 0))
    .add(ring(a, lead + 1.2)).add(pin(b).translate(length, 0, 0));
  return { body, accents, trims, length };
}

/** Zo ver steekt een poot opzij, vanaf het midden. De stekels van de kop komen niet verder. */
export const legReach = (j: Joint, size: number) => j.half + 11.4 * size;

/** Een korte poot met drie tenen, plat op het bed. */
function leg(length: number, b: Joint, s: number): Solid {
  const h = b.half, x = length - 8.5 * s;
  const thigh = pair(
    [x - 4.5 * s, h - 3 * s, 0], [x + 4 * s, h - 3 * s, 0], [x - 4 * s, h - 3 * s, 8.2 * s], [x + 3 * s, h - 3 * s, 8.6 * s],
    [x - 2.5 * s, h + 2.6 * s, 0], [x + 3 * s, h + 2.2 * s, 0], [x - 1.6 * s, h + 2 * s, 6 * s], [x + 2.2 * s, h + 1.4 * s, 6.6 * s],
  );
  const foot = pair(
    [x - 1.5 * s, h + 1 * s, 0], [x + 2.5 * s, h + 1 * s, 0], [x - 1.5 * s, h + 1 * s, 4 * s], [x + 2.5 * s, h + 1 * s, 4 * s],
    [x - 4 * s, h + 6 * s, 0], [x + 1 * s, h + 7 * s, 0], [x - 3 * s, h + 6 * s, 2.6 * s], [x + 0.4 * s, h + 6.6 * s, 2.6 * s],
  );
  const toes = [[-8, 6.6], [-5, 9.8], [-0.6, 11]].map(([tx, ty], i) => {
    const bx = (-3 + i * 1.7) * s, by = h + (5.4 + i * 0.5) * s, w = 1.15 * s;
    const dx = tx! * s - bx, dy = h + ty! * s - by, d = Math.hypot(dx, dy), nx = (-dy / d) * w, ny = (dx / d) * w;
    return pair(
      [x + bx - nx, by - ny, 0], [x + bx + nx, by + ny, 0], [x + bx, by, 2.9 * s],
      [x + bx + dx * 0.6, by + dy * 0.6, 2.3 * s],
      [x + bx + dx - nx * 0.3, by + dy - ny * 0.3, 0], [x + bx + dx + nx * 0.3, by + dy + ny * 0.3, 0], [x + bx + dx, by + dy, 0.8],
    );
  });
  return Solid.union([thigh, foot, ...toes]);
}

/** Het vlak op de rug waar een letter past. */
export function letterBox(length: number, a: Joint, b: Joint, size: number): { center: number; width: number; height: number } {
  const height = 2 * (b.half - 3 * size) - 3.2 * size;
  const from = a.round + a.gap + 1.9;
  const to = length + Math.sqrt(b.round ** 2 - (height / 2) ** 2) - 0.5;
  return { center: (from + to) / 2, width: to - from, height };
}

function letter(sign: string, length: number, a: Joint, b: Joint, size: number): Solid {
  const box = letterBox(length, a, b, size);
  const flat = Flat.nonZero(outline(sign));
  const { min, max } = flat.bounds();
  const wide = max[0] - min[0], high = max[1] - min[1];
  // Kleine tekens zoals een punt of streepje blijven klein, letters met een accent worden iets lager.
  const scale = Math.min(box.height / Math.max(1000, high), (box.width / wide) * 1.25);
  const squeeze = Math.min(1, box.width / (wide * scale));
  const low = Math.min(0, min[1]), tall = Math.max(1000, max[1]) - low;
  const middle = high >= 1000 ? (min[1] + max[1]) / 2 : low + tall / 2;
  return flat
    .translate([-(min[0] + max[0]) / 2, -middle])
    .scale([scale * squeeze, scale])
    .simplify(0.01)
    .extrude(LETTER_HEIGHT + 0.6)
    .translate(box.center, 0, b.top - 0.6)
    .asOriginal();
}
