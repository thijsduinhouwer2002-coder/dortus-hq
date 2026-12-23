import {
  defaultValues,
  type Exporter,
  type Generator,
  type Model,
  type Setting,
  type Values,
} from "../model";
import { Viewer } from "./viewer";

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

export function startApp(host: HTMLElement, generators: Generator[], exporters: Exporter[]): void {
  let generator = generators[0]!;
  let values: Values = defaultValues(generator);
  let colors = new Map<string, string>();
  let model: Model = { parts: [] };
  let pending = 0;

  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const settings = element("div", { className: "group" });
  const colorList = element("div", { className: "group colors" });
  const size = element("p", { className: "size" });
  const message = element("p", { className: "message", role: "alert" });
  const downloads = element("div", { className: "downloads" });
  const panel = element("aside", { className: "panel" });
  host.append(stage, panel);

  if (generators.length > 1) {
    const picker = element("select", { ariaLabel: "Model" });
    picker.append(...generators.map((g) => element("option", { value: g.id }, g.name)));
    picker.addEventListener("change", () => choose(generators.find((g) => g.id === picker.value)!));
    panel.append(picker);
  } else {
    panel.append(element("h1", {}, generator.name));
  }
  panel.append(settings, colorList, size, message, downloads);

  const viewer = createViewer(stage);
  const viewButton = element("button", { type: "button", className: "view" }, "Reset view");
  viewButton.addEventListener("click", () => viewer?.resetView());
  if (viewer) stage.append(viewButton);

  for (const exporter of exporters) {
    const button = element("button", { type: "button" }, exporter.label);
    button.addEventListener("click", () => void download(exporter, button));
    downloads.append(button);
  }

  choose(generator);

  function choose(next: Generator): void {
    generator = next;
    values = defaultValues(next);
    colors = new Map();
    settings.replaceChildren(...next.settings.map(slider));
    rebuild();
    viewer?.resetView();
  }

  function slider(setting: Setting): HTMLElement {
    const text = (value: number) => `${value}${setting.unit === "°" ? "°" : setting.unit ? ` ${setting.unit}` : ""}`;
    const output = element("output", {}, text(setting.default));
    const input = element("input", { type: "range" });
    input.min = String(setting.min);
    input.max = String(setting.max);
    input.step = String(setting.step);
    input.value = String(setting.default);
    input.addEventListener("input", () => {
      values[setting.key] = input.valueAsNumber;
      output.textContent = text(input.valueAsNumber);
      scheduleRebuild();
    });
    return element("label", { className: "slider" }, element("span", {}, setting.label), output, input);
  }

  /** Hooguit één keer per beeld opnieuw rekenen, ook als de schuif sneller gaat. */
  function scheduleRebuild(): void {
    pending ||= requestAnimationFrame(rebuild);
  }

  function rebuild(): void {
    cancelAnimationFrame(pending);
    pending = 0;
    try {
      const built = generator.build({ ...values });
      model = {
        parts: built.parts.map((part) => ({ ...part, color: colors.get(part.name) ?? part.color })),
      };
      message.textContent = "";
    } catch (error) {
      console.error(error);
      model = { parts: [] };
      message.textContent = "This combination does not work. Move a slider back.";
    }
    const usable = model.parts.length > 0;
    for (const button of downloads.querySelectorAll("button")) button.disabled = !usable;
    size.textContent = usable
      ? `Size: ${modelSize(model).map((mm) => mm.toFixed(1)).join(" × ")} mm`
      : "";
    viewer?.setModel(model);
    updateColors();
  }

  function updateColors(): void {
    const names = [...new Set(model.parts.map((part) => part.name))];
    const shown = [...colorList.querySelectorAll("input")].map((input) => input.name);
    if (names.length === 0 || names.join("\n") === shown.join("\n")) return;
    colorList.replaceChildren(
      ...names.map((name) => {
        const input = element("input", { type: "color", name });
        input.value = model.parts.find((part) => part.name === name)!.color;
        input.addEventListener("input", () => {
          colors.set(name, input.value);
          for (const part of model.parts) if (part.name === name) part.color = input.value;
          viewer?.setColor(name, input.value);
        });
        return element("label", {}, input, name);
      }),
    );
  }

  async function download(exporter: Exporter, button: HTMLButtonElement): Promise<void> {
    if (pending) rebuild();
    button.disabled = true;
    try {
      const url = URL.createObjectURL(await exporter.export(model));
      element("a", { href: url, download: `${generator.id}.${exporter.extension}` }).click();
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
    stage.append(element("p", { className: "fallback" }, "Your browser cannot show the 3D preview. Turn on WebGL or try another browser."));
    return undefined;
  }
}
