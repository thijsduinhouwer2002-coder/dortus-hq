import type { DragonModel } from "../dragon";
import { modelToStl } from "../export/stl";
import { defaultValues, type Model, type Setting } from "../model";
import { cleanName, dragon, MAX_NAME_LENGTH } from "./stub";
import { Viewer } from "./viewer";

type Palette = { name: string; body: string; letters: string };

/** Alleen voor het voorbeeld: een STL heeft geen kleur. */
const PALETTES: Palette[] = [
  { name: "Jade and gold", body: "#2f8f6b", letters: "#f6cf57" },
  { name: "Red and cream", body: "#c23b2e", letters: "#fff0d2" },
  { name: "Blue and silver", body: "#2c5f9e", letters: "#e6edf2" },
  { name: "Purple and lime", body: "#7a4fa3", letters: "#d3ee6a" },
  { name: "Black and orange", body: "#33383a", letters: "#ff9a3d" },
];

const START_NAME = "EMMA";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

/** Breedte, diepte en hoogte van het hele model in millimeter. */
export function modelSize(model: Model): [number, number, number] {
  const low = [Infinity, Infinity, Infinity];
  const high = [-Infinity, -Infinity, -Infinity];
  for (const { positions } of model.parts) {
    for (let i = 0; i < positions.length; i++) {
      const axis = i % 3;
      low[axis] = Math.min(low[axis]!, positions[i]!);
      high[axis] = Math.max(high[axis]!, positions[i]!);
    }
  }
  return [high[0]! - low[0]!, high[1]! - low[1]!, high[2]! - low[2]!];
}

export function fileName(name: string): string {
  const slug = name.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "-").replace(/^-|-$/g, "");
  return `name-dragon-${slug || "blank"}.stl`;
}

export function startApp(host: HTMLElement): void {
  let name = START_NAME;
  let palette = PALETTES[0]!;
  let model: DragonModel = { parts: [], links: [] };
  let timer = 0;
  const values = defaultValues(dragon);

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const input = element("input", {
    id: "name",
    type: "text",
    value: name,
    autocomplete: "off",
    spellcheck: false,
    enterKeyHint: "done",
  });
  input.setAttribute("autocapitalize", "characters");
  const hint = element("p", { className: "hint", id: "name-hint", role: "status" });
  input.setAttribute("aria-describedby", hint.id);
  const swatches = element("div", { className: "swatches" });
  const size = element("p", { className: "size" });
  const message = element("p", { className: "message", role: "alert" });
  const download = element("button", { type: "button", className: "download" }, "Download STL");

  host.append(
    stage,
    element(
      "aside",
      { className: "panel" },
      element("header", {}, element("h1", {}, "Name Dragon"), element("p", {}, "Type a name. Print a dragon that moves.")),
      element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Name"), input, hint),
      ...dragon.settings.map(slider),
      element("fieldset", {}, element("legend", {}, "Preview color"), swatches),
      element("div", { className: "finish" }, size, message, download),
    ),
  );

  for (const option of PALETTES) {
    const radio = element("input", { type: "radio", name: "palette", checked: option === palette, ariaLabel: option.name });
    radio.addEventListener("change", () => {
      palette = option;
      paint();
    });
    const dot = element("span", { title: option.name });
    dot.style.background = `linear-gradient(135deg, ${option.body} 58%, ${option.letters} 58%)`;
    swatches.append(element("label", {}, radio, dot));
  }

  const viewer = createViewer(stage);
  if (viewer) {
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const move = element("button", { type: "button" });
    const setMoving = (moving: boolean) => {
      viewer.setMoving(moving);
      move.textContent = moving ? "Show as printed" : "Make it move";
      move.dataset["moving"] = String(moving);
    };
    move.addEventListener("click", () => setMoving(move.dataset["moving"] !== "true"));
    setMoving(!still);
    const reset = element("button", { type: "button" }, "Reset view");
    reset.addEventListener("click", () => viewer.resetView());
    stage.append(element("div", { className: "tools" }, move, reset));
  }

  input.addEventListener("input", (event) => {
    if ((event as InputEvent).isComposing) return;
    readName();
  });
  input.addEventListener("compositionend", readName);
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") input.blur();
  });
  download.addEventListener("click", save);

  rebuild();

  function readName(): void {
    const typed = input.value;
    const clean = cleanName(typed);
    const caret = input.selectionStart ?? typed.length;
    if (clean !== typed) {
      input.value = clean;
      const place = Math.min(cleanName(typed.slice(0, caret)).length, clean.length);
      input.setSelectionRange(place, place);
    }
    hint.textContent = nameHint(typed, clean);
    if (clean === name) return;
    name = clean;
    schedule();
  }

  function slider(setting: Setting): HTMLElement {
    const text = (value: number) => `${value}${setting.unit === "%" || setting.unit === "°" ? "" : " "}${setting.unit ?? ""}`.trim();
    const output = element("output", {}, text(setting.default));
    const range = element("input", { type: "range" });
    range.min = String(setting.min);
    range.max = String(setting.max);
    range.step = String(setting.step);
    range.value = String(setting.default);
    range.addEventListener("input", () => {
      values[setting.key] = range.valueAsNumber;
      output.textContent = text(range.valueAsNumber);
      schedule();
    });
    return element("label", { className: "slider" }, element("span", {}, setting.label), output, range);
  }

  /** Even wachten tijdens het typen of schuiven, zodat het scherm soepel blijft. */
  function schedule(): void {
    clearTimeout(timer);
    timer = window.setTimeout(rebuild, 120);
  }

  function rebuild(): void {
    clearTimeout(timer);
    timer = 0;
    try {
      model = dragon.buildNamed(name.trim(), { ...values });
      message.textContent = "";
    } catch (error) {
      console.error(error);
      model = { parts: [], links: [] };
      message.textContent = "This name could not be made. Try another one.";
    }
    const usable = model.parts.length > 0;
    download.disabled = !usable;
    size.textContent = usable ? sizeText(modelSize(model)) : "";
    viewer?.setModel(model);
    paint();
  }

  function paint(): void {
    host.style.setProperty("--dragon", palette.body);
    for (const part of new Set(model.parts.map((p) => p.name))) {
      viewer?.setColor(part, part === "Letters" ? palette.letters : palette.body);
    }
  }

  function save(): void {
    if (timer) rebuild();
    if (model.parts.length === 0) return;
    try {
      const url = URL.createObjectURL(modelToStl(model));
      element("a", { href: url, download: fileName(name.trim()) }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
      message.textContent = "";
    } catch (error) {
      console.error(error);
      message.textContent = "The file could not be made. Please try again.";
    }
  }
}

export function nameHint(typed: string, clean: string): string {
  if (typed.trim() === "") return "Type a name to put it on the dragon.";
  if (cleanName(typed.slice(0, 1)) === "" && clean === "") return "Use the letters A to Z.";
  if (clean.length === MAX_NAME_LENGTH && typed.length > MAX_NAME_LENGTH) return `Up to ${MAX_NAME_LENGTH} letters fit.`;
  if (clean.length < typed.trimStart().length) return "Only letters A to Z and spaces work here.";
  return "";
}

/** Maat in millimeter, en of het past op de twee gangbaarste vierkante printbedden. */
export function sizeText([width, depth, height]: [number, number, number]): string {
  const longest = Math.max(width, depth);
  const text = `${Math.round(width)} × ${Math.round(depth)} × ${Math.round(height)} mm`;
  if (longest <= 176) return `${text}. Fits a 180 mm bed.`;
  if (longest <= 250) return `${text}. Fits a 256 mm bed.`;
  return `${text}. Needs a bed larger than 256 mm.`;
}

function createViewer(stage: HTMLElement): Viewer | undefined {
  try {
    return new Viewer(stage);
  } catch (error) {
    console.error(error);
    stage.append(
      element("p", { className: "fallback" }, "Your browser cannot show the 3D preview. Turn on WebGL or try another browser. You can still download the file."),
    );
    return undefined;
  }
}
