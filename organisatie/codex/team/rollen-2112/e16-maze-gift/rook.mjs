// Draait de gebouwde bestanden in node met een nagemaakte pagina. Geen echte browser: zegt niets over beeld.
// node rook.mjs <map met app-*.js>   geeft als laatste regel JSON
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const map = process.argv[2];
const vind = (begin) => readdirSync(map).find((f) => f.startsWith(begin));
const events = [], fouten = [];
Object.defineProperty(process, "type", { value: "renderer" }); // manifold moet denken dat dit een browser is
const nodeFetch = globalThis.fetch;
globalThis.XMLHttpRequest = class { // voor file:-adressen; op de site gaat het via fetch
  open(_, u) { this.u = u; } send() { const b = readFileSync(fileURLToPath(this.u)); this.status = 200; this.response = b.buffer.slice(b.byteOffset, b.byteOffset + b.length); setTimeout(() => this.onload()); }
};

class Knoop extends EventTarget {
  constructor(tag) { super(); this.tagName = tag.toUpperCase(); this.kids = []; this.attrs = {}; this.className = ""; this.ouder = null; this.clientWidth = 0; this.clientHeight = 0;
    this.style = { setProperty() {}, removeProperty() {} }; this.dataset = {}; const k = this;
    this.classList = { contains: (c) => k.className.split(/\s+/).includes(c), add: (c) => k.classList.toggle(c, true), remove: (c) => k.classList.toggle(c, false),
      toggle(c, aan = !this.contains(c)) { const r = new Set(k.className.split(/\s+/).filter(Boolean)); aan ? r.add(c) : r.delete(c); k.className = [...r].join(" "); return aan; } }; }
  get children() { return this.kids.filter((k) => k instanceof Knoop); } get childNodes() { return this.kids; }
  get parentElement() { return this.ouder; } get parentNode() { return this.ouder; } get firstChild() { return this.kids[0] ?? null; }
  get isConnected() { let k = this; while (k.ouder) k = k.ouder; return k === wortel; }
  get textContent() { return this.kids.map((k) => (k instanceof Knoop ? k.textContent : k)).join(""); } set textContent(t) { this.replaceChildren(...(t === "" ? [] : [String(t)])); }
  get valueAsNumber() { return Number(this.value); }
  zet(i, n) { for (const x of n) { if (x instanceof Knoop) { x.remove(); x.ouder = this; } } this.kids.splice(i, 0, ...n); }
  append(...n) { this.zet(this.kids.length, n); } prepend(...n) { this.zet(0, n); } appendChild(n) { this.append(n); return n; }
  before(...n) { this.ouder.zet(this.ouder.kids.indexOf(this), n); } after(...n) { this.ouder.zet(this.ouder.kids.indexOf(this) + 1, n); }
  replaceChildren(...n) { for (const k of this.children) k.ouder = null; this.kids = []; this.append(...n); } replaceWith(...n) { this.before(...n); this.remove(); }
  remove() { if (this.ouder) { this.ouder.kids = this.ouder.kids.filter((k) => k !== this); this.ouder = null; } }
  setAttribute(n, w) { this.attrs[n] = String(w); if (n === "class") this.className = String(w); } getAttribute(n) { return this.attrs[n] ?? null; } hasAttribute(n) { return n in this.attrs; } removeAttribute(n) { delete this.attrs[n]; } toggleAttribute(n, a) { a ? this.setAttribute(n, "") : this.removeAttribute(n); }
  klopt(s) { const [, tag, rest] = /^([a-z0-9]*)(.*)$/i.exec(s); return (!tag || tag.toUpperCase() === this.tagName) && (rest.match(/[.#][\w-]+|\[[^\]]+\]/g) ?? []).every((d) => {
    if (d[0] === ".") return this.classList.contains(d.slice(1)); if (d[0] === "#") return this.id === d.slice(1);
    const [, n, w] = /^\[([\w-]+)(?:="?([^"]*)"?)?\]$/.exec(d) ?? []; const heeft = this[n] ?? this.attrs[n]; return w === undefined ? heeft !== undefined : String(heeft) === w; }); }
  querySelectorAll(s) { const uit = []; const loop = (k) => { for (const c of k.children) { if (s.split(",").some((deel) => { const stap = deel.trim().split(/\s+/); if (!c.klopt(stap.pop())) return false; let o = c.ouder; while (stap.length && o) { if (o.klopt(stap.at(-1))) stap.pop(); o = o.ouder; } return !stap.length; })) uit.push(c); loop(c); } }; loop(this); return uit; }
  querySelector(s) { return this.querySelectorAll(s)[0] ?? null; } closest(s) { let k = this; while (k && !k.klopt(s)) k = k.ouder; return k; } contains(x) { while (x && x !== this) x = x.ouder; return !!x; }
  getContext() { return null; } getBoundingClientRect() { return { top: 0, left: 0, width: 0, height: 0, bottom: 0, right: 0 }; } focus() {} blur() {} scrollIntoView() {} getRootNode() { return document; }
  click() { if (!this.disabled) this.dispatchEvent(new Event("click")); }
}
class Anker extends Knoop { click() { downloads.push({ naam: this.download, href: this.href }); } }
const downloads = [], wortel = new Knoop("html"), app = new Knoop("div"); app.id = "app"; app.append(new Knoop("p")); wortel.append(app);
const maak = (t) => (t === "a" ? new Anker("a") : new Knoop(t));
Object.assign(globalThis, { HTMLElement: Knoop, HTMLAnchorElement: Anker, HTMLInputElement: Knoop, HTMLButtonElement: Knoop, Element: Knoop, Node: Knoop,
  document: Object.assign(new EventTarget(), { createElement: maak, createElementNS: (_, t) => maak(t), querySelector: (s) => wortel.querySelector(s), querySelectorAll: (s) => wortel.querySelectorAll(s), getElementById: (i) => wortel.querySelector("#" + i), documentElement: wortel, body: wortel, activeElement: null, visibilityState: "visible" }),
  window: globalThis, matchMedia: () => ({ matches: false, addEventListener() {} }), requestAnimationFrame: (f) => setTimeout(() => f(performance.now()), 16), cancelAnimationFrame: clearTimeout, ResizeObserver: class { observe() {} disconnect() {} },
  MutationObserver: class { constructor(f) { this.f = f; } observe() { this.t = setInterval(this.f, 20); } disconnect() { clearInterval(this.t); } takeRecords() { return []; } },
  umami: { track: (n, d) => events.push([n, d]) } });
const foutConsole = console.error; console.error = (...a) => fouten.push(a.map(String).join(" ").slice(0, 200));
let laatste = null;
globalThis.Worker = class extends EventTarget {
  constructor(url) { super(); const post = (d) => setTimeout(() => { if (d.built) laatste = d.built; this.onmessage?.({ data: d }); this.dispatchEvent(new MessageEvent("message", { data: d })); });
    this.bereik = { postMessage: post, set onmessage(f) { this.f = f; }, addEventListener(_, f) { this.f = f; }, location: { href: String(url) } }; globalThis.self = this.bereik;
    this.klaar = import(String(url)).catch((e) => { fouten.push("worker: " + e.stack); this.onerror?.({ message: String(e) }); }); }
  postMessage(d) { this.klaar.then(() => setTimeout(() => this.bereik.f({ data: d }))); } terminate() {}
};
const stop = (reden) => { foutConsole("ROOKTEST FOUT: " + reden + "\n" + fouten.join("\n")); process.exit(1); };
process.on("unhandledRejection", (e) => stop(e.stack)); process.on("uncaughtException", (e) => stop(e.stack));
const wacht = async (wat, test, ms = 120000) => { const t = Date.now(); while (!test()) { if (Date.now() - t > ms) stop("duurt te lang: " + wat + " | melding: " + app.querySelector(".message")?.textContent); await new Promise((r) => setTimeout(r, 25)); } return Date.now() - t; };

await import(pathToFileURL(join(map, vind("app-"))).href);
const knop = () => app.querySelector(".download");
if (app.querySelector("h1")) stop("het programma heeft nog een eigen h1");
const busyAanHetBegin = app.classList.contains("is-busy");
const eerste = await wacht("eerste doosje", () => knop() && !knop().disabled);
await wacht("melding weg", () => !app.classList.contains("is-busy"), 3000);
const maat = () => { const deel = laatste.model.parts.map(({ positions: p }) => { const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i++) { lo[i % 3] = Math.min(lo[i % 3], p[i]); hi[i % 3] = Math.max(hi[i % 3], p[i]); } return { lo, hi }; });
  const lo = [0, 1, 2].map((a) => Math.min(...deel.map((d) => d.lo[a]))), hi = [0, 1, 2].map((a) => Math.max(...deel.map((d) => d.hi[a])));
  const s = laatste.size; return { binnen: [s.cavity * 2, s.top - s.floor], buiten: [Math.max(...deel.map((d) => d.hi[1] - d.lo[1])), s.roof], bed: [hi[0] - lo[0], hi[1] - lo[1]], onder: lo[2] }; };
const cash = maat();
const kies = app.querySelectorAll(".contents input"); if (kies.length < 2) stop("keuze voor wat erin gaat niet gevonden");
kies[1].checked = true; kies[1].dispatchEvent(new Event("change"));
const grijs = knop().disabled; await new Promise((r) => setTimeout(r, 60)); const busy = app.classList.contains("is-busy"); const knoptekst = knop().textContent;
await wacht("doosje voor de cadeaukaart", () => !knop().disabled); const card = maat();
const naam = app.querySelectorAll("input").find((i) => i.type === "text"); naam.value = "Geheim Persoon"; naam.dispatchEvent(new Event("input"));
await wacht("doosje met andere naam", () => knop().disabled, 2000); await wacht("doosje met andere naam", () => !knop().disabled);
knop().click(); await wacht("download", () => downloads.length > 0, 5000);
const stl = new Uint8Array(await (await nodeFetch(downloads[0].href)).arrayBuffer()), n = new DataView(stl.buffer).getUint32(80, true);
if (stl.length !== 84 + n * 50 || n < 1000) stop("de STL klopt niet: " + stl.length + " bytes, " + n + " driehoeken");
await new Promise((r) => setTimeout(r, 60));
const gemeten = events.find(([e]) => e === "mazepuzzlebox-download"); if (!gemeten) stop("de download wordt niet gemeten");
if (/geheim|persoon/i.test(JSON.stringify(events))) stop("de naam op het doosje komt in de meting terecht");
if (!events.some(([e]) => e === "mazepuzzlebox-klaar")) stop("mazepuzzlebox-klaar ontbreekt");
if (!grijs || !busy || !busyAanHetBegin) stop("wachten is niet zichtbaar");
kies[0].checked = true; kies[0].dispatchEvent(new Event("change")); naam.value = "Å".repeat(20); naam.dispatchEvent(new Event("input"));
await wacht("uitleg bij een te dun accent", () => app.querySelector(".message").textContent !== ""); const dun = app.querySelector(".message").textContent;
if (!knop().disabled || !/too thin|too long/.test(dun)) stop("een te dun accent wordt niet geweigerd: " + dun);
const onverwacht = fouten.filter((f) => !/WebGL/i.test(f)); if (onverwacht.length) stop("onverwachte melding");
console.log(JSON.stringify({ dun, cash, card, bestand: downloads[0].naam, stlKB: Math.round(stl.length / 1024), driehoeken: n, events, eersteDoosjeMs: eerste, knoptekst, nummer: app.querySelector(".number input")?.value ?? null }));
process.exit(0);
