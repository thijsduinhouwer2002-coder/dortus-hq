# Changelog

Click Bind for Blender. The newest version is on top.

## 0.3.1 (concept, not released)

- New method Fast, on by default. It works out the weights from the distance between the skin and the bones, through the body. Classic (the method of 0.2.5) stays available under Method. If a model does not fit Fast, Click Bind uses Classic and says so.
- Characters made of hard separate pieces, such as robots, toys and blocky characters: each piece follows one bone, so it turns but does not bend. Before, this did not switch on for rigs with a shoulder bone, such as Mixamo rigs, and pieces followed the wrong limb.
- A small loose piece, such as a lock of hair over the shoulder, follows bones that are joined in the rig.
- One sword or prop bone on one side no longer shifts the middle of the character. Before, it could erase good weights on the other leg.
- The first bone of a tentacle, a snake or a lying character is bound again. Before, it was left out as a floor bone.
- Rigs with more than one bone on the floor, such as Root, Global and Position in VRoid characters: Click Bind leaves out all of them. Before, only the first was left out and the shoes tore when a knee bent.
- A floor, a table or a second character that is selected by accident is left alone, and the panel names it. If the character and the rig are not in the same place, Click Bind stops and says so.
- One vertex far away from the character no longer spoils the whole bind.
- Characters with thousands of loose pieces bind in seconds. Before, Blender could hang for minutes.
- If the Armature modifier was switched off, Click Bind switches it on. It tells you when the rig shows its Rest Position, when the rig is posed, or when a mesh has two Armature modifiers for the same rig.
- The pose check raises the upper arm, not the shoulder bone. After a warning it suggests the other method.
- Very small characters and meshes without faces no longer give empty weights without a message.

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
