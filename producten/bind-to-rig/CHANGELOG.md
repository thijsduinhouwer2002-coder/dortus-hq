# Changelog

Click Bind for Blender. The newest version is on top.

## 0.2.5 (24 Dec 2026)

- Your old weights are saved first, in a copy of the mesh named "<object> before Click Bind". Binding again without painting makes no extra copy. To go back, pick that mesh in the Data tab. Your new mesh stays in the file too.
- A loose prop weighted fully to a socket bone, such as a sword, stays on that socket. Click Bind warns you when it takes an object off its bone.
- Moving a character to a new rig with mostly the same bone names replaces the old rig, and the message names it.
- A mesh that also follows another rig, such as a face rig, keeps following it, and Click Bind tells you. If the two rigs share only some bone names, it stops and explains what to do. This also happens when your new rig has many extra bones, such as fingers.
- A mesh linked from another file is refused, with the steps to fix it. Before, its new weights were gone after reopening the file.
- Only a selected rig is used. Before, a rig you clicked earlier could be used by mistake.
- A character that is already on its rig stays exactly where it is, so binding twice gives exactly the same weights, also on a rotated rig.
- Characters without old weights get the same weights as in 0.2.4.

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
