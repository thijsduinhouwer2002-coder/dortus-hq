import type { Options } from "../kern";
import { makeBatch, type BatchResult } from "./make";

export type BatchJob = { names: string[]; options: Omit<Options, "text"> };
export type BatchReply = { progress: number } | { result: BatchResult } | { error: string };

const reply = (message: BatchReply) => postMessage(message);

onmessage = async ({ data }: MessageEvent<BatchJob>) => {
  try {
    reply({ result: await makeBatch(data.names, data.options, (progress) => reply({ progress })) });
  } catch (error) {
    reply({ error: error instanceof Error ? error.message : String(error) });
  }
};
