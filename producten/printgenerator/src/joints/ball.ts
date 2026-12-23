import type { Values } from "../model";
import { toPart, withWorkshop, type Vec2 } from "./kernel";
import { clearanceSetting, readValues, type MovingGenerator } from "./motion";

const SEGMENTS = 96;
const DEGREE = Math.PI / 180;

const settings = [
  { key: "size", label: "Ball diameter", min: 10, max: 30, step: 0.5, default: 14, unit: "mm" },
  clearanceSetting,
];

/**
 * Kogelgewricht dat liggend en in elkaar geprint wordt, zonder steun.
 *
 * De kogel en de kom zijn onderaan plat afgesneden op 45 graden. Daardoor raken beide delen het
 * printbed en hangt niets verder over dan 45 graden. De kogel blijft zitten doordat de kom hem om
 * het midden heen vasthoudt: elke opening is smaller dan de kogel. De bovenkant van de kogel is
 * expres rond. Was die ook plat, dan glipt de kogel eruit als je hem een kwartslag om de steel draait.
 */
function measure(values: Values) {
  const { size, clearance } = readValues(settings, values) as { size: number; clearance: number };
  const radius = size / 2;
  // Een ronde vorm van rechte stukjes is tussen de punten iets kleiner. De kom krijgt daarom een
  // fractie extra, zodat de ruimte ook daar niet onder de ingestelde maat komt.
  const cavity = (radius + clearance) / Math.cos(Math.PI / SEGMENTS) ** 2;
  const half = radius * Math.SQRT1_2;
  const outer = cavity + Math.max(1.6, radius * 0.3);

  const stemHalf = Math.max(1.6, radius * 0.34);
  const stemTop = radius * 0.4;
  // Zo ver weg dat het handvat langs de rand van de kom kan draaien.
  const reach = Math.hypot(outer, half) + clearance;

  // De mond van de kom: zo wijd als kan, maar smal genoeg om de kogel vast te houden.
  const grip = Math.max(radius * 0.25, clearance + 0.4);
  const mouth = Math.asin((radius - grip) / cavity);
  const swing = Math.min(35, Math.floor((mouth - Math.asin((stemHalf + clearance) / cavity)) / DEGREE));

  return { radius, clearance, cavity, half, outer, stemHalf, stemTop, reach, swing };
}

/** Plat handvat met ronde hoeken, van x = `from` tot x = `to`. */
function handle(from: number, to: number, halfWidth: number): Vec2[] {
  const round = halfWidth * 0.5;
  const outline: Vec2[] = [[from, -halfWidth]];
  for (let i = 0; i <= 12; i++) {
    const angle = (-90 + (i / 12) * 90) * DEGREE;
    outline.push([to - round + round * Math.cos(angle), -halfWidth + round + round * Math.sin(angle)]);
  }
  for (let i = 0; i <= 12; i++) {
    const angle = (i / 12) * 90 * DEGREE;
    outline.push([to - round + round * Math.cos(angle), halfWidth - round + round * Math.sin(angle)]);
  }
  outline.push([from, halfWidth]);
  return outline;
}

export const ballJoint: MovingGenerator = {
  id: "ball-joint",
  name: "Ball joint",
  settings,

  build(values) {
    const m = measure(values);
    return withWorkshop((shop) => {
      const arc = (radius: number, from: number, to: number, steps: number): Vec2[] =>
        Array.from({ length: steps + 1 }, (_, i) => {
          const angle = (from + ((to - from) * i) / steps) * DEGREE;
          return [Math.max(0, radius * Math.cos(angle)), radius * Math.sin(angle)];
        });

      const gripLength = m.outer * 1.6;
      const gripHalf = m.outer * 0.8;

      const ball = shop.lathe(
        [[0, -m.half], ...arc(m.radius, -45, 90, (SEGMENTS * 3) / 8)],
        SEGMENTS,
      );
      const bevel = m.stemHalf * 0.4;
      // Doorsnede van de steel, met schuine randen zodat hij in de mond van de kom rond kan draaien.
      const section: Vec2[] = [
        [-m.stemHalf + bevel, -m.half],
        [m.stemHalf - bevel, -m.half],
        [m.stemHalf, -m.half + bevel],
        [m.stemHalf, m.stemTop - bevel],
        [m.stemHalf - bevel, m.stemTop],
        [-m.stemHalf + bevel, m.stemTop],
        [-m.stemHalf, m.stemTop - bevel],
        [-m.stemHalf, -m.half + bevel],
      ];
      // Rechtop gemaakt, daarna omgelegd: z wordt x, en de doorsnede staat in y en z.
      const stem = shop.turn(shop.turn(shop.prism(section, 0, m.reach + 1), [90, 0, 0]), [0, 0, 90]);
      const ballHandle = shop.prism(
        handle(m.reach, m.reach + gripLength, gripHalf),
        -m.half,
        m.half,
      );

      const ring = shop.lathe(
        [[0, -m.half], [m.outer, -m.half], [m.outer, m.half], [0, m.half]],
        SEGMENTS,
      );
      const socketHandle = shop.turn(
        shop.prism(handle(0, m.reach + gripLength, gripHalf), -m.half, m.half),
        [0, 0, 180],
      );
      const hollow = shop.lathe(arc(m.cavity, -90, 90, SEGMENTS / 2), SEGMENTS);
      const slope = Math.tan(m.swing * DEGREE);
      const start = (m.stemHalf + m.clearance) / Math.cos(m.swing * DEGREE);
      const far = m.outer + 1;
      const mouth = shop.prism(
        [[0, -start], [far, -start - far * slope], [far, start + far * slope], [0, start]],
        -m.half - 1,
        m.half + 1,
      );

      const up = (solid: typeof ball) => shop.move(solid, [0, 0, m.half]);
      return {
        parts: [
          toPart("Socket", "#2f7f86", up(shop.cut(shop.add(ring, socketHandle), hollow, mouth))),
          toPart("Ball", "#f2a541", up(shop.add(ball, stem, ballHandle))),
        ],
      };
    });
  },

  motions(values) {
    const m = measure(values);
    const base = { parts: ["Ball"], pivot: [0, 0, m.half] as [number, number, number] };
    return [
      { ...base, label: "Side to side", axis: [0, 0, 1], min: -m.swing, max: m.swing },
      { ...base, label: "Up and down", axis: [0, -1, 0], min: -80, max: 90 },
      // Verder draaien botst niet, maar dan wordt de ruimte tussen steel en kom kleiner dan ingesteld.
      { ...base, label: "Twist", axis: [1, 0, 0], min: -30, max: 30 },
    ];
  },
};
