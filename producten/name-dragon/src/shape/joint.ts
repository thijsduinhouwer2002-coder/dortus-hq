import { Flat, Solid } from "./kernel";

/** Uiterste hoek per gewricht in graden, naar beide kanten. */
export const MAX_ANGLE = 25;
/** Zoveel verder is er ruimte uitgesneden, zodat de uiterste stand ook vrij blijft. */
const SPARE_ANGLE = 1.5;
const ROUND = 64;

/**
 * De maten van één gewricht. Een pen hangt onder het dak van de voorste schakel, een ring aan de
 * achterste schakel ligt eromheen. De pen wordt onderaan breder dan het gat bovenin de ring, en boven de
 * ring zit het dak: zo kan hij draaien maar er niet af. Alles begint op het printbed.
 */
export type Joint = {
  clearance: number;
  /** Ruimte tussen de lijven van twee schakels. */
  gap: number;
  pin: number;
  flare: number;
  /** Hoogte van de brede voet van de pen. */
  foot: number;
  ring: number;
  /** Hoogte van de ring. */
  height: number;
  /** Ronde achterkant van de schakel. */
  round: number;
  /** Bovenkant van de schakel. */
  top: number;
  /** Halve breedte van de schakel. */
  half: number;
  tongue: number;
  /** Schuine kant bovenaan de ring. */
  bevel: number;
};

export function joint(size: number, clearance: number): Joint {
  const pin = Math.max(1.7, 2.5 * size);
  const flare = clearance + Math.max(0.6, 0.9 * size);
  const ring = pin + flare + clearance + Math.max(1.6, 2.6 * size);
  const height = Math.max(3.8, 5.6 * size);
  const round = ring + clearance + Math.max(1.4, 1.9 * size);
  return {
    clearance,
    gap: clearance + 0.2,
    pin,
    flare,
    foot: 0.7 * Math.max(0.8, size),
    ring,
    height,
    round,
    top: height + clearance + Math.max(3.2, 4 * size),
    half: Math.max(round + 1.2, 11.2 * size),
    tongue: Math.max(3.8, 5.8 * size),
    bevel: 1.7 * size,
  };
}

/** Schuine rand onderaan, want de eerste printlaag wordt vaak iets breder. */
const BED = 0.4;

const lathe = (profile: [number, number][], segments = ROUND) => new Flat([profile]).revolve(segments);

/** De pen, met de as op x = 0. Hij steekt een stukje in het dak. */
export function pin(j: Joint): Solid {
  const wide = j.pin + j.flare, roof = j.height + j.clearance;
  return lathe([
    [0, 0], [wide - BED, 0], [wide, BED], [wide, j.foot],
    [j.pin, j.foot + j.flare], [j.pin, roof - 0.5], [j.pin + 0.5, roof], [j.pin + 0.5, roof + 0.6], [0, roof + 0.6],
  ]);
}

/** De ring met zijn tong naar achteren. `reach` is tot waar de tong in het lijf steekt. */
export function ring(j: Joint, reach: number): Solid {
  const { clearance: c, height: h } = j;
  // Schuin gemeten is de ruimte ook c. Een beetje extra omdat een rond gat uit rechte stukjes bestaat.
  const hole = j.pin + c + 0.02, wide = j.pin + j.flare + c + 0.02;
  const slant = c * (Math.SQRT2 - 1);
  const outer = lathe([
    [0, 0], [j.ring - BED, 0], [j.ring, BED], [j.ring, h - j.bevel], [j.ring - j.bevel, h], [0, h],
  ]);
  const y = j.tongue / 2, b = Math.min(j.bevel, y - 1);
  const tongue = new Flat([[
    [-y + BED, 0], [y - BED, 0], [y, BED], [y, h - b], [y - b, h], [-y + b, h], [-y, h - b], [-y, BED],
  ]]).extrude(reach).rotate(90, 0, 90);
  const bore = lathe([
    [0, -1], [wide + BED, -1], [wide + BED, 0], [wide, BED], [wide, j.foot + slant],
    [hole, j.foot + slant + (wide - hole)], [hole, h - 0.5], [hole + 0.5, h], [hole + 0.5, h + 1], [0, h + 1],
  ]);
  return outer.add(tongue).subtract(bore);
}

/** De holte waar ring en tong in draaien, open aan de achterkant. */
export function pocket(j: Joint): Solid {
  const { clearance: c } = j;
  const r = j.ring + c + 0.02, roof = j.height + c;
  const around = lathe([
    [0, -1], [r + BED, -1], [r + BED, 0], [r, BED], [r, j.height - j.bevel + c * 0.42], [r - j.bevel, roof + 0.001], [0, roof + 0.001],
  ]);
  // Boven de opening loopt het dak naar achteren schuin omhoog, dan hoeft er geen steun onder.
  const edge = j.round + 1;
  const lip = 0.9, slope = 0.85;
  const start = Math.max(j.pin + 1, j.round - (j.top - lip - roof) / slope);
  const mouth = lathe([[0, -1], [edge, -1], [edge, roof + (edge - start) * slope], [start, roof], [0, roof]]);
  const y = j.tongue / 2 + c;
  const beam = Flat.square([edge * 2, y * 2]).translate([0, -y]);
  const sweep: Flat[] = [];
  const turn = MAX_ANGLE + SPARE_ANGLE;
  for (let i = 0; i <= 12; i++) sweep.push(beam.rotate(-turn + (i / 12) * 2 * turn));
  return around.add(mouth.intersect(Flat.union(sweep).extrude(j.top + 4).translate(0, 0, -2)));
}

/** De achterkant van een schakel van boven gezien, met de pen op x = 0. */
export function tailOutline(j: Joint, long: number): Flat {
  const straight = -j.round * 0.35;
  return Flat.hull([
    Flat.circle(j.round, ROUND * 2),
    new Flat([[[-long, -j.half], [straight, -j.half], [straight, j.half], [-long, j.half]]]),
  ]);
}

/** Wat de volgende schakel vrij moet laten, over de hele beweging. */
export function sweptOutline(j: Joint, long: number): Flat {
  // Dezelfde maat komt bij bijna elke schakel terug, dus één keer rekenen is genoeg.
  const key = `${j.round} ${j.half} ${j.gap} ${long}`;
  if (swept?.key !== key) swept = { key, points: sweep(j, long).toPolygons() };
  return new Flat(swept.points);
}

let swept: { key: string; points: [number, number][][] } | undefined;

function sweep(j: Joint, long: number): Flat {
  const wide = tailOutline(j, long).offset(j.gap, "Round", 2, ROUND);
  const turn = MAX_ANGLE + SPARE_ANGLE;
  const steps = 20;
  return Flat.union(Array.from({ length: steps + 1 }, (_, i) => wide.rotate(-turn + (i / steps) * 2 * turn))).simplify(0.01);
}
