/** Code om de download mee te proberen. Er zit nog geen betaling achter en hij beschermt niets. */
const TEST_CODE = "TEST-2026";
const STORE = "maze-gift-code";

let unlocked = accepts(remembered());

export function accepts(code: string): boolean {
  return code.trim().toUpperCase() === TEST_CODE;
}

/** Mag de download? Bekijken en aanpassen mag altijd. */
export function isUnlocked(): boolean {
  return unlocked;
}

/** Probeert een code. Een goede code blijft in deze browser bewaard. */
export function unlock(code: string): boolean {
  if (!accepts(code)) return false;
  unlocked = true;
  try {
    localStorage.setItem(STORE, code);
  } catch {
    // Geen opslag, bijvoorbeeld in een privévenster. Dan geldt de code tot de pagina dichtgaat.
  }
  return true;
}

function remembered(): string {
  try {
    return localStorage.getItem(STORE) ?? "";
  } catch {
    return "";
  }
}
