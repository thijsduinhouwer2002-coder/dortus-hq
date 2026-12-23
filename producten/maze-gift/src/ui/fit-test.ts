import { FIT_GAPS } from "../fit/gaps";
import { startFitTest } from "../jobs/start";
import { element, saveFile } from "./element";
import "./extras.css";

/** Blok om het passtuk op te halen en daarna de beste speling te kiezen. */
export function fitTestPanel(options: { gap: number; onPick(gap: number): void }): HTMLElement {
  const problem = element("p", { className: "message", role: "alert" });
  const button = element("button", { type: "button", className: "second" }, "Download the fit test");
  button.addEventListener("click", async () => {
    button.disabled = true;
    problem.textContent = "";
    try {
      saveFile(await startFitTest().done, "maze-gift-fit-test.stl");
    } catch (error) {
      console.error(error);
      problem.textContent = "The file could not be made. Please try again.";
    } finally {
      button.disabled = false;
    }
  });

  const picks = element("div", { className: "choices" });
  for (const gap of FIT_GAPS) {
    const input = element("input", { type: "radio", name: "fit", checked: Math.abs(gap - options.gap) < 1e-6 });
    input.addEventListener("change", () => options.onPick(gap));
    picks.append(element("label", {}, input, element("span", {}, gap.toFixed(1))));
  }

  return element(
    "details",
    { className: "extra" },
    element("summary", {}, "Find the right gap for your printer"),
    element("p", {}, "Every printer is a little different. Print this small test before you print a whole box."),
    button,
    problem,
    element(
      "ol",
      { className: "steps" },
      element("li", {}, "Print it with the plastic and settings you will use for the box."),
      element("li", {}, "Hold the point on the ring above the opening in a post, push it down and turn it all the way round."),
      element("li", {}, "Start at 0.5 and work down. Pick the lowest number that still turns smoothly."),
    ),
    element("fieldset", { className: "field" }, element("legend", {}, "Which number turned best?"), picks),
  );
}
