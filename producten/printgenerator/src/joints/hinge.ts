import type { Values } from "../model";
import { toPart, withWorkshop, type Solid, type Vec2 } from "./kernel";
import { clearanceSetting, readValues, type MovingGenerator } from "./motion";

const SEGMENTS = 64;

const settings = [
  { key: "size", label: "Hinge thickness", min: 8, max: 24, step: 0.5, default: 10, unit: "mm" },
  { key: "width", label: "Width", min: 25, max: 120, step: 1, default: 40, unit: "mm" },
  { key: "leaf", label: "Leaf length", min: 15, max: 80, step: 1, default: 25, unit: "mm" },
  clearanceSetting,
];

/**
 * Scharnier dat plat en in elkaar geprint wordt, zonder steun.
 *
 * Er zit geen losse pen in. De knokkels van het ene blad hebben kegels die in holtes van het
 * andere blad vallen. De wand van zo'n kegel staat op 45 graden, dus hij kan liggend geprint worden.
 */
function measure(values: Values) {
  const { size, width, leaf, clearance } = readValues(settings, values) as Record<
    "size" | "width" | "leaf" | "clearance",
    number
  >;
  const radius = size / 2;
  // Oneven, zodat hetzelfde blad aan beide uiteinden zit en niets opzij kan schuiven.
  const count = Math.min(9, Math.max(3, 2 * Math.round((width / (size * 1.3) - 1) / 2) + 1));
  const knuckle = (width - (count - 1) * clearance) / count;

  const wall = Math.max(1.2, radius * 0.25);
  const coneRadius = radius - wall - clearance * (Math.SQRT2 - 1);
  // Kegels van twee kanten mogen elkaar in de knokkel niet raken.
  const coneLength = Math.min(coneRadius - 0.6, (knuckle - 1.6) / 2 - clearance);
  if (coneLength < clearance + 0.5) throw new Error("Too narrow for this thickness");

  // De voet van een knokkel steekt iets buiten de ronding; ook die moet vrij langs het andere blad.
  const sweep = (radius / Math.cos(Math.PI / 8) + clearance) / Math.cos(Math.PI / SEGMENTS);
  return { radius, width, leaf, clearance, count, knuckle, coneRadius, coneLength, sweep, thickness: radius * 0.7 };
}

export const hinge: MovingGenerator = {
  id: "hinge",
  name: "Hinge",
  settings,

  build(values) {
    const m = measure(values);
    return withWorkshop((shop) => {
      const { radius: r, clearance: c } = m;
      const pitch = m.knuckle + c;
      // Alles draait om de y-as op hoogte r. `lay` legt een vorm die rechtop gemaakt is langs die as.
      const lay = (solid: Solid) => shop.move(shop.turn(solid, [-90, 0, 0]), [0, 0, r]);
      const start = (index: number) => -m.width / 2 + index * pitch;

      const round = (radius: number, from: number, to: number) =>
        lay(shop.lathe([[0, from], [radius, from], [radius, to], [0, to]], SEGMENTS));

      // Rond, met een platte voet op het bed en schuine kanten van 45 graden.
      const foot: Vec2[] = [
        [-r * Math.tan(Math.PI / 8), -r],
        [r * Math.tan(Math.PI / 8), -r],
        [r * Math.SQRT1_2, -r * Math.SQRT1_2],
        [-r * Math.SQRT1_2, -r * Math.SQRT1_2],
      ];
      const knuckle = (index: number) => {
        const from = start(index);
        // Omgelegd wijst de y van deze doorsnede naar beneden, vandaar het minteken.
        const outline = foot.map(([x, z]): Vec2 => [x, -z]).reverse();
        return shop.add(
          round(r, from, from + m.knuckle),
          lay(shop.prism(outline, from, from + m.knuckle)),
        );
      };

      /** Kegel met een platte punt vanaf y = `at`, in de richting `way` (1 of -1). */
      const cone = (at: number, way: number, base: number, length: number) => {
        const tip = base - length;
        const outline: Vec2[] = [[0, 0], [base, 0], [tip, length], [0, length]];
        const solid = shop.lathe(outline, SEGMENTS);
        return shop.move(shop.turn(solid, [way > 0 ? -90 : 90, 0, 0]), [0, at, r]);
      };

      const build = (side: 1 | -1) => {
        // Het linkerblad heeft de knokkels 0, 2, 4 en zo verder, het rechterblad de rest.
        const mine = (index: number) => (index % 2 === 0) === (side < 0);
        const ends = [side * m.sweep * 0.5, side * (m.sweep + m.leaf)].sort((a, b) => a - b);
        const plate = shop.box(
          [ends[0]!, -m.width / 2, 0],
          [ends[1]!, m.width / 2, m.thickness],
        );
        const space: Solid[] = [];
        const own: Solid[] = [];
        const holes: Solid[] = [];
        for (let i = 0; i < m.count; i++) {
          const from = start(i);
          const to = from + m.knuckle;
          if (!mine(i)) {
            space.push(round(m.sweep, i === 0 ? from - 1 : from - c, i === m.count - 1 ? to + 1 : to + c));
            continue;
          }
          own.push(knuckle(i));
          if (side < 0) {
            if (i > 0) own.push(cone(from, -1, m.coneRadius, m.coneLength));
            if (i < m.count - 1) own.push(cone(to, 1, m.coneRadius, m.coneLength));
          } else {
            // De holte is dezelfde kegel, haaks op de wand precies de ruimte groter.
            const base = m.coneRadius + c * Math.SQRT2;
            const wide = base / Math.cos(Math.PI / SEGMENTS);
            holes.push(cone(from - c, 1, wide, m.coneLength + c));
            holes.push(cone(to + c, -1, wide, m.coneLength + c));
          }
        }
        return shop.cut(shop.add(shop.cut(plate, ...space), ...own), ...holes);
      };

      return {
        parts: [
          toPart("Left leaf", "#2f7f86", build(-1)),
          toPart("Right leaf", "#f2a541", build(1)),
        ],
      };
    });
  },

  motions(values) {
    const m = measure(values);
    return [
      {
        label: "Open and close",
        parts: ["Right leaf"],
        pivot: [0, 0, m.radius],
        axis: [0, -1, 0],
        min: -45,
        max: 180,
      },
    ];
  },
};
