import { expect, test } from "vitest";
import { buildHead, buildTip } from "./ends";
import { memory, scope } from "./kernel";
import { buildLink } from "./link";

test("honderden keren bouwen loopt het geheugen niet vol", { timeout: 120_000 }, () => {
  const work = (i: number) => scope(() => {
    const size = 0.8 + (i % 10) * 0.05;
    buildLink({ kind: "letter", sign: "Ö", front: size, back: size * 0.98, clearance: 0.4 }).body.getMesh();
    buildLink({ kind: "legs", front: size, back: size, clearance: 0.4 }).body.getMesh();
    buildHead(size, 0.4).body.getMesh();
    buildTip(size, 0.4).body.getMesh();
  });
  for (let i = 0; i < 20; i++) work(i);
  const before = memory();
  for (let i = 0; i < 100; i++) work(i);
  expect(memory()).toBeLessThanOrEqual(before);
});
