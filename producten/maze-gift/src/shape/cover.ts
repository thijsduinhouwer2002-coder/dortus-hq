import { makeGrip, ROUND } from "./box";
import type { Solid, Workshop } from "./kernel";
import { SLOPE, type Size } from "./size";
import { layOutMessage, layOutName, type GiftText } from "./text";

/** Hoe ver de naam uitsteekt en hoe diep de boodschap in het dak zit. */
const RAISED = 0.8;
const SUNK = 0.8;

/** De deksel in de dichte stand: naam op de voorkant, boodschap bovenop, pen aan de binnenkant onderaan. */
export function makeCover(shop: Workshop, size: Size, text: GiftText): Solid {
  const { sleeve, cover, mouth, ceiling, roof, gripHeight, grip } = size;
  const lead = 0.5;
  const wall = shop.lathe([
    [sleeve + lead, mouth], [cover, mouth], [cover, roof - 1],
    [0, roof - 1], [0, ceiling], [sleeve, ceiling], [sleeve, mouth + lead],
  ], ROUND);
  const inside = shop.lathe([[0, roof - gripHeight - 1], [sleeve + 1, roof - gripHeight - 1], [sleeve + 1, ceiling], [0, ceiling]], ROUND);
  const rim = shop.cut(makeGrip(shop, size, roof - gripHeight, true), inside);
  const pieces = [wall, rim, makePin(shop, size)];

  const low = mouth, high = roof - gripHeight;
  const name = layOutName(text.name, 2 * Math.PI * cover * 0.88, Math.min(16, (high - low) * 0.45));
  if (name.length > 0) {
    const flat = shop.letters(name, RAISED + 0.6, 2);
    pieces.push(shop.bend(flat, (point) => {
      const angle = size.front + point[0] / cover;
      const radius = cover - 0.6 + point[2];
      point[2] = (low + high) / 2 + point[1];
      point[0] = radius * Math.cos(angle);
      point[1] = radius * Math.sin(angle);
    }));
  }
  const solid = shop.add(...pieces);

  const message = layOutMessage(text.message, grip - 3.5, 12);
  if (message.length === 0) return solid;
  return shop.cut(solid, shop.move(shop.letters(message, SUNK + 1), [0, 0, roof - SUNK]));
}

/** Een afgeplatte kegel die vanuit de wand naar binnen wijst. */
function makePin(shop: Workshop, { sleeve, mouth, pinTip, pinReach, pinBase, firstRow, front }: Size): Solid {
  const inWall = 0.8;
  const length = sleeve + inWall - pinReach;
  const thick = pinBase + SLOPE * inWall;
  const cone = shop.lathe([[0, 0], [thick, 0], [pinTip, length], [0, length]], 48);
  // De kegel wijst eerst omhoog. Hierna wijst hij van de voorkant naar de as.
  const lying = shop.turn(cone, [0, 90, (front * 180) / Math.PI + 180]);
  const from = sleeve + inWall;
  if (firstRow - thick <= mouth) throw new Error("The pin does not fit in the cover.");
  return shop.move(lying, [from * Math.cos(front), from * Math.sin(front), firstRow]);
}
