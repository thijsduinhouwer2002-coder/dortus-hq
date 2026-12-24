import { afterEach, beforeEach, expect, test, vi } from "vitest";
import { settings } from "../shape/size";
import { startApp } from "./app";
import type { Built, Request } from "./maker";

/**
 * Draait de hele pagina op een nagemaakt, heel klein document, zonder browser. Dit bewijst wat er staat
 * en wat de knoppen doen, niet hoe het eruitziet.
 */
class FakeNode {
  children: (FakeNode | string)[] = [];
  parent: FakeNode | undefined;
  className = "";
  value = "";
  checked = false;
  style = { setProperty() {} };
  private listeners: [string, (event: unknown) => void][] = [];
  constructor(readonly tag: string) {}

  get isConnected() { return this.parent !== undefined; }
  get valueAsNumber() { return Number(this.value); }
  get textContent(): string { return this.children.map((c) => (typeof c === "string" ? c : c.textContent)).join(""); }
  set textContent(text: string) { this.children = text === "" ? [] : [text]; }

  private put(at: number, nodes: (FakeNode | string)[]) {
    this.children.splice(at, 0, ...nodes);
    for (const node of nodes) if (typeof node !== "string") node.parent = this;
  }
  append(...nodes: (FakeNode | string)[]) { this.put(this.children.length, nodes); }
  before(...nodes: FakeNode[]) { this.parent!.put(this.parent!.children.indexOf(this), nodes); }
  after(...nodes: FakeNode[]) { this.parent!.put(this.parent!.children.indexOf(this) + 1, nodes); }
  remove() {
    this.parent?.children.splice(this.parent.children.indexOf(this), 1);
    this.parent = undefined;
  }

  addEventListener(type: string, run: (event: unknown) => void) { this.listeners.push([type, run]); }
  fire(type: string) { for (const [name, run] of this.listeners) if (name === type) run({ preventDefault() {} }); }
  click() {
    if (this.tag === "a") links.push(this as unknown as { download: string });
    this.fire("click");
  }

  all(): FakeNode[] { return this.children.flatMap((c) => (typeof c === "string" ? [] : [c, ...c.all()])); }
  querySelectorAll(what: string) {
    return this.all().filter((n) => (what.startsWith(".") ? n.className.split(" ").includes(what.slice(1)) : n.tag === what));
  }
  querySelector(what: string) { return this.querySelectorAll(what)[0] ?? null; }
}

const links: { download: string }[] = [];
const maker = vi.hoisted(() => ({ requests: [] as unknown[], current: undefined as unknown }));

vi.mock("./maker", () => ({
  Maker: class {
    ready = Promise.resolve({ settings });
    onBuilt = () => {};
    onError = () => {};
    constructor() { maker.current = this; }
    request(request: unknown) { maker.requests.push(request); }
  },
}));
vi.mock("./viewer", () => ({
  Viewer: class {
    onProgress = () => {};
    setModel() {}
    setColor() {}
    setView() {}
    resetView() {}
    play() {}
    seek() {}
  },
}));
vi.mock("../export/stl", () => ({ modelToStl: () => new Blob(["stl"]) }));

const page = () => maker.current as { onBuilt(built: Built): void; onError(reason: string): void };
const asked = () => maker.requests.at(-1) as Request;
const finish = () => page().onBuilt({ model: { parts: [] }, assembly: { moving: [], closed: {}, path: [] }, size: {} } as unknown as Built);

async function open(): Promise<FakeNode> {
  const host = new FakeNode("main");
  await startApp(host as unknown as HTMLElement);
  return host;
}
const button = (host: FakeNode) => host.querySelector(".download") as FakeNode & { disabled: boolean };
const spoken = (host: FakeNode) => host.querySelector(".status")!.textContent;
const numberField = (host: FakeNode) => host.querySelector(".number")!.querySelector("input")!;

beforeEach(() => {
  vi.useFakeTimers();
  links.length = 0;
  maker.requests.length = 0;
  vi.stubGlobal("document", { createElement: (tag: string) => new FakeNode(tag), activeElement: null });
  vi.stubGlobal("window", globalThis);
  vi.stubGlobal("matchMedia", () => ({ matches: true }));
});
afterEach(() => {
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

test("de knop zegt dat het doosje gemaakt wordt, bij de start en na elke wijziging", async () => {
  const host = await open();
  expect(button(host)).toMatchObject({ disabled: true, textContent: "Making your box..." });
  expect(spoken(host)).toBe("Making your box...");
  finish();
  expect(button(host)).toMatchObject({ disabled: false, textContent: "Download STL" });
  expect(spoken(host)).toBe("Your box is ready to download.");

  const name = host.querySelectorAll("input").find((n) => n.value === "Emma")!;
  name.value = "Noah";
  name.fire("input");
  expect(button(host)).toMatchObject({ disabled: true, textContent: "Making your box..." });
  // Een doosje dat nog van de vorige naam is, geeft de knop niet vrij.
  finish();
  expect(button(host).disabled).toBe(true);
  vi.advanceTimersByTime(300);
  expect(asked().text.name).toBe("Noah");
  finish();
  expect(button(host)).toMatchObject({ disabled: false, textContent: "Download STL" });
});

test("een afgekeurd doosje geeft de reden, en de knop blijft uit zonder te doen alsof hij nog rekent", async () => {
  const host = await open();
  page().onError("Nope.");
  expect(button(host)).toMatchObject({ disabled: true, textContent: "Download STL" });
  expect(host.querySelector(".message")!.textContent).toBe("Nope.");
});

test("elke bezoeker begint met een eigen doolhof, en het nummer op de pagina is het nummer van het doosje", async () => {
  const seeds = new Set<number>();
  for (let i = 0; i < 20; i++) {
    const host = await open();
    seeds.add(asked().values.seed!);
    expect(numberField(host).value).toBe(String(asked().values.seed));
  }
  expect(seeds.size).toBeGreaterThan(15);
});

test("een ingetikt nummer komt terug in het doosje en in de bestandsnaam", async () => {
  const host = await open();
  const field = numberField(host);
  field.value = "4321";
  field.fire("input");
  vi.advanceTimersByTime(300);
  expect(asked().values).toMatchObject({ seed: 4321, size: 36, height: 85 });
  finish();
  button(host).click();
  expect(links.map((link) => link.download)).toEqual(["maze-gift-emma-4321-medium-36x85-gap04.stl"]);

  field.value = "abc";
  field.fire("input");
  expect(button(host)).toMatchObject({ disabled: true, textContent: "Download STL" });
  field.fire("change");
  expect(field.value).toBe("4321");
});

test("de eerlijke zinnen over passen, speling en steun staan op de pagina", async () => {
  const host = await open();
  const said = host.textContent;
  expect(said).toContain("How easily the lid turns depends on your printer, so print it a few days early and try it before you wrap it.");
  expect(said).toContain("Lid too tight? Choose more space and print both parts again. The maze changes with it.");
  expect(said).toContain("drawn to print without supports, and supports in there are hard to get out.");
  expect(said).toContain("Space between box and lid");
});

test("een cadeaukaart zet de maten goed", async () => {
  const host = await open();
  const card = host.querySelector(".contents")!.querySelectorAll("input")[1]!;
  card.fire("change");
  vi.advanceTimersByTime(10);
  expect(asked().values).toMatchObject({ size: 56, height: 90 });
  expect(card.checked).toBe(true);
});
