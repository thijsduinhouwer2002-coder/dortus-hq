import { expect, test } from "vitest";
import { files as alone } from "../flavor/swords";
import { build, type Options } from "../kern";
import { makeBatch } from "./make";
import { numberedFileName, readNames } from "./names";
import { zipFiles } from "./zip";

const options: Omit<Options, "text"> = { shape: "blade", size: "medium", fit: "normal", grip: "smooth", hand: "volwassen" };
const TWENTY = [
  "Emma", "Noah", "Zoë", "Liam", "Olivia", "José", "Mila", "Sem", "Anne-Fleur", "O'Neill",
  "Bo", "Maximiliaan", "Lucas", "Emma", "Søren", "Finn", "Björn", "Chloé", "Jan 2", "Wim",
];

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

test("reads names from lines, commas and a spreadsheet", () => {
  expect(names("Emma\nNoah\r\n\r\n  Zoë  \n")).toEqual(["Emma", "Noah", "Zoë"]);
  expect(names("Emma, Noah; Zoë")).toEqual(["Emma", "Noah", "Zoë"]);
  expect(names("Emma\tNoah")).toEqual(["Emma", "Noah"]);
  expect(names("Emma, Noah,\nZoë; Liam")).toEqual(["Emma", "Noah", "Zoë", "Liam"]);
  expect(names("Emma\t2 pcs\n\tNoah\t1")).toEqual(["Emma", "Noah"]);
  expect(names("1. Emma\n2) Noah\n- Mila\n• Sem\n-Bo\n2 Fast")).toEqual(["Emma", "Noah", "Mila", "Sem", "-Bo", "2 Fast"]);
  expect(names("Emma\nemma\nEmma")).toEqual(["Emma", "emma", "Emma"]);
  expect(names("\ufeffEm\u200bma\nAnne–Fleur\n\u00a0Zoe\u0308\u00a0")).toEqual(["Emma", "Anne-Fleur", "Zoë"]);
  expect(names('"Emma"\nMila,,\nO’Neill\n')).toEqual(["Emma", "Mila", "O'Neill"]);
  expect(names(" \n\t\n")).toEqual([]);
});

test("says for each name what is wrong with it", () => {
  expect(readNames("Emma\nLiam 😀\n愛 #\nMaximiliaan de Grote").map((line) => line.problem)).toEqual([
    "", "😀 can't go on the handle", "愛 # can't go on the handle", "Longer than 12 letters",
  ]);
  expect(readNames(TWENTY.join("\n")).filter((line) => line.problem)).toEqual([]);
});

test("file names are never the same and hold nothing odd", () => {
  expect(numberedFileName(0, 3, "Zoë & Jo")).toBe("01-zoë-jo.stl");
  expect(numberedFileName(0, 200, "Emma")).toBe("001-emma.stl");
  expect(numberedFileName(4, 9, "../..\\C:")).toBe("05-c.stl");
  expect(numberedFileName(4, 9, "♥")).toBe("05.stl");
});

test("puts loose files in a zip", async () => {
  const bytes = Uint8Array.from({ length: 5000 }, (_, i) => i % 7);
  const files = await unzip(await zipFiles([{ name: "blade.stl", bytes }, { name: "leeg.stl", bytes: new Uint8Array(0) }]));
  expect([...files.keys()]).toEqual(["blade.stl", "leeg.stl"]);
  expect(same(files.get("blade.stl")!, bytes)).toBe(true);
});

test("twenty names give twenty files, each the same as making that name alone", async () => {
  const steps: number[] = [];
  const { zip, made, skipped } = await makeBatch(TWENTY, options, (done) => steps.push(done));
  expect([made, skipped]).toEqual([20, []]);
  expect(steps).toEqual(TWENTY.map((_, i) => i + 1));
  const files = await unzip(zip);
  expect([...files.keys()]).toEqual([...TWENTY.map((name, i) => numberedFileName(i, 20, name)), "list.csv"]);
  for (const i of [0, 2, 11, 19]) {
    const single = build({ ...options, text: TWENTY[i]! }).file();
    expect(same(files.get(numberedFileName(i, 20, TWENTY[i]!))!, single)).toBe(true);
  }
  expect(same(files.get("01-emma.stl")!, files.get("02-noah.stl")!)).toBe(false);
  expect(same(files.get("01-emma.stl")!, files.get("14-emma.stl")!)).toBe(true);
}, 120_000);

test("a loose grip gives one grip for each name and the blade once", async () => {
  const loose = { ...options, grip: "knight" };
  const { zip, made } = await makeBatch(["Emma", "Noah"], loose);
  expect(made).toBe(2);
  const files = await unzip(zip);
  expect([...files.keys()]).toEqual(["blade.stl", "01-emma.stl", "02-noah.stl", "list.csv"]);
  const [blade, handle] = alone({ ...loose, text: "Noah" }).files;
  expect(same(files.get("blade.stl")!, blade!.bytes)).toBe(true);
  expect(same(files.get("02-noah.stl")!, handle!.bytes)).toBe(true);
}, 120_000);

test("a name that fails does not stop the others and is in the list", async () => {
  const { zip, made, skipped } = await makeBatch(["Liam 😀", "-Bo", "W".repeat(40), "Emma"], options);
  expect(made).toBe(2);
  expect(skipped).toEqual([
    { name: "Liam 😀", reason: "😀 can't go on the handle" },
    { name: "W".repeat(40), reason: "Too long for this blade" },
  ]);
  const files = await unzip(zip);
  expect([...files.keys()]).toEqual(["02-bo.stl", "04-emma.stl", "list.csv"]);
  const list = new TextDecoder("utf-8", { ignoreBOM: true }).decode(files.get("list.csv"));
  expect(list.startsWith("\ufeff")).toBe(true);
  expect(list).toContain(`"02-bo.stl","'-Bo","Made"`);
  expect(list).toContain(`"","Liam 😀","😀 can't go on the handle"`);
}, 60_000);

test("a name that a loose handle can't hold is skipped, never left out in silence", async () => {
  const { made, skipped } = await makeBatch(["Maximiliaan", "Emma"], { ...options, grip: "knight", hand: "kind" });
  expect(made).toBe(1);
  expect(skipped).toEqual([{ name: "Maximiliaan", reason: "Too long for this handle" }]);
}, 120_000);

test("several files of one name all get their own place", async () => {
  const part = (name: string, shared = false) => ({ name, bytes: new Uint8Array(4), shared });
  const { zip } = await makeBatch(["Emma", "Emma"], options, undefined,
    () => ({ files: [part("rose.stl", true), part("vase-emma.stl"), part("letters-emma.stl")] }));
  expect([...(await unzip(zip)).keys()]).toEqual([
    "rose.stl", "01-vase-emma.stl", "01-letters-emma.stl", "02-vase-emma.stl", "02-letters-emma.stl", "list.csv",
  ]);
});

test("a name without a file of its own is an error, not a success", async () => {
  const shared = { files: [{ name: "handle.stl", bytes: new Uint8Array(4), shared: true }] };
  await expect(makeBatch(["Emma", "Noah"], options, undefined, () => shared)).rejects.toThrow("Emma");
});

test("the room measured with the test piece ends up in the files", async () => {
  const measured = { ...options, gap: 0.5 };
  const { zip } = await makeBatch(["Emma"], measured);
  const file = (await unzip(zip)).get("01-emma.stl")!;
  expect(same(file, build({ ...measured, text: "Emma" }).file())).toBe(true);
  expect(same(file, build({ ...options, text: "Emma" }).file())).toBe(false);
}, 60_000);
