import type { HumanBone } from "../model";

/** Hoe een botnaam na het opschonen kan heten, per menselijk bot zonder kant. Van precies naar ruim. */
const CENTER: [HumanBone, RegExp][] = [
  ["hips", /^(hips?|pelvis|下半身|腰|センター)$/],
  ["upperChest", /^(upperchest|spine0?[23]|上半身[23])$/],
  ["chest", /^(chest|spine0?1|上半身2?)$/],
  ["spine", /^(spine|上半身|torso|abdomen)$/],
  ["neck", /^(neck|neck0?1|首)$/],
  ["head", /^(head|頭)$/],
];
const SIDED: [string, RegExp][] = [
  ["Shoulder", /^(shoulder|clavicle|collar|collarbone|肩)$/],
  ["LowerArm", /^(lowerarm|forearm|elbow|armlower|ひじ)$/],
  ["UpperArm", /^(upperarm|arm|armupper|腕)$/],
  ["Hand", /^(hand|wrist|手首)$/],
  ["LowerLeg", /^(lowerleg|leg|calf|shin|knee|leglower|ひざ)$/],
  ["UpperLeg", /^(upperleg|upleg|thigh|legupper|足)$/],
  ["Toes", /^(toes?|toebase|ball|つま先)$/],
  ["Foot", /^(foot|ankle|足首)$/],
];
const FINGERS: [string, RegExp][] = [
  ["Thumb", /^(?:hand)?(?:f)?(?:finger)?thumb(?:finger)?(proximal|intermediate|distal|metacarpal|\d+)$/],
  ["Index", /^(?:hand)?(?:f)?(?:finger)?index(?:finger)?(proximal|intermediate|distal|\d+)$/],
  ["Middle", /^(?:hand)?(?:f)?(?:finger)?middle(?:finger)?(proximal|intermediate|distal|\d+)$/],
  ["Ring", /^(?:hand)?(?:f)?(?:finger)?ring(?:finger)?(proximal|intermediate|distal|\d+)$/],
  ["Little", /^(?:hand)?(?:f)?(?:finger)?(?:little|pinky|pinkie)(?:finger)?(proximal|intermediate|distal|\d+)$/],
];

/** Haalt voorvoegsels weg en zoekt de kant. "mixamorig:LeftForeArm" wordt { side: "left", name: "forearm" }. */
export function readName(raw: string): { side: "left" | "right" | ""; name: string } {
  let text = raw
    .replace(/^.*[:|]/, "")
    .replace(/^(mixamorig\d*|J_(Bip|Adj|Sec|Opt)|Bip0*\d*|ValveBiped|DEF|ORG|CC_Base|b)[_ .-]+/i, "")
    .replace(/^mixamorig/i, "");
  let side: "left" | "right" | "" = "";
  const take = (pattern: RegExp, found: "left" | "right") => {
    if (side || !pattern.test(text)) return;
    side = found;
    text = text.replace(pattern, "$1");
  };
  take(/^()(?:左)/, "left");
  take(/^()(?:右)/, "right");
  take(/(^|[a-z_ .-])left/i, "left");
  take(/(^|[a-z_ .-])right/i, "right");
  take(/^()[lL][_ .-]/, "left");
  take(/^()[rR][_ .-]/, "right");
  take(/^()C[_ .-]/, "" as "left");
  text = text.replace(/^C[_ .-]/, "");
  take(/()[_ .-][lL](?=$|[_ .-]\d*$)/, "left");
  take(/()[_ .-][rR](?=$|[_ .-]\d*$)/, "right");
  return { side, name: text.toLowerCase().replace(/[_ .-]/g, "") };
}

const PARTS = ["Proximal", "Intermediate", "Distal"];

/** Welk menselijk bot hoort bij deze naam? Niets als dat niet duidelijk is. */
export function recognise(raw: string): HumanBone | undefined {
  const { side, name } = readName(raw);
  if (!side) return CENTER.find(([, pattern]) => pattern.test(name))?.[0];
  const sided = SIDED.find(([, pattern]) => pattern.test(name));
  if (sided) return side + sided[0];
  for (const [finger, pattern] of FINGERS) {
    const part = pattern.exec(name)?.[1];
    if (!part) continue;
    const order = finger === "Thumb" ? ["Metacarpal", "Proximal", "Distal"] : PARTS;
    const index = /^\d+$/.test(part) ? Number(part) - 1 : ["proximal", "intermediate", "distal"].indexOf(part);
    return order[index] && side + finger + order[index];
  }
  return undefined;
}

/**
 * Geeft elk bot zijn menselijke naam. Bij dubbele namen wint het bot dat het hoogst in de boom zit.
 * Daarna worden wervels rechtgezet: van onder naar boven spine, chest, upperChest.
 */
export function recogniseAll(bones: { name: string; parent: number }[]): (HumanBone | undefined)[] {
  const result: (HumanBone | undefined)[] = [];
  const taken = new Set<HumanBone>();
  bones.forEach((bone, i) => {
    const human = recognise(bone.name);
    if (human && !taken.has(human)) {
      taken.add(human);
      result[i] = human;
    } else {
      result[i] = undefined;
    }
  });
  const above = (from: string): number[] => {
    const chain: number[] = [];
    let at = result.indexOf(from);
    if (at < 0) return chain;
    for (at = bones[at]!.parent; at >= 0; at = bones[at]!.parent) chain.push(at);
    return chain;
  };
  const chain = above("neck").length > 0 ? above("neck") : above("head");
  const hips = chain.findIndex((i) => result[i] === "hips");
  if (hips > 0) {
    const back = chain.slice(0, hips).reverse();
    for (const i of back) result[i] = undefined;
    const names = ["spine", "chest", "upperChest"];
    // Meer dan drie wervels: de onderste, de middelste en de bovenste.
    const chosen = back.length <= 3 ? back : [back[0]!, back[Math.floor(back.length / 2)]!, back[back.length - 1]!];
    chosen.forEach((i, k) => (result[i] = names[k]));
  }
  return result;
}
