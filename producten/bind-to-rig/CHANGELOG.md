# Changelog

Click Bind for Blender. The newest version is on top.

## 0.2.5 (draft, not released)

- When heat weighting fails on the shared skin, or the skin misses part of the model, Click Bind now tries other sizes and then thicker faces. No limb stays behind without weight.
- Separate parts: weight is only held back for bones that clearly belong to another part, so sleeves and coats keep their arm weights.
- Binding takes longer on models that need a second try.

## 0.2.4 (23 Dec 2026)

- Short English comments in the source code. Binding, panel and messages work the same as in 0.2.3.

## 0.2.3 (16 Dec 2026)

- Weights follow the surface of each limb: on our test character with a hand on the hip, the hip no longer stretches with the raised arm.
- Control bones recognised by their name or place (IK targets, weapon slots, a root bone on the floor) are left out. The panel lists them; untick one to bind it after all.
- The pose check also bends the elbow and wrist.

## 0.2.1 (16 Dec 2026)

- Small loose pieces such as a ball at the knee bend with both sides of the joint.

## 0.2.0 (16 Dec 2026)

- Separate parts (arm, helmet, tunic) keep to their own bones.
- Pose check after binding, with a warning when an edge stretches far.

## 0.1.0 (15 Dec 2026)

- First version.
