import type { Choice } from "./types";

/** Een greep, met de instellingen die de rekenkern nodig heeft om hem echt te maken. */
export type Grip = Choice & { settings: Record<string, unknown> };

/**
 * Alles wat bij "Grip" te kiezen is. Een nieuwe greep komt er hier als één regel bij, met zijn instellingen
 * voor de rekenkern. Zet hem er pas in als de kern hem maakt: de klant mag niets kiezen wat niet in de STL zit.
 * De tests bouwen elke greep op elke vorm en vergelijken het bestand met de gladde greep.
 */
export const grips: Grip[] = [{ id: "smooth", name: "Smooth", settings: {} }];
