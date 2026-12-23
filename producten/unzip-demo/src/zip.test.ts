import { expect, test } from "vitest";
import * as THREE from "three";
import { balls, core, cut, findAxis, findSeam, lining, snap, type Soup } from "./cut";
import { pose, readParts } from "./model";
import { warp, type Opening, type Vec3 } from "./warp";

const OPEN: Opening = { slider: -0.5, angle: 1.05, reach: 0.75, ramp: 0.42, curl: 0.05 };
const mesh = (geometry: THREE.BufferGeometry, x = 0, y = 0, z = 0) => {
  const made = new THREE.Mesh(geometry, new THREE.MeshStandardMaterial());
  made.position.set(x, y, z);
  return made;
};
function soups(...meshes: THREE.Mesh[]): Soup[] {
  const root = new THREE.Group();
  root.add(...meshes);
  const out = pose(readParts(root), false, 0).map(({ soup }) => soup);
  out.forEach((soup) => snap(soup));
  return out;
}
const ball = () => soups(mesh(new THREE.SphereGeometry(1, 48, 32)));
const area = (p: Float32Array) => {
  let sum = 0;
  const [a, b, c] = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()];
  for (let i = 0; i < p.length; i += 9) sum += new THREE.Triangle(a.fromArray(p, i), b.fromArray(p, i + 3), c.fromArray(p, i + 6)).getArea();
  return sum;
};

test("elk model wordt 2 groot en staat in het midden", () => {
  const box = new THREE.Box3().setFromArray(soups(mesh(new THREE.BoxGeometry(10, 400, 30), 77, -5, 3))[0]!.position);
  expect(box.getSize(new THREE.Vector3()).toArray()).toEqual([expect.closeTo(0.05), expect.closeTo(2), expect.closeTo(0.15)]);
  expect(box.getCenter(new THREE.Vector3()).length()).toBeLessThan(1e-6);
});

test("knippen laat het oppervlak heel en zet elke driehoek aan één kant", () => {
  const [soup] = ball(), axis = findAxis([soup!]), part = cut(soup!, axis, 0.05);
  expect(area(part.position)).toBeCloseTo(area(soup!.position), 4);
  for (let v = 0; v < part.side.length; v++) expect(part.position[v * 3]! * part.side[v]!).toBeGreaterThanOrEqual(0);
});

test("de rits loopt over de voorkant van boven naar beneden, met buiten naar buiten", () => {
  const parts = ball(), { points, length } = findSeam(parts, findAxis(parts), 0.034);
  expect(points[0]!.at[1]).toBeCloseTo(1, 1);
  expect(points.at(-1)!.at[1]).toBeCloseTo(-1, 1);
  expect(length).toBeCloseTo(Math.PI, 0);
  for (const { at, out } of points.slice(3, -3)) expect(at[1] * out[1] + at[2] * out[2]).toBeGreaterThan(0.9);
});

test("bij losse onderdelen loopt de rits over het buitenste", () => {
  const parts = soups(mesh(new THREE.BoxGeometry(1, 2, 1)), mesh(new THREE.SphereGeometry(0.4, 32, 24), 0, 0, 0.6));
  const middle = findSeam(parts, findAxis(parts), 0.034).points.find(({ at }) => Math.abs(at[1]) < 0.03)!;
  const front = Math.max(...parts.map(({ position }) => new THREE.Box3().setFromArray(position).max.z));
  expect(middle.at[2]).toBeCloseTo(front, 1);
});

test("van opzij is er geen rits als het model daar niets heeft", () => {
  const parts = soups(mesh(new THREE.BoxGeometry(0.2, 1, 0.2), -1), mesh(new THREE.BoxGeometry(0.2, 1, 0.2), 1));
  expect(findSeam(parts, findAxis(parts), 0.034).length).toBe(0);
});

test("onder de schuiver beweegt niets, erboven wijken de randen even ver uiteen", () => {
  const low: Vec3 = [0.2, -0.6, 0.7];
  expect(warp(low, 1, 0, OPEN)).toEqual(low);
  const left = warp([0, 0.6, 0.8], -1, 0, OPEN), right = warp([0, 0.6, 0.8], 1, 0, OPEN);
  expect(right[0]).toBeGreaterThan(0.3);
  expect(left[0]).toBeCloseTo(-right[0], 6);
});

test("de achterkant blijft staan, ook precies op de lijn", () => {
  for (const side of [-1, 1]) {
    const [x, , z] = warp([0, 0.6, -0.8], side, 0, OPEN);
    expect(Math.hypot(x, z + 0.8)).toBeLessThan(0.02);
  }
});

test("de voering heeft een rand langs de rits en ligt binnen het model", () => {
  const [soup] = ball(), part = cut(soup!, findAxis([soup!]), 0.05), back = lining(part, 0.022);
  expect(back.rim.includes(1)).toBe(true);
  for (let i = 0; i < back.position.length; i += 3) expect(Math.hypot(back.position[i]!, back.position[i + 1]!, back.position[i + 2]!)).toBeLessThan(1.001);
});

test.each([["bol", ball], ["blok", () => soups(mesh(new THREE.BoxGeometry(1, 1.6, 1, 8, 8, 8)))]] as const)("de binnenkant steekt nergens door een open %s", (_, make) => {
  const [soup] = make(), axis = findAxis([soup!]), part = cut(soup!, axis, 0.05);
  const inside = core([part], axis, OPEN.angle, 1);
  const shell: number[] = [];
  for (let v = 0; v < part.side.length; v++) shell.push(...warp([part.position[v * 3]!, part.position[v * 3 + 1]!, part.position[v * 3 + 2]!], part.side[v]!, part.axis[v]!, { ...OPEN, slider: -0.9 }));
  // Per vakje van hoogte en hoek: de binnenkant moet dichter bij de as liggen dan de schil.
  const cells = new Map<string, number>();
  const cell = (x: number, y: number, z: number) => `${Math.floor(y * 12)},${Math.floor((Math.atan2(x, z) / Math.PI) * 18)}`;
  for (let i = 0; i < shell.length; i += 3) {
    const key = cell(shell[i]!, shell[i + 1]!, shell[i + 2]!), r = Math.hypot(shell[i]!, shell[i + 2]!);
    if (Math.abs(shell[i + 1]!) < 0.7) cells.set(key, Math.min(cells.get(key) ?? 9, r));
  }
  let checked = 0;
  for (let i = 0; i < inside.length; i += 3) {
    const limit = cells.get(cell(inside[i]!, inside[i + 1]!, inside[i + 2]!));
    if (limit === undefined) continue;
    checked++;
    expect(Math.hypot(inside[i]!, inside[i + 2]!)).toBeLessThan(limit + 0.02);
  }
  expect(checked).toBeGreaterThan(1000);
});

test("de balletjes blijven binnen de vorm en vullen hem steeds hetzelfde", () => {
  const [soup] = ball(), axis = findAxis([soup!]), inside = core([cut(soup!, axis, 0.05)], axis, OPEN.angle, 1);
  const filled = balls(inside, axis, -1, 0.08);
  expect(filled.length).toBeGreaterThan(60);
  expect(balls(inside, axis, -1, 0.08)).toEqual(filled);
  for (const { at, radius } of filled) expect(Math.hypot(...at) + radius).toBeLessThan(1);
});

test("op een dun deel steekt de voering niet door de andere kant", () => {
  const [soup] = soups(mesh(new THREE.BoxGeometry(1, 2, 0.02, 20, 40, 1))), part = cut(soup!, findAxis([soup!]), 0.05), { position } = lining(part, 0.022);
  for (let i = 2; i < position.length; i += 3) expect(Math.abs(position[i]!)).toBeLessThan(0.0101);
});
