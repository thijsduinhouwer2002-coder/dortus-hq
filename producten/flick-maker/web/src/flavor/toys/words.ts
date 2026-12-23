import type { About, Flavor } from "../type";

export const about: Record<string, About> = {
  rose: {
    nameOn: "vase",
    steps: [
      "Slide the stem free, one piece at a time.",
      "Put the cap in the bottom of the stem and press it all the way in.",
      "Put a few small dots of glue on the outside of the widest tube, just above the cap, and slide the stem into the vase.",
      "Pull out the thinnest tube and slide the leaves onto its pin, tips pointing up.",
      "Put a small drop of glue on the top 10 mm of the pin and push the flower all the way on, about 13 mm deep. Then glue the leaves against it.",
      "Let it dry for a day, lying down, with the thinnest tube still out.",
    ],
    notes: ["Closed it stands on its own. Open, hold it or it may tip."],
    second: "Be mine ♥",
    colors: "The files have no colors, so you pick them. Print the stem, the vase and the rose each in their own color. For colored letters, paint them in your print app.",
    youGet: "You get files for a 3D printer, not a finished rose.",
    listNote: "Print the stem and the rose once for every vase.",
  },
  wand: {
    nameOn: "handle",
    steps: [
      "Slide the tubes free, one piece at a time.",
      "Glue the thickest tube into the handle.",
      "Put a small drop of glue on the tip of the thinnest tube and push the star all the way on, about 13 mm deep.",
    ],
    notes: ["Small parts can come loose. Not for children under 3."],
    colors: "The files have no colors, so you pick them. Print the stem, the handle and the star each in their own color. For colored letters, paint them in your print app.",
    youGet: "You get files for a 3D printer, not a finished wand.",
    listNote: "Print the stem and the star once for every handle.",
  },
};

/** Speelgoed dat uitschiet. Echt andere vormen, dus hier staat ook nergens een woord uit de andere uitvoering. */
export const flavor: Flavor = {
  title: "Pop-out Toys",
  tagline: "Pick a toy. Type a name. Flick!",
  description: "Pick a toy, type a name and flick it open.",
  first: { shape: "rose", grip: "smooth", hand: "volwassen" },
  toys: true,
  shapeTitle: "Pick a toy",
  thing: "toy",
  longest: 24,
  pause: 1200,
  about: (shape) => about[shape]!,
};
