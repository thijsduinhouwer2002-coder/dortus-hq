import type { About, Flavor } from "../type";

export const about: Record<string, About> = {
  rose: {
    nameOn: "vase",
    steps: [
      "Slide the stem free, one piece at a time.",
      "Put the cap in the bottom of the stem and press it all the way in.",
      "Glue the stem into the vase.",
      "Glue the pin around the tip of the stem. Glue the leaves around the pin, then the flower on top.",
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
      "Glue the pin onto the tip of the thinnest tube, and the star onto the pin.",
    ],
    notes: ["The points of the star can be sharp. Not for small children."],
    printing: "The pin stands on a small foot, so turn on a brim for the stem.",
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
