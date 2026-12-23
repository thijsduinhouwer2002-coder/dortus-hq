import type { Matrix } from "../check";
import type { Model } from "../model";

/**
 * De tussenlaag naar de rekenkern. Het scherm kent alleen dit bestand.
 * Een andere kern aansluiten: maak een `Kern` en zet die in `index.ts`.
 */
export type Shape = {
  id: string;
  name: string;
  /** Doorsnede als SVG-pad in een vlak van 24 x 24, voor de keuzeknop. */
  icon: string;
  /** Is de vorm vooral aan de kopse kant te zien, zoals een hart, dan kijkt het beeld daar meer tegenaan. */
  showEnd?: boolean;
};

export type Choice<T extends string = string> = { id: T; name: string };

export type Options = {
  shape: string;
  text: string;
  size: SizeId;
  fit: FitId;
};

export type SizeId = "small" | "medium" | "large";
export type FitId = "tight" | "normal" | "loose";

export type Flick = {
  /** Alles zoals het op het printbed ligt. Dit gaat in het bestand. */
  print: Model;
  /**
   * Waar elk onderdeel heen gaat als hij in elkaar zit: 0 is ingeschoven, 1 is uitgeschoven.
   * De matrix verplaatst een onderdeel vanaf zijn plek op het printbed.
   */
  pose(extended: number): Record<string, Matrix>;
  /** Naam van het deel dat je vasthoudt. */
  handle: string;
  /** Ruimte die overal tussen de delen hoort te zitten op het printbed, in mm. */
  clearance: number;
  closedLength: number;
  openLength: number;
  /** Letters die niet op het handvat kunnen. */
  skipped: string[];
};

export type Kern = {
  /**
   * "draft": een voorbeeldvorm om het scherm mee te laten zien, niet bedoeld om te printen.
   * "ready": de echte kern.
   */
  status: "draft" | "ready";
  shapes: Shape[];
  build(options: Options): Promise<Flick>;
};

export const MAX_LETTERS = 12;
