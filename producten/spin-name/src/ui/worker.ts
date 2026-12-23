import type { Setting, Values } from "../model";
import { design, designChecked, inspection, maxLetters, ready, settings, THICKNESS, type Design } from "../shape";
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
  /** Het laatste `built` met dit nummer is gekeurd en mag gedownload worden. */
  | { kind: "checked"; id: number }
  | { kind: "failed"; id: number; reason: string };

const send = (answer: Answer, transfer: Transferable[] = []) =>
  (self as unknown as Worker).postMessage(answer, transfer);

/** Nummer van de laatste opdracht. Een keuring van een oudere naam stopt vanzelf. */
let latest = 0;

/** Laat een bericht dat klaarstaat eerst binnen. */
const pause = () => new Promise<void>((done) => setTimeout(done));

function deliver(id: number, { angles, ...rest }: Design): void {
  const table: Record<string, Float32Array> = {};
  for (let step = 0; step <= STEPS; step++) {
    for (const [part, angle] of Object.entries(angles(step / STEPS))) {
      (table[part] ??= new Float32Array(STEPS + 1))[step] = angle;
    }
  }
  send({ kind: "built", id, built: { ...rest, angles: table } });
}

self.addEventListener("message", ({ data }: MessageEvent<Order>) => {
  latest = data.id;
  void work(data);
});

/** Stuurt de vorm meteen naar het scherm en keurt hem daarna. */
async function work({ id, name, values }: Order): Promise<void> {
  try {
    const made = design(name, values);
    deliver(id, made);
    const checking = inspection(made);
    let step = checking.next();
    while (!step.done) {
      await pause();
      if (id !== latest) return;
      step = checking.next();
    }
    // Afgekeurd: zoek een haar kleinere maat die wel goed is.
    if (step.value.length > 0) deliver(id, designChecked(name, values));
    send({ kind: "checked", id });
  } catch (error) {
    send({ kind: "failed", id, reason: String(error) });
  }
}

ready.then(() => send({ kind: "ready", settings, reliefFrom: THICKNESS, limits: BEDS.map(({ longest }) => maxLetters(longest)) }));
