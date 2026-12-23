import type { Pose } from "../model";

type Turn = [number, number, number, number];
const about = (axis: "x" | "y" | "z", degrees: number): Turn => {
  const s = Math.sin((degrees * Math.PI) / 360);
  const c = Math.cos((degrees * Math.PI) / 360);
  return [axis === "x" ? s : 0, axis === "y" ? s : 0, axis === "z" ? s : 0, c];
};

/** Houdingen waarin het passen zelf kijkt of het lijf erdoor komt. Links is +X, de figuur kijkt naar +Z. */
export const TRY: Pose[] = [
  { name: "rust", turns: {} },
  { name: "armen omlaag", turns: { leftUpperArm: about("z", -70), rightUpperArm: about("z", 70) } },
  { name: "armen omhoog", turns: { leftUpperArm: about("z", 60), rightUpperArm: about("z", -60) } },
  { name: "armen naar voren, ellebogen gebogen", turns: { leftUpperArm: about("y", -70), rightUpperArm: about("y", 70), leftLowerArm: about("y", -80), rightLowerArm: about("y", 80) } },
  { name: "zitten", turns: { leftUpperLeg: about("x", -85), rightUpperLeg: about("x", -85), leftLowerLeg: about("x", 85), rightLowerLeg: about("x", 85) } },
  { name: "diep gehurkt", turns: { leftUpperLeg: about("x", -115), rightUpperLeg: about("x", -115), leftLowerLeg: about("x", 130), rightLowerLeg: about("x", 130), spine: about("x", 15) } },
  // Wie hurkt met de voeten plat, buigt de enkel ver. De broekzoom en de schoenrand moeten dat aankunnen.
  { name: "gehurkt met platte voeten", turns: { leftUpperLeg: about("x", -100), rightUpperLeg: about("x", -100), leftLowerLeg: about("x", 135), rightLowerLeg: about("x", 135), leftFoot: about("x", -38), rightFoot: about("x", -38) } },
  { name: "op de tenen, armen recht vooruit", turns: { leftUpperArm: about("y", -92), rightUpperArm: about("y", 92), leftFoot: about("x", 35), rightFoot: about("x", 35) } },
  { name: "grote stap links", turns: { leftUpperLeg: about("x", -50), rightUpperLeg: about("x", 30), rightLowerLeg: about("x", 35), leftUpperArm: about("z", -60), rightUpperArm: about("z", 60) } },
  { name: "grote stap rechts", turns: { rightUpperLeg: about("x", -50), leftUpperLeg: about("x", 30), leftLowerLeg: about("x", 35), leftUpperArm: about("z", -60), rightUpperArm: about("z", 60) } },
  { name: "benen wijd", turns: { leftUpperLeg: about("z", 35), rightUpperLeg: about("z", -35) } },
  { name: "draaien en buigen", turns: { spine: about("y", 25), chest: about("x", 20), leftUpperArm: about("z", -40), rightUpperArm: about("z", 40) } },
  { name: "achterover", turns: { spine: about("x", -15), chest: about("z", 15) } },
];
