import type { HandId } from "../kern/types";

export type Grip = { id: string; name: string };

/** Kleuren van houder, letters, bovenkant en steel (buitenste en binnenste buis). */
export type Palette = { id: string; name: string; holder: string; letters: string; top: string; stem: [string, string] };

/** Uitleg bij één keuze. */
export type About = {
  /** Waar de naam op staat. */
  nameOn: string;
  /** In elkaar zetten na het printen. */
  steps: string[];
  /** Waar je op moet letten als hij af is. */
  notes: string[];
  /** Extra bij het printen, zoals een rand (brim) voor iets dat hoog en smal staat. */
  printing?: string;
  /** Voorbeeld voor een tweede regel onder de naam. Leeg: er is geen plek voor. */
  second?: string;
  /** Welk bestand welke kleur krijgt. */
  colors: string;
  /** Wat je krijgt, voor wie een pakketje verwacht. */
  youGet?: string;
  /** Na een namenlijst met delen die voor elke naam gelijk zijn. */
  listNote: string;
};

/** Wat er per uitvoering anders is op het scherm. Alles wat hier staat, komt letterlijk op de pagina. */
export type Flavor = {
  title: string;
  tagline: string;
  /** Voor zoekmachines. */
  description: string;
  /** Waarmee het scherm begint. */
  first: { shape: string; grip: string; hand: HandId };
  /** De vorm is de eerste keuze, met plaatjes. Er zijn dan geen losse grepen. */
  toys: boolean;
  shapeTitle: string;
  /** Wat het is, midden in een zin: "too long for this …". */
  thing: string;
  /** Zoveel letters mag je typen. Of het echt past, zegt de rekenkern. */
  longest: number;
  /** Zo lang staat hij de eerste keer dicht voordat hij uitschiet, in ms. */
  pause: number;
  about(shape: string, grip: string): About;
};
