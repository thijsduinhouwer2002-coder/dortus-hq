import type { Setting, Values } from "../model";
import type { Answer, Built, Order } from "./worker";
import BuildWorker from "./worker?worker&inline";

export type { Built } from "./worker";

/** Rekent op de achtergrond, zodat de pagina soepel blijft tijdens het typen. */
export class Builder {
  /** `reliefFrom` is de hoogte in mm waar de letters beginnen uit te steken. */
  onReady: (settings: Setting[], reliefFrom: number) => void = () => {};
  onBuilt: (built: Built) => void = () => {};
  onFailed: (reason: string) => void = () => {};
  /** De rekenaar zelf doet het niet, bijvoorbeeld omdat de browser te oud is. */
  onBroken: (error: unknown) => void = () => {};

  private readonly worker = new BuildWorker();
  private last = 0;
  private busy = false;
  private waiting: Order | undefined;

  constructor() {
    this.worker.addEventListener("message", ({ data }: MessageEvent<Answer>) => this.receive(data));
    this.worker.addEventListener("error", (event) => this.onBroken(event.message));
  }

  build(name: string, values: Values): void {
    this.waiting = { id: ++this.last, name, values };
    this.next();
  }

  /** Laat lopend werk vallen: een antwoord dat nog komt telt niet meer. */
  cancel(): void {
    this.last++;
    this.waiting = undefined;
  }

  private next(): void {
    if (this.busy || !this.waiting) return;
    this.busy = true;
    this.worker.postMessage(this.waiting);
    this.waiting = undefined;
  }

  private receive(answer: Answer): void {
    if (answer.kind === "ready") {
      this.onReady(answer.settings, answer.reliefFrom);
      return;
    }
    this.busy = false;
    if (answer.id === this.last) {
      if (answer.kind === "built") this.onBuilt(answer.built);
      else this.onFailed(answer.reason);
    }
    this.next();
  }
}

/** Stand van elk onderdeel na `turn` draaien van het wiel, van 0 tot 1. */
export function anglesAt(built: Built, turn: number): Record<string, number> {
  return Object.fromEntries(
    Object.entries(built.angles).map(([part, table]) => {
      const at = Math.min(1, Math.max(0, turn)) * (table.length - 1);
      const low = Math.floor(at);
      const from = table[low]!;
      return [part, from + ((table[low + 1] ?? from) - from) * (at - low)];
    }),
  );
}
