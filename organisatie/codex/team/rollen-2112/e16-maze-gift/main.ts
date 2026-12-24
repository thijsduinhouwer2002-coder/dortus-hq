/** Zet Maze Gift op dortus.com/tools/maze-puzzle-box/. De bron van het programma zelf blijft ongewijzigd. */
import "../ui/style.css";
import "./site.css";
import { startApp } from "../ui/app";

declare global {
  interface Window { umami?: { track(name: string, data?: Record<string, string>): void } }
}

const track = (name: string, data: Record<string, string> = {}) => {
  try {
    window.umami?.track(name, data);
  } catch { /* meten mag het programma nooit stuk maken */ }
};

const host = document.querySelector<HTMLElement>("#app")!;
host.replaceChildren();

// Meet echte downloads. De bestandsnaam bevat de naam op het doosje, dus die gaat nooit mee: alleen niveau en maat.
const click = HTMLAnchorElement.prototype.click;
HTMLAnchorElement.prototype.click = function (this: HTMLAnchorElement) {
  if (/\.stl$/i.test(this.download)) {
    const [, level = "?", size = "?"] = /-(easy|medium|hard)-(\d+x\d+)-gap[\d.]+\.stl$/i.exec(this.download) ?? [];
    track("mazepuzzlebox-download", { niveau: level, maat: size });
    this.download = this.download.replace(/^maze-gift/, "maze-puzzle-box");
  }
  click.call(this);
};

// Het wiel hoort bij de pagina. Zoomen op het doosje kan met Ctrl en het wiel, of met knijpen.
host.addEventListener("wheel", (event) => { if (!event.ctrlKey) event.stopImmediatePropagation(); }, { capture: true });

void startApp(host);

// De pagina heeft zelf al een kop en een intro.
host.querySelector("header")?.remove();

const button = host.querySelector<HTMLButtonElement>(".download")!;
const message = host.querySelector<HTMLElement>(".message")!;
let ready = false;
let failed = false;

/** Rekenen duurt op een telefoon even. Dan staat er over het beeld heen dat er een nieuw doosje komt. */
function watch(): void {
  const fault = message.textContent !== "";
  const busy = !fault && /^Making/.test(button.textContent ?? "");
  if (host.classList.contains("is-busy") !== busy) host.classList.toggle("is-busy", busy);
  if (!button.disabled && !ready) {
    ready = true;
    track("mazepuzzlebox-klaar");
  }
  if (fault && !failed) {
    failed = true;
    track("mazepuzzlebox-melding", { moment: ready ? "later" : "eerste doosje" });
  }
}

new MutationObserver(watch).observe(host, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["disabled"] });
watch();
