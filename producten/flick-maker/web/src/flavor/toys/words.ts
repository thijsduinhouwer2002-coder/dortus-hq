import type { Flavor } from "../type";

/** Speelgoed dat uitschiet. Echt andere vormen, dus hier staat ook nergens een woord uit de andere uitvoering. */
export const flavor: Flavor = {
  title: "Pop-out Toys",
  tagline: "Pick a toy. Type a name. Flick!",
  description: "Pick a toy, type a name and flick it open.",
  first: { shape: "rose", grip: "smooth" },
  toys: true,
  shapeTitle: "Pick a toy",
  thing: "toy",
  nameOn: "vase",
  pause: 1200,
  brim: [],
  steps: () => [
    "Slide the stem free, one piece at a time.",
    "Put the cap in the bottom of the stem and press it all the way in.",
    "Glue the stem into the vase.",
    "Glue the pin around the tip of the stem, and the flower onto the pin.",
  ],
  listNote: "Print the stem and the rose once for every vase.",
};
