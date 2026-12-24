import { modelToStl } from "../export/stl";
import type { Setting, Values } from "../model";
import { createDragon, type Dragon } from "../shape";
import { inspectFile } from "../shape/inspect";

/**
 * Rekent de draak uit naast de pagina, zodat het voorbeeld blijft bewegen. Met `file` komt het printbestand
 * terug, en alleen als precies die bytes door de keuring zijn.
 */
export type Request = { name: string; values: Values; file?: boolean };
export type Reply = { settings: Setting[] } | { model: Dragon } | { file: ArrayBuffer } | { problems: string[] } | { error: string };

const reply = (message: Reply) => postMessage(message);

addEventListener("message", async ({ data }: MessageEvent<Request>) => {
  try {
    const model = createDragon(data.name).build(data.values);
    if (!data.file) return reply({ model });
    const file = await modelToStl(model).arrayBuffer();
    const { ok, problems } = inspectFile(file, model, data.values);
    reply(ok ? { file } : { problems });
  } catch (error) {
    reply({ error: String(error) });
  }
});

reply({ settings: createDragon("").settings });
