import type { Generator, Values } from "../model";

export type GiftText = { name: string; message: string };

export type Assembly = {
  /** Per onderdeel 12 getallen (3 rijen van 4): van de stand op het printbed naar het dichte doosje. */
  closed: Record<string, number[]>;
  /** Onderdelen die bij het openen meegaan. */
  moving: string[];
  /** Van dicht tot helemaal los: draaien in radialen om Z, optillen in millimeter. */
  path: { turn: number; lift: number }[];
};

/** Wat het scherm van de vorm nodig heeft. */
export type Shape = {
  /** Klaar met laden. Pas daarna mazeGift en assembly gebruiken. */
  ready: Promise<void>;
  mazeGift(text: GiftText): Generator;
  assembly(text: GiftText, values: Values): Assembly;
  maxName: number;
  maxMessage: number;
};
