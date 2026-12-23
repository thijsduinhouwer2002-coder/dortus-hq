export type Point2 = [number, number];

/** Hoek waaronder de tanden op elkaar duwen. */
const PRESSURE = (22 * Math.PI) / 180;
/** Hoogte en diepte van een tand, in keren de module. */
const ADDENDUM = 0.9;
/** Ruimte onder een tandpunt, in keren de module. */
const ROOT_SPACE = 0.25;
const FLANK_POINTS = 6;

export const pitchRadius = (teeth: number, module: number): number => (teeth * module) / 2;
export const baseRadius = (teeth: number, module: number): number => pitchRadius(teeth, module) * Math.cos(PRESSURE);
export const tipRadius = (teeth: number, module: number): number => pitchRadius(teeth, module) + ADDENDUM * module;
/** De voet ligt minstens `gap` dieper dan nodig, zodat tanden ook vrij blijven als de assen naar elkaar toe schuiven. */
export const rootRadius = (teeth: number, module: number, gap: number): number =>
  pitchRadius(teeth, module) - ADDENDUM * module - Math.max(ROOT_SPACE * module, gap);
/** De module waarbij de voet van een tandwiel op straal `radius` ligt. */
export const moduleForRoot = (teeth: number, radius: number, gap: number): number =>
  Math.max(radius / (teeth / 2 - ADDENDUM - ROOT_SPACE), (radius + gap) / (teeth / 2 - ADDENDUM));

const involute = (angle: number): number => Math.tan(angle) - angle;

/**
 * Omtrek van een tandwiel met evolvente tanden. De speling tussen de tanden moet er nog af, alleen de voet is al diep genoeg.
 * Er staat een tand precies in de richting `phase` (in radialen).
 */
export function gearOutline(teeth: number, module: number, phase: number, gap: number): Point2[] {
  const base = baseRadius(teeth, module), tip = tipRadius(teeth, module), root = rootRadius(teeth, module, gap);
  const half = Math.PI / (2 * teeth) + involute(PRESSURE);
  const start = Math.max(base, root);
  const flank: Point2[] = root < base ? [[root, half]] : [];
  for (let i = 0; i <= FLANK_POINTS; i++) {
    // Kwadratisch verdeeld: dicht bij de voet buigt de flank het meest.
    const radius = start + (tip - start) * (i / FLANK_POINTS) ** 1.5;
    flank.push([radius, half - involute(Math.acos(Math.min(1, base / radius)))]);
  }
  const points: Point2[] = [];
  const add = (radius: number, angle: number) => points.push([radius * Math.cos(angle), radius * Math.sin(angle)]);
  for (let tooth = 0; tooth < teeth; tooth++) {
    const middle = phase + (tooth / teeth) * 2 * Math.PI;
    for (const [radius, angle] of flank) add(radius, middle - angle);
    add(tip, middle);
    for (const [radius, angle] of [...flank].reverse()) add(radius, middle + angle);
    add(root, middle + Math.PI / teeth);
  }
  return points;
}

/** Zoekt de stand waarin een tandwiel midden in de tanden van zijn buur past. */
export function meshedPhase(
  parent: { teeth: number; phase: number }, teeth: number, direction: number,
): number {
  const turn = 2 * Math.PI;
  const along = ((direction - parent.phase) * parent.teeth) / turn;
  return direction + Math.PI - ((0.5 - along) * turn) / teeth;
}
