import type { Dragon } from "../dragon";
import { modelToStl } from "../export/stl";
import type { Model, Setting, Values } from "../model";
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

type Shape = typeof import("./stub");

const EMPTY: Dragon = { parts: [], joints: [], accents: {} };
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
  let model = EMPTY;
  let shape: Shape | undefined;
  let timer = 0;
  const values: Values = {};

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
  const sliders = element("div", { className: "sliders" });
  const size = element("p", { className: "size" });
  const message = element("p", { className: "message", role: "alert" });
  const download = element("button", { type: "button", className: "download", disabled: true }, "Download STL");

  host.append(
    stage,
    element(
      "aside",
      { className: "panel" },
      element("header", {}, element("h1", {}, "Name Dragon"), element("p", {}, "Type a name. Print a dragon that moves.")),
      element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Name"), input, hint),
      sliders,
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
    readField();
  });
  input.addEventListener("compositionend", readField);
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") input.blur();
  });
  download.addEventListener("click", save);

  paint();
  const loading = element("p", { className: "loading", role: "status" }, "Waking up the dragon…");
  stage.append(loading);
  // De rekenkern is groot. De pagina staat er al terwijl die laadt.
  import("./stub").then(
    (loaded) => {
      shape = loaded;
      const { settings } = loaded.createDragon(name);
      for (const setting of settings) values[setting.key] = setting.default;
      sliders.replaceChildren(...settings.map(slider));
      readField();
      rebuild();
      loading.remove();
    },
    (error: unknown) => {
      console.error(error);
      loading.remove();
      message.textContent = "The dragon could not load. Refresh the page or try another browser.";
    },
  );

  function readField(): void {
    if (!shape) return;
    const { cleanName } = shape;
    const typed = input.value;
    const clean = cleanName(typed);
    const caret = input.selectionStart ?? typed.length;
    if (clean !== typed) {
      input.value = clean;
      const place = Math.min(cleanName(typed.slice(0, caret)).length, clean.length);
      input.setSelectionRange(place, place);
    }
    hint.textContent = nameHint(typed, shape);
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
    if (!shape) return;
    try {
      model = shape.createDragon(name.trim()).build({ ...values });
      message.textContent = "";
    } catch (error) {
      console.error(error);
      model = EMPTY;
      message.textContent = "This name could not be made. Try another one.";
    }
    const usable = model.parts.length > 0;
    download.disabled = !usable;
    size.textContent = usable ? sizeText(modelSize(model)) : "";
    viewer?.setModel(model, shape.poseDragon);
  }

  function paint(): void {
    viewer?.setColors(palette.body, palette.letters);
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

/** Zegt in gewone woorden wat er met de getypte naam gebeurt. Leeg als alles past. */
export function nameHint(typed: string, shape: Pick<Shape, "cleanName" | "readName" | "MAX_NAME_LENGTH">): string {
  if (typed.trim() === "") return "Type a name to put it on the dragon.";
  const { unsupported, problem } = shape.readName(typed);
  if (unsupported.length > 0) return `This character does not work here: ${unsupported.join(" ")}`;
  if (typed.trim().length > shape.MAX_NAME_LENGTH) return `Up to ${shape.MAX_NAME_LENGTH} characters fit.`;
  return problem ?? "";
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
