/** Bestandsnaam zonder accenten en vreemde tekens, zodat elke computer hem aankan. */
export function fileName(name: string): string {
  const safe = name.normalize("NFKD").replace(/\p{M}/gu, "").replace(/[^a-z0-9]+/gi, "-").replace(/^-|-$/g, "").toLowerCase();
  return safe ? `maze-gift-${safe}` : "maze-gift";
}
