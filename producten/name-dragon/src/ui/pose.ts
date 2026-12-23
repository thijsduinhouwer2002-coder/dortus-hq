import { Matrix4, Vector3 } from "three";
import type { Link } from "../dragon";

/** Zo ver mag het lijf hooguit van zijn rechte lijn wegdraaien. Verder buigen laat bochten elkaar raken. */
const MAX_HEADING = 0.85;
/** Deel van de vrije ruimte dat het voorbeeld gebruikt. */
const USE_OF_RANGE = 0.85;
const SPEED = 2.6;

/**
 * Hoeken voor een golf die van kop naar staart loopt. `strength` 0 is de printstand, 1 is vol kronkelen.
 * Geen enkele hoek komt boven de `maxAngle` van zijn schakel.
 */
export function waveAngles(links: Link[], seconds: number, strength: number): number[] {
  const range = Math.min(...links.slice(1).map((link) => link.maxAngle)) * USE_OF_RANGE;
  if (!Number.isFinite(range) || range <= 0) return links.map(() => 0);
  const phase = 2 * Math.asin(Math.min(1, range / (2 * MAX_HEADING)));
  return links.map((_, i) => (i === 0 ? 0 : strength * range * Math.sin(seconds * SPEED - i * phase)));
}

function hinge({ pivot, axis }: Link, angle: number): Matrix4 {
  const [x, y, z] = pivot;
  return new Matrix4()
    .makeTranslation(x, y, z)
    .multiply(new Matrix4().makeRotationAxis(new Vector3(...axis).normalize(), angle))
    .multiply(new Matrix4().makeTranslation(-x, -y, -z));
}

/** Plaats van elke schakel ten opzichte van de printstand. De draak blijft op zijn plek en in zijn richting. */
export function poseLinks(links: Link[], angles: number[]): Matrix4[] {
  const pose: Matrix4[] = [];
  const headings: number[] = [];
  const home = new Vector3();
  const now = new Vector3();
  links.forEach((link, i) => {
    const turn = hinge(link, angles[i]!);
    pose.push(i === 0 ? turn : pose[i - 1]!.clone().multiply(turn));
    headings.push((headings[i - 1] ?? 0) + angles[i]! * Math.sign(link.axis[2]));
    home.add(new Vector3(...link.pivot));
    now.add(new Vector3(...link.pivot).applyMatrix4(pose[i]!));
  });
  if (links.length === 0) return pose;
  home.divideScalar(links.length);
  now.divideScalar(links.length);
  const heading = headings.reduce((sum, h) => sum + h, 0) / links.length;
  const settle = new Matrix4()
    .makeTranslation(home.x, home.y, 0)
    .multiply(new Matrix4().makeRotationZ(-heading))
    .multiply(new Matrix4().makeTranslation(-now.x, -now.y, 0));
  return pose.map((matrix) => matrix.premultiply(settle));
}
