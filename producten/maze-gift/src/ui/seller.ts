import { numberMazes } from "../batch/make";
import { maxNames, readNames } from "../batch/names";
import { startBatch, type Running } from "../jobs/start";
import type { Values } from "../model";
import type { GiftText } from "../shape";
import { element, saveFile } from "./element";
import "./extras.css";

export type SellerOptions = {
  /** Wat er nu op het scherm is ingevuld. Alles daarvan geldt voor elke naam, behalve de naam zelf. */
  current(): { text: GiftText; values: Values };
  /** Laagste en hoogste nummer van een doolhof. */
  mazes: { min: number; max: number };
  /** Mag er gedownload worden? Zo niet, dan zorgt deze functie zelf voor de uitleg. */
  allowed(): boolean;
};

/** Blok voor verkopers: een lijst met namen plakken en één zip terugkrijgen. */
export function sellerPanel(options: SellerOptions): HTMLElement {
  const list = element("textarea", {
    rows: 5, placeholder: "Emma\nNoah\nZoë", spellcheck: false, autocomplete: "off",
  });
  const count = element("p", { className: "count" });
  const wrong = element("ul", { className: "wrong" });
  const different = element("input", { type: "checkbox", checked: true });
  const button = element("button", { type: "button", className: "second", disabled: true }, "Make the zip");
  const stop = element("button", { type: "button", className: "quiet", hidden: true }, "Stop");
  const bar = element("progress", { hidden: true });
  const status = element("p", { className: "status", role: "status" });
  let running: Running<unknown> | undefined;

  const good = () => readNames(list.value).filter((line) => line.problem === "").map((line) => line.name);

  function check(): void {
    const lines = readNames(list.value);
    const bad = lines.filter((line) => line.problem !== "");
    const fine = lines.length - bad.length;
    count.textContent = lines.length === 0 ? `Up to ${maxNames} names.`
      : fine > maxNames ? `${fine} names. Please keep it to ${maxNames} at a time.`
      : bad.length === 0 ? `${boxes(fine)}, one file each.`
      : `${boxes(fine)}. These will be left out:`;
    wrong.replaceChildren(...bad.map((line) => element("li", {}, `${line.name}: ${line.problem}`)));
    button.disabled = running !== undefined || fine === 0 || fine > maxNames;
  }

  function show(busy: boolean): void {
    bar.hidden = stop.hidden = !busy;
    list.disabled = different.disabled = busy;
    check();
  }

  list.addEventListener("input", () => {
    status.textContent = "";
    check();
  });
  stop.addEventListener("click", () => {
    running?.cancel();
    running = undefined;
    status.textContent = "Stopped.";
    show(false);
  });
  button.addEventListener("click", async () => {
    if (!options.allowed()) return;
    const { text, values } = options.current();
    const names = good();
    const items = numberMazes(names, values.seed ?? options.mazes.min, different.checked, options.mazes);
    bar.max = names.length;
    bar.value = 0;
    status.textContent = `Making ${boxes(names.length)}. Keep this page open.`;
    const job = startBatch({ items, text: { ...text }, values: { ...values } }, (done) => {
      if (running !== job) return;
      bar.value = done;
      status.textContent = `${done} of ${names.length} ready. Keep this page open.`;
    });
    running = job;
    show(true);
    try {
      const { zip, made, skipped } = await job.done;
      if (running !== job) return;
      if (made > 0) saveFile(zip, "maze-gift-names.zip");
      status.textContent = [
        made > 0 ? `Done: ${boxes(made)} in the zip, with a list of names and maze numbers.` : "No boxes were made.",
        ...skipped.map(({ name, reason }) => `${name}: ${reason}`),
      ].join("\n");
    } catch (error) {
      if (running !== job) return;
      console.error(error);
      status.textContent = "The zip could not be made. Try again with fewer names.";
    } finally {
      if (running === job) {
        running = undefined;
        show(false);
      }
    }
  });
  check();

  return element(
    "details",
    { className: "extra" },
    element("summary", {}, "Make many names at once"),
    element("p", {}, "Paste a list with one name per line. Every box gets the size, maze level and message you chose above."),
    element("label", { className: "field" }, element("span", { className: "label" }, "Names"), list),
    count,
    wrong,
    element("label", { className: "check" }, different, element("span", {}, "Give every box its own maze")),
    button,
    bar,
    status,
    stop,
  );
}

function boxes(count: number): string {
  return count === 1 ? "1 box" : `${count} boxes`;
}
