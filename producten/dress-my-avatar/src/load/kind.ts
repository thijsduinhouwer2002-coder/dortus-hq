import type { Kind } from "../model";

const WORDS: [Kind, RegExp][] = [
  ["hair", /hair|bangs|ponytail|髪/],
  ["clothes", /cloth|tops|bottoms|shoes|shirt|hoodie|sleeve|jacket|coat|skirt|dress|pants|trouser|shorts|jeans|socks|boots|sneaker|uniform|suit|glove|belt|scarf|tie\b|ribbon|onepiece|accessory|wear|outfit|costume|服|靴/],
  ["face", /face|eye|mouth|brow|lash|teeth|tongue|iris|顔/],
  ["body", /body|skin|torso|naked|nude|肌|体/],
];

/** Raadt aan de naam wat een oppervlak is. De naam van het materiaal zegt meer dan die van de vorm. */
export function kindOf(material: string, mesh: string): Kind {
  for (const text of [material.toLowerCase(), mesh.toLowerCase()]) {
    const found = WORDS.find(([, words]) => words.test(text));
    if (found) return found[0];
  }
  return "other";
}
