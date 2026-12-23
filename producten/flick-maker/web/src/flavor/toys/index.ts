import type { Grip } from "../type";

export { paint, palettes, shapes } from "../../kern/toys";
export { early, files, preview } from "./make";
export { flavor } from "./words";

/** Speelgoed heeft geen losse grepen: de naam staat op het ding zelf. */
export const grips: Grip[] = [{ id: "smooth", name: "Smooth" }];
export const shapeFits = (_shape: string, _hand: string): boolean => true;
export const gripFits = (_grip: string, _shape: string, _hand: string): boolean => true;

/** Plaatjes van het speelgoed, gemaakt met `beeld/maak.mjs`. */
export const pictures = import.meta.glob<string>("./pictures/*.webp", { eager: true, query: "?inline", import: "default" });
