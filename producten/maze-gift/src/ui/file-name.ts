import type { Values } from "../model";

export const LEVELS = ["Easy", "Medium", "Hard"];

/** Alles wat je nodig hebt om hetzelfde doosje terug te krijgen, zoals maze-gift-emma-4321-hard-36x85-gap04. */
export function boxFileName(name: string, { seed, difficulty, size, height, gap }: Values): string {
  const space = String(Number(gap!.toFixed(2))).replace(".", "");
  return `${fileName(name)}-${seed}-${LEVELS[difficulty! - 1]!.toLowerCase()}-${size}x${height}-gap${space}`;
}

/** Bestandsnaam zonder accenten en vreemde tekens, zodat elke computer hem aankan. */
export function fileName(name: string): string {
  const safe = name.normalize("NFKD").replace(/\p{M}/gu, "").replace(/[^a-z0-9]+/gi, "-").replace(/^-|-$/g, "").toLowerCase();
  return safe ? `maze-gift-${safe}` : "maze-gift";
}
