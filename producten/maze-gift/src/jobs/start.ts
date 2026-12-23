import type { BatchResult } from "../batch/make";
import ShapeWorker from "../ui/worker?worker&inline";
import type { Job, JobReply } from "./run";

export type Running<T> = { done: Promise<T>; cancel(): void };

/** Elke klus krijgt een eigen werker. Stoppen is dan gewoon die werker afsluiten. */
function start<T>(job: Job, read: (reply: JobReply) => T | undefined): Running<T> {
  const worker = new ShapeWorker();
  const done = new Promise<T>((resolve, reject) => {
    worker.onerror = (event) => reject(new Error(event.message));
    worker.onmessage = ({ data }: MessageEvent<JobReply | object>) => {
      if ("jobError" in data) reject(new Error(data.jobError));
      else if ("failed" in data) reject(new Error(String(data.failed)));
      else {
        const result = read(data as JobReply);
        if (result !== undefined) resolve(result);
      }
    };
    worker.postMessage({ job });
  }).finally(() => worker.terminate());
  return { done, cancel: () => worker.terminate() };
}

export function startBatch(job: Omit<Job & { kind: "batch" }, "kind">, onProgress: (done: number) => void): Running<BatchResult> {
  return start({ kind: "batch", ...job }, (reply) => {
    if ("progress" in reply) onProgress(reply.progress);
    return "batch" in reply ? reply.batch : undefined;
  });
}

export function startFitTest(): Running<Blob> {
  return start({ kind: "fit" }, (reply) => ("fit" in reply ? reply.fit : undefined));
}
