import { expect, test, vi } from "vitest";

vi.mock("./viewer", () => ({ Viewer: class {} }));
vi.mock("./worker?worker&inline", () => ({ default: class {} }));
import { nameNote } from "./app";

test("zegt niets als de naam past", () => {
  expect(nameNote("Emma")).toBe("");
  expect(nameNote("Zoë")).toBe("");
  expect(nameNote("Mary Ann")).toBe("");
  expect(nameNote("Groß-Li’s ♥")).toBe("");
});

test("zegt wat er niet past", () => {
  expect(nameNote("  ")).toBe("Type a name to start.");
  expect(nameNote("🙂")).toBe("Use letters or numbers.");
  expect(nameNote("Tom🙂")).toBe("Left out: 🙂");
  expect(nameNote("Bartholomeusje")).toBe("Only the first 12 letters fit.");
});
