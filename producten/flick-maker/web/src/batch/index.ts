import type { Options } from "../kern";
import type { BatchResult } from "./make";
import type { BatchJob, BatchReply } from "./worker";
import BatchWorker from "./worker?worker&inline";

export type { BatchResult, Skipped } from "./make";
export { MAX_NAMES, readNames, type NameLine } from "./names";
export { zipFiles } from "./zip";

export type RunningBatch = {
  done: Promise<BatchResult>;
  /** Stopt meteen. `done` komt dan nooit meer. */
  cancel(): void;
};

/** Maakt de zip in de achtergrond, zodat het scherm niet hapert. Geef alleen namen zonder `problem` mee. */
export function startBatch(
  names: string[], options: Omit<Options, "text">, onProgress: (done: number) => void = () => {},
): RunningBatch {
  const worker = new BatchWorker();
  const done = new Promise<BatchResult>((resolve, reject) => {
    worker.onmessage = ({ data }: MessageEvent<BatchReply>) => {
      if ("progress" in data) return onProgress(data.progress);
      worker.terminate();
      if ("result" in data) resolve(data.result);
      else reject(new Error(data.error));
    };
    worker.onerror = (event) => {
      worker.terminate();
      reject(new Error(event.message || "The worker stopped"));
    };
  });
  // Alles gaat mee, ook keuzes die er later bij komen, zoals de ruimte uit het passtuk.
  worker.postMessage({ names, options: { ...options } } satisfies BatchJob);
  return { done, cancel: () => worker.terminate() };
}
