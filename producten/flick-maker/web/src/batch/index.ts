import { makeBatch, type BatchOptions, type BatchResult, type Task, type TaskResult } from "./make";
import BatchWorker from "./worker?worker&inline";

export type { BatchResult, Skipped } from "./make";
export { MAX_NAMES, readNames, type NameLine } from "./names";
export { zipFiles } from "./zip";

/** Zoveel namen rekenen we hooguit tegelijk uit. Meer kost een telefoon te veel geheugen. */
const MOST_WORKERS = 4;

export type RunningBatch = {
  done: Promise<BatchResult>;
  /** Stopt meteen. `done` komt dan nooit meer. */
  cancel(): void;
};

/** Maakt de zip in de achtergrond, zodat het scherm niet hapert. Geef alleen namen zonder `problem` mee. */
export function startBatch(
  names: string[], options: BatchOptions, onProgress: (done: number) => void = () => {},
): RunningBatch {
  // Eén rekenkern blijft vrij voor het scherm.
  const cores = navigator.hardwareConcurrency || 2;
  const pool = new Pool(Math.max(1, Math.min(MOST_WORKERS, cores - 1, names.length)));
  // Een kopie: kiest iemand intussen iets anders, dan blijft deze lijst gelijk.
  const done = makeBatch(names, { ...options }, (count) => { if (!pool.stopped) onProgress(count); }, (task) => pool.run(task));
  return { done: done.finally(() => pool.stop()), cancel: () => pool.stop() };
}

/** Verdeelt taken over een paar Workers. */
class Pool {
  stopped = false;
  private readonly idle: Worker[];
  private readonly all: Worker[];
  private readonly waiting: (() => void)[] = [];

  constructor(size: number) {
    this.all = Array.from({ length: size }, () => new BatchWorker());
    this.idle = [...this.all];
  }

  run(task: Task): Promise<TaskResult> {
    return new Promise((resolve, reject) => {
      const start = () => {
        const worker = this.idle.pop()!;
        worker.onmessage = ({ data }: MessageEvent<TaskResult>) => {
          this.idle.push(worker);
          this.waiting.shift()?.();
          resolve(data);
        };
        worker.onerror = (event) => reject(new Error(event.message || "The worker stopped"));
        worker.postMessage(task);
      };
      if (this.idle.length > 0) start();
      else this.waiting.push(start);
    });
  }

  stop(): void {
    this.stopped = true;
    this.waiting.length = 0;
    for (const worker of this.all) worker.terminate();
  }
}
