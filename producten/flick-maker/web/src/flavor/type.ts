/** Wat er per uitvoering anders is op het scherm. Alles wat hier staat, komt letterlijk op de pagina. */
export type Flavor = {
  title: string;
  tagline: string;
  /** Voor zoekmachines. */
  description: string;
  /** Waarmee het scherm begint. */
  first: { shape: string; grip: string };
  shapeTitle: string;
  /** De vorm is de eerste keuze, met plaatjes. Er zijn dan geen losse grepen. */
  shapePictures: boolean;
  /** Wat de vorm is, midden in een zin: "too long for this …". */
  thing: string;
  /** Waar de naam op staat. */
  nameOn: string;
  /** Bestandsnaam van het deel dat voor elke naam gelijk is, bij een losse greep. */
  partFile: string;
  /** Grepen die hoog en smal staan en met een rand (brim) geprint moeten worden. */
  brim: string[];
  glueStep: string;
  /** Na een namenlijst met een losse greep. */
  listNote: string;
};
