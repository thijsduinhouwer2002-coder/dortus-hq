import type { Setting, Values } from "../model";

export const settings: Setting[] = [
  { key: "size", label: "Inside width", min: 30, max: 60, step: 2, default: 36, unit: "mm" },
  { key: "height", label: "Inside height", min: 40, max: 120, step: 5, default: 80, unit: "mm" },
  { key: "difficulty", label: "Difficulty", min: 1, max: 3, step: 1, default: 2 },
  { key: "seed", label: "Maze number", min: 1, max: 9999, step: 1, default: 1 },
  { key: "gap", label: "Gap on each side", min: 0.2, max: 0.5, step: 0.05, default: 0.4, unit: "mm" },
];

/** Hoeveel de zijkanten en de onderkant van een groef wijken per mm diepte. */
export const SLOPE = 0.6;
/** Hetzelfde voor de bovenkant. Die hangt bij het printen over, 45 graden kan zonder steun. */
export const ROOF_SLOPE = 1;
/** Straal van de punt van de pen. */
const PIN_TIP = 1;
/** Zo diep steekt de pen in de groef als de deksel precies in het midden zit. */
const PIN_DEPTH = 1.7;
/** Materiaal onder de diepste plek van een groef. */
const INNER_WALL = 1.4;
/** Kleinste wand tussen twee groeven. */
const RIDGE = 1.6;

/** Alle maten in mm. Doos en deksel staan hier in de dichte stand, met de doos op z = 0. */
export type Size = ReturnType<typeof measure>;

export function measure(values: Values) {
  const read = (key: string) => {
    const { min, max, default: usual } = settings.find((setting) => setting.key === key)!;
    const value = values[key] ?? usual;
    if (!Number.isFinite(value)) throw new Error(`The setting "${key}" needs a number.`);
    return Math.min(max, Math.max(min, value));
  };
  const gap = read("gap");
  const cavity = read("size") / 2;
  const floor = 2;
  const base = 9;

  // De zijkanten van pen en groef lopen evenwijdig. Haaks gemeten zit er overal `gap` tussen.
  const sideways = gap * Math.hypot(1, SLOPE);
  const depth = PIN_DEPTH + gap;
  const grooveFloor = PIN_TIP + sideways - SLOPE * gap;
  const grooveTop = grooveFloor + SLOPE * depth;
  const roofFloor = PIN_TIP + gap * Math.hypot(1, ROOF_SLOPE) - ROOF_SLOPE * gap;
  const roofTop = roofFloor + ROOF_SLOPE * depth;
  const outer = cavity + INNER_WALL + depth;
  const top = floor + read("height");

  const sleeve = outer + gap;
  const cover = sleeve + 2.4;
  const mouth = base + gap;
  const pinBase = PIN_TIP + SLOPE * (PIN_DEPTH + gap);
  const pinHeight = pinBase + 1.5;

  const pitch = 2 * grooveTop + RIDGE;
  const columns = Math.floor((2 * Math.PI * outer) / pitch);
  const firstRow = mouth + pinHeight;
  const room = top - roofTop - RIDGE - firstRow;
  const rows = Math.floor(room / (grooveTop + roofTop + RIDGE)) + 1;

  return {
    gap,
    difficulty: read("difficulty"),
    seed: Math.round(read("seed")),
    /** Binnenstraal van de doos. */
    cavity,
    floor,
    /** Hoogte van de voet. */
    base,
    /** Buitenstraal van het doolhof. */
    outer,
    depth,
    /** Van het midden van een groef naar de zijkant of onderkant, op de bodem en aan de buitenkant. */
    grooveFloor,
    grooveTop,
    /** Hetzelfde naar de bovenkant. */
    roofFloor,
    roofTop,
    /** Bovenkant van de doos. */
    top,
    /** Binnen- en buitenstraal van de deksel. */
    sleeve,
    cover,
    /** Onderrand van de deksel. */
    mouth,
    /** Onderkant en bovenkant van het dak van de deksel. */
    ceiling: top + gap,
    roof: top + gap + 2.4,
    pinTip: PIN_TIP,
    /** Straal waar de punt van de pen zit, gemeten vanaf de as. */
    pinReach: outer - PIN_DEPTH,
    /** Straal van de pen waar hij uit de deksel komt. */
    pinBase,
    columns,
    rows,
    firstRow,
    rowStep: rows > 1 ? room / (rows - 1) : 0,
    /** Hoek tussen twee kolommen, in radialen. */
    columnStep: (2 * Math.PI) / columns,
    /** De pen en de naam zitten aan de voorkant. */
    front: -Math.PI / 2,
    /** Straal van de geribbelde randen onderaan en bovenaan. */
    grip: cover + 1.2,
    gripHeight: base,
  };
}
