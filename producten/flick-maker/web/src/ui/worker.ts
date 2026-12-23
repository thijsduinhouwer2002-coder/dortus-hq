import { makeFiles, makeTest, makeView, type Failure, type Made, type View } from "./make";
import type { Options } from "../kern";

export type Job = { id: number; options: Options; want: "view" | "files" | "test" };
export type Answer = { id: number } & ({ view: View } | { made: Made } | { failure: Failure });

onmessage = ({ data: { id, options, want } }: MessageEvent<Job>) => {
  const result = want === "view" ? makeView(options) : want === "test" ? makeTest() : makeFiles(options);
  const answer: Answer = { id, ...result };
  const buffers = "view" in result
    ? result.view.parts.flatMap(({ positions, indices }) => [positions.buffer, indices.buffer])
    : "made" in result ? result.made.files.map(({ bytes }) => bytes.buffer) : [];
  postMessage(answer, { transfer: buffers as ArrayBuffer[] });
};
