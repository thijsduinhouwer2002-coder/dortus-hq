import type { Failure, Made, View } from "../flavor/result";
import { makeFiles, makeTest, makeView } from "./make";
import type { Options } from "../kern/types";

export type Job = { id: number; options: Options; want: "view" | "files" | "test" };
export type Answer = { id: number } & ({ view: View } | { made: Made } | { failure: Failure });

onmessage = ({ data: { id, options, want } }: MessageEvent<Job>) => {
  const result = want === "view" ? makeView(options) : want === "test" ? makeTest() : makeFiles(options);
  const answer: Answer = { id, ...result };
  const buffers = "view" in result
    ? buffersOf(result.view)
    : "made" in result ? [...result.made.files.map(({ bytes }) => bytes.buffer), ...(result.made.view ? buffersOf(result.made.view) : [])] : [];
  postMessage(answer, { transfer: buffers as ArrayBuffer[] });
};

function buffersOf({ parts }: View): ArrayBufferLike[] {
  return parts.flatMap(({ positions, indices }) => [positions.buffer, indices.buffer]);
}
