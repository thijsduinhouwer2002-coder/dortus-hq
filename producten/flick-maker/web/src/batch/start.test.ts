import { beforeEach, expect, test, vi } from "vitest";
import { startBatch } from "./index";
import type { BatchOptions, Task, TaskResult } from "./make";

const workers = vi.hoisted(() => [] as FakeWorker[]);

type FakeWorker = {
  tasks: Task[];
  stopped: boolean;
  onmessage?: (event: { data: TaskResult }) => void;
  onerror?: (event: { message: string }) => void;
};

vi.mock("./worker?worker&inline", () => ({
  default: class {
    tasks: Task[] = [];
    stopped = false;
    constructor() { workers.push(this); }
    postMessage(task: Task) { this.tasks.push(structuredClone(task)); }
    terminate() { this.stopped = true; }
  },
}));

const options: BatchOptions = { shape: "blade", size: "large", fit: "tight", grip: "smooth", hand: "kind", gap: 0.45 };
const answer = (worker: FakeWorker, data: TaskResult = { files: [{ name: "a.stl", bytes: new Uint8Array([1, 2, 3]), shared: false }] }) => worker.onmessage!({ data });
const settle = () => new Promise((resolve) => setTimeout(resolve, 20));

beforeEach(() => {
  workers.length = 0;
  vi.stubGlobal("navigator", { hardwareConcurrency: 3 });
});

test("every choice reaches the worker, also the measured room between the pieces", async () => {
  const steps: number[] = [];
  const { done } = startBatch(["Emma"], options, (n) => steps.push(n));
  await settle();
  expect(workers.map(({ tasks }) => tasks)).toEqual([[{ name: "Emma", options }]]);
  answer(workers[0]!);
  expect(await done).toMatchObject({ made: 1, skipped: [] });
  expect(steps).toEqual([1]);
  expect(workers[0]!.stopped).toBe(true);
});

test("names are shared between workers and each name is made once", async () => {
  const names = ["Emma", "Noah", "Mila", "Sem", "Bo"];
  const { done } = startBatch(names, options);
  await settle();
  expect(workers).toHaveLength(2);
  // De tweede is steeds eerder klaar dan de eerste.
  while (workers.reduce((sum, { tasks }) => sum + tasks.length, 0) < names.length) answer(workers[1]!);
  answer(workers[1]!, { reason: "Too long for this handle" });
  answer(workers[0]!);
  const asked = workers.flatMap(({ tasks }) => tasks.map(({ name }) => name));
  expect([...asked].sort()).toEqual([...names].sort());
  expect(await done).toMatchObject({ made: 4, skipped: [{ name: "Bo", reason: "Too long for this handle" }] });
});

test("cancel stops every worker and the progress", async () => {
  const steps: number[] = [];
  const running = startBatch(["Emma", "Noah"], options, (n) => steps.push(n));
  await settle();
  running.cancel();
  answer(workers[0]!);
  await settle();
  expect(workers.map(({ stopped }) => stopped)).toEqual([true, true]);
  expect(steps).toEqual([]);
});

test("a worker that breaks gives an error instead of waiting forever", async () => {
  const { done } = startBatch(["Emma", "Noah"], options);
  await settle();
  workers[0]!.onerror!({ message: "out of memory" });
  workers[1]!.onerror!({ message: "out of memory" });
  await expect(done).rejects.toThrow("out of memory");
  expect(workers.every(({ stopped }) => stopped)).toBe(true);
});
