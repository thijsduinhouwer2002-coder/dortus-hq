import { runTask, type Task, type TaskResult } from "./make";

onmessage = ({ data }: MessageEvent<Task>) => {
  const result: TaskResult = runTask(data);
  postMessage(result, { transfer: "bytes" in result ? [result.bytes.buffer] : [] });
};
