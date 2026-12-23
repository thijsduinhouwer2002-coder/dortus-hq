import type { Generator, Setting, Values } from "../model";

/**
 * Hoe een deel beweegt. Elke beweging begint in de stand waarin het model geprint wordt (0 graden).
 * Positief draait tegen de klok in als je langs de as naar je toe kijkt (rechterhandregel).
 */
export type Motion = {
  label: string;
  /** Namen van de onderdelen die samen bewegen. De rest staat stil. */
  parts: string[];
  /** Een punt op de draaias, in millimeter. */
  pivot: [number, number, number];
  /** Richting van de draaias, lengte 1. */
  axis: [number, number, number];
  /** Kleinste en grootste hoek in graden. */
  min: number;
  max: number;
};

/** Een generator waarvan delen bewegen. De pagina kan hem gebruiken als gewone Generator. */
export type MovingGenerator = Generator & { motions(values: Values): Motion[] };

/**
 * De ruimte tussen bewegende delen. Dit is een eigen schuif en schaalt niet mee met de grootte:
 * een printer heeft bij een klein en een groot gewricht ongeveer dezelfde ruimte nodig.
 */
export const clearanceSetting: Setting = {
  key: "clearance",
  label: "Space between parts",
  min: 0.25,
  max: 0.6,
  step: 0.05,
  default: 0.35,
  unit: "mm",
};

/** Vult ontbrekende waarden aan en weigert waarden buiten de schuif. */
export function readValues(settings: Setting[], values: Values): Values {
  return Object.fromEntries(
    settings.map((setting) => {
      const value = values[setting.key] ?? setting.default;
      if (!(value >= setting.min - 1e-9 && value <= setting.max + 1e-9)) {
        throw new Error(`${setting.label}: ${value} is outside ${setting.min} to ${setting.max}`);
      }
      return [setting.key, value];
    }),
  );
}
