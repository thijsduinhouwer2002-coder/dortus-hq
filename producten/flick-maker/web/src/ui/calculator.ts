import type { Options } from "../kern";
import type { Failure, Made, View } from "./make";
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
  private viewer = new CalcWorker();
  private busy = false;
  private waiting?: Options;
  private current = 0;
  private filer?: Worker;
  private files?: Promise<Result<{ made: Made }>>;

  constructor(private readonly onView: (result: Result<{ view: View }>) => void) {
    this.viewer.onmessage = ({ data }: MessageEvent<Answer>) => {
      this.busy = false;
      if (this.waiting) this.view(this.waiting);
      else if (data.id === this.current && !("made" in data)) this.onView(data);
    };
    this.viewer.onerror = () => {
      this.viewer.terminate();
      this.busy = false;
      this.onView({ failure: "blade" });
    };
  }

  view(options: Options): void {
    this.stopFiles();
    this.waiting = undefined;
    if (this.busy) {
      this.waiting = { ...options };
      return;
    }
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
      if (!("view" in data)) done(data);
    };
    worker.onerror = () => done({ failure: "blade" });
    worker.postMessage(job);
  });
}
