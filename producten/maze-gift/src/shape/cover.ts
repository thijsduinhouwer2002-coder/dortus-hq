import { makeGrip, ROUND } from "./box";
import type { Solid, Vec2, Workshop } from "./kernel";
import { ROOF_SLOPE, SLOPE, type Size } from "./size";
import { layOutMessage, layOutName, type GiftText } from "./text";

/** Hoe ver de naam uitsteekt en hoe diep de boodschap in het dak zit. */
const RAISED = 1.2;
const SUNK = 0.8;
/** Hoeveel de letters van de naam per mm naar buiten schuin aflopen. */
const LEAN = 1;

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
  const name = layOutName(text.name, 2 * Math.PI * cover, Math.min(16, (high - low) * 0.45));
  if (name.length > 0) pieces.push(wrapName(shop, size, name, (low + high) / 2));
  const solid = shop.add(...pieces);

  const message = layOutMessage(text.message, grip - 3.5, 12);
  if (message.length === 0) return solid;
  return shop.cut(solid, shop.move(shop.letters(message, SUNK + 1), [0, 0, roof - SUNK]));
}

/**
 * Buigt de naam om de wand. De letters worden eerst te dik gemaakt, daarna blijft alleen over wat in
 * een ring om de deksel valt. Zo loopt de voorkant van de letters precies gelijk met de wand.
 */
function wrapName(shop: Workshop, { cover, front }: Size, name: Vec2[][], middle: number): Solid {
  const inner = cover - 0.6, outer = cover + RAISED, spare = 1;
  const flat = shop.letters(name, outer - inner + 2 * spare, 2);
  const bent = shop.bend(flat, (point) => {
    const angle = front + point[0] / cover;
    const radius = inner - spare + point[2];
    // De deksel print op zijn kop. Scheef naar buiten hangen de letters dan niet in de lucht.
    point[2] = middle + point[1] - LEAN * (radius - cover);
    point[0] = radius * Math.cos(angle);
    point[1] = radius * Math.sin(angle);
  });
  const [low, high] = [middle - 30, middle + 30];
  return shop.overlap(bent, shop.lathe([[inner, low], [outer, low], [outer, high], [inner, high]], ROUND));
}

/** Een afgeplatte kegel die vanuit de wand naar binnen wijst. De bovenkant loopt schuiner af, net als bij de groeven. */
export function makePin(shop: Workshop, { sleeve, mouth, pinTip, pinReach, pinBase, firstRow, front }: Size): Solid {
  const inWall = 0.8;
  const length = sleeve + inWall - pinReach;
  const thick = pinBase + SLOPE * inWall;
  const cone = shop.lathe([[0, 0], [thick, 0], [pinTip, length], [0, length]], 48);
  // De kegel wijst eerst omhoog, met de latere bovenkant aan de kant van -x.
  const leaning = shop.bend(cone, (point) => {
    if (point[0] >= 0) return;
    const deep = length - point[2];
    point[0] *= (pinTip + ROOF_SLOPE * deep) / (pinTip + SLOPE * deep);
  });
  // Hierna wijst hij van de voorkant naar de as.
  const lying = shop.turn(leaning, [0, 90, (front * 180) / Math.PI + 180]);
  const from = sleeve + inWall;
  if (firstRow - thick <= mouth) throw new Error("The pin does not fit in the cover.");
  return shop.move(lying, [from * Math.cos(front), from * Math.sin(front), firstRow]);
}
