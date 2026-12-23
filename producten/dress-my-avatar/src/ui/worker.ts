import { fit } from "../fit";
import type { Figure, Fitted } from "../model";

export type Ask = { avatar: Figure; garment: Figure };
export type Answer = { fitted: Fitted } | { error: string };

self.onmessage = ({ data }: MessageEvent<Ask>) => {
  let answer: Answer;
  try {
    answer = { fitted: fit(data.avatar, data.garment) };
  } catch (error) {
    console.error(error);
    answer = { error: "This outfit could not be fitted." };
  }
  self.postMessage(answer);
};
