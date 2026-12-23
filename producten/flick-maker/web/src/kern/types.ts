import type { Matrix } from "../check";
import type { Model } from "../model";

export type Shape = {
  id: string;
  name: string;
  /** SVG-pad in een vlak van 24 x 24, voor de keuzeknop. */
  icon: string;
  /** Is de vorm vooral aan de kopse kant te zien, zoals een hart, dan wijst die open naar de kijker. */
  showEnd?: boolean;
};

export type Choice<T extends string = string> = { id: T; name: string };

export type SizeId = "small" | "medium" | "large";
/** Ruimte tussen de delen. */
export type FitId = "tight" | "normal" | "loose";

export type Options = { shape: string; text: string; size: SizeId; fit: FitId; grip: string };

export type Flick = {
  /** Alles zoals het op het printbed ligt. */
  print: Model;
  /** Het STL-bestand, rechtstreeks uit de rekenkern. */
  file(): Uint8Array<ArrayBuffer>;
  /**
   * Waar elk onderdeel heen gaat als hij in elkaar zit: 0 is ingeschoven, 1 is uitgeschoven.
   * De matrix verplaatst een onderdeel vanaf zijn plek op het printbed.
   */
  pose(extended: number): Record<string, Matrix>;
  /** Zoveel is hij om zijn lengteas gedraaid om de naam naar voren te krijgen, in radialen. */
  turn: number;
  /** Ruimte tussen de delen op het printbed, in mm. */
  clearance: number;
  closedLength: number;
  openLength: number;
  /** Letters die niet op het handvat kunnen. */
  skipped: string[];
};

export const MAX_LETTERS = 12;
