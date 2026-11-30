// Het doel tijdens de ronde: wie je moet halen en op welke plek je nu staat.
// Puur rekenwerk op de ranglijst van vandaag, zodat het in de toetsen kan draaien.
import type {RijRanglijst} from './api.ts'

export type DoelRij = {naam: string; hoeden: number; jij?: boolean}

export type DoelStand = {
  /** Je plek als de ronde nu stopte (1 = bovenaan). */
  plek: number
  /** De eerste die nog boven je staat; undefined als je bovenaan staat. */
  volgende: DoelRij | undefined
  /** De plek van die volgende. */
  plekVolgende: number
}

/**
 * De rijen om tegen te spelen, hoogste eerst.
 * In de dagbeurt telt je eigen rij niet mee (die maak je nu). Bij oefenen speel je ook tegen je
 * eigen uitslag van vandaag, of anders tegen je beste ooit.
 */
export function doelRijen(
  top: readonly RijRanglijst[],
  naam: string | undefined,
  dagbeurt: boolean,
  besteOoit: number,
): DoelRij[] {
  const rijen: DoelRij[] = []
  for (const r of top) {
    if (naam && r.naam === naam) {
      if (!dagbeurt)
        rijen.push({naam: 'your run today', hoeden: r.hoeden, jij: true})
      continue
    }
    if (r.hoeden > 0) rijen.push({naam: `u/${r.naam}`, hoeden: r.hoeden})
  }
  if (rijen.length === 0 && besteOoit > 0)
    rijen.push({naam: 'your best ever', hoeden: besteOoit, jij: true})
  return rijen.sort((a, b) => b.hoeden - a.hoeden)
}

/** Waar je staat met `hoeden`. Gelijk is nog niet voorbij: je moet er één meer hebben. */
export function doelStand(
  rijen: readonly DoelRij[],
  hoeden: number,
): DoelStand {
  let boven = 0
  for (const r of rijen) if (r.hoeden >= hoeden) boven++
  const volgende = boven > 0 ? rijen[boven - 1] : undefined
  return {plek: boven + 1, volgende, plekVolgende: boven}
}

/** Wie je inhaalde toen je van `voor` naar `na` hoeden ging (hoogste eerst). */
export function ingehaald(
  rijen: readonly DoelRij[],
  voor: number,
  na: number,
): DoelRij[] {
  return rijen.filter(r => r.hoeden >= voor && r.hoeden < na)
}

/** Korte naam voor in beeld. */
export function kortNaam(naam: string, max = 14): string {
  return naam.length > max ? `${naam.slice(0, max - 1)}…` : naam
}
