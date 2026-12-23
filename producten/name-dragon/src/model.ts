/**
 * De afspraak tussen alle onderdelen van de printgenerator.
 *
 * - Maten in millimeter, Z omhoog, het printbed ligt op z = 0.
 * - Driehoeken staan van buitenaf gezien tegen de klok in.
 */
export type Part = {
  name: string;
  /** Kleur als "#rrggbb". */
  color: string;
  /** x, y, z per punt. */
  positions: Float32Array;
  /** Drie puntnummers per driehoek. */
  indices: Uint32Array;
};

export type Model = { parts: Part[] };

/** Eén schuif op de pagina. */
export type Setting = {
  key: string;
  label: string;
  min: number;
  max: number;
  step: number;
  default: number;
  unit?: string;
};

export type Values = Record<string, number>;

/** Iets wat je kunt maken: een lijst schuiven en een functie die er een model van maakt. */
export type Generator = {
  id: string;
  name: string;
  settings: Setting[];
  build(values: Values): Model;
};

/** Een downloadknop. `extension` is zonder punt, bijvoorbeeld "stl". */
export type Exporter = {
  label: string;
  extension: string;
  export(model: Model): Blob | Promise<Blob>;
};

export function defaultValues(generator: Generator): Values {
  return Object.fromEntries(generator.settings.map((s) => [s.key, s.default]));
}
