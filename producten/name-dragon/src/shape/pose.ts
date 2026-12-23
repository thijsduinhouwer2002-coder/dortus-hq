import { rotation } from "../check/motion";
import type { Matrix } from "../check/tree";
import type { Dragon } from "./index";

// Los van index.ts, zodat de pagina kan bewegen zonder het zware rekenprogramma te laden.

const STILL: Matrix = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0];

function multiply(a: Matrix, b: Matrix): Matrix {
  const result: number[] = [];
  for (let row = 0; row < 3; row++) {
    for (let column = 0; column < 4; column++) {
      let sum = column === 3 ? a[row * 4 + 3]! : 0;
      for (let k = 0; k < 3; k++) sum += a[row * 4 + k]! * b[k * 4 + column]!;
      result.push(sum);
    }
  }
  return result;
}

/**
 * Waar elk onderdeel heen gaat bij deze hoeken, één per gewricht van kop naar staart. 0 is recht.
 * Een matrix is drie rijen van vier getallen, vanaf de printstand. De kop blijft liggen.
 */
export function poseDragon(dragon: Dragon, angles: number[]): Record<string, Matrix> {
  const first = dragon.joints[0]!.parent;
  const result: Record<string, Matrix> = { [first]: STILL };
  dragon.joints.forEach((joint, i) => {
    const angle = Math.min(joint.to, Math.max(joint.from, angles[i] ?? 0));
    result[joint.part] = multiply(result[joint.parent]!, rotation(joint.origin, joint.axis, angle - joint.rest));
  });
  return result;
}
