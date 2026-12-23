import { GREPEN } from "../../../greep/index.js";
import type { Choice, HandId } from "./types";

/**
 * Een greep. `smooth` is de koker zelf, met de naam erop. De andere zijn een los deel dat je eromheen lijmt;
 * dan staat de naam daarop en blijft de koker glad.
 */
export type Grip = Choice & { style?: string; color: string };

const hex = (rgb: number[]) => `#${rgb.map((v) => v.toString(16).padStart(2, "0")).join("")}`;

export const grips: Grip[] = [
  { id: "smooth", name: "Smooth", color: "#2f3b52" },
  ...Object.entries(GREPEN).map(([style, { en, kleur }]) => {
    const name = style === "elf" ? "Leaf" : en;
    return { id: name.toLowerCase(), name, style, color: hex(kleur) };
  }),
];

/** Kwamen niet in alle drie de maten door de keuring van de grepen: te kort, te dun of een stuk dat in de lucht begint. */
const FAILED: Record<string, Partial<Record<HandId, string[]>>> = {
  blade: { volwassen: ["leaf", "heart", "crystal"] },
  crystal: { volwassen: ["crystal"] },
  heart: { kind: ["bone", "crystal"] },
  star: { volwassen: ["leaf", "heart", "bone", "crystal"], kind: ["leaf", "bone", "crystal"] },
};

/** Past deze greep bij deze vorm en hand? Om een klaver wordt de wand van elke losse greep te dun. */
export function gripFits(grip: string, shape: string, hand: HandId): boolean {
  return grip === "smooth" || (shape !== "clover" && !FAILED[shape]?.[hand]?.includes(grip));
}

/** Bij kinderen alleen vormen zonder scherpe staande hoeken: aan een ster zijn die 26 tot 56 graden, gemeten in de rekenkern. */
const FOR_KIDS = ["blade", "staff", "crystal", "heart"];
export function shapeFits(shape: string, hand: HandId): boolean {
  return hand !== "kind" || FOR_KIDS.includes(shape);
}
