import { Matrix4, Vector3 } from "three";
import type { Dragon, DragonJoint } from "../shape";

const RAD = Math.PI / 180;
/** Zo ver mag het lijf hooguit van zijn rechte lijn wegdraaien. Verder buigen laat bochten elkaar raken. */
const MAX_HEADING = 0.9;
/** Deel van de vrije ruimte dat het voorbeeld gebruikt. */
const USE_OF_RANGE = 0.85;
const SPEED = 2.4;

const mix = (a: number, b: number, t: number) => a + (b - a) * t;

/** Hoeken in graden voor een golf die van kop naar staart loopt, binnen de grenzen van elk gewricht. */
export function waveAngles(joints: DragonJoint[], seconds: number): number[] {
  const range = Math.max(0, Math.min(...joints.map((j) => Math.min(-j.from, j.to)))) * USE_OF_RANGE;
  if (!Number.isFinite(range) || range === 0) return joints.map(() => 0);
  const phase = 2 * Math.asin(Math.min(1, (range * RAD) / (2 * MAX_HEADING)));
  return joints.map((_, i) => range * Math.sin(seconds * SPEED - i * phase));
}

/** Tussen de printstand (0) en de golf (1) in. */
export function anglesAt(joints: DragonJoint[], seconds: number, strength: number): number[] {
  const wave = waveAngles(joints, seconds);
  return joints.map((joint, i) => mix(joint.rest, wave[i]!, strength));
}

function matrixFrom(rows: ArrayLike<number>): Matrix4 {
  const m = Array.from(rows);
  return new Matrix4().set(
    m[0]!, m[1]!, m[2]!, m[3]!, m[4]!, m[5]!, m[6]!, m[7]!, m[8]!, m[9]!, m[10]!, m[11]!, 0, 0, 0, 1,
  );
}

/** Per onderdeelnaam de plek van dat onderdeel. */
export type Pose = Record<string, Matrix4>;

export const poseFrom = (rows: Record<string, ArrayLike<number>>): Pose =>
  Object.fromEntries(Object.entries(rows).map(([name, row]) => [name, matrixFrom(row)]));

const jointSpot = (joint: DragonJoint, pose: Pose) => new Vector3(...joint.origin).applyMatrix4(pose[joint.part]!);

/** Richting van kop naar staart als de draak recht ligt, in radialen in het vlak van het bed. */
export function straightHeading(dragon: Dragon, straight: Pose): number {
  const first = dragon.joints[0];
  const last = dragon.joints.at(-1);
  if (!first || !last || first === last) return 0;
  const along = jointSpot(last, straight).sub(jointSpot(first, straight));
  return Math.atan2(along.y, along.x);
}

/**
 * Houdt de draak op zijn plek in beeld. In de printstand verandert er niets, bij het kronkelen ligt
 * de kop links en de staart rechts, zodat je de naam kunt lezen.
 */
export function settle(dragon: Dragon, pose: Pose, angles: number[], heading: number, strength: number): Matrix4 {
  const { joints } = dragon;
  if (joints.length === 0) return new Matrix4();
  const home = new Vector3();
  const now = new Vector3();
  let turned = 0;
  let mean = 0;
  joints.forEach((joint, i) => {
    turned += angles[i]! * RAD * Math.sign(joint.axis[2]);
    mean += turned / joints.length;
    home.add(new Vector3(...joint.origin));
    now.add(jointSpot(joint, pose));
  });
  home.divideScalar(joints.length);
  now.divideScalar(joints.length);
  return new Matrix4()
    .makeTranslation(home.x, home.y, 0)
    .multiply(new Matrix4().makeRotationZ(-(heading + mean) * strength))
    .multiply(new Matrix4().makeTranslation(-now.x, -now.y, 0));
}

/** Richting waarin je de naam leest in de printstand, in radialen. Zonder letters gewoon naar rechts. */
export function readingHeading({ joints }: Dragon): number {
  let x = 0;
  let y = 0;
  joints.forEach((joint, i) => {
    const next = joints[i + 1];
    if (!next || !joint.part.startsWith("Letter")) return;
    const dx = next.origin[0] - joint.origin[0];
    const dy = next.origin[1] - joint.origin[1];
    const length = Math.hypot(dx, dy) || 1;
    x += dx / length;
    y += dy / length;
  });
  return Math.hypot(x, y) < 1e-6 ? 0 : Math.atan2(y, x);
}
