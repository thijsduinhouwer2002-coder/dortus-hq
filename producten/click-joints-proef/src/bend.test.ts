import { Quaternion, Vector3 } from "three";
import { expect, test } from "vitest";
import { ballTurn, hingeTurn, inward, keepOut, split, type JointData } from "./bend";

const knee: JointData = { deel: "left shin", ouder: "left thigh", kogel: false, midden: [25.2, 5.5, 77.7], as: [0.023, -0.07, -0.997], scharnier: [-1, 0, -0.023], buigkant: [0.0016, 0.9976, -0.07], graden: 120, straal_ouder: 28, straal_deel: 28 };
const elbow: JointData = { ...knee, deel: "left forearm", as: [0.353, 0.084, -0.932], scharnier: [0.935, 0, 0.355], buigkant: [0.03, -0.997, -0.078], graden: 140 };
const hip: JointData = { ...knee, deel: "left thigh", kogel: true, as: [0, 0, -1], scharnier: null, buigkant: null, graden: 20 };

test("een knie buigt naar achteren, een elleboog naar voren", () => {
  // In Blender kijkt de robot naar -y.
  expect(new Vector3(...knee.as).applyQuaternion(hingeTurn(knee, 90)).y).toBeGreaterThan(0.9);
  expect(new Vector3(...elbow.as).applyQuaternion(hingeTurn(elbow, 90)).y).toBeLessThan(-0.9);
});

test("een kogel stopt bij zijn grens, welke kant je ook op trekt", () => {
  for (let i = 0; i < 12; i++) {
    const wanted = new Quaternion().setFromAxisAngle(new Vector3(Math.cos(i), Math.sin(i), 0), 1.2);
    const { turn, degrees } = ballTurn(hip, wanted, 0, 0);
    expect(degrees).toBeCloseTo(20);
    expect((new Vector3(0, 0, -1).applyQuaternion(turn).angleTo(new Vector3(0, 0, -1)) * 180) / Math.PI).toBeCloseTo(20);
  }
});

test("schuin en rondom vormen samen weer de hele draai, en rondom blijft binnen de grens", () => {
  const axis = new Vector3(0, 0, -1), wanted = new Quaternion().setFromAxisAngle(new Vector3(0.1, 0.05, -1).normalize(), 1.5);
  const { tilt, spinDegrees } = split(wanted, axis);
  const back = tilt.clone().multiply(new Quaternion().setFromAxisAngle(axis, (spinDegrees * Math.PI) / 180));
  expect(back.angleTo(wanted)).toBeLessThan(1e-3);
  const other = split(new Quaternion().setFromAxisAngle(axis, -0.7), axis);
  expect(other.spinDegrees).toBeCloseTo((-0.7 * 180) / Math.PI);
  expect(Math.abs(split(ballTurn(hip, wanted, 0, 30).turn, axis).spinDegrees)).toBeCloseTo(30);
});

test("een been gaat niet door het andere been, maar wel gewoon naar buiten en naar voren", () => {
  const lean = (x: number, y: number) => new Quaternion().setFromUnitVectors(new Vector3(0, 0, -1), new Vector3(x, y, -1).normalize());
  const stopped = keepOut(lean(-0.3, -0.2), hip, 1, 4);
  expect(inward(stopped, hip, 1)).toBeCloseTo(4);
  expect(new Vector3(0, 0, -1).applyQuaternion(stopped).y).toBeLessThan(-0.15);
  expect(keepOut(lean(0.3, 0), hip, 1, 4).angleTo(lean(0.3, 0))).toBeLessThan(1e-6);
  // Rechts is naar binnen juist de andere kant op.
  expect(inward(keepOut(lean(0.3, 0), hip, -1, 4), hip, -1)).toBeCloseTo(4);
});
