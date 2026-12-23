import { makeGrip } from "../kern/grip";
import type { GripJob, MadeGrip } from "../kern";

export type GripAnswer = { grip: MadeGrip; fine: boolean } | { error: string };

const answer = (message: GripAnswer) => postMessage(message);

// Eerst een snel voorbeeld, daarna meteen het echte bestand met de keuring erbij.
onmessage = ({ data }: MessageEvent<GripJob>) => {
  try {
    for (const fine of [false, true]) answer({ grip: makeGrip(data, fine), fine });
  } catch (error) {
    answer({ error: error instanceof Error ? error.message : String(error) });
  }
};
