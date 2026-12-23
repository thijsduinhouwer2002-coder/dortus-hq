import type { Options } from "../kern/types";
import type { Failure, Made, View } from "../flavor/result";
import type { Answer, Job } from "./worker";
import CalcWorker from "./worker?worker&inline";

export type Result<T> = T | { failure: Failure };

/**
 * Laat rekenen buiten het scherm om, zodat dat nooit hapert.
 *
 * Een nieuw voorbeeld wacht tot het vorige klaar is, en alleen de laatste keuze telt. De printbestanden
 * kosten een paar seconden. Die beginnen vanzelf zodra het voorbeeld er is, en stoppen bij een andere keuze.
 */
export class Calculator {
  private viewer: Worker;
  private busy = false;
  private waiting?: Options;
  private current = 0;
  private filer?: Worker;
  private files?: Promise<Result<{ made: Made }>>;

  constructor(private readonly onView: (result: Result<{ view: View }>) => void, private readonly onEarly: (view: View) => void) {
    this.viewer = this.listen(new CalcWorker());
  }

  private listen(worker: Worker): Worker {
    worker.onmessage = ({ data }: MessageEvent<Answer>) => {
      if ("early" in data) {
        if (!this.waiting) this.onEarly(data.early);
        return;
      }
      this.busy = false;
      if (this.waiting) this.start(this.waiting);
      else if (data.id === this.current && !("made" in data)) this.onView(data);
    };
    worker.onerror = () => {
      worker.terminate();
      this.viewer = this.listen(new CalcWorker());
      this.busy = false;
      this.onView({ failure: "shape" });
    };
    return worker;
  }

  view(options: Options): void {
    this.stopFiles();
    if (this.busy) this.waiting = { ...options };
    else this.start(options);
  }

  private start(options: Options): void {
    this.waiting = undefined;
    this.busy = true;
    this.viewer.postMessage({ id: ++this.current, options, want: "view" } satisfies Job);
  }

  /** Dezelfde vraag nog een keer geeft hetzelfde antwoord, zonder opnieuw te rekenen. */
  getFiles(options: Options): Promise<Result<{ made: Made }>> {
    if (!this.files) {
      const worker = this.filer = new CalcWorker();
      this.files = ask(worker, { id: 0, options, want: "files" });
    }
    return this.files;
  }

  getTest(options: Options): Promise<Result<{ made: Made }>> {
    return ask(new CalcWorker(), { id: 0, options, want: "test" });
  }

  private stopFiles(): void {
    this.filer?.terminate();
    this.filer = undefined;
    this.files = undefined;
  }
}

function ask(worker: Worker, job: Job): Promise<Result<{ made: Made }>> {
  return new Promise((resolve) => {
    const done = (result: Result<{ made: Made }>) => {
      worker.terminate();
      resolve(result);
    };
    worker.onmessage = ({ data }: MessageEvent<Answer>) => {
      if (!("view" in data || "early" in data)) done(data);
    };
    worker.onerror = () => done({ failure: "shape" });
    worker.postMessage(job);
  });
}
