import { modelToStl } from "../export/stl";
import { ZipWriter } from "../export/zip";
import type { Model } from "../model";
import { numberedFileName } from "./names";

export type BatchItem = {
  name: string;
  /** Het nummer van het doolhof, zodat een verkoper het later precies zo terug kan maken. */
  maze: number;
};

export type Skipped = { name: string; reason: string };
export type BatchResult = { zip: Blob; made: number; skipped: Skipped[] };

/**
 * Maakt een zip met een STL per naam en een lijst erbij. Een naam die niet lukt, wordt overgeslagen
 * en staat met de reden in de lijst. De rest gaat gewoon door.
 */
export async function makeBatch(
  items: BatchItem[],
  build: (item: BatchItem) => Model,
  onProgress: (done: number) => void = () => {},
): Promise<BatchResult> {
  const writer = new ZipWriter();
  const rows = [["File", "Name", "Maze number", "Result"]];
  const skipped: Skipped[] = [];
  for (const [index, item] of items.entries()) {
    const file = `${numberedFileName(index, items.length, item.name)}.stl`;
    try {
      const stl = modelToStl(build(item));
      await writer.add(file, new Uint8Array(await stl.arrayBuffer()));
      rows.push([file, item.name, String(item.maze), "Made"]);
    } catch (error) {
      const reason = error instanceof Error ? error.message : String(error);
      skipped.push({ name: item.name, reason });
      rows.push(["", item.name, String(item.maze), reason]);
    }
    onProgress(index + 1);
  }
  await writer.add("list.csv", toCsv(rows));
  return { zip: writer.finish("application/zip"), made: items.length - skipped.length, skipped };
}

/** Elke naam zijn eigen doolhof, of allemaal hetzelfde. Na nummer `max` gaat het verder bij `min`. */
export function numberMazes(
  names: string[], first: number, different: boolean, { min, max }: { min: number; max: number },
): BatchItem[] {
  return names.map((name, i) => ({ name, maze: different ? min + ((first - min + i) % (max - min + 1)) : first }));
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
