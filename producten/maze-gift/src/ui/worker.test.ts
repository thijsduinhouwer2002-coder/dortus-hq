import { beforeAll, beforeEach, expect, test, vi } from "vitest";
import type { Model, Values } from "../model";
import type * as Shape from "../shape";
import type { Built, Reply } from "./maker";

/** Praat met de werker zoals de pagina dat doet. `damage` maakt het doosje stuk voordat het gekeurd wordt. */
let damage: ((model: Model) => Model) | undefined;
let replies: Reply[] = [];
const scope = { postMessage: (reply: Reply) => replies.push(reply) } as {
  postMessage(reply: Reply): void;
  onmessage?: (event: { data: unknown }) => void;
};
let start: Values;

vi.mock("../shape", async (original) => {
  const real = await original<typeof Shape>();
  return {
    ...real,
    mazeGift: (text: Shape.GiftText) => {
      const generator = real.mazeGift(text);
      return { ...generator, build: (values: Values) => (damage ?? ((m) => m))(generator.build(values)) };
    },
  };
});

beforeAll(async () => {
  vi.stubGlobal("self", scope);
  await import("./worker");
  await vi.waitFor(() => expect(replies).toHaveLength(1), { timeout: 30_000 });
  const [reply] = replies;
  if (!("info" in reply!)) throw new Error("geen info");
  start = Object.fromEntries(reply.info.settings.map((s) => [s.key, s.default]));
}, 60_000);

beforeEach(() => {
  replies = [];
  damage = undefined;
});

function ask(name: string, change: Values = {}): Reply {
  replies = [];
  scope.onmessage!({ data: { text: { name, message: "" }, values: { ...start, ...change } } });
  expect(replies).toHaveLength(1);
  return replies[0]!;
}

const built = (reply: Reply): Built => {
  if (!("built" in reply)) throw new Error(JSON.stringify(reply));
  return reply.built;
};

test("een goed doosje komt door de keuring en mag gedownload worden", { timeout: 60_000 }, () => {
  expect(built(ask("Emma")).model.parts).toHaveLength(2);
});

test("een doosje met een gat wordt geweigerd, met uitleg", { timeout: 60_000 }, () => {
  const log = vi.spyOn(console, "error").mockImplementation(() => {});
  damage = ({ parts: [box, ...rest] }) => ({ parts: [{ ...box!, indices: box!.indices.slice(3) }, ...rest] });
  expect(ask("Emma")).toEqual({ error: expect.stringContaining("found a fault in the shape, so you can't download it") });
  expect(log).toHaveBeenCalled();
  log.mockRestore();
});

test("een deksel die onderweg vastloopt wordt geweigerd, met uitleg", { timeout: 60_000 }, () => {
  const log = vi.spyOn(console, "error").mockImplementation(() => {});
  // De deksel zit een halve millimeter te hoog aan de as, dus de pen loopt niet meer door het midden van de groef.
  damage = ({ parts: [box, cover] }) => ({ parts: [box!, { ...cover!, positions: cover!.positions.map((v, i) => (i % 3 === 2 ? v + 0.5 : v)) }] });
  expect(ask("Emma")).toEqual({ error: expect.stringContaining("the lid would get stuck") });
  log.mockRestore();
});

test("hetzelfde doolhofnummer geeft precies hetzelfde doosje terug, een ander nummer niet", { timeout: 60_000 }, () => {
  const first = built(ask("Emma", { seed: 4321, difficulty: 3 }));
  const other = built(ask("Emma", { seed: 4322, difficulty: 3 }));
  const again = built(ask("Emma", { seed: 4321, difficulty: 3 }));
  expect(again).toEqual(first);
  expect(other.assembly.path).not.toEqual(first.assembly.path);
});
