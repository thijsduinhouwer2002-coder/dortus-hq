import type { Generator, Values } from "../model";
import { makeBox } from "./box";
import { makeCover } from "./cover";
import { toPart, withWorkshop } from "./kernel";
import { makeMaze, type Maze } from "./maze";
import { measure, settings, type Size } from "./size";
import { readText, type GiftText } from "./text";

export { ready } from "./kernel";
export { maxMessage, maxName, unsupported, type GiftText } from "./text";

export const BOX = "Box";
export const COVER = "Cover";

/** Ruimte tussen de twee delen op het printbed. */
const BED_SPACE = 8;

/** Een stand van de deksel: gedraaid om de as (radialen) en opgetild (mm), geteld vanaf dicht. */
export type Step = { turn: number; lift: number };

export type Assembly = {
  /** Van de printstand naar het dichte doosje, met de as op x = y = 0 en de onderkant op z = 0. */
  closed: Record<string, number[]>;
  /** De delen die bij het openen draaien en omhoog gaan. */
  moving: string[];
  /** De enige weg van dicht tot helemaal los. Tussen twee stappen beweegt de deksel recht. */
  path: Step[];
};

/** Een doosje dat pas opengaat als je de pen door het doolhof draait. */
export function mazeGift(text: GiftText): Generator {
  return {
    id: "maze-gift",
    name: "Maze Gift",
    settings,
    build(values) {
      const size = measure(values);
      const words = readText(text);
      return withWorkshop((shop) => {
        const box = shop.move(makeBox(shop, size, mazeOf(size)), [-bedOffset(size), 0, 0]);
        // De deksel print met het dak op het bed.
        const cover = shop.turn(makeCover(shop, size, words), [0, 180, 0]);
        return {
          parts: [
            toPart(BOX, "#f2b632", box),
            toPart(COVER, "#3a6ea5", shop.move(cover, [bedOffset(size), 0, size.roof])),
          ],
        };
      });
    },
  };
}

export function assembly(_text: GiftText, values: Values): Assembly {
  const size = measure(values);
  const offset = bedOffset(size);
  const { solution } = mazeOf(size);
  const path = solution.map(({ column, row }) => ({
    turn: (column - solution[0]!.column) * size.columnStep,
    lift: row * size.rowStep,
  }));
  const { turn } = path[path.length - 1]!;
  path.push({ turn, lift: size.top - size.mouth + 5 });
  return {
    closed: {
      [BOX]: [1, 0, 0, offset, 0, 1, 0, 0, 0, 0, 1, 0],
      [COVER]: [-1, 0, 0, offset, 0, 1, 0, 0, 0, 0, -1, size.roof],
    },
    moving: [COVER],
    path,
  };
}

function mazeOf(size: Size): Maze {
  return makeMaze(size.columns, size.rows, size.difficulty, size.seed);
}

function bedOffset(size: Size): number {
  return size.grip + BED_SPACE / 2;
}
