import { MAX_LETTERS } from "../../kern/types.ts";
import type { Flavor } from "../type";

/** Deze staan hoog en smal op het bed. */
const TALL = ["leaf", "heart", "bone", "crystal"];

/** Zwaarden met een losse greep. Alleen voor de eigen site. */
export const flavor: Flavor = {
  title: "Flick Maker",
  tagline: "Type a name. Pick a handle. Flick!",
  description: "Type a name, pick a handle and flick your sword open.",
  first: { shape: "blade", grip: "pirate", hand: "kind" },
  toys: false,
  shapeTitle: "Shape",
  thing: "blade",
  longest: MAX_LETTERS,
  pause: 500,
  about: (_shape, grip) => {
    const loose = grip !== "smooth";
    return {
      nameOn: "handle",
      steps: [
        "Slide the pieces free, one by one.",
        "Put the cap in the bottom and press it all the way in.",
        ...(loose ? ["Glue the blade into the handle."] : []),
      ],
      notes: loose ? ["Thin points on a handle can be sharp. Not for small children."] : [],
      printing: TALL.includes(grip) ? "This handle is tall and thin, so turn on a brim." : undefined,
      colors: `Preview colors. The ${loose ? "files have" : "file has"} no colors.`,
      listNote: loose ? "Print the blade once for every handle." : "",
    };
  },
};
