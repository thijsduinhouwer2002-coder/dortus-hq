import { files, flavor } from "#flavor";
import { Failed, type MadeFile } from "../flavor/result";
import { NameTooLong } from "../kern/core";
import type { Options } from "../kern/types";
import { cannotPrint, numberedFileName } from "./names";
import { ZipWriter } from "./zip";

export type Skipped = { name: string; reason: string };
export type BatchResult = { zip: Blob; made: number; skipped: Skipped[] };

export type BatchOptions = Omit<Options, "text">;
export type Task = { name: string; options: BatchOptions };
export type TaskResult = { files: MadeFile[] } | { reason: string };

/** De bestanden van één naam, met dezelfde keuring als bij één naam op het scherm. Gooit nooit een fout. */
export function runTask({ name, options }: Task): TaskResult {
  const { nameOn } = flavor.about(options.shape, options.grip);
  const wrong = cannotPrint(name, nameOn);
  if (wrong) return { reason: wrong };
  try {
    const made = files({ ...options, text: name });
    // Op het scherm zie je dat de naam ontbreekt, in een zip met twintig bestanden niet.
    if (made.view?.nameless) return { reason: `Too long for this ${nameOn}` };
    return { files: made.files };
  } catch (error) {
    return { reason: explain(error, nameOn) };
  }
}

/**
 * Maakt een zip met een STL per naam en een lijst erbij. Een naam die niet lukt, wordt overgeslagen
 * en staat met de reden in de lijst. `run` mag meer taken tegelijk doen: ze gaan op volgorde de zip in.
 */
export async function makeBatch(
  names: string[],
  options: BatchOptions,
  onProgress: (done: number) => void = () => {},
  run: (task: Task) => TaskResult | Promise<TaskResult> = runTask,
): Promise<BatchResult> {
  const writer = new ZipWriter();
  const rows = [["File", "Name", "Result"]];
  const skipped: Skipped[] = [];
  const shared = new Set<string>();
  let done = 0;
  const results = names.map(async (name) => {
    const result = await run({ name, options });
    onProgress(++done);
    return result;
  });
  // Gaat er iets stuk, dan meldt de lus hieronder dat zodra hij bij die naam is.
  for (const result of results) result.catch(() => {});
  for (const [index, name] of names.entries()) {
    const result = await results[index]!;
    // Zo hoeft een groot bestand niet in het geheugen te blijven tot de hele lijst klaar is.
    delete results[index];
    if ("reason" in result) {
      skipped.push({ name, reason: result.reason });
      rows.push(["", name, result.reason]);
      continue;
    }
    // Wat voor iedereen gelijk is, zit er één keer in en staat vooraan.
    for (const file of result.files.filter((file) => file.shared && !shared.has(file.name))) {
      shared.add(file.name);
      await writer.add(file.name, file.bytes);
      rows.push([file.name, "", `Print one for every ${flavor.about(options.shape, options.grip).nameOn}`]);
    }
    const own = result.files.filter((file) => !file.shared);
    // Anders telt een naam als gemaakt terwijl hij in geen enkel bestand staat.
    if (own.length === 0) throw new Error(`No file of its own for ${name}`);
    for (const { name: part, bytes } of own) {
      const file = numberedFileName(index, names.length, own.length > 1 ? part.replace(/\.stl$/, "") : name);
      await writer.add(file, bytes);
      rows.push([file, name, "Made"]);
    }
  }
  await writer.add("list.csv", toCsv(rows));
  return { zip: writer.finish(), made: names.length - skipped.length, skipped };
}

function explain(error: unknown, nameOn: string): string {
  if (error instanceof NameTooLong) return `Too long for this ${flavor.thing}`;
  if (error instanceof Failed && error.failure === "misfit") return `Does not fit this ${nameOn}. Try another ${nameOn}`;
  console.error(error instanceof Failed ? error.details : error);
  return error instanceof Failed && error.failure === "check" ? "Did not pass our check" : "Could not be made";
}

function toCsv(rows: string[][]): string {
  const cell = (text: string) => {
    // Een rekenblad ziet =, +, - en @ vooraan aan voor een formule. Een aanhalingsteken ervoor voorkomt dat.
    const safe = /^[=+\-@]/.test(text) ? `'${text}` : text;
    return `"${safe.replaceAll('"', '""')}"`;
  };
  // Zonder dit teken vooraan leest Excel accenten verkeerd.
  return "\ufeff" + rows.map((row) => row.map(cell).join(",")).join("\r\n") + "\r\n";
}
