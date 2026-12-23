import { modelToStl } from "../export/stl";
import type { Model, Setting, Values } from "../model";
import type { GiftText } from "../shape";
import { fileName } from "./file-name";
import { Maker, type Info } from "./maker";
import { isUnlocked, unlock } from "./unlock";
import { Viewer, type View } from "./viewer";

/** Kleuren van het voorbeeld: het deksel en het doosje, met een achtergrond die erbij past. */
const WRAPS = [
  { name: "Raspberry", moving: "#c8274f", still: "#f6dfc4", stage: "#f7d5d6" },
  { name: "Pine", moving: "#1f6b4f", still: "#f0d9a8", stage: "#cfe5d6" },
  { name: "Midnight", moving: "#27407f", still: "#f3c14b", stage: "#cfdaf0" },
  { name: "Tangerine", moving: "#ef7a2f", still: "#fff1dc", stage: "#fde0bf" },
  { name: "Lilac", moving: "#8a6fd1", still: "#fbe37a", stage: "#e3daf6" },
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
  const downloadButton = element("button", { type: "button", className: "download", disabled: true }, "Download STL");
  const form = element("section", { className: "panel", ariaLabel: "Your box" });
  downloadButton.addEventListener("click", () => (isUnlocked() ? download() : askCode()));
  const codeInput = element("input", { type: "text", autocomplete: "off", spellcheck: false, ariaLabel: "Download code" });
  const codeHint = element("p", { className: "message", role: "alert" });
  const codeForm = element(
    "form",
    { className: "code", hidden: true },
    element("p", {}, "Enter your code to download the file."),
    element("div", {}, codeInput, element("button", { type: "submit" }, "Unlock")),
    codeHint,
  );
  codeForm.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!unlock(codeInput.value)) {
      codeHint.textContent = "This code is not right. Check it and try again.";
      return;
    }
    codeForm.hidden = true;
    downloadButton.hidden = false;
    if (!downloadButton.disabled) download();
  });
  form.append(
    element(
      "header",
      {},
      element("p", { className: "brand" }, "Maze Gift"),
      element("h1", {}, "A gift box with a maze for a lock"),
      element("p", { className: "lead" }, "The lid only comes off when they find the way through."),
    ),
    message,
    element("div", { className: "downloads" }, downloadButton, codeForm),
  );
  host.append(stage, form);
  host.style.setProperty("--stage", wrap.stage);

  const waiting = element("p", { className: "waiting" }, "Making your box");
  stage.append(waiting);

  let maker: Maker;
  let info: Info;
  try {
    maker = new Maker();
    info = await maker.ready;
  } catch (error) {
    console.error(error);
    waiting.remove();
    message.textContent = "This page could not start. Reload it or try another browser.";
    return;
  }
  const values: Values = Object.fromEntries(info.settings.map((s) => [s.key, s.default]));

  message.before(
    textField("Name on the box", "name", "Emma"),
    textField("Message on top (optional)", "message", "Happy birthday"),
  );
  message.after(levelPicker(), wrapPicker(), sizeSettings(), howTo());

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

  function levelPicker(): HTMLElement {
    const field = choices("Maze", "level", LEVELS, values.difficulty! - 1, (index) => {
      values.difficulty = index + 1;
      schedule();
    });
    const seed = info.settings.find((s) => s.key === "seed")!;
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
    const shown = info.settings.filter((s) => s.key !== "seed" && s.key !== "difficulty");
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
      element("li", {}, "To close it, hold the name above the opening in the rim and follow the blue line down. Drag the bar under the preview from right to left to see every turn."),
    );
  }

  /** De download hoort altijd bij wat er is ingevuld, dus die wacht tot het nieuwe doosje klaar is. */
  function schedule(delay = 0): void {
    current = false;
    downloadButton.disabled = true;
    clearTimeout(timer);
    timer = window.setTimeout(request, delay);
  }

  function request(): void {
    timer = 0;
    current = true;
    maker.request({ text: { name: text.name.trim(), message: text.message.trim() }, values: { ...values } });
  }

  function settle(usable: boolean): void {
    if (current) downloadButton.disabled = !usable;
  }

  function paint(): void {
    host.style.setProperty("--stage", wrap.stage);
    for (const part of model.parts) {
      part.color = moving.includes(part.name) ? wrap.moving : wrap.still;
      viewer?.setColor(part.name, part.color);
    }
  }

  function askCode(): void {
    downloadButton.hidden = true;
    codeForm.hidden = false;
    codeInput.focus();
  }

  function download(): void {
    try {
      const url = URL.createObjectURL(modelToStl(model));
      element("a", { href: url, download: `${fileName(text.name)}.stl` }).click();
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
