import type { Model, Setting, Values } from "../model";
import type { Assembly, GiftText } from "../shape";
import type { Size } from "../shape/size";
import ShapeWorker from "./worker?worker&inline";

export type Info = { settings: Setting[] };
export type Built = { model: Model; assembly: Assembly; size: Size };
export type Request = { text: GiftText; values: Values };
export type Reply = { info: Info } | { failed: string } | { built: Built } | { error: string };

/**
 * Vraagt doosjes aan bij de werker. Er loopt hooguit één som tegelijk. Komt er intussen meer
 * binnen, dan telt daarvan alleen de laatste.
 */
export class Maker {
  /** Klaar met laden, met wat de pagina moet weten om het formulier te maken. */
  readonly ready: Promise<Info>;
  onBuilt: (built: Built) => void = () => {};
  onError: (message: string) => void = () => {};

  private readonly worker = new ShapeWorker();
  private busy = false;
  private next: Request | undefined;

  constructor() {
    this.ready = new Promise((resolve, reject) => {
      this.worker.onerror = (event) => {
        reject(new Error(event.message));
        this.finish(() => this.onError("Something went wrong. Reload the page and try again."));
      };
      this.worker.onmessage = ({ data }: MessageEvent<Reply>) => {
        if ("info" in data) resolve(data.info);
        else if ("failed" in data) reject(new Error(data.failed));
        else if ("built" in data) this.finish(() => this.onBuilt(data.built));
        else this.finish(() => this.onError(data.error));
      };
    });
  }

  request(request: Request): void {
    this.next = request;
    if (!this.busy) this.start();
  }

  private start(): void {
    const request = this.next;
    if (!request) return;
    this.next = undefined;
    this.busy = true;
    this.worker.postMessage(request);
  }

  private finish(show: () => void): void {
    this.busy = false;
    if (this.next) this.start();
    else show();
  }
}
