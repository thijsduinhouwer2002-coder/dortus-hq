import type { Matrix } from "../check";
import type { Model, Part } from "../model";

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

export type Options = { shape: string; text: string; size: SizeId; fit: FitId; grip: string; hand?: HandId; /** Uit het passtuk, in mm. Gaat voor `fit`. */ gap?: number; /** Korte tweede regel onder de naam. Alleen op de vaas. */ second?: string; /** Kleurenset, alleen voor het speelgoed. */ palette?: string };

export type HandId = "volwassen" | "kind";

/** Wat er nodig is om de losse greep te maken. */
export type GripJob = {
  style: string;
  hand: HandId;
  name: string;
  /** De koker waar hij omheen moet. */
  tube: { omtrek: number[][]; midden: number[]; hoogte: number };
  color: string;
  /** Het handvat als STL. Daarmee keuren we of de greep er echt omheen past. */
  handle: Uint8Array<ArrayBuffer>;
};

export type MadeGrip = {
  part: Part;
  pose: Matrix;
  /** Zoveel mm steekt de greep onder de dop uit. */
  below: number;
  file: Uint8Array<ArrayBuffer>;
  /** Wat de keuring van de greep vond. Een voorbeeld wordt niet gekeurd. */
  faults: string[];
};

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
  /** De losse greep die hierbij hoort. Het rekenen daaraan duurt lang en gebeurt apart. */
  grip?: GripJob;
};

export const MAX_LETTERS = 12;
