import type { Matrix } from "../check";
import type { Flick } from "../kern/types";
import type { Part } from "../model";

/** Wat het 3D-beeld nodig heeft. Alleen gegevens, geen functies, want het komt uit een Worker. */
export type View = {
  parts: Part[];
  /** Plek van elk onderdeel, van ingeschoven naar uitgeschoven. Tussen twee standen gaat het in een rechte lijn. */
  poses: Record<string, Matrix>[];
  turn: number;
  /** De naam loopt om iets ronds heen. */
  round: boolean;
  closedLength: number;
  openLength: number;
  /** Letters die niet kunnen. */
  skipped: string[];
  /** De naam is te lang en daarom weggelaten. */
  nameless: boolean;
};

export type MadeFile = {
  name: string;
  bytes: Uint8Array<ArrayBuffer>;
  /** Is dit deel voor elke naam hetzelfde? Dan hoeft het in een namenlijst maar één keer. */
  shared: boolean;
};
/** `view` is hetzelfde beeld, maar dan met de fijne vormen uit het bestand. */
export type Made = { files: MadeFile[]; view?: View };

/** `misfit`: het ligt aan de naam. `check`: het bestand kwam niet door de keuring. */
export type Failure = "name" | "shape" | "grip" | "check" | "misfit";

export class Failed extends Error {
  constructor(readonly failure: Failure, readonly details?: unknown) {
    super(failure);
  }
}

/** `steps`: draait er iets tijdens het uitschieten, dan zijn er meer standen nodig dan alleen begin en eind. */
export function viewOf(flick: Flick, { nameless = false, steps = 1, round = false } = {}): View {
  return {
    parts: flick.print.parts, poses: Array.from({ length: steps + 1 }, (_, i) => flick.pose(i / steps)), turn: flick.turn, round,
    closedLength: flick.closedLength, openLength: flick.openLength, skipped: flick.skipped, nameless,
  };
}

/** Bestandsnaam uit losse woorden. Van een naam blijven alleen gewone letters en cijfers over. */
export function fileName(...words: string[]): string {
  const plain = words.map((word) => word.normalize("NFD").replace(/[^a-z0-9]+/gi, "").toLowerCase());
  return [...new Set(plain.filter(Boolean))].join("-");
}
