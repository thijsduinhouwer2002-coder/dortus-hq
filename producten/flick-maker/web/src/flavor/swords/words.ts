import type { Flavor } from "../type";

/** Zwaarden met een losse greep. Alleen voor de eigen site. */
export const flavor: Flavor = {
  title: "Flick Maker",
  tagline: "Type a name. Pick a handle. Flick!",
  description: "Type a name, pick a handle and flick your sword open.",
  first: { shape: "blade", grip: "katana" },
  shapeTitle: "Shape",
  shapePictures: false,
  thing: "blade",
  nameOn: "handle",
  partFile: "blade",
  brim: ["leaf", "heart", "bone", "crystal"],
  glueStep: "Glue the blade into the handle.",
  listNote: "Print the blade once for every handle.",
};
