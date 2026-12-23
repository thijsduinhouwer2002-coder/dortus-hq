import { checkModel } from "../check";
import { build, NameTooLong, type Flick, type Options } from "../kern";
import { makeGrip } from "../kern/grip";
import { numberedFileName } from "./names";
import { ZipWriter } from "./zip";

export type Skipped = { name: string; reason: string };
export type BatchResult = { zip: Blob; made: number; skipped: Skipped[] };

/** Bij een losse greep staat de naam op de greep. De kling is dan voor iedereen gelijk en zit er één keer in. */
export const BLADE_FILE = "blade-for-every-grip.stl";

/** Een fout met een uitleg die zo op het scherm mag. */
class Refused extends Error {}

/**
 * Maakt een zip met een STL per naam en een lijst erbij. Elk bestand krijgt dezelfde controle als bij
 * één naam. Een naam die niet lukt, wordt overgeslagen en staat met de reden in de lijst.
 */
export async function makeBatch(
  names: string[],
  options: Omit<Options, "text">,
  onProgress: (done: number) => void = () => {},
): Promise<BatchResult> {
  const writer = new ZipWriter();
  const rows = [["File", "Name", "Result"]];
  const skipped: Skipped[] = [];
  let blade = false;
  for (const [index, name] of names.entries()) {
    const file = numberedFileName(index, names.length, name);
    try {
      const flick = build({ ...options, text: name });
      if (flick.skipped.length > 0) throw new Refused(`${flick.skipped.join(" ")} can't go on the handle`);
      // De kling is steeds dezelfde, dus één keer controleren is genoeg.
      const bladeFile = flick.grip && blade ? undefined : checkedFile(flick);
      const named = flick.grip ? gripFile(flick) : bladeFile!;
      if (flick.grip && !blade) {
        await writer.add(BLADE_FILE, bladeFile!);
        rows.push([BLADE_FILE, "", "Print one for every grip"]);
        blade = true;
      }
      await writer.add(file, named);
      rows.push([file, name, "Made"]);
    } catch (error) {
      const reason = explain(error);
      skipped.push({ name, reason });
      rows.push(["", name, reason]);
    }
    onProgress(index + 1);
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
  if (made.faults.length > 0) throw new Refused("The grip did not pass our check");
  return made.file;
}

function explain(error: unknown): string {
  if (error instanceof Refused) return error.message;
  if (error instanceof NameTooLong) return "Too long for this shape and size";
  if (error instanceof Error && error.message.startsWith("De naam")) return "Too long for this grip";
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
