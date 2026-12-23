/** De zwiep als tijdlijn: hoe schuin het handvat staat en hoe ver alles is uitgeschoven. */
export type Moment = { lean: number; extended: number };

export const FLICK_MS = 1150;
export const CLOSE_MS = 480;

const clamp = (t: number) => Math.min(1, Math.max(0, t));
const smooth = (t: number) => t * t * (3 - 2 * t);
const part = (ms: number, from: number, to: number) => clamp((ms - from) / (to - from));

/** Eerst achteruit, dan een snelle zwiep. Onderweg schiet alles eruit. `rest` is de stand waarin hij eindigt. */
export function flickAt(ms: number, rest: number): Moment {
  const back = -0.55 * smooth(part(ms, 0, 320));
  const swing = part(ms, 320, 480);
  const settle = part(ms, 480, FLICK_MS);
  const over = 0.2 * Math.exp(-5 * settle) * Math.cos(settle * 13) * (1 - settle);
  const lean = ms < 320 ? back : ms < 480 ? -0.55 + (rest + 0.2 + 0.55) * smooth(swing) : rest + over;
  const out = part(ms, 380, 640);
  return { lean, extended: 1 - (1 - out) ** 3 };
}

export function closeAt(ms: number, from: Moment): Moment {
  const t = smooth(clamp(ms / CLOSE_MS));
  return { lean: from.lean * (1 - t), extended: from.extended * (1 - t) };
}
