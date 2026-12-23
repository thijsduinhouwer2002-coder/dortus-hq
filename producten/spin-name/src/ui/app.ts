import { stlExporter } from "../export/stl";
import { defaultValues, type Setting, type Values } from "../model";
import { cleanName, createSpinName, design as makeDesign, MAX_LETTERS, ready, type Design } from "./standin";
import { partColors, themes } from "./themes";
import { Viewer } from "./viewer";

const SPIN_TIME = 3200;
const TYPING_PAUSE = 180;

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

/** Wat er met de getypte tekst gebeurt, in gewone woorden. Leeg als alles past. */
export function nameNote(typed: string): string {
  const letters = [...typed.normalize("NFC")].filter((letter) => letter.trim() !== "");
  const dropped = [...new Set(letters.filter((letter) => cleanName(letter) === ""))];
  if (letters.length === 0) return "Type a name to start.";
  if (dropped.length === letters.length) return "Use letters or numbers.";
  if (dropped.length > 0) return `Left out: ${dropped.join(" ")}`;
  if (letters.length > MAX_LETTERS) return `Only the first ${MAX_LETTERS} letters fit.`;
  return "";
}

export function startApp(host: HTMLElement): void {
  const settings = createSpinName("A").settings;
  const values: Values = defaultValues(createSpinName("A"));
  let theme = themes[0]!;
  let design: Design | undefined;
  let turn = 0;
  let animation = 0;
  let typing = 0;

  const nameInput = element("input", {
    id: "name",
    type: "text",
    value: "EMMA",
    autocomplete: "off",
    spellcheck: false,
    enterKeyHint: "done",
  });
  const note = element("p", { className: "note", role: "status" });
  const spinButton = element("button", { type: "button", className: "spin" });
  const scrub = element("input", { type: "range", min: "0", max: "1", step: "0.001", value: "0", ariaLabel: "Turn the wheel" });
  const hint = element("p", { className: "hint" }, "Drag the big wheel");
  const viewButton = element("button", { type: "button", className: "view", hidden: true }, "Reset view");
  const stage = element(
    "section",
    { className: "stage", ariaLabel: "3D preview" },
    hint,
    viewButton,
    element("div", { className: "turn" }, spinButton, scrub),
  );
  const size = element("p", { className: "size" });
  const message = element("p", { className: "message", role: "alert" });
  const download = element("button", { type: "button", className: "download" }, "Download STL");

  host.append(
    element(
      "header",
      {},
      element("h1", {}, "Spin Name"),
      element("p", {}, "Type a name. Turn one wheel. Every letter spins into place."),
    ),
    stage,
    element(
      "div",
      { className: "panel" },
      element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Your name"), nameInput, note),
      colorPicker(),
      element("div", { className: "get" }, download, size, message),
      element("details", {}, element("summary", {}, "Size and fit"), ...settings.map(slider)),
    ),
  );

  let viewer: Viewer | undefined;
  try {
    viewer = new Viewer(stage);
    viewer.onMoved = (moved) => (viewButton.hidden = !moved);
    viewer.onGrab = () => {
      stopAnimation();
      hint.hidden = true;
    };
    viewer.onWheel = (degrees) => {
      if (!design) return;
      const wholeTurn = design.angles(1)[design.driver]! - design.angles(0)[design.driver]!;
      setTurn(Math.min(1, Math.max(0, turn + degrees / wholeTurn)));
    };
  } catch (error) {
    console.error(error);
    stage.append(element("p", { className: "fallback" }, "Your browser cannot show the 3D preview. Turn on WebGL or try another browser."));
  }

  viewButton.addEventListener("click", () => viewer?.resetView());
  spinButton.addEventListener("click", () => animateTo(turn > 0.5 ? 0 : 1));
  scrub.addEventListener("input", () => {
    stopAnimation();
    setTurn(scrub.valueAsNumber);
  });
  nameInput.addEventListener("input", () => {
    note.textContent = nameNote(nameInput.value);
    rebuildSoon();
  });
  nameInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") nameInput.blur();
  });
  download.addEventListener("click", () => void save());

  paintStage();
  setTurn(0);
  download.disabled = true;
  ready.then(rebuild, (error: unknown) => {
    console.error(error);
    message.textContent = "The page could not start. Please reload it.";
  });

  function colorPicker(): HTMLElement {
    return element(
      "fieldset",
      { className: "colors" },
      element("legend", {}, "Preview colors"),
      ...themes.map((option) => {
        const input = element("input", { type: "radio", name: "theme", checked: option === theme, ariaLabel: option.name });
        input.addEventListener("change", () => {
          theme = option;
          paintStage();
          if (design) viewer?.setColors(partColors(design, theme));
        });
        const swatch = element("span", { title: option.name });
        swatch.style.background = `linear-gradient(135deg, ${option.stage} 50%, ${option.frame} 50%)`;
        return element("label", {}, input, swatch);
      }),
    );
  }

  function paintStage(): void {
    document.documentElement.style.setProperty("--stage", theme.stage);
  }

  function slider(setting: Setting): HTMLElement {
    const text = (value: number) => `${value}${setting.unit ? ` ${setting.unit}` : ""}`;
    const output = element("output", {}, text(setting.default));
    const input = element("input", { type: "range" });
    // Eerst de grenzen, dan pas de waarde: anders knipt de browser hem af.
    input.min = String(setting.min);
    input.max = String(setting.max);
    input.step = String(setting.step);
    input.value = String(setting.default);
    input.addEventListener("input", () => {
      values[setting.key] = input.valueAsNumber;
      output.textContent = text(input.valueAsNumber);
      rebuildSoon();
    });
    return element("label", { className: "slider" }, element("span", {}, setting.label), output, input);
  }

  function rebuildSoon(): void {
    clearTimeout(typing);
    download.disabled = true;
    typing = window.setTimeout(rebuild, TYPING_PAUSE);
  }

  function rebuild(): void {
    clearTimeout(typing);
    const name = cleanName(nameInput.value);
    if (!name) {
      design = undefined;
      size.textContent = "";
      return;
    }
    const renamed = name !== nameInput.dataset.shown;
    try {
      design = makeDesign(name, { ...values });
      message.textContent = "";
    } catch (error) {
      console.error(error);
      design = undefined;
      size.textContent = "";
      message.textContent = "This size does not work. Move a slider back.";
      return;
    }
    nameInput.dataset.shown = name;
    download.disabled = false;
    size.textContent = `${design.size.map((mm) => Math.round(mm)).join(" × ")} mm, one file`;
    viewer?.setDesign(design, partColors(design, theme));
    if (renamed) {
      stopAnimation();
      if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
        setTurn(1);
      } else {
        setTurn(0);
        animateTo(1, 700);
      }
    } else {
      setTurn(turn);
    }
  }

  function setTurn(next: number): void {
    turn = next;
    scrub.value = String(next);
    spinButton.textContent = next > 0.5 ? "Mix it up" : "Spin it";
    if (design) viewer?.setAngles(design.angles(next));
  }

  function animateTo(goal: number, wait = 0): void {
    stopAnimation();
    const from = turn;
    const duration = SPIN_TIME * Math.max(0.25, Math.abs(goal - from));
    const start = performance.now() + wait;
    const step = (now: number) => {
      const progress = Math.min(1, Math.max(0, (now - start) / duration));
      const eased = progress < 0.5 ? 2 * progress ** 2 : 1 - 2 * (1 - progress) ** 2;
      setTurn(from + (goal - from) * eased);
      animation = progress < 1 ? requestAnimationFrame(step) : 0;
    };
    animation = requestAnimationFrame(step);
  }

  function stopAnimation(): void {
    cancelAnimationFrame(animation);
    animation = 0;
  }

  async function save(): Promise<void> {
    if (!design) return;
    try {
      const name = cleanName(nameInput.value).toLowerCase();
      const url = URL.createObjectURL(await stlExporter.export(design.model));
      element("a", { href: url, download: `spin-name-${name}.stl` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
      message.textContent = "";
    } catch (error) {
      console.error(error);
      message.textContent = "The file could not be made. Please try again.";
    }
  }
}
