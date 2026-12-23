import { expect, test } from "vitest";
import { ballJoint } from "./ball";
import { checkClearance, extremes, load, ROUNDING, steps, transform } from "./checks";
import type { Motion } from "./motion";

checkClearance(ballJoint);

test("kogel mag tegelijk opzij en op en neer", () => {
  for (const values of extremes(ballJoint)) {
    const { still, moving, motions } = load(ballJoint, values);
    const [side, up] = motions as [Motion, Motion];
    for (const pitch of steps(up.min, up.max, 15)) {
      const raised = transform(up, pitch)(moving);
      for (const yaw of [side.min, side.max]) {
        const gap = still.minGap(transform(side, yaw)(raised), values.clearance!);
        expect(gap, `${pitch}° en ${yaw}°`).toBeGreaterThan(values.clearance! - ROUNDING);
      }
    }
  }
}, 120_000);
