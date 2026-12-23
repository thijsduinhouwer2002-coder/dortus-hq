import type { Design } from "./standin";

export type Theme = {
  name: string;
  stage: string;
  frame: string;
  gear: string;
  letter: string;
  wheel: string;
};

/** Kleuren van het voorbeeld. Een STL-bestand bewaart geen kleuren. */
export const themes: Theme[] = [
  { name: "Sunshine", stage: "#ffc93c", frame: "#28335c", gear: "#ffffff", letter: "#28335c", wheel: "#ee4f36" },
  { name: "Ocean", stage: "#86d3ea", frame: "#12466f", gear: "#f7fbff", letter: "#12466f", wheel: "#ff7a45" },
  { name: "Berry", stage: "#f6a9c5", frame: "#6a1f50", gear: "#fff6ec", letter: "#b81f5a", wheel: "#ffb52b" },
  { name: "Meadow", stage: "#aed893", frame: "#23563c", gear: "#fffdf0", letter: "#23563c", wheel: "#f0932b" },
  { name: "Night", stage: "#4a5088", frame: "#1b1f3f", gear: "#a9b0ff", letter: "#1b1f3f", wheel: "#ffd23f" },
];

export function partColors(design: Design, theme: Theme): Map<string, string> {
  const colors = new Map(design.view.parts.map((part) => [part.name, theme.frame]));
  for (const { part, letterPart } of design.gears) {
    colors.set(part, theme.gear);
    if (letterPart) colors.set(letterPart, theme.letter);
  }
  colors.set(design.driver, theme.wheel);
  return colors;
}
