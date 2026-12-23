import { expect, test } from "vitest";
import { ballJoint } from "./ball";
import { checkGrip, escape, extremes, load, transform } from "./checks";
import type { Motion } from "./motion";

checkGrip(ballJoint);

test("kogel blijft zitten als hij gedraaid en gekanteld is", () => {
  for (const values of extremes(ballJoint)) {
    const { still, moving, motions } = load(ballJoint, values);
    const [, up, twist] = motions as [Motion, Motion, Motion];
    for (const turned of [45, 90, 135]) {
      const spun = transform(twist, turned)(moving);
      for (const pitch of [up.min, up.min / 2, 0, up.max / 2, up.max]) {
        expect(escape(still, transform(up, pitch)(spun), values.clearance!), `${turned}° en ${pitch}°`).toBe("");
      }
    }
  }
}, 120_000);
