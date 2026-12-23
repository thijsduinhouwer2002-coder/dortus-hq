import { stlExporter } from "../export/stl";
import type { Setting, Values } from "../model";
import { cleanName, MAX_LETTERS, skippedCharacters } from "../shape/text";
import { BEDS } from "./beds";
import { anglesAt, Builder, type Built } from "./builder";
import { notices } from "./notices";
import { partColors, themes } from "./themes";
import { Viewer } from "./viewer";

const SPIN_TIME = 3200;
const TYPING_PAUSE = 180;
const DOWNLOAD = "Download STL";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  props: Partial<HTMLElementTagNameMap[K]> = {},
  ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

/** Verder dan dit staat een letter zichtbaar scheef, in graden. */
const LEAN_LIMIT = 25;

/** Een waarschuwing als de buitenste letters door de speling te scheef kunnen zakken. */
export const leanNote = (play: number): string =>
  play > LEAN_LIMIT ? ` The outer letters can lean up to ${Math.round(play)}°. Bigger letters, less space or a shorter name helps.` : "";

/** De letters die echt op het bed passen. */
export const fittingName = (typed: string, limit: number): string =>
  [...cleanName(typed)].slice(0, limit).join("").trim();

/** Wat er met de getypte tekst gebeurt, in gewone woorden. Leeg als alles past. */
export function nameNote(typed: string, limit = MAX_LETTERS): string {
  if (typed.trim() === "") return "Type a name to start.";
  const name = cleanName(typed);
  if (name === "") return "Use letters or numbers.";
  const notes: string[] = [];
  const skipped = skippedCharacters(typed);
  if (skipped.length > 0) notes.push(`Left out: ${skipped.join(" ")}`);
  const kept = [...typed.normalize("NFC").replace(/\s+/g, " ").trim()].filter((letter) => !skipped.includes(letter));
  if (Math.max(kept.length, [...name].length) > limit) {
    const advice = limit < MAX_LETTERS ? ` on this bed. A bigger bed fits ${MAX_LETTERS}.` : ".";
    notes.push(`Only the first ${limit} letters fit${advice}`);
  }
  return notes.join(" ");
}

export function startApp(host: HTMLElement): void {
  const values: Values = { bed: BEDS[1]!.longest };
  let theme = themes[0]!;
  let design: Built | undefined;
  let shown = "";
  let limits = BEDS.map(() => MAX_LETTERS);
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
  const colorTip = element("p", { className: "note" });
  const swapStep = element("li");
  const fit = element("details", {}, element("summary", {}, "Size and fit"));
  const download = element("button", { type: "button", className: "download" }, DOWNLOAD);

  host.append(
    element(
      "header",
      {},
      element("h1", {}, "Spin Name"),
      element("p", {}, "Type a name and watch every letter spin into place on your screen. Then download the file for your 3D printer."),
    ),
    stage,
    element(
      "div",
      { className: "panel" },
      element("div", { className: "field" }, element("label", { htmlFor: "name" }, "Your name"), nameInput, note),
      bedPicker(),
      element("div", { className: "get" }, download, size, message, colorTip),
      element(
        "details",
        {},
        element("summary", {}, "How to print and use it"),
        element(
          "ol",
          {},
          element("li", {}, "Print the file flat, just as it opens, without supports. All parts are already in place."),
          swapStep,
          element("li", {}, "Turn the wheel clockwise, one full turn, until its hole points at the triangle again. That is where the letters line up. In a long name the outer letters have the most play, so they can tilt a bit."),
        ),
      ),
      colorPicker(),
      fit,
      element("details", {}, element("summary", {}, "Licenses"), element("pre", {}, notices)),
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
      const wholeTurn = anglesAt(design, 1)[design.driver]! - anglesAt(design, 0)[design.driver]!;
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
    describeName();
    rebuildSoon();
  });
  nameInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") nameInput.blur();
  });
  download.addEventListener("click", () => void save());

  paintStage();
  setTurn(0);
  download.disabled = true;
  size.textContent = "Loading…";

  const builder = new Builder();
  builder.onReady = ({ settings, reliefFrom, limits: letters }) => {
    limits = letters;
    colorTip.textContent = `An STL file has no colors. Change filament at ${reliefFrom} mm to make the letters stand out.`;
    swapStep.textContent = `Set a filament change at ${reliefFrom} mm in your slicer. The letters, the arrow and the triangle are above that height, so they print in the second color.`;
    for (const setting of settings) {
      if (setting.key === "bed") continue;
      values[setting.key] = setting.default;
      fit.append(slider(setting));
    }
    fit.append(element("p", { className: "note" }, "Do the gears stick after printing? Add more space between the parts and print again."));
    rebuild();
  };
  builder.onBuilt = show;
  builder.onChecked = () => {
    download.disabled = false;
    download.textContent = DOWNLOAD;
  };
  builder.onFailed = (reason) => {
    console.error(reason);
    size.textContent = "";
    download.disabled = true;
    download.textContent = DOWNLOAD;
    message.textContent = "This name could not be made. Try another name or size.";
  };
  builder.onBroken = (error) => {
    console.error(error);
    size.textContent = "";
    message.textContent = "Your browser cannot make the file. Reload the page or try another browser.";
  };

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

  function bedPicker(): HTMLElement {
    return element(
      "fieldset",
      { className: "beds" },
      element("legend", {}, "Your print bed"),
      ...BEDS.map(({ label, longest }) => {
        const input = element("input", { type: "radio", name: "bed", checked: values.bed === longest });
        input.addEventListener("change", () => {
          values.bed = longest;
          describeName();
          rebuildSoon();
        });
        return element("label", {}, input, element("span", {}, label));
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

  function limit(): number {
    return limits[BEDS.findIndex(({ longest }) => longest === values.bed)]!;
  }

  function describeName(): void {
    note.textContent = nameNote(nameInput.value, limit());
  }

  function rebuildSoon(): void {
    clearTimeout(typing);
    download.disabled = true;
    // Een keuring die nog loopt gaat over de vorige naam.
    builder.cancel();
    typing = window.setTimeout(rebuild, TYPING_PAUSE);
  }

  function rebuild(): void {
    clearTimeout(typing);
    message.textContent = "";
    const name = fittingName(nameInput.value, limit());
    if (!name) {
      builder.cancel();
      size.textContent = "";
      download.textContent = DOWNLOAD;
      return;
    }
    size.textContent = "Making your name…";
    builder.build(name, { ...values });
  }

  function show(built: Built): void {
    const name = fittingName(nameInput.value, limit());
    const renamed = name !== shown;
    shown = name;
    design = built;
    download.disabled = true;
    download.textContent = "Checking your file…";
    const mm = built.size.map((length) => Math.round(length)).join(" × ");
    const smaller = built.letterHeight < values.letter! - 0.5 ? ", made smaller to fit" : "";
    size.textContent = `${mm} mm. Letters ${built.letterHeight.toFixed(0)} mm high${smaller}.${leanNote(built.play)}`;
    viewer?.setDesign(built, partColors(built, theme));
    if (!renamed) {
      setTurn(turn);
    } else if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
      stopAnimation();
      setTurn(1);
    } else {
      setTurn(0);
      animateTo(1, 700);
    }
  }

  function setTurn(next: number): void {
    turn = next;
    scrub.value = String(next);
    spinButton.textContent = next > 0.5 ? "Mix it up" : "Spin it";
    if (design) viewer?.setAngles(anglesAt(design, next));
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
      const name = shown.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "-").replace(/^-|-$/g, "") || "gears";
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
