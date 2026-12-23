import { missingBones, readFigure } from "../load";
import type { Figure, Fitted } from "../model";
import { permissionWarnings, save } from "../save";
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
  const bare = (figure: Figure): Figure => ({ ...figure, materials: figure.materials.map(({ image: _, toon: __, ...rest }) => rest) });
  const worker = new FitWorker();
  return new Promise<Fitted>((resolve, reject) => {
    worker.onmessage = ({ data }: MessageEvent<Answer>) => ("fitted" in data ? resolve(data.fitted) : reject(new Error(data.error)));
    worker.onerror = () => reject(new Error("This outfit could not be fitted."));
    worker.postMessage({ avatar: bare(avatar), garment: bare(garment) } satisfies Ask);
  }).finally(() => worker.terminate());
}

type Loaded = { name: string; bytes: Uint8Array; figure: Figure };

export function startApp(host: HTMLElement): void {
  const stage = element("section", { className: "stage", ariaLabel: "3D preview" });
  const message = element("p", { className: "message", role: "alert" });
  const result = element("p", { className: "lead", role: "status" });
  const dress = element("button", { type: "button", disabled: true }, "Put it on");
  const poses = element("fieldset", { className: "poses", hidden: true }, element("legend", {}, "Try a pose"));
  const own = element("input", { type: "checkbox" });
  const keep = element("label", { className: "keep", hidden: true }, own, "Keep the clothes my avatar already wears");
  const download = element("button", { type: "button", hidden: true }, "Save as VRM");
  const panel = element(
    "section", { className: "panel" },
    element("h1", {}, "Dress My Avatar"),
    element("p", { className: "lead" }, "Test version. Your files stay on this device."),
    picker("avatar"), picker("outfit"), keep, dress, message, result, poses, download,
  );
  host.append(stage, panel);
  const viewer = new Viewer(stage);
  const loaded = new Map<Slot, Loaded>();
  let dressed: { avatar: Loaded; outfit: Loaded; fitted: Fitted } | undefined;

  POSES.forEach(({ name, turns }, i) => {
    const choice = element("input", { type: "radio", name: "pose", checked: i === 0 });
    choice.addEventListener("change", () => viewer.pose("avatar", turns));
    poses.append(element("label", {}, choice, name));
  });
  dress.addEventListener("click", () => void putOn());
  own.addEventListener("change", () => dressed && showDressed());
  download.addEventListener("click", () => saveFile());

  async function putOn(): Promise<void> {
    const avatar = loaded.get("avatar"), outfit = loaded.get("outfit");
    if (!avatar || !outfit) return;
    dress.disabled = true;
    dress.textContent = "Fitting the clothes";
    message.textContent = "";
    try {
      const fitted = await fitAside(avatar.figure, outfit.figure);
      // Intussen kan er een ander bestand gekozen zijn.
      if (loaded.get("avatar") !== avatar || loaded.get("outfit") !== outfit) return;
      dressed = { avatar, outfit, fitted };
      viewer.hide("outfit");
      showDressed();
      poses.hidden = false;
      download.hidden = !avatar.figure.format.startsWith("vrm");
      result.replaceChildren(...[
        `Done in ${(fitted.milliseconds / 1000).toFixed(1)} seconds.`, ...fitted.warnings,
        ...[avatar, outfit].flatMap(({ bytes, name }) => permissionWarnings(bytes, name)),
      ].map((line) => element("span", {}, line)));
    } catch (error) {
      message.textContent = error instanceof Error ? error.message : "This outfit could not be fitted.";
    } finally {
      dress.textContent = "Put it on";
      dress.disabled = loaded.size < 2;
    }
  }

  /** Nummers van de kleding die de avatar zelf al aan had en die weg moet. */
  function leftOut(avatar: Figure): number[] {
    return own.checked ? [] : avatar.surfaces.flatMap((s, i) => (s.kind === "clothes" ? [i] : []));
  }

  function showDressed(): void {
    const { avatar: { figure: avatar }, outfit, fitted } = dressed!;
    const gone = leftOut(avatar);
    viewer.show("avatar", avatar, [
      { surfaces: avatar.surfaces.filter((_, i) => !gone.includes(i)), materials: avatar.materials },
      { surfaces: fitted.surfaces, materials: outfit.figure.materials },
    ]);
    const chosen = [...poses.querySelectorAll("input")].findIndex((input) => input.checked);
    viewer.pose("avatar", POSES[chosen]!.turns);
  }

  function saveFile(): void {
    const { avatar, outfit, fitted } = dressed!;
    message.textContent = "";
    try {
      const bytes = save(avatar.bytes, avatar.figure, outfit.figure, fitted, leftOut(avatar.figure));
      const url = URL.createObjectURL(new Blob([bytes.slice()], { type: "model/gltf-binary" }));
      element("a", { href: url, download: `${avatar.name.replace(/\.[^.]+$/, "")}-dressed.vrm` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch (error) {
      console.error(error);
      message.textContent = error instanceof Error ? error.message : "The file could not be saved.";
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
        const bytes = new Uint8Array(await file.arrayBuffer());
        load(slot, { name: file.name, bytes, figure: readFigure(bytes, file.name) });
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

  function load(slot: Slot, file: Loaded): void {
    const { figure } = file;
    if (slot === "avatar" && missingBones(figure).length > 0) {
      throw new Error("This avatar has no skeleton we recognise. Try a VRM file.");
    }
    const isClothes = (s: Figure["surfaces"][number]) => s.kind === "clothes";
    if (slot === "outfit" && !figure.surfaces.some(isClothes)) throw new Error("We found no clothes in this file.");
    loaded.set(slot, file);
    dressed = undefined;
    // Na een nieuw bestand staan beide weer los naast elkaar.
    for (const [place, { figure: shown }] of loaded) {
      const surfaces = place === "avatar" ? shown.surfaces : shown.surfaces.filter(isClothes);
      viewer.show(place, shown, [{ surfaces, materials: shown.materials }]);
    }
    keep.hidden = !loaded.get("avatar")?.figure.surfaces.some(isClothes);
    poses.hidden = download.hidden = true;
    result.textContent = "";
    dress.disabled = loaded.size < 2;
  }
}
