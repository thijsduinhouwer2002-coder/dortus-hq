import { beforeAll, expect, test } from "vitest";
import { checkModel } from "../check";
import { modelToStl } from "../export/stl";
import { defaultValues, type Model } from "../model";
import { mazeGift, ready } from "../shape";
import { makeBatch, numberMazes, type BatchItem } from "./make";
import { numberedFileName, readNames } from "./names";

beforeAll(() => ready);

const values = { ...defaultValues(mazeGift({ name: "", message: "" })), height: 40 };
const build = ({ name, maze }: BatchItem): Model => mazeGift({ name, message: "" }).build({ ...values, seed: maze });

/** Leest de zip terug via de inhoudsopgave achterin, zoals een uitpakprogramma dat doet. */
async function unzip(blob: Blob): Promise<Map<string, Uint8Array>> {
  const buffer = await blob.arrayBuffer();
  const view = new DataView(buffer);
  const end = buffer.byteLength - 22;
  expect(view.getUint32(end, true)).toBe(0x06054b50);
  const files = new Map<string, Uint8Array>();
  let at = view.getUint32(end + 16, true);
  for (let i = 0; i < view.getUint16(end + 10, true); i++) {
    expect(view.getUint32(at, true)).toBe(0x02014b50);
    const packed = view.getUint32(at + 20, true), nameLength = view.getUint16(at + 28, true);
    const start = view.getUint32(at + 42, true);
    const name = new TextDecoder().decode(new Uint8Array(buffer, at + 46, nameLength));
    const data = start + 30 + view.getUint16(start + 26, true) + view.getUint16(start + 28, true);
    const stream = new Blob([buffer.slice(data, data + packed)]).stream().pipeThrough(new DecompressionStream("deflate-raw"));
    const content = new Uint8Array(await new Response(stream).arrayBuffer());
    expect(content.length).toBe(view.getUint32(at + 24, true));
    files.set(name, content);
    at += 46 + nameLength;
  }
  return files;
}

const same = (a: Uint8Array, b: Uint8Array) => a.length === b.length && a.every((byte, i) => byte === b[i]);
const names = (text: string) => readNames(text).map((line) => line.name);

test("leest namen onder elkaar, met komma's en uit een rekenblad", () => {
  expect(names("Emma\nNoah\r\n\r\n  Zoë  \n")).toEqual(["Emma", "Noah", "Zoë"]);
  expect(names("Emma, Noah; Zoë")).toEqual(["Emma", "Noah", "Zoë"]);
  expect(names("Emma\tNoah")).toEqual(["Emma", "Noah"]);
  expect(names('"Emma"\n"Jan ""de Man"""\nMila,,\n')).toEqual(["Emma", 'Jan "de Man"', "Mila"]);
  expect(names("Vries, Jan de\nSmit, Els")).toEqual(["Vries, Jan de", "Smit, Els"]);
  expect(names(" \n\t\n")).toEqual([]);
});

test("zegt per naam wat er niet kan", () => {
  const lines = readNames("Emma\nLiam 😀\nJosé-Marie O’Neill\n愛\nabcdefghijklmnopqrstuvwxyz");
  expect(lines.map((line) => line.problem)).toEqual([
    "", "😀 can't be printed", "", "愛 can't be printed", "Longer than 20 characters",
  ]);
});

test("bestandsnamen zijn altijd anders en bevatten niets geks", () => {
  expect(numberedFileName(0, 3, "Zoë & Jo")).toBe("01-zoë-jo");
  expect(numberedFileName(0, 200, "Emma")).toBe("001-emma");
  expect(numberedFileName(4, 9, "../..\\C:")).toBe("05-c");
  expect(numberedFileName(4, 9, "♥")).toBe("05");
});

test("geeft een goed bestand per naam, ook bij dubbele namen", { timeout: 60_000 }, async () => {
  const items = numberMazes(["Emma", "Emma", "Zoë"], 9999, true, { min: 1, max: 9999 });
  expect(items.map((item) => item.maze)).toEqual([9999, 1, 2]);
  const steps: number[] = [];
  const { zip, made, skipped } = await makeBatch(items, build, (done) => steps.push(done));
  expect([made, skipped, steps]).toEqual([3, [], [1, 2, 3]]);
  const files = await unzip(zip);
  expect([...files.keys()]).toEqual(["01-emma.stl", "02-emma.stl", "03-zoë.stl", "list.csv"]);
  for (const [i, item] of items.entries()) {
    const model = build(item);
    expect(checkModel(model).ok).toBe(true);
    const alone = new Uint8Array(await modelToStl(model).arrayBuffer());
    expect(same(files.get(`${numberedFileName(i, 3, item.name)}.stl`)!, alone)).toBe(true);
  }
  // Eigen doolhof per naam: twee keer Emma mag niet hetzelfde bestand zijn.
  expect(same(files.get("01-emma.stl")!, files.get("02-emma.stl")!)).toBe(false);
});

test("een naam die niet lukt houdt de rest niet tegen en staat in de lijst", { timeout: 60_000 }, async () => {
  const wide = "W".repeat(20);
  const small = ({ name, maze }: BatchItem) => mazeGift({ name, message: "" }).build({ ...values, size: 30, seed: maze });
  const { zip, made, skipped } = await makeBatch(numberMazes([wide, "=1+1", "Emma"], 5, false, { min: 1, max: 9999 }), small);
  expect(made).toBe(2);
  expect(skipped).toEqual([{ name: wide, reason: expect.stringContaining("too long") }]);
  const files = await unzip(zip);
  expect([...files.keys()]).toEqual(["02-1-1.stl", "03-emma.stl", "list.csv"]);
  const list = new TextDecoder("utf-8", { ignoreBOM: true }).decode(files.get("list.csv"));
  expect(list.startsWith("\ufeff")).toBe(true);
  expect(list).toContain(`"02-1-1.stl","'=1+1","5","Made"`);
  expect(list).toContain("too long");
});
