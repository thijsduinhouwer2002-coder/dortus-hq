import type { Failure, Made, View } from "../flavor/result";
import { makeEarly, makeFiles, makeTest, makeView } from "./make";
import type { Options } from "../kern/types";

export type Job = { id: number; options: Options; want: "view" | "files" | "test" };
/** `early`: alleen het eerste stuk, de rest komt nog. */
export type Answer = { id: number } & ({ early: View } | { view: View } | { made: Made } | { failure: Failure });

let last = "";

onmessage = ({ data: { id, options, want } }: MessageEvent<Job>) => {
  if (want === "view") {
    // Alleen als er meer verandert dan de naam of de greep. Anders blijft het oude beeld liever heel.
    const { text: _, grip: __, ...rest } = options;
    const first = JSON.stringify(rest) === last ? undefined : makeEarly(options);
    last = JSON.stringify(rest);
    if (first) postMessage({ id, early: first } satisfies Answer, { transfer: buffersOf(first) as ArrayBuffer[] });
  }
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
