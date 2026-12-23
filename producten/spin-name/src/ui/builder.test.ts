import { expect, test, vi } from "vitest";
import type { Answer, Order } from "./worker";

const { workers } = vi.hoisted(() => ({ workers: [] as { sent: Order[]; answer: (data: Answer) => void }[] }));
vi.mock("./worker?worker&inline", () => ({
  default: class {
    sent: Order[] = [];
    answer: (data: Answer) => void = () => {};
    constructor() {
      workers.push(this);
    }
    addEventListener(type: string, listen: (event: { data: Answer }) => void) {
      if (type === "message") this.answer = (data) => listen({ data });
    }
    postMessage(order: Order) {
      this.sent.push(order);
    }
  },
}));
import { anglesAt, Builder, type Built } from "./builder";

const built = (angles: Record<string, Float32Array> = {}) => ({ angles }) as Built;

function setup() {
  const builder = new Builder();
  const shown: Built[] = [];
  builder.onBuilt = (result) => shown.push(result);
  return { builder, shown, worker: workers.at(-1)! };
}

test("tijdens snel typen telt alleen de laatste naam", () => {
  const { builder, shown, worker } = setup();
  for (const name of ["E", "EM", "EMM", "EMMA"]) builder.build(name, {});
  expect(worker.sent.map((order) => order.name)).toEqual(["E"]);
  worker.answer({ kind: "built", id: worker.sent[0]!.id, built: built() });
  expect(shown).toHaveLength(0);
  expect(worker.sent.map((order) => order.name)).toEqual(["E", "EMMA"]);
  worker.answer({ kind: "built", id: worker.sent[1]!.id, built: built() });
  expect(shown).toHaveLength(1);
});

test("een leeggemaakt veld krijgt geen oud antwoord meer", () => {
  const { builder, shown, worker } = setup();
  builder.build("EMMA", {});
  builder.cancel();
  worker.answer({ kind: "built", id: worker.sent[0]!.id, built: built() });
  expect(shown).toHaveLength(0);
});

test("standen tussen twee stappen lopen vloeiend door en stoppen aan de randen", () => {
  const result = built({ Wheel: new Float32Array([0, -180, -360]) });
  expect(anglesAt(result, 0.25).Wheel).toBe(-90);
  expect(anglesAt(result, 1).Wheel).toBe(-360);
  expect(anglesAt(result, 2).Wheel).toBe(-360);
});
