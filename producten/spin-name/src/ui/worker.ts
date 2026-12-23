import type { Setting, Values } from "../model";
import { design, maxLetters, ready, settings, THICKNESS, type Design } from "../shape";
import { BEDS } from "./beds";

/** Zoveel standen per draai rekenen we vooraf uit. */
export const STEPS = 720;

export type Order = { id: number; name: string; values: Values };
/** Een ontwerp zonder functies, want die kunnen niet naar een andere draad. */
export type Built = Omit<Design, "angles"> & { angles: Record<string, Float32Array> };
export type Answer =
  | {
      kind: "ready";
      settings: Setting[];
      /** Hoogte in mm waar de letters beginnen uit te steken. */
      reliefFrom: number;
      /** Hoeveel letters er op elk bed uit `BEDS` passen. */
      limits: number[];
    }
  | { kind: "built"; id: number; built: Built }
  | { kind: "failed"; id: number; reason: string };

const send = (answer: Answer, transfer: Transferable[] = []) =>
  (self as unknown as Worker).postMessage(answer, transfer);

self.addEventListener("message", ({ data }: MessageEvent<Order>) => {
  const { id, name, values } = data;
  try {
    const { angles, ...rest } = design(name, values);
    const table: Record<string, Float32Array> = {};
    for (let step = 0; step <= STEPS; step++) {
      for (const [part, angle] of Object.entries(angles(step / STEPS))) {
        (table[part] ??= new Float32Array(STEPS + 1))[step] = angle;
      }
    }
    send({ kind: "built", id, built: { ...rest, angles: table } });
  } catch (error) {
    send({ kind: "failed", id, reason: String(error) });
  }
});

ready.then(() => send({ kind: "ready", settings, reliefFrom: THICKNESS, limits: BEDS.map(({ longest }) => maxLetters(longest)) }));
