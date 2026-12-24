import * as shape from "../shape";
import { inspect } from "../shape/inspect";
import { measure } from "../shape/size";
import type { Built, Info, Reply, Request } from "./maker";

/** Rekent het doosje uit buiten de pagina om, zodat die niet hapert tijdens het typen. */
const scope = self as unknown as {
  onmessage: (event: MessageEvent<Request>) => void;
  postMessage(reply: Reply, transfer?: Transferable[]): void;
};

const reason = (error: unknown) => (error instanceof Error ? error.message : String(error));

scope.onmessage = ({ data: { text, values } }) => {
  try {
    const built: Built = {
      model: shape.mazeGift(text).build(values),
      assembly: shape.assembly(text, values),
      size: measure(values),
    };
    const fault = inspect(built.model, built.assembly, values);
    if (fault) {
      scope.postMessage({ error: fault });
      return;
    }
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
