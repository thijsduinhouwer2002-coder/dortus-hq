import { Flat, Solid } from "./kernel";

/** Uiterste hoek per gewricht in graden, naar beide kanten. */
export const MAX_ANGLE = 25;
/** Zoveel verder is er ruimte uitgesneden, zodat de uiterste stand ook vrij blijft. */
const SPARE_ANGLE = 1.5;
const ROUND = 64;
/** Zo steil loopt het dak boven de ring omhoog. Per printlaag van 0,2 mm steekt het dan minder dan 0,3 mm uit. */
const ROOF_SLOPE = 0.7;
/** De pen loopt bovenaan over deze hoogte en breedte steil uit, tot het dak begint. */
const NECK = 0.5;
/** Zo dik blijft het dak op zijn dunste plek, aan de achterrand. */
const LIP = 0.9;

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
  const pin = Math.max(2, 2.6 * size);
  const flare = clearance + Math.max(1.4, 1.4 * size);
  const ring = pin + flare + clearance + Math.max(1.6, 2.2 * size);
  const height = Math.max(3.2, 3.8 * size);
  const round = ring + clearance + Math.max(1.4, 1.9 * size);
  const roof = height + clearance;
  return {
    clearance,
    gap: clearance + 0.2,
    pin,
    flare,
    foot: 0.7 * Math.max(0.8, size),
    ring,
    height,
    round,
    // Hoog genoeg voor het schuine dak, van de pen tot de achterrand.
    top: Math.max(roof + 3.2, roof + 4 * size, roof + NECK + (round - pin - NECK) * ROOF_SLOPE + LIP),
    half: Math.max(round + 1.2, 11.2 * size),
    tongue: Math.max(3.8, 5.8 * size),
    // De ring loopt bijna tot het gat schuin toe. Zo sluit het dak erboven meteen aan op de pen, want
    // een pen die lang los staat kan omvallen tijdens het printen.
    bevel: Math.min(ring - pin - clearance - 0.6, height - 0.6),
  };
}

/** Schuine rand onderaan, want de eerste printlaag wordt vaak iets breder. */
const BED = 0.4;
/** De pen staat tijdens het printen even los, dus die houdt zoveel mogelijk vlak op het bed. */
const PIN_BED = 0.25;

const lathe = (profile: [number, number][], segments = ROUND) => new Flat([profile]).revolve(segments);

/** De pen, met de as op x = 0. Hij steekt een stukje in het dak. */
export function pin(j: Joint): Solid {
  const wide = j.pin + j.flare, roof = j.height + j.clearance;
  return lathe([
    [0, 0], [wide - PIN_BED, 0], [wide, PIN_BED], [wide, j.foot],
    [j.pin, j.foot + j.flare], [j.pin, roof - NECK], [j.pin + NECK, roof + NECK], [j.pin + NECK, roof + NECK + 0.6], [0, roof + NECK + 0.6],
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
  // Net iets anders dan de buitenrand, anders liggen hun hoekpunten bij sommige maten precies op één lijn.
  const flat = BED + 0.013;
  const bore = lathe([
    [0, -1], [wide + flat, -1], [wide + flat, 0], [wide, flat], [wide, j.foot + slant],
    [hole, j.foot + slant + (wide - hole)], [hole, h - 0.5], [hole + 0.5, h], [hole + 0.5, h + 1], [0, h + 1],
  ]);
  return outer.add(tongue).subtract(bore);
}

/** De holte waar ring en tong in draaien, open aan de achterkant. */
export function pocket(j: Joint): Solid {
  const { clearance: c } = j;
  const r = j.ring + c + 0.02, roof = j.height + c;
  // Het dak loopt vanaf de pen naar alle kanten schuin omhoog. Zo hangt nergens een laag los in de lucht.
  const start = j.pin + NECK, low = roof + NECK;
  const wall = j.height - j.bevel + c * 0.42;
  // Hier komt de schuine kant van de wand het dak tegen.
  const meet = (r + wall - low + ROOF_SLOPE * start) / (1 + ROOF_SLOPE);
  const around = lathe([
    [0, -1], [r + BED, -1], [r + BED, 0], [r, BED], [r, wall], [meet, wall + r - meet], [start, low], [0, low],
  ]);
  const edge = j.round + 1;
  const mouth = lathe([[0, -1], [edge, -1], [edge, low + (edge - start) * ROOF_SLOPE], [start, low], [0, low]]);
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
