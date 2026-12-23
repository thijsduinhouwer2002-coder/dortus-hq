import { Matrix4, Quaternion, Vector3 } from "three";
import type { Bone, Figure, HumanBone, Pose } from "../model";

type Turns = Record<HumanBone, Quaternion>;

const X = new Vector3(1, 0, 0);
const Y = new Vector3(0, 1, 0);
const Z = new Vector3(0, 0, 1);
const turn = (axis: Vector3, degrees: number) => new Quaternion().setFromAxisAngle(axis, (degrees * Math.PI) / 180);
/** Eerst de laatste draaiing, dan die ervoor. */
const both = (...turns: Quaternion[]) => turns.reduce((all, one) => all.multiply(one), new Quaternion());

// De figuur kijkt naar +Z, links is dus +X. Alles hieronder gaat uit van armen recht opzij.
// Armen omlaag is links -Z en rechts +Z, armen en ellebogen naar voren is links -Y en rechts +Y, benen naar voren is -X.
type Plan = { name: string; turns: Turns };

const POSES: Plan[] = [
  {
    name: "stand",
    turns: { leftUpperArm: turn(Z, -72), rightUpperArm: turn(Z, 72), leftLowerArm: turn(Y, -12), rightLowerArm: turn(Y, 12) },
  },
  {
    name: "arms-up",
    turns: {
      leftShoulder: turn(Z, 15),
      rightShoulder: turn(Z, -15),
      leftUpperArm: turn(Z, 55),
      rightUpperArm: turn(Z, -55),
    },
  },
  {
    name: "arms-forward",
    turns: { leftUpperArm: turn(Y, -85), rightUpperArm: turn(Y, 85), leftLowerArm: turn(Y, -25), rightLowerArm: turn(Y, 25) },
  },
  {
    name: "walk",
    turns: {
      spine: turn(Y, 8),
      leftUpperArm: both(turn(X, 30), turn(Z, -70)),
      rightUpperArm: both(turn(X, -30), turn(Z, 70)),
      leftLowerArm: turn(Y, -15),
      rightLowerArm: turn(Y, 35),
      leftUpperLeg: turn(X, -32),
      rightUpperLeg: turn(X, 22),
      leftLowerLeg: turn(X, 12),
      rightLowerLeg: turn(X, 35),
      rightFoot: turn(X, 15),
    },
  },
  {
    name: "sit",
    turns: {
      leftUpperArm: both(turn(X, -25), turn(Z, -68)),
      rightUpperArm: both(turn(X, -25), turn(Z, 68)),
      leftLowerArm: turn(Y, -45),
      rightLowerArm: turn(Y, 45),
      leftUpperLeg: turn(X, -85),
      rightUpperLeg: turn(X, -85),
      leftLowerLeg: turn(X, 85),
      rightLowerLeg: turn(X, 85),
    },
  },
  {
    name: "squat",
    turns: {
      spine: turn(X, 25),
      leftUpperArm: turn(Y, -70),
      rightUpperArm: turn(Y, 70),
      leftUpperLeg: both(turn(Y, 18), turn(X, -105)),
      rightUpperLeg: both(turn(Y, -18), turn(X, -105)),
      leftLowerLeg: turn(X, 120),
      rightLowerLeg: turn(X, 120),
      leftFoot: turn(X, -20),
      rightFoot: turn(X, -20),
    },
  },
  {
    name: "twist-and-bend",
    turns: {
      spine: both(turn(Y, 20), turn(X, 20)),
      chest: both(turn(Y, 15), turn(X, 15)),
      neck: turn(Y, 15),
      leftUpperArm: turn(Z, -30),
      rightUpperArm: turn(Z, 60),
    },
  },
  {
    name: "hands-on-hips",
    turns: {
      leftUpperArm: both(turn(X, 25), turn(Z, -45)),
      rightUpperArm: both(turn(X, 25), turn(Z, 45)),
      leftLowerArm: turn(Z, -95),
      rightLowerArm: turn(Z, 95),
      leftUpperLeg: turn(Z, 22),
      rightUpperLeg: turn(Z, -22),
    },
  },
];

/** Botten die deze houdingen nodig hebben. Ontbreekt er een, dan is de proef niet eerlijk te doen. */
export const NEEDED: HumanBone[] = [...new Set(POSES.flatMap((pose) => Object.keys(pose.turns)))].filter(
  // Volgens VRM mogen deze ontbreken.
  (bone) => !["leftShoulder", "rightShoulder", "chest", "neck"].includes(bone),
);

/** Alleen voor de eindmeting met een eigen vlag. Tellen nergens anders mee. */
const LAST: Plan[] = [
  {
    name: "cross-legged",
    turns: {
      leftUpperArm: both(turn(X, -25), turn(Z, -60)),
      rightUpperArm: both(turn(X, -25), turn(Z, 60)),
      leftLowerArm: turn(Y, -40),
      rightLowerArm: turn(Y, 40),
      leftUpperLeg: both(turn(Y, 55), turn(Z, -80), turn(X, -84)),
      rightUpperLeg: both(turn(Y, -48), turn(Z, 80), turn(X, -84)),
      leftLowerLeg: turn(X, 135),
      rightLowerLeg: turn(X, 125),
    },
  },
  {
    name: "leg-aside",
    turns: { leftUpperArm: turn(Z, -45), rightUpperArm: turn(Z, 60), leftUpperLeg: turn(Z, 55), rightUpperLeg: turn(Z, -4) },
  },
];

const place = (bone: Bone) => new Vector3(bone.rest[12], bone.rest[13], bone.rest[14]);

/** De acht houdingen voor deze figuur. Staan de armen in de ruststand schuin omlaag, dan telt dat mee. */
export const posesFor = (figure: Figure): Pose[] => turned(figure, POSES);
export const lastPosesFor = (figure: Figure): Pose[] => turned(figure, LAST);
/** Houdingen waarin een rok over de benen hoort te vallen. */
export const SEATED = ["sit", "cross-legged"];

function turned(figure: Figure, plans: Plan[]): Pose[] {
  const find = (name: HumanBone) => figure.bones.find((bone) => bone.human === name);
  const level: Turns = {};
  for (const side of ["left", "right"]) {
    const straight = new Vector3(side === "left" ? 1 : -1, 0, 0);
    let above = new Quaternion();
    for (const [name, next] of [["UpperArm", "LowerArm"], ["LowerArm", "Hand"]]) {
      const from = find(side + name);
      const to = find(side + next);
      if (!from || !to) continue;
      const direction = place(to).sub(place(from)).normalize();
      const whole = new Quaternion().setFromUnitVectors(direction, straight);
      level[side + name] = above.clone().invert().multiply(whole);
      above = whole;
    }
  }
  return plans.map(({ name, turns }) => {
    const all: Pose["turns"] = {};
    for (const bone of new Set([...Object.keys(turns), ...Object.keys(level)])) {
      // De draaiing van de onderarm staat in de assen van de rechte bovenarm.
      const upper = bone.replace("Lower", "Upper");
      const above = bone.endsWith("LowerArm") ? (level[upper] ?? new Quaternion()) : new Quaternion();
      const wanted = turns[bone] ?? new Quaternion();
      const q = above.clone().invert().multiply(wanted).multiply(above).multiply(level[bone] ?? new Quaternion());
      all[bone] = [q.x, q.y, q.z, q.w];
    }
    return { name, turns: all };
  });
}

/** Per bot de matrix die een punt van de ruststand naar de houding brengt, 16 getallen achter elkaar. */
export function moves(bones: Bone[], turns: Pose["turns"]): Float64Array {
  const all: Matrix4[] = [];
  const out = new Float64Array(bones.length * 16);
  bones.forEach((bone, i) => {
    const own = new Matrix4();
    const q = bone.human ? turns[bone.human] : undefined;
    if (q) {
      const joint = place(bone);
      own
        .makeTranslation(joint)
        .multiply(new Matrix4().makeRotationFromQuaternion(new Quaternion(...q)))
        .multiply(new Matrix4().makeTranslation(joint.negate()));
    }
    const above = all[bone.parent];
    all.push(above ? above.clone().multiply(own) : own);
    out.set(all[i]!.elements, i * 16);
  });
  return out;
}

/** Zet punten in een houding, met de botten en gewichten per punt. */
export function skin(points: Float32Array, joints: Uint16Array, weights: Float32Array, matrices: Float64Array) {
  const out = new Float32Array(points.length);
  for (let i = 0; i < points.length / 3; i++) {
    const x = points[i * 3]!;
    const y = points[i * 3 + 1]!;
    const z = points[i * 3 + 2]!;
    for (let k = 0; k < 4; k++) {
      const w = weights[i * 4 + k]!;
      if (w === 0) continue;
      const m = joints[i * 4 + k]! * 16;
      for (let a = 0; a < 3; a++)
        out[i * 3 + a]! +=
          w * (matrices[m + a]! * x + matrices[m + 4 + a]! * y + matrices[m + 8 + a]! * z + matrices[m + 12 + a]!);
    }
  }
  return out;
}
