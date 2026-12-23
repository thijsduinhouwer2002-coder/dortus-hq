import { runJob, type Job, type JobReply } from "../jobs/run";
import * as shape from "../shape";
import { measure } from "../shape/size";
import type { Built, Info, Reply, Request } from "./maker";

/** Rekent het doosje uit buiten de pagina om, zodat die niet hapert tijdens het typen. */
const scope = self as unknown as {
  onmessage: (event: MessageEvent<Request | { job: Job }>) => void;
  postMessage(reply: Reply | JobReply, transfer?: Transferable[]): void;
};

const reason = (error: unknown) => (error instanceof Error ? error.message : String(error));

scope.onmessage = ({ data }) => {
  if ("job" in data) {
    void runJob(data.job, (reply) => scope.postMessage(reply));
    return;
  }
  const { text, values } = data;
  try {
    const built: Built = {
      model: shape.mazeGift(text).build(values),
      assembly: shape.assembly(text, values),
      size: measure(values),
    };
    scope.postMessage(
      { built },
      built.model.parts.flatMap((part) => [part.positions.buffer, part.indices.buffer] as Transferable[]),
    );
  } catch (error) {
    scope.postMessage({ error: reason(error) });
  }
};

shape.ready.then(
  () => {
    const info: Info = {
      settings: shape.mazeGift({ name: "", message: "" }).settings,
    };
    scope.postMessage({ info });
  },
  (error: unknown) => scope.postMessage({ failed: reason(error) }),
);
