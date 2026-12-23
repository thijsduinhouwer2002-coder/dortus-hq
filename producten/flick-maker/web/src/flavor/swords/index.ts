import type { Part } from "../../model";
import type { Palette } from "../type";

export { gripFits, grips, shapes } from "../../kern";
export { early, files, preview } from "./make";
export { flavor } from "./words";

/** De andere vormen hebben scherpe staande hoeken in de schalen, dus die zijn niet voor een kinderhand. */
const FOR_KIDS = ["blade", "staff", "crystal", "heart"];
export const shapeFits = (shape: string, hand: string): boolean => hand !== "kind" || FOR_KIDS.includes(shape);

/** Een zwaard heeft vaste kleuren. */
export const palettes: Record<string, Palette[]> = {};
export const paint = (_parts: Part[], _palette: Palette): void => {};

/** Plaatjes van de grepen, gemaakt met `beeld/maak.mjs`. */
export const pictures = import.meta.glob<string>("./pictures/*.webp", { eager: true, query: "?inline", import: "default" });
