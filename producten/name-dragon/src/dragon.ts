import type { Generator, Model, Values } from "./model";

export type Vec3 = [number, number, number];

/** Eén schakel, met het draaipunt naar de schakel ervoor. Alle maten gelden in de printstand. */
export type Link = {
  /** Nummers in `model.parts` die samen deze schakel vormen, dus ook de letter. */
  parts: number[];
  pivot: Vec3;
  axis: Vec3;
  /** Zover kan de schakel naar elke kant draaien zonder iets te raken, in radialen. */
  maxAngle: number;
};

/** Schakels op volgorde van kop naar staart. */
export type DragonModel = Model & { links: Link[] };

export type DragonGenerator = Generator & {
  buildNamed(name: string, values: Values): DragonModel;
};
