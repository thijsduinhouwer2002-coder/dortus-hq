import type { Matrix } from "../check";
import type { Model } from "../model";
import { carveMaze, ROUND } from "../shape/box";
import { makePin } from "../shape/cover";
import { toPart, withWorkshop, type Solid, type Vec2, type Workshop } from "../shape/kernel";
import type { Maze } from "../shape/maze";
import { measure, ROOF_SLOPE, SLOPE, type Size } from "../shape/size";
import { layOutName } from "../shape/text";

/**
 * Een klein teststukje om eerst te printen: een ring met dezelfde pen als in de deksel, en vier
 * paaltjes met dezelfde groef als in de doos. Elk paaltje heeft een andere speling. Het kleinste
 * getal waarbij de ring soepel een heel rondje draait, is de speling voor deze printer.
 */

/** De spelingen om te proberen, in mm per kant. */
export const FIT_GAPS = [0.2, 0.3, 0.4, 0.5];

export const POSTS = "Posts";
export const RING = "Ring";

/** Binnenstraal van de ring. Die is voor alle paaltjes hetzelfde, alleen het paaltje wordt dunner. */
const SLEEVE = 11.6;
const RING_WALL = 2.4;
/** Hoe ver de pen uit de ring steekt. */
const PIN_LENGTH = 2.1;
const PIN_TIP = 1;
const POINTER = 2;
const PLATE = 2;
/** Ruimte onder de ring als de pen in de groef zit. */
const UNDER_RING = 1;
const CELL: Vec2 = [34, 42];
/** Hoe ver het paaltje achter het midden van zijn vak staat, zodat het getal ervoor past. */
const BACK = 5;
const LABEL = 6;
const COLUMNS = 12;
const BED_SPACE = 6;

/** Eén groef helemaal rond, met één opening naar boven. */
const loop: Maze = {
  columns: COLUMNS,
  rows: 1,
  right: new Array<boolean>(COLUMNS).fill(true),
  up: new Array<boolean>(COLUMNS).fill(false),
  start: 0,
  exit: 0,
  solution: [{ column: 0, row: 0 }],
};

function measurePost(gap: number): Size {
  const grooveFloor = PIN_TIP + gap * Math.hypot(1, SLOPE) - SLOPE * gap;
  const grooveTop = grooveFloor + SLOPE * PIN_LENGTH;
  const roofFloor = PIN_TIP + gap * Math.hypot(1, ROOF_SLOPE) - ROOF_SLOPE * gap;
  const roofTop = roofFloor + ROOF_SLOPE * PIN_LENGTH;
  const firstRow = PLATE + UNDER_RING + ringHeight / 2;
  return {
    ...measure({}),
    gap,
    base: PLATE,
    outer: SLEEVE - gap,
    depth: PIN_LENGTH,
    grooveFloor,
    grooveTop,
    roofFloor,
    roofTop,
    top: firstRow + roofTop + 1.6,
    cavity: SLEEVE - PIN_LENGTH - Math.max(...FIT_GAPS) - 1.6,
    columns: COLUMNS,
    rows: 1,
    firstRow,
    rowStep: 0,
    columnStep: (2 * Math.PI) / COLUMNS,
  };
}

const ringHeight = 2 * (PIN_TIP + SLOPE * PIN_LENGTH + 1.5);

/** Midden van elk paaltje op het bed. */
function postCenter(index: number): Vec2 {
  return [((index % 2) - 0.5) * CELL[0], (0.5 - Math.floor(index / 2)) * CELL[1] + BACK];
}

const ringCenter: Vec2 = [CELL[0] + BED_SPACE + SLEEVE + RING_WALL, BACK];

export function fitTest(): Model {
  return withWorkshop((shop) => ({
    parts: [toPart(POSTS, "#f6dfc4", makePosts(shop)), toPart(RING, "#c8274f", makeRing(shop))],
  }));
}

function makePosts(shop: Workshop): Solid {
  const [width, depth] = CELL;
  const pieces: Solid[] = [shop.box([-width, -depth, 0], [width, depth, PLATE])];
  const holes: Solid[] = [];
  FIT_GAPS.forEach((gap, index) => {
    const size = measurePost(gap);
    const [x, y] = postCenter(index);
    pieces.push(shop.move(carveMaze(shop, size, loop), [x, y, 0]));
    holes.push(shop.move(
      shop.lathe([[0, PLATE], [size.cavity, PLATE], [size.cavity, size.top + 1], [0, size.top + 1]], ROUND),
      [x, y, 0],
    ));
    const label = shop.letters(layOutName(gap.toFixed(1), 1000, LABEL), 1.4);
    pieces.push(shop.move(label, [x, y - BACK - depth / 2 + LABEL / 2 + 2, PLATE - 0.6]));
  });
  return shop.cut(shop.add(...pieces), ...holes);
}

/** De ring ligt plat. De punt aan de buitenkant wijst aan waar binnenin de pen zit. */
function makeRing(shop: Workshop): Solid {
  const outside = SLEEVE + RING_WALL;
  const lead = 0.5;
  const wall = shop.lathe([
    [SLEEVE + lead, 0], [outside, 0], [outside, ringHeight], [SLEEVE + lead, ringHeight],
    [SLEEVE, ringHeight - lead], [SLEEVE, lead],
  ], ROUND);
  const pointer = shop.prism([[-3, -outside + 0.6], [0, -outside - POINTER], [3, -outside + 0.6]], 0, ringHeight);
  const pin = makePin(shop, {
    ...measure({}),
    sleeve: SLEEVE,
    mouth: 0,
    pinTip: PIN_TIP,
    pinReach: SLEEVE - PIN_LENGTH,
    pinBase: PIN_TIP + SLOPE * PIN_LENGTH,
    firstRow: ringHeight / 2,
  });
  return shop.move(shop.add(wall, pointer, pin), [ringCenter[0], ringCenter[1], 0]);
}

/** Zet de ring vanaf het bed op een paaltje: gedraaid in radialen, en zoveel mm boven de groef. */
export function ringOnPost(index: number, turn: number, lift: number): Matrix {
  const [x, y] = postCenter(index);
  const [rx, ry] = ringCenter;
  const c = Math.cos(turn), s = Math.sin(turn);
  return [c, -s, 0, x - c * rx + s * ry, s, c, 0, y - s * rx - c * ry, 0, 0, 1, PLATE + UNDER_RING + lift];
}
