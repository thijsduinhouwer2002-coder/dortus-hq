import type { Model } from "./model";

export type Vec3 = [number, number, number];

/** Eén gewricht tussen twee schakels. `part` en `parent` zijn nummers in `model.parts`. Hoeken in graden, 0 is recht. */
export type Joint = {
  part: number;
  parent: number;
  origin: Vec3;
  axis: Vec3;
  from: number;
  to: number;
  /** De hoek waarin het gewricht in de printstand staat. */
  rest: number;
};

/** Drie rijen van vier getallen: draaien en verplaatsen. */
export type Matrix12 = number[];

export type Dragon = Model & {
  /** Van kop naar staart. */
  joints: Joint[];
  /** Per onderdeel de driehoeken met een tweede kleur, als [start, aantal] in `indices`. */
  accents: Record<string, [number, number][]>;
};
