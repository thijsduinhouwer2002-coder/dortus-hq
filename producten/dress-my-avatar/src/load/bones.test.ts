import { expect, test } from "vitest";
import { recognise, recogniseAll } from "./bones";

test.each([
  ["mixamorig:LeftForeArm", "leftLowerArm"], ["mixamorig:RightUpLeg", "rightUpperLeg"], ["mixamorigLeftLeg", "leftLowerLeg"],
  ["J_Bip_L_UpperArm", "leftUpperArm"], ["J_Bip_R_LowerLeg", "rightLowerLeg"], ["J_Bip_C_Head", "head"], ["J_Bip_C_Hips", "hips"],
  ["Upper_arm.L", "leftUpperArm"], ["Lower_leg.R", "rightLowerLeg"], ["Shoulder_L", "leftShoulder"], ["Left arm", "leftUpperArm"],
  ["Left elbow", "leftLowerArm"], ["Right wrist", "rightHand"], ["Left ankle", "leftFoot"], ["Hips", "hips"], ["thigh_l", "leftUpperLeg"],
  ["calf_r", "rightLowerLeg"], ["左腕", "leftUpperArm"], ["右ひざ", "rightLowerLeg"], ["LeftToeBase", "leftToes"], ["Bip01 L Thigh", "leftUpperLeg"],
  ["mixamorig:LeftHandIndex1", "leftIndexProximal"], ["mixamorig:RightHandThumb1", "rightThumbMetacarpal"], ["J_Bip_L_Little3", "leftLittleDistal"],
])("%s is %s", (name, human) => expect(recognise(name)).toBe(human));

test.each(["Skirt_L_001", "HairFront", "J_Sec_L_Bust1", "Tail", "LeftEye", "RollBone", "Belt"])("%s is geen menselijk bot", (name) =>
  expect(recognise(name)).toBeUndefined());

test("vier wervels worden spine, chest en upperChest van onder naar boven", () => {
  const names = ["Hips", "Spine", "Spine1", "Spine2", "Spine3", "Neck", "Head"];
  const found = recogniseAll(names.map((name, i) => ({ name, parent: i - 1 })));
  expect(found).toEqual(["hips", "spine", undefined, "chest", "upperChest", "neck", "head"]);
});
