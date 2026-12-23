import { fit } from "../fit";
import { hide, type Layer } from "../hide";
import type { Figure, Fitted, Hidden } from "../model";

export type Ask = { avatar: Figure; garment: Figure } | { avatar: Figure; worn: Layer[] };
export type Answer = { done: Fitted | Hidden } | { error: string };

self.onmessage = async ({ data }: MessageEvent<Ask>) => {
  let answer: Answer;
  try {
    answer = { done: "worn" in data ? await hide(data.avatar, data.worn) : fit(data.avatar, data.garment) };
  } catch (error) {
    console.error(error);
    answer = { error: "worn" in data ? "The skin could not be hidden." : "This outfit could not be fitted." };
  }
  self.postMessage(answer);
};
