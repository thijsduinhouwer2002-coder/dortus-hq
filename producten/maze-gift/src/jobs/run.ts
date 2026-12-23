import { makeBatch, type BatchItem, type BatchResult } from "../batch/make";
import { modelToStl } from "../export/stl";
import { fitTest } from "../fit";
import type { Values } from "../model";
import { mazeGift, ready, type GiftText } from "../shape";

/** Werk dat naast het voorbeeld loopt, in een eigen werker. */
export type Job =
  | { kind: "batch"; items: BatchItem[]; text: GiftText; values: Values }
  | { kind: "fit" };

export type JobReply = { progress: number } | { batch: BatchResult } | { fit: Blob } | { jobError: string };

export async function runJob(job: Job, reply: (message: JobReply) => void): Promise<void> {
  try {
    await ready;
    if (job.kind === "fit") {
      reply({ fit: modelToStl(fitTest()) });
      return;
    }
    const build = ({ name, maze }: BatchItem) =>
      mazeGift({ ...job.text, name }).build({ ...job.values, seed: maze });
    reply({ batch: await makeBatch(job.items, build, (progress) => reply({ progress })) });
  } catch (error) {
    reply({ jobError: error instanceof Error ? error.message : String(error) });
  }
}
