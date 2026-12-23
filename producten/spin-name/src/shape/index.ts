import type { Generator, Model, Part, Setting, Values } from "../model";
import { baseRadius, gearOutline, meshedPhase, moduleForRoot, pitchRadius, rootRadius, tipRadius, type Point2 } from "./gear";
import { SplinterError, toPart, withKit, type CrossSection, type Kit, type Manifold } from "./solid";
import { cleanName, letterOutline, MAX_LETTERS, readsUpsideDown, skippedCharacters } from "./text";

export { ready } from "./solid";
export { designChecked, inspect, inspection } from "./inspect";
export { cleanName, MAX_LETTERS, skippedCharacters } from "./text";

/** Dikte van de tandwielen en de lijst. */
export const THICKNESS = 7;
/** Zo ver steken letters en tekens boven de tandwielen uit. */
export const RELIEF = 1;
const LEVELS = [0, THICKNESS, THICKNESS + RELIEF];
/** Naam van de lijst waar alles in draait. */
export const FRAME = "Frame";
/** Naam van het wiel waar je aan draait. */
export const WHEEL = "Wheel";

const COLORS = { frame: "#27424d", wheel: "#f2a541", gears: ["#2f8f9d", "#59b3a8"], letter: "#fff7e6" };

const WHEEL_TEETH = 22;
/** Tanden voor letters die op hun kop anders zijn, en voor letters die dan hetzelfde lijken. */
const TEETH = [15, 14, 16, 17];
const TEETH_HALF_TURN = [17, 16, 18];
const FEWEST_TEETH = 14;
const AVERAGE_TEETH = 16;

/** De tandpunten zijn boven en onder zo ver afgeschuind. De lijst valt daar overheen. */
const LIP = 1.5;
/** Rand van de lijst om de tandwielen. */
const WALL = 4.5;
/** Een lange lijst buigt makkelijker door, dus die krijgt per letter boven de zes een bredere rand. */
const wallFor = (letters: number) => WALL + 0.15 * Math.max(0, letters - 6);
/** Zo ver knippen we de scherpe punten van de lijst weg. Wat overblijft is overal ongeveer 1,2 mm of dikker. */
const POINT_CUT = 1.5;
const EDGE = 0.6;
/** Vrije rand rond een letter. */
const LETTER_MARGIN = 0.4;
const LETTER_PER_RADIUS = 1.55;
const FLATTEST = (20 * Math.PI) / 180;
/** Steiler lees je geen naam meer, maar twee losse regels. */
const STEEPEST = (31 * Math.PI) / 180;
const CIRCLE = 128;

export const settings: Setting[] = [
  { key: "letter", label: "Letter height", min: 10, max: 22, step: 1, default: 14, unit: "mm" },
  { key: "gap", label: "Space between parts", min: 0.3, max: 0.45, step: 0.05, default: 0.3, unit: "mm" },
  { key: "bed", label: "Longest size", min: 170, max: 350, step: 10, default: 250, unit: "mm" },
];

export type Gear = {
  /** Naam van het tandwiel in `model` en `view`. */
  part: string;
  /** Naam van de losse letter in `view`. */
  letterPart?: string;
  letter: string;
  origin: [number, number, number];
  axis: [number, number, number];
  teeth: number;
  /** Hoeveel hij draait als het draaiwiel één keer rondgaat, zonder speling. Min is de andere kant op. */
  ratio: number;
  /** Naam van het tandwiel dat hem aandrijft. Leeg bij het draaiwiel. */
  drivenBy?: string;
};

export type Design = {
  /** Het printbestand, in de beginstand: alles door elkaar. */
  model: Model;
  /** Voor op het scherm: hetzelfde, maar de letters zijn losse onderdelen met een eigen kleur. */
  view: Model;
  gears: Gear[];
  driver: string;
  /**
   * Graden per onderdeel van `view` nadat het draaiwiel `turn` keer rond is, positief is tegen de klok in.
   * De speling zit erin: een tandwiel begint pas te draaien als de tanden elkaar raken.
   */
  angles(turn: number): Record<string, number>;
  letterHeight: number;
  /** Ruimte tussen losse delen, in mm. */
  gap: number;
  /** Zoveel graden kan de losste letter bewegen terwijl het wiel stilstaat. Telt op langs de rij. */
  play: number;
  size: [number, number, number];
  skipped: string[];
};

export type Placed = Gear & { x: number; y: number; phase: number; lag: number; high: boolean; parent?: Placed };

export function createSpinName(name: string): Generator {
  return { id: "spin-name", name: "Spin Name", settings, build: (values) => design(name, values).model };
}

/** De indeling van een naam, zonder de vorm zelf: welk wiel staat waar en hoe groot. */
export type Plan = { letters: string[]; teeth: number[]; module: number; rise: number; gap: number };

export function plan(name: string, values: Values): Plan {
  const letters = [...cleanName(name)];
  if (letters.length === 0) throw new Error("Type at least one letter.");
  const wanted = Object.fromEntries(settings.map((s) => [s.key, Math.min(s.max, Math.max(s.min, values[s.key] ?? s.default))]));
  const gap = wanted.gap!;
  const teeth = chooseTeeth(letters);
  return { letters, teeth, gap, ...fit(teeth, wanted.letter!, gap, wanted.bed!) };
}

const ATTEMPTS = 10;

/** `accept` mag een ontwerp afkeuren. Dan proberen we een haar kleinere maat, net als bij een plat driehoekje. */
export function design(name: string, values: Values, accept: (made: Design) => boolean = () => true): Design {
  const { letters, teeth, module, rise, gap } = plan(name, values);
  for (let attempt = 0; attempt < ATTEMPTS; attempt++) {
    // Heel soms laat het rekenen een plat driehoekje achter. Een duizendste kleiner valt alles net anders.
    const smaller = 1 - attempt / 1000;
    try {
      const made = assemble(name, letters, teeth, module * smaller, rise * smaller, gap);
      if (accept(made)) return made;
    } catch (error) {
      if (!(error instanceof SplinterError) || attempt === ATTEMPTS - 1) throw error;
    }
  }
  throw new Error("No size of this name passed the check.");
}

function assemble(name: string, letters: string[], teeth: number[], module: number, rise: number, gap: number): Design {
  const placed = place(letters, teeth, module, rise, gap);

  const angles = (turn: number): Record<string, number> => {
    const result: Record<string, number> = {};
    for (const gear of placed) {
      let angle = -360 * turn;
      if (gear.parent) {
        const pushed = (-result[gear.parent.part]! * gear.parent.teeth) / gear.teeth;
        angle = Math.sign(pushed) * Math.max(0, Math.abs(pushed) - gear.lag);
      }
      result[gear.part] = angle;
    }
    for (const gear of placed) if (gear.letterPart) result[gear.letterPart] = result[gear.part]!;
    return result;
  };

  const parts = withKit((kit) => build(kit, placed, module, gap, angles(1)));
  return {
    ...parts,
    gears: placed.map(({ part, letterPart, letter, origin, axis, teeth, ratio, parent }) => (
      { part, letterPart, letter, origin, axis, teeth, ratio, drivenBy: parent?.part }
    )),
    driver: WHEEL,
    angles,
    letterHeight: letterHeight(module, gap),
    gap,
    play: Math.max(...placed.map(looseness)),
    skipped: skippedCharacters(name),
  };
}

/** Zoveel graden kan dit tandwiel bewegen terwijl het draaiwiel stilstaat. */
export const looseness = (gear: Placed): number =>
  gear.parent ? (looseness(gear.parent) * gear.parent.teeth) / gear.teeth + 2 * gear.lag : 0;

/**
 * Hoeveel letters er op een bed van deze maat mogen. Bij kleinere tandwielen telt de speling zwaarder,
 * en dan kunnen de buitenste letters van een lange naam zichtbaar scheef zakken.
 */
export const maxLetters = (bed: number): number => (bed < 200 ? 9 : MAX_LETTERS);

/** Verschillende tandwielen naast elkaar, zodat elke letter in het begin anders scheef staat. */
function chooseTeeth(letters: string[]): number[] {
  const chosen: number[] = [];
  for (const letter of letters) {
    let options = readsUpsideDown(letter) ? TEETH_HALF_TURN : TEETH;
    // In een lange rij is elke tand minder winst: dan worden de letters groter en is er minder speling.
    if (letters.length > 9 && options === TEETH_HALF_TURN) options = options.slice(0, 2);
    const before = chosen.slice(options.length > 2 ? -2 : -1);
    const start = chosen.length % options.length;
    const turned = [...options.slice(start), ...options.slice(0, start)];
    chosen.push(turned.find((count) => !before.includes(count))!);
  }
  return chosen;
}

const letterRadius = (teeth: number, module: number, gap: number) => rootRadius(teeth, module, gap) - gap / 2 - LETTER_MARGIN;
const letterHeight = (module: number, gap: number) => LETTER_PER_RADIUS * letterRadius(FEWEST_TEETH, module, gap);
const moduleFor = (height: number, gap: number) =>
  moduleForRoot(FEWEST_TEETH, height / LETTER_PER_RADIUS + gap / 2 + LETTER_MARGIN, gap);

/** De middelste letter hangt laag, met het draaiwiel eronder. */
const middleOf = (count: number) => Math.floor((count - 1) / 2);

/** Afstand van elke letter tot de vorige als de rijen `rise` uit elkaar liggen. */
const strides = (teeth: number[], module: number, rise: number) =>
  teeth.slice(1).map((count, i) => Math.sqrt(((count + teeth[i]!) * module / 2) ** 2 - rise ** 2));

/** Zo vlak mogelijk als de naam past, anders steiler golven, en pas daarna kleiner. */
function fit(teeth: number[], height: number, gap: number, longest: number): { module: number; rise: number } {
  let module = moduleFor(height, gap);
  for (;;) {
    for (let step = 0; step <= 8; step++) {
      const slope = FLATTEST + ((STEEPEST - FLATTEST) * step) / 8;
      const rise = AVERAGE_TEETH * module * Math.sin(slope);
      const side = (count: number) => tipRadius(count, module) - gap / 2 + gap + wallFor(teeth.length);
      const width = strides(teeth, module, rise).reduce((sum, stride) => sum + stride, 0) + side(teeth[0]!) + side(teeth.at(-1)!);
      if (width <= longest) return { module, rise };
    }
    module *= 0.99;
  }
}

export function place(letters: string[], teeth: number[], module: number, rise: number, gap: number): Placed[] {
  const middle = middleOf(letters.length);
  const stride = strides(teeth, module, rise);
  const xs = [0];
  for (const step of stride) xs.push(xs.at(-1)! + step);
  const lag = (count: number) => ((gap / baseRadius(count, module)) * 180) / Math.PI;

  const wheel: Placed = {
    part: WHEEL, letterPart: "Wheel arrow", letter: "", axis: [0, 0, 1], teeth: WHEEL_TEETH, ratio: 1, lag: 0, phase: 0, high: false,
    x: xs[middle]!, y: -pitchRadius(teeth[middle]!, module) - pitchRadius(WHEEL_TEETH, module), origin: [0, 0, 0],
  };
  const row: Placed[] = [];
  const add = (i: number, parent: Placed) => {
    const high = (i - middle) % 2 !== 0;
    const x = xs[i]!, y = high ? rise : 0;
    row[i] = {
      part: `Gear ${i + 1}`, letterPart: letters[i] === " " ? undefined : `Letter ${i + 1}`, letter: letters[i]!,
      axis: [0, 0, 1], origin: [0, 0, 0], teeth: teeth[i]!, x, y, high, parent, lag: lag(teeth[i]!),
      ratio: (-parent.ratio * parent.teeth) / teeth[i]!,
      phase: meshedPhase(parent, teeth[i]!, Math.atan2(y - parent.y, x - parent.x)),
    };
  };
  add(middle, wheel);
  for (let i = middle - 1; i >= 0; i--) add(i, row[i + 1]!);
  for (let i = middle + 1; i < letters.length; i++) add(i, row[i - 1]!);

  // Eerst het draaiwiel, dan van binnen naar buiten: wie aandrijft staat voor wie meedraait.
  const order = [wheel, ...row.map((gear, i) => ({ gear, far: Math.abs(i - middle) })).sort((a, b) => a.far - b.far).map(({ gear }) => gear)];
  const left = Math.min(...order.map((gear) => gear.x - tipRadius(gear.teeth, module)));
  const right = Math.max(...order.map((gear) => gear.x + tipRadius(gear.teeth, module)));
  const low = Math.min(...order.map((gear) => gear.y - tipRadius(gear.teeth, module)));
  const high = Math.max(...order.map((gear) => gear.y + tipRadius(gear.teeth, module)));
  for (const gear of order) {
    gear.x -= (left + right) / 2;
    gear.y -= (low + high) / 2;
    gear.origin = [gear.x, gear.y, 0];
  }
  return order;
}

function build(
  kit: Kit, placed: Placed[], module: number, gap: number, final: Record<string, number>,
): Pick<Design, "model" | "view" | "size"> {
  const { lib: { CrossSection, Manifold }, keep } = kit;
  const model: Part[] = [], view: Part[] = [];
  const raised = (shape: CrossSection, from: number) =>
    keep(keep(shape.extrude(THICKNESS + RELIEF - from)).translate(0, 0, from));
  /** Tekent `shape` als reliëf op `body`: vast in het printbestand, los op het scherm. */
  const finish = (part: string, color: string, body: Manifold, reliefName: string | undefined, shape: CrossSection | undefined) => {
    view.push(toPart(part, color, body, LEVELS));
    if (!reliefName || !shape) {
      model.push(toPart(part, color, body, LEVELS));
      return;
    }
    view.push(toPart(reliefName, COLORS.letter, raised(shape, THICKNESS), LEVELS));
    model.push(toPart(part, color, keep(body.add(raised(shape, THICKNESS - 1))), LEVELS));
  };

  const frame = buildFrame(kit, placed, module, gap);
  const wheel = placed[0]!;
  const markAt = wheel.y - (tipRadius(WHEEL_TEETH, module) + gap / 2);
  const mark = keep(new CrossSection([[
    [wheel.x, markAt - 0.4], [wheel.x - 2.4, markAt - 3.6], [wheel.x + 2.4, markAt - 3.6],
  ]]));
  finish(FRAME, COLORS.frame, frame, "Frame mark", mark);

  for (const gear of placed) {
    let body = buildGear(kit, gear, module, gap);
    let relief: CrossSection | undefined;
    if (gear === wheel) {
      const inside = letterRadius(WHEEL_TEETH, module, gap);
      const hole = inside * 0.38;
      const drill = keep(Manifold.cylinder(THICKNESS + 2, hole, hole, 64));
      body = keep(body.subtract(keep(drill.translate(gear.x, gear.y - (inside - hole - 1.2), -1))));
      relief = keep(keep(new CrossSection([turnArrow(inside)])).translate(gear.x, gear.y));
    } else if (gear.letterPart) {
      const outline = letterOutline(gear.letter, letterHeight(module, gap), letterRadius(gear.teeth, module, gap));
      const upright = keep(CrossSection.nonZero(outline));
      // Zo ver terugdraaien dat de letter na één draai van het wiel precies recht staat.
      relief = keep(keep(upright.rotate(-final[gear.part]!)).translate(gear.x, gear.y));
    }
    const color = gear === wheel ? COLORS.wheel : COLORS.gears[gear.high ? 1 : 0]!;
    finish(gear.part, color, body, gear.letterPart, relief);
  }

  const { min, max } = frame.boundingBox();
  return { model: { parts: model }, view: { parts: view }, size: [max[0] - min[0], max[1] - min[1], THICKNESS + RELIEF] };
}

/** Omtrek van een tandwiel zoals het geprint wordt, om 0, 0. */
export function printedOutline({ lib: { CrossSection }, keep }: Kit, teeth: number, phase: number, module: number, gap: number): CrossSection {
  // Iedereen geeft de helft van de speling, dan blijft tussen twee tanden overal de hele speling over.
  const exact = keep(new CrossSection([gearOutline(teeth, module, phase, gap)]));
  return keep(keep(exact.offset(-gap / 2, "Miter", 2)).simplify(0.002));
}

function buildGear(kit: Kit, gear: Placed, module: number, gap: number): Manifold {
  const { lib: { Manifold }, keep } = kit;
  const outline = printedOutline(kit, gear.teeth, gear.phase, module, gap);
  const tip = tipRadius(gear.teeth, module) - gap / 2;
  const cone = keep(Manifold.revolve([[
    [0, 0], [tip - LIP, 0], [tip + 0.5, LIP + 0.5], [tip + 0.5, THICKNESS - LIP - 0.5], [tip - LIP, THICKNESS], [0, THICKNESS],
  ]], CIRCLE));
  const slab = keep(keep(outline.extrude(THICKNESS + 2)).translate(0, 0, -1));
  return keep(keep(slab.intersect(cone)).translate(gear.x, gear.y, 0));
}

/** De lijst: een plaat met voor elk tandwiel een kamer waar het in kan draaien, maar niet uit kan. */
function buildFrame({ lib: { CrossSection, Manifold }, keep }: Kit, placed: Placed[], module: number, gap: number): Manifold {
  const tips = placed.map((gear) => tipRadius(gear.teeth, module) - gap / 2);
  // Een cirkel van rechte stukjes ligt tussen de hoeken iets te ver naar binnen. Dat trekken we recht.
  const round = 1 / Math.cos(Math.PI / CIRCLE);
  const circles = (extra: number) => keep(CrossSection.union(placed.map((gear, i) =>
    keep(keep(CrossSection.circle((tips[i]! + extra) * round, CIRCLE)).translate(gear.x, gear.y)))));

  /** Haalt punten weg die niets aan de rand toevoegen, dat scheelt veel rekenwerk. */
  const tidy = (shape: CrossSection) => keep(keep(shape).simplify(0.01));

  // Smalle hoeken tussen de cirkels opvullen, zodat de rand vloeiend loopt.
  const outside = tidy(tidy(circles(gap + wallFor(placed.length - 1)).offset(9, "Round", 2, CIRCLE)).offset(-9, "Round", 2, CIRCLE));
  const edge = keep(tidy(outside.offset(2, "Round", 2, 32)).subtract(tidy(outside.offset(-EDGE, "Round", 2, 32))));
  const edgeRing = keep(edge.extrude(EDGE + 1));
  const slope = gap * Math.SQRT2;
  const chambers = placed.map((gear, i) => {
    const wide = (tips[i]! + gap) * round, narrow = (tips[i]! - LIP + slope) * round;
    const climb = wide - narrow;
    const chamber = keep(Manifold.revolve([[
      [0, -1], [narrow - 1, -1], [wide, climb], [wide, THICKNESS - climb], [narrow - 1, THICKNESS + 1], [0, THICKNESS + 1],
    ]], CIRCLE));
    return keep(chamber.translate(gear.x, gear.y, 0));
  });
  // Waar twee tandwielen elkaar raken, loopt de lijst uit in scherpe punten. Daar halen we alles weg wat te dun is.
  const passages = placed.flatMap((gear) => {
    const { parent } = gear;
    if (!parent) return [];
    const a = tips[placed.indexOf(parent)]! + gap, b = tips[placed.indexOf(gear)]! + gap;
    const dx = gear.x - parent.x, dy = gear.y - parent.y, between = Math.hypot(dx, dy);
    const along = (between ** 2 + a ** 2 - b ** 2) / (2 * between), aside = Math.sqrt(a ** 2 - along ** 2);
    const ends = [1, -1].map((side) => keep(keep(CrossSection.circle(POINT_CUT, 40)).translate(
      parent.x + (along * dx - side * aside * dy) / between, parent.y + (along * dy + side * aside * dx) / between,
    )));
    return [keep(keep(keep(CrossSection.hull(ends)).extrude(THICKNESS + 2)).translate(0, 0, -1))];
  });
  const solid = keep(outside.extrude(THICKNESS));
  return keep(Manifold.difference([
    solid, ...chambers, ...passages, keep(edgeRing.translate(0, 0, -1)), keep(edgeRing.translate(0, 0, THICKNESS - EDGE)),
  ]));
}

/** Een gebogen pijl met de klok mee, over de bovenkant van het draaiwiel. */
function turnArrow(inside: number): Point2[] {
  const middle = inside * 0.66, half = inside * 0.085, head = inside * 0.24;
  const from = (165 * Math.PI) / 180, neck = (42 * Math.PI) / 180, point = (12 * Math.PI) / 180;
  const at = (radius: number, angle: number): Point2 => [radius * Math.cos(angle), radius * Math.sin(angle)];
  const steps = 32;
  const arc = (radius: number) => Array.from({ length: steps + 1 }, (_, i) => at(radius, neck + ((from - neck) * i) / steps));
  return [at(middle, point), at(middle + head, neck), ...arc(middle + half), ...arc(middle - half).reverse(), at(middle - head, neck)];
}
