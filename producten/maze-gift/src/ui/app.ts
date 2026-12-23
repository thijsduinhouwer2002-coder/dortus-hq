import { defaultValues, type Exporter, type Model, type Setting, type Values } from "../model";
import type { GiftText, Shape } from "./contract";
import { Viewer, type View } from "./viewer";

/** Kleuren van het voorbeeld: het deksel, het doosje en de letters. */
const WRAPS = [
  { name: "Raspberry", moving: "#c8274f", still: "#f6dfc4", text: "#fff4e6", stage: "#f7d5d6" },
  { name: "Pine", moving: "#1f6b4f", still: "#f0d9a8", text: "#fbe9c0", stage: "#cfe5d6" },
  { name: "Midnight", moving: "#27407f", still: "#f3c14b", text: "#ffd873", stage: "#cfdaf0" },
  { name: "Tangerine", moving: "#ef7a2f", still: "#fff1dc", text: "#fffaf0", stage: "#fde0bf" },
  { name: "Lilac", moving: "#8a6fd1", still: "#fbe37a", text: "#fff3b8", stage: "#e3daf6" },
];

const LEVELS = ["Easy", "Medium", "Hard"];

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

export function fileName(name: string): string {
  const safe = name.normalize("NFKD").replace(/[^a-z0-9]+/gi, "-").replace(/^-|-$/g, "").toLowerCase();
  return safe ? `maze-gift-${safe}` : "maze-gift";
}

export async function startApp(host: HTMLElement, shape: Shape, exporters: Exporter[]): Promise<void> {
  const text: GiftText = { name: "Emma", message: "" };
  let generator = shape.mazeGift(text);
  const values: Values = defaultValues(generator);
  let wrap = WRAPS[0]!;
  let model: Model = { parts: [] };
  let moving: string[] = [];
  let timer = 0;
  let touched = false;

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const downloads = element("div", { className: "downloads" });
  const form = element("form", { className: "panel" });
  form.addEventListener("submit", (event) => event.preventDefault());
  host.append(stage, form);

  const viewer = createViewer(stage);
  const openButton = element("button", { type: "button", className: "open" }, "Open the box");
  const scrub = element("input", { type: "range", min: "0", max: "1000", value: "0", ariaLabel: "How far the box is open" });
  const player = element("div", { className: "player" }, openButton, scrub);
  let isOpening = false;

  if (viewer) {
    stage.append(viewPicker(viewer), player);
    openButton.addEventListener("click", () => {
      touched = true;
      viewer.play(isOpening ? 0 : 1);
    });
    scrub.addEventListener("input", () => {
      touched = true;
      viewer.seek(scrub.valueAsNumber / 1000);
    });
    viewer.onProgress = (progress, playing) => {
      if (document.activeElement !== scrub || playing) scrub.value = String(Math.round(progress * 1000));
      if (!playing) isOpening = progress > 0.5;
      openButton.textContent = isOpening ? "Close the box" : "Open the box";
    };
    const play = viewer.play.bind(viewer);
    viewer.play = (goal) => {
      isOpening = goal === 1;
      play(goal);
    };
  }

  form.append(
    element(
      "header",
      {},
      element("p", { className: "brand" }, "Maze Gift"),
      element("h1", {}, "A gift box with a maze for a lock"),
      element("p", { className: "lead" }, "The lid only comes off when they find the way through."),
    ),
    textField("Name on the box", "name", shape.maxName, "Emma"),
    textField("Message on top (optional)", "message", shape.maxMessage, "Happy birthday"),
    levelPicker(),
    wrapPicker(),
    sizeSettings(),
    message,
    downloads,
    howTo(),
  );

  for (const exporter of exporters) {
    const button = element("button", { type: "button", className: "download" }, exporter.label);
    button.addEventListener("click", () => void download(exporter, button));
    downloads.append(button);
  }

  setUsable(false);
  stage.classList.add("loading");
  try {
    await shape.ready;
  } catch (error) {
    console.error(error);
    message.textContent = "This page could not start. Reload it or try another browser.";
    return;
  } finally {
    stage.classList.remove("loading");
  }
  rebuild();
  viewer?.resetView();
  if (viewer && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    setTimeout(() => !touched && viewer.play(1), 900);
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

  function textField(label: string, key: keyof GiftText, maxLength: number, placeholder: string): HTMLElement {
    const input = element("input", {
      type: "text", maxLength, placeholder, value: text[key], autocomplete: "off", spellcheck: false,
    });
    input.addEventListener("input", () => {
      text[key] = input.value;
      schedule(250);
    });
    return element("label", { className: "field" }, element("span", { className: "label" }, label), input);
  }

  function levelPicker(): HTMLElement {
    const field = choices("Maze", "level", LEVELS, values.difficulty! - 1, (index) => {
      values.difficulty = index + 1;
      schedule();
    });
    const seed = generator.settings.find((s) => s.key === "seed")!;
    const button = element("button", { type: "button", className: "quiet" }, "New maze");
    button.addEventListener("click", () => {
      const old = values.seed;
      while (values.seed === old) values.seed = seed.min + Math.floor(Math.random() * (seed.max - seed.min + 1));
      schedule();
    });
    field.querySelector(".choices")!.after(button);
    return field;
  }

  function wrapPicker(): HTMLElement {
    const field = choices("Colors in the preview", "wrap", WRAPS.map((w) => w.name), 0, (index) => {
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
    const shown = generator.settings.filter((s) => s.key !== "seed" && s.key !== "difficulty");
    return element("details", {}, element("summary", {}, "Size and fit"), ...shown.map(slider));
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
      output.textContent = label(input.valueAsNumber);
      schedule(60);
    });
    return element("label", { className: "slider" }, element("span", {}, setting.label), output, input);
  }

  function howTo(): HTMLElement {
    return element(
      "ol",
      { className: "steps" },
      element("li", {}, "Print the parts as they lie in the file."),
      element("li", {}, "Put your gift inside."),
      element("li", {}, "Close the lid by going through the maze backwards. Drag the bar under the preview to see the way."),
    );
  }

  function schedule(delay = 0): void {
    clearTimeout(timer);
    timer = window.setTimeout(rebuild, delay);
  }

  function rebuild(): void {
    clearTimeout(timer);
    timer = 0;
    try {
      const clean = { name: text.name.trim(), message: text.message.trim() };
      generator = shape.mazeGift(clean);
      const built = generator.build({ ...values });
      const assembly = shape.assembly(clean, { ...values });
      model = built;
      moving = assembly.moving;
      viewer?.setModel(model, assembly);
      paint();
      message.textContent = "";
      setUsable(true);
    } catch (error) {
      console.error(error);
      message.textContent = error instanceof Error ? error.message : "This does not work. Try another name or size.";
      setUsable(false);
    }
  }

  function setUsable(usable: boolean): void {
    for (const button of downloads.querySelectorAll("button")) button.disabled = !usable;
  }

  function paint(): void {
    host.style.setProperty("--stage", wrap.stage);
    for (const part of model.parts) {
      part.color = /name|message|text|letter/i.test(part.name)
        ? wrap.text
        : moving.includes(part.name) ? wrap.moving : wrap.still;
      viewer?.setColor(part.name, part.color);
    }
  }

  async function download(exporter: Exporter, button: HTMLButtonElement): Promise<void> {
    if (timer) rebuild();
    if (button.disabled) return;
    button.disabled = true;
    try {
      const url = URL.createObjectURL(await exporter.export(model));
      element("a", { href: url, download: `${fileName(text.name)}.${exporter.extension}` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
      message.textContent = "";
    } catch (error) {
      console.error(error);
      message.textContent = "The file could not be made. Please try again.";
    } finally {
      button.disabled = false;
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
