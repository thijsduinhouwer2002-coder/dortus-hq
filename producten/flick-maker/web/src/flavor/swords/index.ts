export { build, gripFits, grips, shapes, withGrip } from "../../kern";
export { makeGrip } from "../../kern/grip";
export { flavor } from "./words";

/** Plaatjes van de grepen, gemaakt met `beeld/maak.mjs`. */
export const pictures = import.meta.glob<string>("./pictures/*.webp", { eager: true, query: "?inline", import: "default" });
