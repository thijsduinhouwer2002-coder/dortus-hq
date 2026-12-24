/** Hoe een gewricht buigt. Alle maten in millimeter en graden, zoals Click Joints Pro ze heeft uitgerekend (z omhoog). */
import { Quaternion, Vector3 } from "three";

export interface JointData {
  deel: string;
  ouder: string;
  kogel: boolean;
  midden: [number, number, number];
  as: [number, number, number];
  scharnier: [number, number, number] | null;
  buigkant: [number, number, number] | null;
  /** Tot hier buigt het gewricht: van recht tot zoveel graden (scharnier) of zoveel graden schuin (kogel). */
  graden: number;
  straal_ouder: number;
  straal_deel: number;
}

/** Zover mag je voorbij de stop trekken. Dan kleurt het rood, net als in Blender. Loslaten veert terug. */
export const OVER = 14;

/** De scharnier-as, met de draairichting zo gekozen dat meer graden naar de buigkant toe is. */
export function hingeAxis(joint: JointData): Vector3 {
  const axis = new Vector3(...joint.scharnier!).normalize();
  const move = axis.clone().cross(new Vector3(...joint.as));
  return move.dot(new Vector3(...joint.buigkant!)) < 0 ? axis.negate() : axis;
}

export function hingeTurn(joint: JointData, degrees: number): Quaternion {
  return new Quaternion().setFromAxisAngle(hingeAxis(joint), (degrees * Math.PI) / 180);
}

/** Splitst een draai in schuin (om een dwarse as) en rondom (om de as van het lid zelf). */
export function split(turn: Quaternion, axis: Vector3): { tilt: Quaternion; tiltDegrees: number; spinDegrees: number } {
  const along = new Vector3(turn.x, turn.y, turn.z).dot(axis);
  const spin = new Quaternion(axis.x * along, axis.y * along, axis.z * along, turn.w);
  if (spin.lengthSq() < 1e-10) spin.identity();
  spin.normalize();
  const tilt = turn.clone().multiply(spin.clone().invert());
  const degrees = (q: Quaternion) => (2 * Math.acos(Math.min(1, Math.abs(q.w))) * 180) / Math.PI;
  return { tilt, tiltDegrees: degrees(tilt), spinDegrees: degrees(spin) * Math.sign(along * spin.w || 1) * (turn.w < 0 ? 1 : 1) };
}

/** Graden waarmee een lid naar de andere kant van het lijf wijst. `side` is 1 voor links en -1 voor rechts. */
export function inward(turn: Quaternion, joint: JointData, side: number): number {
  const points = new Vector3(...joint.as).normalize().applyQuaternion(turn);
  return (Math.asin(Math.min(1, Math.max(-1, -side * points.x))) * 180) / Math.PI;
}

/** Laat een been niet verder naar binnen gaan dan `room` graden, want daar staat het andere been. */
export function keepOut(turn: Quaternion, joint: JointData, side: number, room: number): Quaternion {
  if (inward(turn, joint, side) <= room) return turn;
  const axis = new Vector3(...joint.as).normalize(), points = axis.clone().applyQuaternion(turn);
  const x = -side * Math.sin((room * Math.PI) / 180), rest = Math.sqrt((1 - x * x) / (points.y * points.y + points.z * points.z));
  return new Quaternion().setFromUnitVectors(axis, points.set(x, points.y * rest, points.z * rest));
}

/** Houdt een kogelgewricht binnen zijn bereik. `spin` is hoever hij rondom mag: alleen het hoofd draait mee. */
export function ballTurn(joint: JointData, wanted: Quaternion, over: number, spin: number): { turn: Quaternion; degrees: number } {
  const axis = new Vector3(...joint.as).normalize(), { tilt, tiltDegrees, spinDegrees } = split(wanted, axis);
  const degrees = Math.min(tiltDegrees, joint.graden + over);
  const kept = tiltDegrees > 1e-6 ? new Quaternion().slerp(tilt, degrees / tiltDegrees) : tilt;
  const around = Math.min(Math.max(spinDegrees, -spin), spin);
  return { turn: kept.multiply(new Quaternion().setFromAxisAngle(axis, (around * Math.PI) / 180)), degrees };
}
