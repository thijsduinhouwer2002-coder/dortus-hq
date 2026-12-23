/**
 * De afspraak tussen rekenkern, controles, export en scherm.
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
  /** Stukken van `indices` (van, tot) die op het scherm een tweede kleur krijgen, zoals de letters. */
  accent?: [number, number][];
  accentColor?: string;
};

export type Model = { parts: Part[] };
