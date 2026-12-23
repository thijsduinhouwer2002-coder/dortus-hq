import { describe, expect, test } from "vitest";
import { rotation } from "../check";
import { Tree, type Matrix } from "../check/tree";
import type { Part } from "../model";
import { createDragon, type Dragon } from "./index";
import { joint } from "./joint";
import { EXTREMES, label } from "./testing";

/**
 * Zoekt of de achterste van twee schakels los kan komen. Vanaf de beginstand gaat hij in kleine stapjes alle
 * kanten op: schuiven in drie richtingen en kantelen om drie assen. Zolang de delen elkaar niet raken telt
 * een stand mee en gaat het zoeken daarvandaan verder. Komt hij zo verder weg dan `FREE`, dan zit hij niet vast.
 */
const FREE = 3;
const SLIDE = 0.2;
const TILT = 4;
const TURN = 12.5;
const LIMIT = 60_000;

function soup(part: Part, near: readonly number[], radius: number): Float64Array {
  const { positions: p, indices } = part;
  const kept: number[] = [];
  for (let t = 0; t < indices.length; t += 3) {
    const corners = [0, 1, 2].map((k) => indices[t + k]! * 3);
    // Alleen het gewricht zelf, met alles wat er omheen zit. Minder vlakken kan het vasthouden nooit beter maken.
    const box = [0, 1].map((k) => corners.map((c) => p[c + k]! - near[k]!));
    if (box.some((values) => Math.min(...values) > radius || Math.max(...values) < -radius)) continue;
    for (const c of corners) kept.push(p[c]!, p[c + 1]!, p[c + 2]!);
  }
  return Float64Array.from(kept);
}

function escapes(dragon: Dragon, joint: number): { free: boolean; stands: number; reach: number } {
  const { origin, rest, part, parent } = dragon.joints[joint]!;
  const find = (name: string) => dragon.parts.find((p) => p.name === name)!;
  const radius = 9 * Math.max(1, dragon.size[2] / 34);
  const holder = new Tree(soup(find(parent), origin, radius));
  const loose = new Tree(soup(find(part), origin, radius));
  const copy = loose.clone();
  const center: [number, number, number] = [origin[0], origin[1], 3];
  const matrix = ([x, y, z, a, b, turn]: number[]): Matrix => {
    const axis = [a! * TILT, b! * TILT, 0] as [number, number, number], tilt = Math.hypot(...axis);
    const spin = rotation(center, [0, 0, 1], turn! * TURN - rest);
    const lean = tilt > 0 ? rotation(center, axis, tilt) : rotation(center, [0, 0, 1], 0);
    const result: number[] = [];
    for (let row = 0; row < 3; row++) {
      for (let column = 0; column < 4; column++) {
        let sum = column === 3 ? lean[row * 4 + 3]! + [x!, y!, z!][row]! * SLIDE : 0;
        for (let k = 0; k < 3; k++) sum += lean[row * 4 + k]! * spin[k * 4 + column]!;
        result.push(sum);
      }
    }
    return result;
  };
  const start = [0, 0, 0, 0, 0, 0];
  const seen = new Set([start.join()]);
  const queue = [start];
  let reach = 0, stands = 0;
  while (queue.length > 0) {
    const stand = queue.pop()!;
    copy.moveFrom(loose, matrix(stand));
    if (holder.distance(copy, 0.01).distance === 0) continue;
    stands++;
    const away = Math.hypot(stand[0]!, stand[1]!, stand[2]!) * SLIDE;
    reach = Math.max(reach, away);
    if (away > FREE || stands > LIMIT) return { free: true, stands, reach };
    for (let k = 0; k < 6; k++) {
      for (const step of [-1, 1]) {
        const next = [...stand];
        next[k]! += step;
        // Verder draaien dan kan, heeft geen zin: dan staan de lijven al tegen elkaar.
        if (k === 5 && Math.abs(next[5]!) > 3) continue;
        const key = next.join();
        if (seen.has(key)) continue;
        seen.add(key);
        queue.push(next);
      }
    }
  }
  return { free: false, stands, reach };
}

describe.each(EXTREMES.map((values) => [label(values), values] as const))("%s", (_label, values) => {
  const dragon = createDragon("Emma").build(values);
  // Het eerste gewricht, een letter en het kleinste gewricht achteraan.
  test.each([0, 5, dragon.joints.length - 1])("gewricht %i kan niet los", { timeout: 120_000 }, (joint) => {
    const found = escapes(dragon, joint);
    expect(found.free).toBe(false);
    expect(found.stands).toBeGreaterThan(10);
    expect(found.reach).toBeLessThan(2.2);
  });
});

test("de controle ziet het als de voet van de pen te smal is", { timeout: 60_000 }, () => {
  const dragon = createDragon("Emma").build(EXTREMES[0]!);
  const { parent, origin } = dragon.joints[5]!;
  const pin = dragon.parts.find((p) => p.name === parent)!;
  // De maten van dit gewricht: tot de rand van de voet alles terug naar de dikte van de pen.
  const { pin: thin, flare } = joint(EXTREMES[0]!.size! / 100, EXTREMES[0]!.clearance!);
  for (let i = 0; i < pin.positions.length; i += 3) {
    const x = pin.positions[i]! - origin[0], y = pin.positions[i + 1]! - origin[1], r = Math.hypot(x, y);
    if (r > thin && r < thin + flare + 0.1 && pin.positions[i + 2]! < 3) {
      pin.positions[i] = origin[0] + (x / r) * thin;
      pin.positions[i + 1] = origin[1] + (y / r) * thin;
    }
  }
  expect(escapes(dragon, 5).free).toBe(true);
});
