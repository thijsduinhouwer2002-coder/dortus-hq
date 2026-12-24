/** Leest een doolhofnummer dat iemand intikt. Niets als het geen heel getal binnen de grenzen is. */
export function readSeed(text: string, { min, max }: { min: number; max: number }): number | undefined {
  if (!/^\d+$/.test(text.trim())) return undefined;
  const seed = Number(text);
  return seed >= min && seed <= max ? seed : undefined;
}
