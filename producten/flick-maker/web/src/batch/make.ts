import { checkModel } from "../check";
import { build, grips, NameTooLong, type Flick, type Options } from "../kern";
import { makeGrip } from "../kern/grip";
import { numberedFileName } from "./names";
import { ZipWriter } from "./zip";

export type Skipped = { name: string; reason: string };
export type BatchResult = { zip: Blob; made: number; skipped: Skipped[] };

/** Bij een losse greep staat de naam op de greep. De kling is dan voor iedereen gelijk en zit er één keer in. */
export const BLADE_FILE = "blade-for-every-handle.stl";

export type BatchOptions = Omit<Options, "text">;
/** Eén bestand maken: dat van een naam, of zonder naam de kling die bij elke greep hoort. */
export type Task = { name?: string; options: BatchOptions };
export type TaskResult = { bytes: Uint8Array<ArrayBuffer> } | { reason: string };

/** Een fout met een uitleg die zo op het scherm mag. */
class Refused extends Error {}

/** Elk bestand krijgt dezelfde controle als bij één naam. Gooit nooit een fout. */
export function runTask({ name, options }: Task): TaskResult {
  try {
    const flick = build({ ...options, text: name ?? "" });
    if (name === undefined) return { bytes: checkedFile(flick) };
    if (flick.skipped.length > 0) throw new Refused(`${flick.skipped.join(" ")} can't go on the handle`);
    return { bytes: flick.grip ? gripFile(flick) : checkedFile(flick) };
  } catch (error) {
    return { reason: explain(error) };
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
  const loose = options.grip !== grips[0]!.id;
  const blade = loose ? await run({ options }) : undefined;
  let done = 0, bladeAdded = false;
  const results = names.map(async (name) => {
    const result = blade && "reason" in blade ? blade : await run({ name, options });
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
    if (blade && "bytes" in blade && !bladeAdded) {
      await writer.add(BLADE_FILE, blade.bytes);
      rows.push([BLADE_FILE, "", "Print one for every handle"]);
      bladeAdded = true;
    }
    const file = numberedFileName(index, names.length, name);
    await writer.add(file, result.bytes);
    rows.push([file, name, "Made"]);
  }
  await writer.add("list.csv", toCsv(rows));
  return { zip: writer.finish(), made: names.length - skipped.length, skipped };
}

function checkedFile(flick: Flick): Uint8Array<ArrayBuffer> {
  const report = checkModel(flick.print, { minClearance: flick.clearance - 0.002 });
  if (!report.ok) throw new Refused("Did not pass our check");
  return flick.file();
}

function gripFile(flick: Flick): Uint8Array<ArrayBuffer> {
  const made = makeGrip(flick.grip!, true);
  if (made.faults.length > 0) throw new Refused("Does not fit this handle. Try another handle");
  return made.file;
}

function explain(error: unknown): string {
  if (error instanceof Refused) return error.message;
  if (error instanceof NameTooLong) return "Too long for this shape and size";
  if (error instanceof Error && error.message.startsWith("De naam")) return "Too long for this handle";
  console.error(error);
  return "Could not be made";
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
