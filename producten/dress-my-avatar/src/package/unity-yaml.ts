import { parse } from "yaml";

/** Alles is tekst, ook getallen: de nummers van Unity zijn te groot voor een gewoon getal. */
export type Node = { [key: string]: any };
export type Document = { type: string; id: string; body: Node };

/** Leest een bestand van Unity (prefab, materiaal). `only` slaat de soorten over die we niet nodig hebben. */
export function readDocuments(source: string, only: string[]): Document[] {
  const found: Document[] = [];
  for (const block of source.split(/^--- /m).slice(1)) {
    const head = /^!u!(\d+) &(-?\d+)[^\n]*\n/.exec(block);
    if (!head || !only.includes(head[1]!)) continue;
    const body = Object.values(readTree(block.slice(head[0].length)))[0];
    if (body && typeof body === "object") found.push({ type: head[1]!, id: head[2]!, body });
  }
  return found;
}

export function readTree(source: string): Node {
  const tree = parse(source, { schema: "failsafe", uniqueKeys: false, logLevel: "silent" });
  return tree && typeof tree === "object" ? tree : {};
}

/** Een verwijzing, als die ergens naartoe gaat. */
export function reference(value: unknown): { id: string; guid?: string } | undefined {
  const { fileID, guid } = (value ?? {}) as { fileID?: string; guid?: string };
  return fileID && fileID !== "0" ? { id: fileID, guid } : undefined;
}

export const listOf = (value: unknown): any[] => (Array.isArray(value) ? value : []);
