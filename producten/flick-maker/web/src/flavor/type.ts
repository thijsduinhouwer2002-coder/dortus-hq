export type Grip = { id: string; name: string };

/** Wat er per uitvoering anders is op het scherm. Alles wat hier staat, komt letterlijk op de pagina. */
export type Flavor = {
  title: string;
  tagline: string;
  /** Voor zoekmachines. */
  description: string;
  /** Waarmee het scherm begint. */
  first: { shape: string; grip: string };
  /** De vorm is de eerste keuze, met plaatjes. Er zijn dan geen losse grepen. */
  toys: boolean;
  shapeTitle: string;
  /** Wat het is, midden in een zin: "too long for this …". */
  thing: string;
  /** Waar de naam op staat. */
  nameOn: string;
  /** Zo lang staat hij de eerste keer dicht voordat hij uitschiet, in ms. */
  pause: number;
  /** Grepen die hoog en smal staan en met een rand (brim) geprint moeten worden. */
  brim: string[];
  /** In elkaar zetten. `loose`: er is een losse greep. */
  steps(loose: boolean): string[];
  /** Na een namenlijst met delen die voor elke naam gelijk zijn. */
  listNote: string;
};
