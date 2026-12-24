/** Een willekeurig doolhofnummer, nooit hetzelfde als `old`. */
export function randomSeed({ min, max }: { min: number; max: number }, old?: number): number {
  let seed = old;
  while (seed === old) seed = min + Math.floor(Math.random() * (max - min + 1));
  return seed!;
}

/** Leest een doolhofnummer dat iemand intikt. Niets als het geen heel getal binnen de grenzen is. */
export function readSeed(text: string, { min, max }: { min: number; max: number }): number | undefined {
  if (!/^\d+$/.test(text.trim())) return undefined;
  const seed = Number(text);
  return seed >= min && seed <= max ? seed : undefined;
}
