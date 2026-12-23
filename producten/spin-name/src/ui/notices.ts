import fredoka from "../../node_modules/@fontsource-variable/fredoka/LICENSE?raw";
import manifold from "../../node_modules/manifold-3d/LICENSE?raw";
import three from "../../node_modules/three/LICENSE?raw";
import letters from "../shape/letters/OFL.txt?raw";

/** Licentieteksten die bij het programma moeten blijven. */
export const notices = [
  ["Three.js", three],
  ["Manifold", manifold],
  ["Fredoka, the font on this page", fredoka],
  ["The font of the letters on the gears", letters],
]
  .map(([title, text]) => `${title}\n\n${text!.trim()}`)
  .join("\n\n\n");
