import type { Flavor } from "../type";

/** Zwaarden met een losse greep. Alleen voor de eigen site. */
export const flavor: Flavor = {
  title: "Flick Maker",
  tagline: "Type a name. Pick a handle. Flick!",
  description: "Type a name, pick a handle and flick your sword open.",
  first: { shape: "blade", grip: "pirate" },
  toys: false,
  shapeTitle: "Shape",
  thing: "blade",
  nameOn: "handle",
  pause: 500,
  brim: ["leaf", "heart", "bone", "crystal"],
  steps: (loose) => [
    "Slide the pieces free, one by one.",
    "Put the cap in the bottom and press it all the way in.",
    ...(loose ? ["Glue the blade into the handle."] : []),
  ],
  listNote: "Print the blade once for every handle.",
};
