import { modelToStl } from "../export/stl";
import type { Model, Setting, Values } from "../model";
import type { GiftText } from "../shape";
import { CONTENTS, whatFits } from "../shape/contents";
import { boxFileName, LEVELS } from "./file-name";
import { Maker, type Info } from "./maker";
import { randomSeed, readSeed } from "./seed";
import { Viewer, type View } from "./viewer";

/** Kleuren van het voorbeeld: het deksel en het doosje, met een achtergrond die erbij past. */
const WRAPS = [
  { name: "Raspberry", moving: "#c8274f", still: "#f6dfc4", stage: "#f7d5d6" },
  { name: "Pine", moving: "#1f6b4f", still: "#f0d9a8", stage: "#cfe5d6" },
  { name: "Midnight", moving: "#27407f", still: "#f3c14b", stage: "#cfdaf0" },
  { name: "Tangerine", moving: "#ef7a2f", still: "#fff1dc", stage: "#fde0bf" },
  { name: "Lilac", moving: "#8a6fd1", still: "#fbe37a", stage: "#e3daf6" },
];

const NUMBER_HINT = "Keep this number. Enter it here with the same level, size and space, and the preview shows the way out.";
const GAP_HINT = "Lid too tight? Choose more space and print both parts again. The maze changes with it.";
const PROMISE = "We check every file by computer: closed walls, and room for the pin all the way. How easily the lid turns depends on your printer, so print it a few days early and try it before you wrap it.";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

export async function startApp(host: HTMLElement): Promise<void> {
  const text: GiftText = { name: "Emma", message: "" };
  let wrap = WRAPS[0]!;
  let model: Model = { parts: [] };
  let moving: string[] = [];
  let timer = 0;
  let current = false;
  let touched = false;
  let isOpening = false;

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const downloadButton = element("button", { type: "button", className: "download", disabled: true });
  const status = element("p", { className: "status", role: "status" });
  const form = element("form", { className: "panel" });
  form.addEventListener("submit", (event) => event.preventDefault());
  downloadButton.addEventListener("click", download);
  form.append(
    element(
      "header",
      {},
      element("p", { className: "brand" }, "Maze Gift"),
      element("h1", {}, "A gift box with a maze for a lock"),
      element("p", { className: "lead" }, "Type a name, download one file and print it. The maze is hidden under the lid, so they have to feel their way out."),
    ),
    message,
    element("div", { className: "downloads" }, downloadButton, status, element("p", { className: "promise" }, PROMISE)),
  );
  host.append(stage, form);
  host.style.setProperty("--stage", wrap.stage);

  const waiting = element("p", { className: "waiting" }, "Making your box");
  stage.append(waiting);
  showState("busy");

  let maker: Maker;
  let info: Info;
  try {
    maker = new Maker();
    info = await maker.ready;
  } catch (error) {
    console.error(error);
    waiting.remove();
    message.textContent = "This page could not start. Reload it or try another browser.";
    showState("blocked");
    return;
  }
  const values: Values = { ...Object.fromEntries(info.settings.map((s) => [s.key, s.default])), ...CONTENTS[0]!.values };
  // Iedereen een eigen doolhof, anders kent iemand die er al een kreeg de weg.
  values.seed = randomSeed(info.settings.find((s) => s.key === "seed")!);
  const sliders = new Map<string, () => void>();
  const fits = element("p", { className: "fits" });
  const contents = contentsPicker();

  message.before(
    textField("Name on the box", "name", "Emma"),
    textField("Message on top (optional)", "message", "Happy birthday"),
  );
  message.after(contents, levelPicker(), wrapPicker(), sizeSettings(), howTo(), element("p", { className: "promise in-flow" }, PROMISE));
  showSize();

  const viewer = createViewer(stage);
  const openButton = element("button", { type: "button", className: "open" }, "Open the box");
  const scrub = element("input", { type: "range", min: "0", max: "1000", value: "0", ariaLabel: "How far the box is open" });
  const player = element("div", { className: "player" }, openButton, scrub);
  if (viewer) {
    stage.append(viewPicker(viewer), player);
    openButton.addEventListener("click", () => {
      touched = true;
      play(isOpening ? 0 : 1);
    });
    scrub.addEventListener("input", () => {
      touched = true;
      viewer.seek(scrub.valueAsNumber / 1000);
    });
    viewer.onProgress = (progress, playing) => {
      if (document.activeElement !== scrub || playing) scrub.value = String(Math.round(progress * 1000));
      scrub.ariaValueText = `${Math.round(progress * 100)}% open`;
      if (!playing) isOpening = progress > 0.5;
      openButton.textContent = isOpening ? "Close the box" : "Open the box";
    };
  }

  maker.onBuilt = ({ model: built, assembly, size }) => {
    const first = waiting.isConnected;
    waiting.remove();
    model = built;
    moving = assembly.moving;
    paint();
    viewer?.setModel(model, assembly, size);
    message.textContent = "";
    settle(true);
    if (!first) return;
    viewer?.resetView();
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setTimeout(() => !touched && play(1), 900);
    }
  };
  maker.onError = (reason) => {
    waiting.remove();
    message.textContent = reason;
    settle(false);
  };
  request();

  function play(goal: 0 | 1): void {
    isOpening = goal === 1;
    viewer?.play(goal);
  }

  function viewPicker(target: Viewer): HTMLElement {
    const options: [View, string][] = [["box", "The box"], ["printer", "On the printer"]];
    return choices("View", "view", options.map(([, label]) => label), 0, (index) => {
      const view = options[index]![0];
      touched = true;
      player.hidden = view !== "box";
      target.setView(view);
    });
  }

  function choices(label: string, key: string, labels: string[], chosen: number, pick: (index: number) => void): HTMLElement {
    const row = element("div", { className: "choices" });
    labels.forEach((name, index) => {
      const input = element("input", { type: "radio", name: key, checked: index === chosen });
      input.addEventListener("change", () => pick(index));
      row.append(element("label", {}, input, element("span", {}, name)));
    });
    return element("fieldset", { className: `field ${key}` }, element("legend", {}, label), row);
  }

  function textField(label: string, key: keyof GiftText, placeholder: string): HTMLElement {
    const input = element("input", {
      type: "text", placeholder, value: text[key], autocomplete: "off", spellcheck: false,
    });
    input.addEventListener("input", () => {
      text[key] = input.value;
      schedule(250);
    });
    return element("label", { className: "field" }, element("span", { className: "label" }, label), input);
  }

  /** Kies wat erin gaat, dan staan de maten meteen goed. Zelf aan een maat draaien kan daarna nog. */
  function contentsPicker(): HTMLElement {
    return choices("What goes inside", "contents", [...CONTENTS.map((c) => c.label), "Other"], 0, (index) => {
      const chosen = CONTENTS[index];
      if (!chosen) {
        details().open = true;
        return;
      }
      Object.assign(values, chosen.values);
      showSize();
      schedule();
    });
  }

  function details(): HTMLDetailsElement {
    return form.querySelector("details")!;
  }

  /** Zet de schuiven, de gekozen knop en de zin eronder gelijk met de maten. */
  function showSize(): void {
    for (const show of sliders.values()) show();
    const names = whatFits(values).map((c) => c.label.toLowerCase());
    fits.textContent = names.length > 0
      ? `Room for: ${names.join(", ")}.`
      : "Too small for cash or a gift card.";
    const exact = CONTENTS.findIndex((c) => c.values.size === values.size && c.values.height === values.height);
    const inputs = contents.querySelectorAll("input");
    inputs[exact < 0 ? CONTENTS.length : exact]!.checked = true;
  }

  function levelPicker(): HTMLElement {
    const field = choices("How hard is the maze?", "level", LEVELS, values.difficulty! - 1, (index) => {
      values.difficulty = index + 1;
      schedule();
    });
    const seed = info.settings.find((s) => s.key === "seed")!;
    const number = element("input", { type: "text", inputMode: "numeric", autocomplete: "off", value: String(values.seed) });
    const hint = element("p", { className: "hint", role: "status" }, NUMBER_HINT);
    number.addEventListener("input", () => {
      const typed = readSeed(number.value, seed);
      hint.textContent = typed === undefined ? `Type a whole number from ${seed.min} to ${seed.max}.` : NUMBER_HINT;
      if (typed === undefined) {
        // Zonder geldig nummer hoort er geen bestand bij wat er staat.
        current = false;
        clearTimeout(timer);
        showState("blocked");
        return;
      }
      values.seed = typed;
      schedule(250);
    });
    number.addEventListener("change", () => {
      if (readSeed(number.value, seed) !== undefined) return;
      number.value = String(values.seed);
      hint.textContent = NUMBER_HINT;
      schedule();
    });
    const button = element("button", { type: "button", className: "quiet" }, "New maze");
    button.addEventListener("click", () => {
      values.seed = randomSeed(seed, values.seed);
      number.value = String(values.seed);
      hint.textContent = NUMBER_HINT;
      schedule();
    });
    field.querySelector(".choices")!.after(
      element("div", { className: "number" }, element("label", {}, "Maze number ", number), button),
      hint,
    );
    return field;
  }

  function wrapPicker(): HTMLElement {
    const field = choices("Preview colors (your filament decides the real ones)", "wrap", WRAPS.map((w) => w.name), 0, (index) => {
      wrap = WRAPS[index]!;
      paint();
    });
    field.querySelectorAll("label").forEach((label, index) => {
      label.style.setProperty("--moving", WRAPS[index]!.moving);
      label.style.setProperty("--still", WRAPS[index]!.still);
    });
    return field;
  }

  function sizeSettings(): HTMLElement {
    const shown = info.settings.filter((s) => s.key !== "seed" && s.key !== "difficulty");
    return element("details", {}, element("summary", {}, "Change the size or fit"), ...shown.map(slider), fits);
  }

  function slider(setting: Setting): HTMLElement {
    const label = (value: number) => (setting.unit ? `${value} ${setting.unit}` : String(value));
    const output = element("output", {}, label(values[setting.key]!));
    const input = element("input", {
      type: "range", min: String(setting.min), max: String(setting.max), step: String(setting.step),
      value: String(values[setting.key]),
    });
    input.addEventListener("input", () => {
      values[setting.key] = input.valueAsNumber;
      showSize();
      schedule(60);
    });
    sliders.set(setting.key, () => {
      input.value = String(values[setting.key]);
      output.textContent = label(values[setting.key]!);
    });
    const row = element("label", { className: "slider" }, element("span", {}, setting.label), output, input);
    return setting.key === "gap" ? element("div", {}, row, element("p", { className: "hint" }, GAP_HINT)) : row;
  }

  function howTo(): HTMLElement {
    return element(
      "ol",
      { className: "steps" },
      element("li", {}, "Print both parts the way they lie in the file. The slopes in the maze are drawn to print without supports, and supports in there are hard to get out."),
      element("li", {}, "Put the gift in. Roll cash up from the short side, so the roll stands as tall as the note's short side."),
      element("li", {}, "Close it through the maze: hold the name above the opening in the rim and follow the blue line down. Slide the bar under the preview from right to left to see each turn."),
    );
  }

  /** De download hoort altijd bij wat er is ingevuld, dus die wacht tot het nieuwe doosje klaar is. */
  function schedule(delay = 0): void {
    current = false;
    showState("busy");
    clearTimeout(timer);
    timer = window.setTimeout(request, delay);
  }

  function request(): void {
    timer = 0;
    current = true;
    maker.request({ text: { name: text.name.trim(), message: text.message.trim() }, values: { ...values } });
  }

  function settle(usable: boolean): void {
    if (current) showState(usable ? "ready" : "blocked");
  }

  /** Op de knop staat altijd of het doosje nog gemaakt wordt. Een schermlezer hoort het ook. */
  function showState(state: "busy" | "ready" | "blocked"): void {
    downloadButton.disabled = state !== "ready";
    downloadButton.ariaBusy = String(state === "busy");
    downloadButton.textContent = state === "busy" ? "Making your box..." : "Download STL";
    const spoken = { busy: "Making your box...", ready: "Your box is ready to download.", blocked: "" }[state];
    // Alleen bij een verandering, anders klinkt het bij elke letter opnieuw.
    if (status.textContent !== spoken) status.textContent = spoken;
  }

  function paint(): void {
    host.style.setProperty("--stage", wrap.stage);
    for (const part of model.parts) {
      part.color = moving.includes(part.name) ? wrap.moving : wrap.still;
      viewer?.setColor(part.name, part.color);
    }
  }

  function download(): void {
    try {
      const url = URL.createObjectURL(modelToStl(model));
      element("a", { href: url, download: `${boxFileName(text.name, values)}.stl` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch (error) {
      console.error(error);
      message.textContent = "The file could not be made. Please try again.";
    }
  }
}

function createViewer(stage: HTMLElement): Viewer | undefined {
  try {
    return new Viewer(stage);
  } catch (error) {
    console.error(error);
    stage.append(
      element("p", { className: "fallback" }, "Your browser cannot show the 3D preview. You can still download the file."),
    );
    return undefined;
  }
}
