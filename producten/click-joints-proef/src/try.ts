/** Klein begin: laat de foto met stippen staan en haalt het 3D-deel pas op als iemand hem aanraakt. */
import type { State, View } from "./view";

const NAMES = ["Neck", "Left shoulder", "Left elbow", "Right shoulder", "Right elbow", "Left hip", "Left knee", "Right hip", "Right knee"];

const root = document.querySelector<HTMLElement>("#try")!;
const $ = <T extends HTMLElement>(query: string) => root.querySelector<T>(query)!;
const canvas = $<HTMLCanvasElement>("canvas"), photo = $(".try-photo"), dots = [...root.querySelectorAll<HTMLButtonElement>(".try-dot")];
const say = $(".try-say"), kind = $(".try-kind"), slider = $<HTMLInputElement>("input"), bend = $(".try-bend"), all = $<HTMLButtonElement>(".try-all"), apart = $<HTMLButtonElement>(".try-apart"), reset = $<HTMLButtonElement>(".try-reset");

let count = 0, view: View | undefined, loading: Promise<View | undefined> | undefined, chosen = -1;

const track = (name: string, data: Record<string, string> = {}) => {
  try { (window as unknown as { umami?: { track: (name: string, data: object) => void } }).umami?.track(name, { pagina: "click-joints-try", ...data }); } catch { /* Meten mag nooit iets stukmaken. */ }
};

function partsText(): void {
  say.textContent = count === 1 ? "1 joint, 2 parts to print." : `${count} joints, ${count + 1} parts to print.`;
}

function changed(state: State): void {
  const first = chosen !== state.index;
  count = state.placed;
  all.disabled = count === 9;
  apart.hidden = reset.hidden = count === 0;
  chosen = state.index;
  if (apart.getAttribute("aria-pressed") === "true") return partsText();
  bend.hidden = false;
  slider.max = String(state.limit);
  slider.value = String(Math.round(state.degrees));
  slider.setAttribute("aria-label", `Bend ${NAMES[state.index]!.toLowerCase()}, in degrees`);
  say.innerHTML = "";
  const name = document.createElement("strong");
  name.textContent = NAMES[state.index]!;
  say.append(name, state.over ? ` Past the ${state.limit}° stop` : ` ${Math.round(state.degrees)}° of ${state.limit}°`);
  root.classList.toggle("over", state.over);
  if (first || !kind.textContent) kind.textContent = !state.hinge ? "Ball joint. Free and Pro both make these." : NAMES[state.index]!.includes("elbow") ? "Hinge with an end stop, made by Pro. It cuts away the inside of the arm so it can fold." : "Hinge with an end stop, made by Pro.";
}

function load(): Promise<View | undefined> {
  return (loading ??= (async () => {
    root.classList.add("loading");
    track("proef-start");
    try {
      if (!("DecompressionStream" in window)) throw new Error("no DecompressionStream");
      const { open } = await import("./view");
      view = await open(canvas, new URL("robot.bin", document.baseURI).href, changed, (places) => places.forEach((p, i) => {
        dots[i]!.style.left = `${p.x}px`;
        dots[i]!.style.top = `${p.y}px`;
        dots[i]!.classList.toggle("done", p.hidden);
      }));
      photo.hidden = true;
      root.classList.add("live");
      return view;
    } catch (problem) {
      console.error(problem);
      say.textContent = "The 3D robot can't load in this browser.";
      kind.innerHTML = `<a href="/click-joints/#demo-pro">Watch the Blender recording instead</a>`;
      return undefined;
    } finally {
      root.classList.remove("loading");
    }
  })());
}

const seen = new Set<number>();
const placed = (index: number) => {
  if (!seen.has(index)) track("proef-gewricht", { gewricht: NAMES[index]! });
  seen.add(index);
};

dots.forEach((dot, index) => {
  dot.addEventListener("pointerdown", (event) => {
    placed(index);
    if (view) return void view.grab(event, index);
    // Nog aan het laden. Houdt iemand vast tot het klaar is, dan gaat het slepen gewoon door.
    let last: PointerEvent | undefined = event;
    const move = (e: PointerEvent) => { if (e.pointerId === event.pointerId) last = e; };
    const up = (e: PointerEvent) => { if (e.pointerId === event.pointerId) last = undefined; };
    addEventListener("pointermove", move);
    addEventListener("pointerup", up);
    addEventListener("pointercancel", up);
    void load().then((v) => {
      removeEventListener("pointermove", move);
      removeEventListener("pointerup", up);
      removeEventListener("pointercancel", up);
      if (!last || !v?.grab(last, index)) v?.place(index, true);
    });
  });
  // Toetsenbord: Enter of spatie geeft een klik zonder aanraking ervoor.
  dot.addEventListener("click", (event) => { if (event.detail === 0) void load().then((v) => { placed(index); v?.place(index, true); slider.focus(); }); });
  dot.addEventListener("touchstart", (event) => { if (view) event.preventDefault(); }, { passive: false });
});
photo.addEventListener("click", () => void load());
photo.addEventListener("pointerenter", () => void import("./view"), { once: true });
all.addEventListener("click", () => { track("proef-alles"); void load().then((v) => v?.placeAll()); });
apart.addEventListener("click", () => {
  const on = apart.getAttribute("aria-pressed") !== "true";
  apart.setAttribute("aria-pressed", String(on));
  apart.textContent = on ? "Put together" : "Take apart";
  if (on) {
    partsText();
    kind.textContent = "Drag to look around. Gold is what the add-on made.";
    root.classList.remove("over");
    bend.hidden = true;
  } else kind.textContent = "";
  view?.apart(on);
});
reset.addEventListener("click", () => {
  if (apart.getAttribute("aria-pressed") === "true") apart.click();
  view?.reset();
  chosen = -1;
  bend.hidden = apart.hidden = reset.hidden = true;
  all.disabled = false;
  say.textContent = "Tap a knee or elbow, then drag.";
  kind.textContent = "";
});
slider.addEventListener("input", () => view?.bend(chosen, Number(slider.value)));

// Voor tests: bij de 3D-weergave kunnen.
Object.assign(window, { proef: { load, view: () => view } });
