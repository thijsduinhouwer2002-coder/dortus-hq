#!/usr/bin/env node
// E16: bouwt /tools/maze-puzzle-box/ uit de NIEUWSTE producten/maze-gift, zet hem in een schone kopie van de live site,
// test de gebouwde bestanden en maakt een patch. Commit en pusht NIETS. Stopt bij de eerste fout met de reden.
//   node organisatie/codex/team/rollen-2112/e16-maze-gift/maak.mjs
// Opties (als omgevingsvariabele): MODULES=<node_modules met vite, three, manifold-3d>  UIT=<lege map>
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, symlinkSync, unlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { gzipSync } from "node:zlib";

const hier = dirname(fileURLToPath(import.meta.url));
const product = resolve(hier, "../../../../../producten/maze-gift");
const uit = resolve(process.env.UIT ?? join(tmpdir(), `e16-maze-gift-${Date.now()}`));
const site = join(uit, "site");
const bouw = join(uit, "bouw");
const doel = join(site, "tools/maze-puzzle-box");
const stop = (reden) => { console.error(`\nGESTOPT: ${reden}\nEr is niets gecommit of gepusht.`); process.exit(1); };
const stap = (wat) => console.log(`== ${wat}`);
const lees = (pad) => readFileSync(pad, "utf8");
const run = (wat, args, map, uitvoer = "pipe") => {
  try { return execFileSync(wat, args, { cwd: map, encoding: "utf8", stdio: ["ignore", uitvoer, "pipe"], maxBuffer: 1 << 28 }); }
  catch (e) { return stop(`${wat} ${args.slice(0, 4).join(" ")}\n${(e.stderr || e.stdout || e.message).slice(-1500)}`); }
};
const git = (...args) => run("git", ["-c", "core.autocrlf=false", ...args], site);

stap("1 nieuwste bron van het programma");
if (existsSync(bouw)) stop(`de map bestaat al: ${bouw}`);
const contents = lees(join(product, "src/shape/contents.ts"));
const paar = (id) => {
  const m = new RegExp(`id: "${id}"[\\s\\S]*?size: (\\d+), height: (\\d+)`).exec(contents) ?? stop(`maat van "${id}" niet gevonden in contents.ts`);
  return [Number(m[1]), Number(m[2])];
};
const cash = paar("cash"), card = paar("card");
if (cash[1] < 85) stop(`briefgeld staat nog op hoogte ${cash[1]}. De herstelde versie van E5 (hoogte 85, keuring D63) staat nog niet in producten/maze-gift.`);
if (!/finest\(/.test(lees(join(product, "src/shape/text.ts")))) stop("de keuring van dunne accenten (E16, 24 dec) staat niet in producten/maze-gift/src/shape/text.ts. Terugzetten: git apply organisatie/codex/team/rollen-2112/e16-maze-gift/accenten.patch (staat stroke.ts er nog, dan met --exclude=*stroke.ts)");
const ruimte = /key: "gap", label: "([^"]+)"/.exec(lees(join(product, "src/shape/size.ts")))?.[1] ?? stop("naam van de schuif voor de ruimte niet gevonden in size.ts");
const maatKnop = /element\("summary", \{[^}]*\}, "([^"]+)"/.exec(lees(join(product, "src/ui/app.ts")))?.[1] ?? stop("naam van het uitklapdeel met de maten niet gevonden in app.ts");
mkdirSync(bouw, { recursive: true });
for (const f of ["package.json", "package-lock.json", "tsconfig.json", "src"]) cpSync(join(product, f), join(bouw, f), { recursive: true });
mkdirSync(join(bouw, "src/site"), { recursive: true });
for (const f of ["main.ts", "site.css"]) cpSync(join(hier, f), join(bouw, "src/site", f));
cpSync(join(hier, "vite.config.ts"), join(bouw, "vite.site.config.ts"));

stap("2 bouwen");
const modules = join(bouw, "node_modules");
const bron = [process.env.MODULES, join(product, "node_modules")].find((m) => m && existsSync(join(m, "vite")) && existsSync(join(m, "manifold-3d")));
if (bron) symlinkSync(resolve(bron), modules, "junction");
else { console.log("   pakketten ophalen met npm ci"); run(process.platform === "win32" ? "cmd" : "npm", process.platform === "win32" ? ["/c", "npm", "ci", "--no-audit", "--no-fund"] : ["ci", "--no-audit", "--no-fund"], bouw); }
run(process.execPath, [join(modules, "vite/bin/vite.js"), "build", "-c", "vite.site.config.ts"], bouw);
const klaar = join(bouw, "dist-site");
const bestanden = readdirSync(klaar);
const vind = (begin, eind) => { const f = bestanden.filter((b) => b.startsWith(begin) && b.endsWith(eind)); return f.length === 1 ? f[0] : stop(`verwacht een bestand ${begin}*${eind}, gevonden: ${f.length}`); };
const app = vind("app-", ".js"), css = vind("style-", ".css"); vind("worker-", ".js"); vind("manifold-", ".wasm");
if (bestanden.some((b) => b.startsWith("_"))) stop("een bestand begint met _, dat slaat GitHub Pages over");

stap("3 gebouwde bestanden laten draaien (zonder browser)");
const rook = JSON.parse(run(process.execPath, [join(hier, "rook.mjs"), klaar], bouw).trim().split("\n").at(-1));
const rond = (n) => String(Math.ceil(n));
const maten = (soort, verwacht) => {
  const { binnen, buiten, bed } = rook[soort];
  if (Math.abs(binnen[0] - verwacht[0]) > 0.01 || Math.abs(binnen[1] - verwacht[1]) > 0.01) stop(`${soort}: het doosje is binnen ${binnen}, verwacht ${verwacht}`);
  return { binnen: verwacht.join(" x "), buiten: `${rond(buiten[0])} x ${rond(buiten[1])}`, bed: `${rond(bed[0])} x ${rond(bed[1])}` };
};
const c = maten("cash", cash), k = maten("card", card);
const inNaam = rook.nummer && new RegExp(`-${rook.nummer}-(easy|medium|hard)-`).test(rook.bestand);
if (!inNaam) console.log(`   LET OP: het doolhofnummer staat niet in de bestandsnaam (${rook.bestand}). De zin daarover blijft weg en de download telt zonder niveau en maat.`);
console.log(`   goed: eerste doosje in ${(rook.eersteDoosjeMs / 1000).toFixed(1)} s, STL ${rook.stlKB} kB, ${rook.driehoeken} driehoeken, ${rook.bestand}`);

stap("4 schone kopie van de live site");
run("git", ["-c", "core.autocrlf=false", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", "https://github.com/thijsduinhouwer2002-coder/dortus.git", site], uit);
git("config", "core.autocrlf", "false"); git("sparse-checkout", "set", "tools", "assets/fonts");
for (const wat of ["user.name", "user.email"]) git("config", wat, run("git", ["config", wat], hier).trim()); // zelfde afzender als deze repo
if (git("status", "--porcelain").trim()) stop(`de kopie van de site is niet schoon: ${site}`);
const basis = git("log", "-1", "--format=%h %s").trim();
console.log(`   live site: ${basis}`);

stap("5 pagina, kaart op /tools/, sitemap en llms.txt");
if (existsSync(doel)) rmSync(doel, { recursive: true });
mkdirSync(doel, { recursive: true });
for (const f of bestanden) cpSync(join(klaar, f), join(doel, f));
cpSync(join(hier, "deelbeeld.png"), join(doel, "maze-puzzle-box.png"));
const licentie = (kop, pad) => `${kop}\n${"=".repeat(kop.length)}\n\n${lees(pad).replaceAll("\r\n", "\n").trim()}\n`;
writeFileSync(join(doel, "licenses.txt"), [
  licentie("Nunito, letters on the box (SIL Open Font License 1.1)", join(product, "src/shape/font-license.txt")),
  licentie("manifold-3d (Apache License 2.0)", join(modules, "manifold-3d/LICENSE")),
  licentie("three.js (MIT License)", join(modules, "three/LICENSE")),
].join("\n\n"));

let html = lees(join(hier, "pagina.html"));
const vul = { APP: app, CSS: css, CASH: c.binnen, CASH_BUITEN: c.buiten, CASH_BED: c.bed, CARD: k.binnen, CARD_BUITEN: k.buiten, CARD_BED: k.bed, RUIMTE: ruimte, MAAT_KNOP: maatKnop,
  BEWAAR: inNaam ? "You find all of them in the name of the file you downloaded." : "Write them down before you close the page." };
for (const [naam, waarde] of Object.entries(vul)) html = html.replaceAll(`{{${naam}}}`, waarde);
const kaal = (t) => t.replace(/<[^>]+>/g, "").replace(/&ldquo;|&rdquo;/g, '"').replace(/&middot;/g, "·").replace(/&Aring;/g, "Å").replace(/&ccedil;/g, "ç").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const vragen = [...html.slice(html.indexOf('id="faq"'), html.indexOf("<h2>More free tools")).matchAll(/<h3>(.*?)<\/h3>\s*<p>(.*?)<\/p>/gs)];
if (vragen.length < 5) stop("de vragen zijn niet gevonden");
html = html.replace("{{FAQ}}", () => JSON.stringify({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: vragen.map(([, v, a]) => ({ "@type": "Question", name: kaal(v), acceptedAnswer: { "@type": "Answer", text: kaal(a) } })) }));
writeFileSync(join(doel, "index.html"), html);

const plak = (bestand, al, voor, tekst) => {
  const pad = join(site, bestand), oud = lees(pad);
  if (oud.includes(al)) return console.log(`   ${bestand}: stond er al`);
  if (oud.split(voor).length !== 2) stop(`${bestand}: de plek om in te voegen staat er niet precies een keer: ${voor.slice(0, 80)}`);
  writeFileSync(pad, oud.replace(voor, () => tekst + voor));
};
const ev = (plek) => `data-umami-event="naar-tools-maze-puzzle-box" data-umami-event-pagina="tools" data-umami-event-plek="${plek}"`;
plak("tools/index.html", 'href="/tools/maze-puzzle-box/"', `          <article class="tl-card">
            <a class="tl-art" href="/tools/repair/"`, `          <article class="tl-card">
            <a class="tl-art" href="/tools/maze-puzzle-box/" aria-hidden="true" tabindex="-1" ${ev("kaart-beeld")}>
              ${lees(join(hier, "kaart.svg")).trim()}
            </a>
            <div class="tl-body">
              <h2><a href="/tools/maze-puzzle-box/" ${ev("kaart-titel")}>Maze puzzle box generator</a></h2>
              <p>Type a name and get a round gift box with a maze for a lock. The lid only comes off when they find the way through. Sized for cash or a gift card, or set your own size.</p>
              <ul class="tl-facts">
                <li>Their name on the box</li>
                <li>Three levels</li>
                <li>Watch it open in 3D</li>
                <li>No account</li>
              </ul>
              <p class="tl-go"><a class="btn btn-primary" href="/tools/maze-puzzle-box/" ${ev("kaart-knop")}>Open the maze maker <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
            </div>
          </article>
`);
const dag = new Date().toLocaleDateString("sv-SE");
plak("sitemap.xml", "/tools/maze-puzzle-box/", "  <url><loc>https://dortus.com/tools/repair/</loc>", `  <url><loc>https://dortus.com/tools/maze-puzzle-box/</loc><lastmod>${dag}</lastmod></url>\n`);
const kaart = join(site, "sitemap.xml");
writeFileSync(kaart, lees(kaart).replace(/(dortus\.com\/tools\/<\/loc><lastmod>)[\d-]+/, `$1${dag}`));
const llms = join(site, "llms.txt"), regel = "- [Hinge box generator](https://dortus.com/tools/hinge-box/)";
if (!lees(llms).includes("/tools/maze-puzzle-box/")) {
  if (!lees(llms).includes(regel)) stop("llms.txt: regel van de hinge box niet gevonden");
  writeFileSync(llms, lees(llms).replace(regel, `${regel}\n- [Maze puzzle box generator](https://dortus.com/tools/maze-puzzle-box/): type a name and download a round gift box with a maze lock as one STL, sized for cash or a gift card.`));
}

stap("6 nakijken");
if (/\{\{|\}\}/.test(html.replace(/<script type="application\/ld\+json">.*?<\/script>/s, ""))) stop("er staat nog een leeg vak in de pagina");
if ((html.match(/<h1/g) ?? []).length !== 1) stop("er hoort precies een h1 te staan");
if (/[\u2014\u2013]|print tested|tested print|\$\d/i.test(kaal(html.replace(/<script.*?<\/script>|<style.*?<\/style>/gs, "")))) stop("gedachtestreepje, testbewering of prijs in de tekst");
const ids = [...html.matchAll(/ id="([^"]+)"/g)].map((m) => m[1]);
if (new Set(ids).size !== ids.length) stop("dubbel id");
const alles = new Set(git("ls-tree", "-r", "--name-only", "HEAD").split("\n"));
for (const [, link] of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
  if (/^(https?:|mailto:)/.test(link)) continue;
  if (link.startsWith("#")) { if (!ids.includes(link.slice(1))) stop(`dood anker ${link}`); continue; }
  const pad = link.endsWith("/") ? `${link}index.html` : link;
  if (!(pad.startsWith("/") ? alles.has(pad.slice(1)) : existsSync(join(doel, pad)))) stop(`dode link ${link}`);
}
JSON.parse(/ld\+json">(.*?)<\/script>/s.exec(html)[1]);

stap("7 patch");
git("add", "-A", "--", "tools", "sitemap.xml", "llms.txt");
const patch = join(uit, "e16-maze-puzzle-box.patch");
writeFileSync(patch, git("diff", "--cached", "--binary"));
const proef = { ...process.env, GIT_INDEX_FILE: join(uit, "proef-index") }; // past de patch op de live versie?
for (const args of [["read-tree", "HEAD"], ["apply", "--cached", "--whitespace=nowarn", patch]]) execFileSync("git", ["-c", "core.autocrlf=false", ...args], { cwd: site, env: proef });
if (execFileSync("git", ["write-tree"], { cwd: site, env: proef, encoding: "utf8" }) !== git("write-tree")) stop("de patch geeft niet hetzelfde als de map");
console.log(git("diff", "--cached", "--stat").trimEnd());
if (bron) unlinkSync(modules);
let ruw = 0, klein = 0;
for (const f of ["index.html", ...bestanden]) { const b = readFileSync(join(doel, f)); ruw += b.length; klein += gzipSync(b).length; }
const p = (pad) => pad.replaceAll("\\", "/");
console.log(`\nLaadgrootte pagina: ${Math.round(klein / 1024)} kB gecomprimeerd (${Math.round(ruw / 1024)} kB uitgepakt), zonder styles.css, letters en meetscript van de site.
KLAAR, niet gecommit en niet gepusht.
Patch:    ${p(patch)} (${Math.round(readFileSync(patch).length / 1024)} kB)
Bekijken: node ${p(join(hier, "kijk.mjs"))} ${p(site)}    dan http://localhost:8123/tools/maze-puzzle-box/ (Chrome, ook op telefoonbreedte)
Live:     git -C ${p(site)} commit -m "Tools: Maze puzzle box generator" && git -C ${p(site)} pull --rebase origin main && git -C ${p(site)} push origin HEAD:main
          Gebouwd op ${basis}. De pull zet hem op de nieuwste versie als er intussen iets bij kwam. Meldt die een conflict: niet pushen, dit script opnieuw draaien.`);
