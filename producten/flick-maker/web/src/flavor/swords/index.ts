export { gripFits, grips, shapes } from "../../kern";
export { early, files, preview } from "./make";
export { flavor } from "./words";

/** Plaatjes van de grepen, gemaakt met `beeld/maak.mjs`. */
export const pictures = import.meta.glob<string>("./pictures/*.webp", { eager: true, query: "?inline", import: "default" });
