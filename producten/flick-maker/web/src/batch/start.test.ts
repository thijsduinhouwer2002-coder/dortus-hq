import { expect, test, vi } from "vitest";
import type { Options } from "../kern";
import { startBatch } from "./index";
import type { BatchJob, BatchReply } from "./worker";

const workers = vi.hoisted(() => [] as FakeWorker[]);

type FakeWorker = {
  jobs: BatchJob[];
  stopped: boolean;
  onmessage?: (event: { data: BatchReply }) => void;
};

vi.mock("./worker?worker&inline", () => ({
  default: class {
    jobs: BatchJob[] = [];
    stopped = false;
    constructor() { workers.push(this); }
    postMessage(job: BatchJob) { this.jobs.push(structuredClone(job)); }
    terminate() { this.stopped = true; }
  },
}));

test("every choice reaches the worker, also the measured room between the pieces", async () => {
  const options: Omit<Options, "text"> = { shape: "blade", size: "large", fit: "tight", grip: "knight", hand: "kind", gap: 0.45 };
  const steps: number[] = [];
  const { done } = startBatch(["Emma"], options, (n) => steps.push(n));
  const worker = workers.at(-1)!;
  expect(worker.jobs).toEqual([{ names: ["Emma"], options }]);
  const result = { zip: new Blob(), made: 1, skipped: [] };
  worker.onmessage!({ data: { progress: 1 } });
  worker.onmessage!({ data: { result } });
  expect(await done).toBe(result);
  expect(steps).toEqual([1]);
  expect(worker.stopped).toBe(true);
});

test("cancel stops the worker", () => {
  startBatch(["Emma"], { shape: "blade", size: "medium", fit: "normal", grip: "smooth" }).cancel();
  expect(workers.at(-1)!.stopped).toBe(true);
});
