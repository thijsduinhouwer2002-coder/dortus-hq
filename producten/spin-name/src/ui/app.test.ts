import { expect, test, vi } from "vitest";

vi.mock("./viewer", () => ({ Viewer: class {} }));
vi.mock("./worker?worker&inline", () => ({ default: class {} }));
import { fittingName, leanNote, nameNote } from "./app";

test("zegt niets als de naam past", () => {
  expect(nameNote("Emma")).toBe("");
  expect(nameNote("Zoë")).toBe("");
  expect(nameNote("Mary Ann")).toBe("");
  expect(nameNote("Groß-Li’s ♥")).toBe("");
});

test("waarschuwt als de letters te ver kunnen zakken", () => {
  expect(leanNote(20.2)).toBe("");
  expect(leanNote(33.1)).toContain("up to 33°");
});

test("zegt wat er niet past", () => {
  expect(nameNote("  ")).toBe("Type a name to start.");
  expect(nameNote("🙂")).toBe("Use letters or numbers.");
  expect(nameNote("Tom🙂")).toBe("Left out: 🙂");
  expect(nameNote("Bartholomeusje")).toBe("Only the first 12 letters fit.");
});

test("op een klein bed passen minder letters, en dat staat erbij", () => {
  expect(fittingName("Bartholomeus", 9)).toBe("BARTHOLOM");
  expect(fittingName("Anna Lee Roos", 9)).toBe("ANNA LEE");
  expect(nameNote("Bartholomeus", 9)).toBe("Only the first 9 letters fit on this bed. A bigger bed fits 12.");
  expect(nameNote("Tom🙂omeusjes", 9)).toBe("Left out: 🙂 Only the first 9 letters fit on this bed. A bigger bed fits 12.");
  expect(nameNote("Emma", 9)).toBe("");
});
