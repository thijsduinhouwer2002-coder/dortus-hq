import type { Values } from "../model";
import type { Answer, Built, Order } from "./worker";
import BuildWorker from "./worker?worker&inline";

export type { Built } from "./worker";

/** Rekent op de achtergrond, zodat de pagina soepel blijft tijdens het typen. */
export class Builder {
  onReady: (facts: Extract<Answer, { kind: "ready" }>) => void = () => {};
  onBuilt: (built: Built) => void = () => {};
  /** De vorm die het laatst binnenkwam is gekeurd: nu mag hij gedownload worden. */
  onChecked: () => void = () => {};
  onFailed: (reason: string) => void = () => {};
  /** De rekenaar zelf doet het niet, bijvoorbeeld omdat de browser te oud is. */
  onBroken: (error: unknown) => void = () => {};

  private readonly worker = new BuildWorker();
  private last = 0;
  /** Nummer van de opdracht waar we op wachten, 0 als er geen loopt. */
  private running = 0;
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
    if (this.running || !this.waiting) return;
    this.running = this.waiting.id;
    this.worker.postMessage(this.waiting);
    this.waiting = undefined;
  }

  private receive(answer: Answer): void {
    if (answer.kind === "ready") {
      this.onReady(answer);
      return;
    }
    // Na `built` keurt de rekenaar nog, maar een nieuwe naam mag dan al voor.
    if (answer.id === this.running) this.running = 0;
    if (answer.id === this.last) {
      if (answer.kind === "built") this.onBuilt(answer.built);
      else if (answer.kind === "checked") this.onChecked();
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
