import { missingBones, readFigure } from "../load";
import type { Figure, Fitted } from "../model";
import { POSES } from "./poses";
import { Viewer, type Slot } from "./viewer";
import type { Answer, Ask } from "./worker";
import FitWorker from "./worker?worker&inline";

function element<K extends keyof HTMLElementTagNameMap>(
  tag: K, props: Partial<HTMLElementTagNameMap[K]> = {}, ...children: (Node | string)[]
): HTMLElementTagNameMap[K] {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

const TEXT: Record<Slot, { label: string; hint: string }> = {
  avatar: { label: "Your avatar", hint: "VRM file" },
  outfit: { label: "The outfit", hint: "VRM, GLB or FBX file" },
};

/** Rekent buiten beeld, zodat de pagina blijft reageren. Plaatjes blijven hier. */
function fitAside(avatar: Figure, garment: Figure): Promise<Fitted> {
  const bare = (figure: Figure): Figure => ({ ...figure, materials: figure.materials.map(({ image: _, ...rest }) => rest) });
  const worker = new FitWorker();
  return new Promise<Fitted>((resolve, reject) => {
    worker.onmessage = ({ data }: MessageEvent<Answer>) => ("fitted" in data ? resolve(data.fitted) : reject(new Error(data.error)));
    worker.onerror = () => reject(new Error("This outfit could not be fitted."));
    worker.postMessage({ avatar: bare(avatar), garment: bare(garment) } satisfies Ask);
  }).finally(() => worker.terminate());
}

export function startApp(host: HTMLElement): void {
  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const result = element("p", { className: "lead", role: "status" });
  const dress = element("button", { type: "button", disabled: true }, "Put it on");
  const poses = element("fieldset", { className: "poses", hidden: true }, element("legend", {}, "Try a pose"));
  const panel = element(
    "section", { className: "panel" },
    element("h1", {}, "Dress My Avatar"),
    element("p", { className: "lead" }, "Test version. Your files stay on this device."),
    picker("avatar"), picker("outfit"), dress, message, result, poses,
  );
  host.append(stage, panel);
  const viewer = new Viewer(stage);
  const loaded = new Map<Slot, Figure>();

  POSES.forEach(({ name, turns }, i) => {
    const choice = element("input", { type: "radio", name: "pose", checked: i === 0 });
    choice.addEventListener("change", () => viewer.pose("avatar", turns));
    poses.append(element("label", {}, choice, name));
  });
  dress.addEventListener("click", () => void putOn());

  async function putOn(): Promise<void> {
    const avatar = loaded.get("avatar"), garment = loaded.get("outfit");
    if (!avatar || !garment) return;
    dress.disabled = true;
    dress.textContent = "Fitting the clothes";
    message.textContent = "";
    try {
      const fitted = await fitAside(avatar, garment);
      // Intussen kan er een ander bestand gekozen zijn.
      if (loaded.get("avatar") !== avatar || loaded.get("outfit") !== garment) return;
      viewer.hide("outfit");
      viewer.show("avatar", avatar, [
        { surfaces: avatar.surfaces.filter((s) => s.kind !== "clothes"), materials: avatar.materials },
        { surfaces: fitted.surfaces, materials: garment.materials },
      ]);
      poses.hidden = false;
      const chosen = [...poses.querySelectorAll("input")].findIndex((input) => input.checked);
      viewer.pose("avatar", POSES[chosen]!.turns);
      result.textContent = [`Done in ${(fitted.milliseconds / 1000).toFixed(1)} seconds.`, ...fitted.warnings].join(" ");
    } catch (error) {
      message.textContent = error instanceof Error ? error.message : "This outfit could not be fitted.";
    } finally {
      dress.textContent = "Put it on";
      dress.disabled = loaded.size < 2;
    }
  }

  function picker(slot: Slot): HTMLElement {
    const { label, hint } = TEXT[slot];
    const status = element("span", { className: "status" }, hint);
    const input = element("input", { type: "file", accept: ".vrm,.glb,.fbx", ariaLabel: label });
    const box = element("label", { className: "drop" }, element("strong", {}, label), status, input);
    const take = async (file?: File) => {
      if (!file) return;
      message.textContent = "";
      status.textContent = "Reading the file";
      try {
        const figure = readFigure(new Uint8Array(await file.arrayBuffer()), file.name);
        load(slot, figure);
        status.textContent = file.name;
      } catch (error) {
        console.error(error);
        status.textContent = hint;
        message.textContent = error instanceof Error ? error.message : "This file could not be read.";
      }
    };
    input.addEventListener("change", () => void take(input.files?.[0]));
    box.addEventListener("dragover", (event) => event.preventDefault());
    box.addEventListener("drop", (event) => {
      event.preventDefault();
      void take(event.dataTransfer?.files[0]);
    });
    return box;
  }

  function load(slot: Slot, figure: Figure): void {
    if (slot === "avatar" && missingBones(figure).length > 0) {
      throw new Error("This avatar has no skeleton we recognise. Try a VRM file.");
    }
    if (slot === "outfit" && !figure.surfaces.some((s) => s.kind === "clothes")) throw new Error("We found no clothes in this file.");
    loaded.set(slot, figure);
    // Na een nieuw bestand staan beide weer los naast elkaar.
    for (const [place, { surfaces, materials, ...rest }] of loaded) {
      const visible = place === "avatar" ? surfaces : surfaces.filter((s) => s.kind === "clothes");
      viewer.show(place, { surfaces, materials, ...rest }, [{ surfaces: visible, materials }]);
    }
    poses.hidden = true;
    result.textContent = "";
    dress.disabled = loaded.size < 2;
  }
}
