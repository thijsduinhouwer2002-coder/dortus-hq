import { turning, type Motion } from "./check";
import type { Generator, Values } from "./model";
import { createSpinName, design } from "./shape";

const NAME = "EMMA";
/** Zoveel graden draait het wiel voor één tand. Daarna herhaalt alles zich. */
const ONE_TOOTH = 17;

/** De modellen die de controles in src/check nalopen. De hele draai staat in src/shape. */
export const generators: (Generator & { motions(values: Values): Motion[] })[] = [{
  ...createSpinName(NAME),
  motions: (values) => [turning("Turn", design(NAME, values).gears, { to: ONE_TOOTH })],
}];
