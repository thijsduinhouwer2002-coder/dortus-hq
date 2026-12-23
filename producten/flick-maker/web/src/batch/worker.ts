import { runTask, type Task, type TaskResult } from "./make";

onmessage = ({ data }: MessageEvent<Task>) => {
  const result: TaskResult = runTask(data);
  postMessage(result, { transfer: "files" in result ? result.files.map(({ bytes }) => bytes.buffer) : [] });
};
