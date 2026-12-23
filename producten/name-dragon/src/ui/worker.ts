import type { Setting, Values } from "../model";
import { createDragon, type Dragon } from "../shape";

/** Rekent de draak uit naast de pagina, zodat het voorbeeld blijft bewegen. */
export type Request = { name: string; values: Values };
export type Reply = { settings: Setting[] } | { model: Dragon } | { error: string };

const reply = (message: Reply) => postMessage(message);

addEventListener("message", ({ data }: MessageEvent<Request>) => {
  try {
    reply({ model: createDragon(data.name).build(data.values) });
  } catch (error) {
    reply({ error: String(error) });
  }
});

reply({ settings: createDragon("").settings });
