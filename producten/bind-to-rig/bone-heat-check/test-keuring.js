// node test-keuring.js   een toets per punt uit de keuring van 24 dec (keuring-d48-2412.md), met een nagespeelde pagina
"use strict";
const A = require("assert"), fs = require("fs"), vm = require("vm"), path = require("path");
const HTML = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const HOEK = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]], VLAK = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]];
const doos = (m = [0, 0, 0], g = 1) => ({ P: HOEK.map((h) => h.map((c, k) => m[k] + (c - 0.5) * g)), F: VLAK });
const vel = (...P) => ({ P, F: [[0, 1, 2, 3]] });
const samen = (...x) => { const P = [], T = []; x.forEach((d) => { const n = P.length; P.push(...d.P); d.F.forEach((f) => T.push([f[0], f[1], f[2]].map((i) => i + n), [f[0], f[2], f[3]].map((i) => i + n))); }); return { P, T }; };
const LIJF = doos(), KNOOP = doos([0, 0, 0.55], 0.02);
// flap op het lijf, in twee losse stukken met dubbele punten op de naad: het buitenste stuk ziet geen bot, tot je samenvoegt
const FLAP = [vel([-0.3, 0, 0.5], [0.3, 0, 0.5], [0.3, 0, 0.6], [-0.3, 0, 0.6]), vel([-0.3, 0, 0.6], [0.3, 0, 0.6], [0.3, 0, 0.7], [-0.3, 0, 0.7])];

// kleine .glb-schrijver: meshes (met of zonder skin) en een skelet van twee botten in het lijf
function glb(meshes, extra) {
  const stuk = [], js = { asset: { version: "2.0" }, scene: 0, scenes: [{ nodes: [] }], nodes: [], meshes: [], accessors: [], bufferViews: [], buffers: [{}] }, aanBot = [];
  let len = 0;
  const erbij = (arr, componentType, type, count) => { const b = Buffer.from(arr.buffer); js.bufferViews.push({ buffer: 0, byteOffset: len, byteLength: b.length }); stuk.push(b); len += b.length; return js.accessors.push({ bufferView: js.bufferViews.length - 1, componentType, type, count }) - 1; };
  meshes.forEach((m, i) => {
    const p = erbij(new Float32Array(m.P.flat()), 5126, "VEC3", m.P.length), t = erbij(new Uint32Array(m.T.flat()), 5125, "SCALAR", m.T.length * 3), attributes = { POSITION: p };
    if (m.bot) { attributes.JOINTS_0 = erbij(new Uint16Array(m.P.flatMap((_, k) => [m.bot(k), 0, 0, 0])), 5123, "VEC4", m.P.length); attributes.WEIGHTS_0 = erbij(new Float32Array(m.P.flatMap(() => [1, 0, 0, 0])), 5126, "VEC4", m.P.length); }
    js.meshes.push({ primitives: [{ attributes, indices: t }] });
    const n = js.nodes.push(Object.assign({ name: m.naam || "mesh" + i, mesh: i }, m.los || m.aanBot ? {} : { skin: 0 }, m.node)) - 1;
    m.aanBot ? aanBot.push(n) : js.scenes[0].nodes.push(n);
  });
  if (meshes.some((m) => !m.los || m.skelet)) { // twee botten in het lijf, plus het hulpbot van Blenders export
    const a = js.nodes.length; js.scenes[0].nodes.push(a);
    js.nodes.push({ name: "b1", translation: [0, 0, -0.2], children: [a + 1, a + 2, ...aanBot] }, { name: "b2", translation: [0, 0, 0.2] }, { name: "neutral_bone", translation: [0, 0, 0.2] });
    const M = (z) => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, z, 1];
    js.skins = [{ joints: [a, a + 1, a + 2], inverseBindMatrices: erbij(new Float32Array([...M(0.2), ...M(0), ...M(0)]), 5126, "MAT4", 3) }];
  }
  js.buffers[0].byteLength = len; Object.assign(js, extra);
  let j = Buffer.from(JSON.stringify(js)); j = Buffer.concat([j, Buffer.alloc((4 - j.length % 4) % 4, 32)]);
  const k = Buffer.alloc(20), c = Buffer.alloc(8); k.writeUInt32LE(0x46546c67, 0); k.writeUInt32LE(2, 4); k.writeUInt32LE(28 + j.length + len, 8); k.writeUInt32LE(j.length, 12); k.writeUInt32LE(0x4e4f534a, 16); c.writeUInt32LE(len, 0); c.writeUInt32LE(0x004e4942, 4);
  return Buffer.concat([k, j, c, ...stuk]);
}
const obj = (m) => Buffer.from(m.P.map((p) => "v " + p.join(" ")).join("\n") + "\n" + m.T.map((t) => "f " + t.map((i) => i + 1).join(" ")).join("\n"));
function stl(m) { const b = Buffer.alloc(84 + 50 * m.T.length); b.writeUInt32LE(m.T.length, 80); m.T.forEach((t, i) => t.forEach((p, k) => m.P[p].forEach((v, c) => b.writeFloatLE(v, 96 + i * 50 + k * 12 + c * 4)))); return b; }
const stlTekst = (m) => "solid a\n" + m.T.map((t) => "facet normal 0 0 0\nouter loop\n" + t.map((p) => "vertex " + m.P[p].join(" ")).join("\n") + "\nendloop\nendfacet").join("\n") + "\nendsolid a\n";

// genoeg pagina om pagina.js echt te laten lopen
function pagina(Werker, haal) {
  const ids = {}, w = {}, El = () => {
    const e = { kinderen: [], bij: {}, eigen: "", hidden: false, checked: false, width: 900, height: 520, gefocust: 0, classList: { toggle() {} }, dataset: {}, setAttribute(k, v) { e[k] = v; }, addEventListener(t, f) { e.bij[t] = f; }, append(...x) { e.kinderen.push(...x); }, scrollIntoView() {}, focus() { e.gefocust++; }, getContext: () => ({ clearRect() {}, fillRect() {} }) };
    Object.defineProperty(e, "textContent", { get: () => e.eigen + e.kinderen.map((q) => (typeof q === "string" ? q : q.textContent)).join("\n"), set: (v) => { e.eigen = String(v); e.kinderen = []; } });
    return e;
  };
  for (const m of HTML.matchAll(/\sid="([\w-]+)"/g)) ids[m[1]] = El();
  const metingen = [], open = [], ctx = { fetch: haal, File: class { constructor(d, naam) { this.name = naam; this.size = d[0].size; this.arrayBuffer = () => d[0].arrayBuffer(); } }, document: { getElementById: (i) => ids[i] || null, createElement: El }, setTimeout, clearTimeout, TextDecoder, console, performance };
  ctx.window = { addEventListener: (t, f) => { w[t] = f; }, umami: { track: (n, d) => metingen.push([n, d]) } }; ctx.self = ctx;
  if (Werker) ctx.Worker = Werker;
  vm.createContext(ctx);
  for (const f of ["kern.js", "advies.js", "pagina.js"]) vm.runInContext(fs.readFileSync(path.join(__dirname, f), "utf8"), ctx, f);
  const naar = vm.runInContext("(b)=>{const u=new Uint8Array(b.length);u.set(b);return u.buffer}", ctx);
  const wacht = async () => { for (let i = 0; i < 300; i++) { await new Promise((r) => setTimeout(r, 10)); if (!/^(Checking|Loading)/.test(ids.stand.textContent)) break; } };
  return { ids, metingen, open, naar, wacht, async sleep(naam, b, size) {
    w.drop({ type: "drop", preventDefault() {}, dataTransfer: { files: [{ name: naam, size: size || b.length, arrayBuffer: async () => { open.push(naam); return naar(b); } }] } });
    for (let i = 0; i < 300; i++) { await new Promise((r) => setTimeout(r, 10)); if (!/^Checking/.test(ids.stand.textContent)) break; }
    const li = ids.stappen.kinderen;
    return { uit: !ids.uit.hidden, stand: ids.stand.textContent, kop: ids.kop.textContent, uitleg: ids.uitleg.textContent, cijfers: ids.cijfers.textContent, stappen: li.map((q) => q.kinderen[0].textContent), tekst: li.map((q) => q.textContent), weten: ids.weten.textContent };
  }, vink(aan) { ids.eigen.checked = aan; ids.eigen.bij.change(); return { kop: ids.kop.textContent, uitleg: ids.uitleg.textContent, stappen: ids.stappen.kinderen.map((q) => q.kinderen[0].textContent) }; } };
}

// de echte werker.js, in een eigen omgeving
class EchteWerker {
  constructor(naam) {
    const zelf = this, ctx = { TextDecoder, console, onmessage: null, postMessage: (d) => setTimeout(() => zelf.dood || zelf.onmessage({ data: d }), 1) };
    ctx.self = ctx; vm.createContext(ctx); ctx.importScripts = (f) => vm.runInContext(fs.readFileSync(path.join(__dirname, f), "utf8"), ctx, f);
    vm.runInContext(fs.readFileSync(path.join(__dirname, naam), "utf8"), ctx, naam);
    this.ctx = ctx; this.naar = vm.runInContext("(b)=>{const u=new Uint8Array(b.length);u.set(b);return u.buffer}", ctx);
  }
  postMessage(d) { const b = this.naar(new Uint8Array(d.buf)); setTimeout(() => this.ctx.onmessage({ data: { naam: d.naam, buf: b } }), 1); }
  terminate() { this.dood = true; }
}
const T = [], toets = (naam, f) => T.push([naam, f]);
const naadMesh = () => samen(LIJF, ...FLAP), naad = () => glb([naadMesh()]), BL = { asset: { version: "2.0", generator: "Khronos glTF Blender I/O v5.3.43" } };
const GOED = "1 hidden part in this file, 0 after merging doubled points", FOUT = "Automatic Weights will probably fail on this mesh", EERST = "Merge the doubled points first";
toets("1a verborgen delen alleen door dubbele punten: de telling na samenvoegen beslist, de stap samenvoegen blijft", async () => {
  const a = await pagina().sleep("a.glb", glb([naadMesh()], BL)); A.equal(a.kop, GOED); A.doesNotMatch(a.uitleg, /probably fail|no hidden/);
  A.match(a.uitleg, /As the file is now, 1 part cannot see the nearest bone\. After merging doubled points: 0 hidden parts\./); A.match(a.uitleg, /Did you download this model\? Then your Blender scene probably has the doubled points too, and Automatic Weights can fail: start with step 1\. Already merged them in Blender\? Then the export split the seams again: go to step 2\./);
  A.equal(a.stappen[0], "Merge the doubled points"); A.match(a.tekst[0], /Zero\? Then the export made them, and you can go to the next step\./); A.equal(a.stappen[1], "Check the bones");
});
toets("1b na samenvoegen nog verborgen delen: dan pas 'probably fail', met beide tellingen", async () => {
  const a = await pagina().sleep("a.glb", glb([samen(LIJF, ...FLAP, KNOOP)])); A.equal(a.kop, FOUT); A.match(a.uitleg, /As the file is now, 2 parts cannot see the nearest bone\. After merging doubled points: 1 hidden part\./);
  A.equal(a.stappen[0], "Merge the doubled points"); A.equal(a.stappen[1], "Separate the loose parts");
});
toets("1c vinkje staat vooraf aan bij een bestand uit Blender, uit bij een ander, en is om te zetten", async () => {
  let p = pagina(); await p.sleep("a.glb", glb([naadMesh()], BL)); A.equal(p.ids.eigen.checked, true); A.equal(p.ids.eigenrij.hidden, false);
  let b = p.vink(false); A.equal(b.kop, FOUT); A.match(b.uitleg, /After merging doubled points: 0 hidden parts\./); A.equal(b.stappen[0], "Merge the doubled points");
  p = pagina(); const a = await p.sleep("a.glb", naad()); A.equal(p.ids.eigen.checked, false); A.equal(a.kop, FOUT); A.equal(a.stappen[0], "Merge the doubled points"); A.doesNotMatch(a.uitleg, /Already merged/);
  b = p.vink(true); A.equal(b.kop, GOED); A.equal(b.stappen[0], "Merge the doubled points");
  await p.sleep("a.obj", obj(samen(LIJF))); A.equal(p.ids.eigenrij.hidden, true);
});
toets("1d .obj met dubbele punten: die zijn echt, dus geen woord over de export", async () => { const a = await pagina().sleep("a.obj", obj(samen(LIJF, vel([-0.3, -0.2, 0.51], [0.45, -0.2, 0.51], [0.45, 0.2, 0.51], [-0.3, 0.2, 0.51]), vel([0.45, -0.2, 0.51], [0.8, -0.2, 0.51], [0.8, 0.2, 0.51], [0.45, 0.2, 0.51])))); A.equal(a.kop, EERST); A.doesNotMatch(a.uitleg + a.tekst.join(), /export split|export made/); });
toets("1e punten zonder gewicht in het bestand: de binding is mislukt, dat staat er", async () => {
  const heel = Object.assign(naadMesh(), { bot: () => 0 }), stuk = Object.assign(naadMesh(), { bot: (k) => (k < 8 ? 0 : 2) }); // 2 = neutral_bone
  let a = await pagina().sleep("a.glb", glb([heel], BL)); A.equal(a.kop, GOED); A.match(a.uitleg, /Every point in this file already has a weight\./);
  a = await pagina().sleep("a.glb", glb([stuk], BL)); A.equal(a.kop, EERST); A.match(a.uitleg, /In this file, 8 points have no weight, so the last parenting failed at least in part\./); A.doesNotMatch(a.uitleg, /Already merged/);
  a = await pagina().sleep("a.glb", glb([naadMesh()], BL)); A.doesNotMatch(a.uitleg, /weight, so/);
});
toets("2 uitleg hoe je het bestand maakt", () => {
  const h = HTML.replace(/<[^>]+>/g, "").replace(/&gt;/g, ">").replace(/\s+/g, " ");
  A.ok(h.includes("How to make the file: in Blender, select the mesh and its armature and choose File > Export > glTF 2.0. Under Include, tick Selected Objects.")); A.doesNotMatch(h, /undo the failed/);
});
toets("3a mesh zonder huid telt mee als er botten zijn: mislukte binding, en na Ctrl+Z", async () => {
  for (const mesh of [Object.assign(samen(LIJF, KNOOP), { los: true, bot: () => 2 }), Object.assign(samen(LIJF, KNOOP), { los: true })]) {
    const a = await pagina().sleep("a.glb", glb([Object.assign(mesh, { skelet: true })])); A.equal(a.kop, FOUT); A.match(a.cijfers, /with bones/); A.match(a.cijfers, /16 points/); A.doesNotMatch(a.cijfers, /Not checked/);
    if (mesh.bot) A.match(a.uitleg, /In this file, 16 points have no weight/);
  }
  const b = await pagina().sleep("a.glb", glb([samen(LIJF), Object.assign(samen(doos([0, 0, 0.55], 0.02)), { los: true })])); A.match(b.cijfers, /2 meshes/);
});
toets("3b meshes die aan een los bot hangen worden gemeld", async () => {
  const a = await pagina().sleep("a.glb", glb([samen(LIJF), Object.assign(samen(doos([3, 0, 0])), { aanBot: true, naam: "Head" }), Object.assign(samen(doos([4, 0, 0])), { aanBot: true, naam: "Leg" })]));
  A.match(a.cijfers, /Not checked: 2 meshes that hang on a single bone and get no weights \(Head, Leg\)\./); A.equal(a.kop, "We found no hidden parts in the meshes we could check");
});
toets("4a geen verborgen delen: botten staan bovenaan en de tekst wijst daarheen", async () => {
  const p = pagina(), a = await p.sleep("a.glb", glb([{ P: samen(LIJF).P, T: samen(LIJF).T.map((t) => t.slice().reverse()) }]));
  A.match(a.uitleg, /see step 1/); A.doesNotMatch(a.uitleg, /last step/); A.equal(a.stappen[0], "Check the bones"); A.ok(a.stappen.includes("Turn the faces outwards"));
});
toets("4b knoop op een lijf als .obj krijgt de raad om te splitsen", async () => {
  const p = pagina(), a = await p.sleep("a.obj", obj(samen(LIJF, KNOOP)));
  A.equal(a.stappen[1], "Separate the loose parts"); A.match(a.tekst[1], /This mesh has 2 loose parts\. We found none that is blocked, but this fix is quick, and it worked on both models we made for this error\./);
});
toets("4c een deel: geen raad om te splitsen", async () => { const a = await pagina().sleep("a.obj", obj(samen(LIJF))); A.ok(!a.stappen.includes("Separate the loose parts")); });
toets("5 stap splitsen telt de delen na samenvoegen", async () => {
  const a = await pagina().sleep("a.glb", glb([samen(LIJF, ...FLAP, KNOOP)])); // 4 delen, na samenvoegen: lijf, flap, knoop
  const s = a.tekst[a.stappen.indexOf("Separate the loose parts")]; A.match(s, /After merging, this mesh has 3 loose parts\./); A.match(s, /every part of this file can see a bone once it stands alone/);
});
toets("6 controle op lege punten en uitleg over de volgorde", () => {
  const h = HTML.replace(/<[^>]+>/g, "").replace(/&gt;/g, ">").replace(/\s+/g, " ");
  A.ok(h.includes("No error does not mean that every point has a weight. In Edit Mode, in vertex select, choose Select > Select All by Trait > Ungrouped Vertices. Nothing selected is what you want."));
  A.ok(h.includes("The order follows your file, so it can differ from our guide."));
});
toets("7 schermlezer: de uitslag krijgt de focus", async () => { A.match(HTML, /<h2 id="kop" tabindex="-1">/); const p = pagina(); await p.sleep("a.glb", naad()); A.equal(p.ids.kop.gefocust, 1); });
const STUK = "This .stl file is damaged or cut off. Try exporting it again.";
toets("8a kapotte .stl", async () => {
  const m = samen(LIJF), b = stl(m), t = stlTekst(m);
  for (const [n, x] of [["afgekapt", b.subarray(0, b.length - 70)], ["extra bytes", Buffer.concat([b, Buffer.alloc(7)])], ["tekst halverwege", Buffer.from(t.slice(0, t.length * 0.6 | 0))], ["tekst op een vlakgrens", Buffer.from(t.slice(0, t.indexOf("endfacet", 400) + 9))], ["kort", Buffer.from([1, 2, 3])], ["leeg", Buffer.alloc(0)]]) { const a = await pagina().sleep("a.stl", x); A.equal(a.uit, false, n); A.equal(a.stand, STUK, n); }
  for (const x of [b, Buffer.from(t)]) A.equal((await pagina().sleep("a.stl", x)).uit, true);
});
const VEEL = "This model has more than 500,000 triangles, too many for this page. Export only the mesh that fails.";
toets("8b te veel driehoeken: stoppen voor het rekenen (nepbestanden met alleen een grote telling)", async () => {
  const s = Buffer.alloc(84 + 500001 * 50); s.writeUInt32LE(500001, 80); A.equal((await pagina(EchteWerker).sleep("a.stl", s)).stand, VEEL);
  const js = { asset: { version: "2.0" }, nodes: [{ mesh: 0 }], meshes: [{ primitives: [{ attributes: { POSITION: 0 }, indices: 1 }] }], accessors: [{ count: 9, componentType: 5126, type: "VEC3" }, { count: 1800000, componentType: 5125, type: "SCALAR" }] };
  A.equal((await pagina(EchteWerker).sleep("a.glb", glb([Object.assign(samen(LIJF), { los: true })], js))).stand, VEEL);
  A.equal((await pagina(EchteWerker).sleep("a.obj", Buffer.concat([Buffer.from("v 0 0 0\nv 1 0 0\nv 0 1 0\n"), Buffer.from("f 1 2 3\n".repeat(500001))]))).stand, VEEL);
});
toets("8c te groot bestand: melding zonder het te openen", async () => {
  const p = pagina(), nep = (naam, mb) => p.sleep(naam, Buffer.alloc(0), mb * 1048576);
  A.match((await nep("a.glb", 400)).stand, /This file is over 150 MB\./); A.match((await nep("a.obj", 90)).stand, /This file is over 60 MB\./); A.deepEqual(p.open, []);
});
const nepWerker = (gedrag) => class { constructor() { this.levend = true; gedrag(this); } postMessage() {} terminate() { this.levend = false; } };
toets("8d werker valt om na de start: niet nog eens op de pagina rekenen", async () => {
  const p = pagina(nepWerker((w) => { setTimeout(() => w.onmessage({ data: { start: true } }), 5); setTimeout(() => w.onerror({ preventDefault() {} }), 20); }));
  const a = await p.sleep("a.glb", naad()); A.equal(a.uit, false); A.match(a.stand, /stopped halfway/);
});
toets("8e werker start nooit: dan wel op de pagina rekenen", async () => {
  const p = pagina(nepWerker((w) => { setTimeout(() => w.onerror({ preventDefault() {} }), 5); })); A.equal((await p.sleep("a.glb", naad())).uit, true);
});
toets("8f de echte werker geeft dezelfde uitslag; zonder werker stopt de pagina al bij 100.000 driehoeken", async () => {
  A.equal((await pagina(EchteWerker).sleep("a.glb", glb([naadMesh()], BL))).kop, GOED); A.equal((await pagina(EchteWerker).sleep("a.stl", Buffer.alloc(5))).stand, STUK);
  const s = Buffer.alloc(84 + 100001 * 50); s.writeUInt32LE(100001, 80); A.match((await pagina().sleep("a.stl", s)).stand, /more than 100,000 triangles/);
});
toets("9 Click Bind met prijs en grens, zonder utm, en meten zonder bestandsnaam", async () => {
  const h = HTML.replace(/<[^>]+>/g, "").replace(/\s+/g, " ");
  A.ok(h.includes("Rather not do the voxel copy by hand? We make Click Bind ($14.99), a Blender add-on with a button that does it for you. Your character needs a rig that already fits. On 98 test characters, a usable start came out on 45 with Click Bind, 40 with a voxel copy and 30 with the free add-on Surface Heat Diffuse Skinning. We used eight of these characters while building Click Bind. On the other 90, it was 37, 35 and 26. Surface Heat came closer to the original weights on 49 of the 98, Click Bind on 44, so try the free steps first."));
  A.doesNotMatch(HTML, /utm_/); const p = pagina(); await p.sleep("geheime-naam.glb", naad());
  A.equal(JSON.stringify(p.metingen), JSON.stringify([["bone-heat-check-klaar", { soort: "glb", botten: "ja", verborgen: "ja", nasamenvoegen: "nee" }]]));
});
toets("9b nergens dat Click Bind beter is; laatste stap noemt altijd de voxelkopie en Surface Heat, gratis", async () => {
  const code = HTML + fs.readFileSync(path.join(__dirname, "advies.js"), "utf8"); A.doesNotMatch(code, /Click Bind[^<"]*better|better[^<"]*Click Bind/i);
  for (const [n, b] of [["a.glb", naad()], ["a.glb", glb([samen(LIJF, KNOOP)])], ["a.obj", obj(samen(LIJF))]]) {
    const p = pagina(), a = await p.sleep(n, b);
    A.equal(a.stappen.at(-1), "Still failing? Two free ways that go further"); A.match(a.tekst.at(-1), /voxel copy[^]*Surface Heat Diffuse Skinning/);
    const links = p.ids.stappen.kinderen.at(-1).kinderen.at(-1).kinderen.flatMap((q) => q.kinderen).map((q) => q.href).filter(Boolean);
    A.deepEqual(links, ["/click-bind/gids/bone-heat-weighting-failed/#voxel", "https://github.com/meshonline/Surface-Heat-Diffuse-Skinning"]);
  }
});
toets("10 gespiegelde mesh: eerst de schaal toepassen", async () => {
  const a = await pagina().sleep("a.glb", glb([Object.assign(samen(LIJF), { los: true, node: { scale: [-1, 1, 1] } })])); const i = a.stappen.indexOf("Turn the faces outwards"); A.ok(i >= 0); A.match(a.tekst[i], /Apply the scale first: Ctrl\+A > Scale\./);
});
toets("11 .fbx en .blend: zeggen wat te doen; geen accept-lijst; .stl krijgt geen zin over .glb", async () => {
  A.match((await pagina().sleep("a.fbx", Buffer.from("x"))).stand, /Open it in Blender and choose File > Export > glTF 2\.0\./); A.doesNotMatch(HTML, /accept=/);
  A.doesNotMatch((await pagina().sleep("a.obj", obj(samen(LIJF, LIJF)))).weten, /\.glb/);
});
const RIDDER = fs.readFileSync(path.join(__dirname, "sample-knight.glb")), blob = (p) => ({ ok: true, blob: async () => ({ size: RIDDER.length, arrayBuffer: async () => p.naar(RIDDER) }) });
toets("14a voorbeeldknop: 20 verborgen delen, 0 na samenvoegen, vinkje uit, eigen meting", async () => {
  const gevraagd = [], p = pagina(null, async (u) => { gevraagd.push(u); return blob(p); }); p.ids.proef.bij.click(); await p.wacht();
  A.deepEqual(gevraagd, ["sample-knight.glb"]); A.equal(p.ids.uit.hidden, false); A.equal(p.ids.eigen.checked, false); A.equal(p.ids.kop.textContent, FOUT); A.match(p.ids.uitleg.textContent, /As the file is now, 20 parts cannot see the nearest bone\. After merging doubled points: 0 hidden parts\./);
  A.deepEqual(p.metingen.map((m) => m[0]), ["bone-heat-check-proef"]);
});
toets("14b eigen bestand wint altijd van een voorbeeld dat nog laadt, ook als dat laden mislukt", async () => {
  for (const lukt of [true, false]) {
    let los; const p = pagina(null, () => new Promise((goed, fout) => { los = () => (lukt ? goed(blob(p)) : fout(new Error("weg"))); }));
    p.ids.proef.bij.click(); const a = await p.sleep("a.obj", obj(samen(LIJF))); los(); await new Promise((r) => setTimeout(r, 400)); await p.wacht();
    A.equal(p.ids.kop.textContent, a.kop); A.match(p.ids.cijfers.textContent, /8 points/); A.equal(p.ids.stand.textContent, ""); A.deepEqual(p.metingen.map((m) => m[0]), ["bone-heat-check-klaar"]);
  }
});
toets("14c voorbeeld niet te laden: nette melding, oude uitslag weg", async () => {
  for (const haal of [async () => ({ ok: false }), async () => { throw new Error("geen net"); }]) { const p = pagina(null, haal); await p.sleep("a.obj", obj(samen(LIJF))); p.ids.proef.bij.click(); await p.wacht(); A.equal(p.ids.uit.hidden, true); A.match(p.ids.stand.textContent, /The sample could not be loaded/); }
});
toets("15 deelbeeld en voorbeeldbestand zijn er, op de plek waar de pagina ze zoekt", () => {
  A.ok(HTML.includes('property="og:image" content="https://dortus.com/click-bind/bone-heat-check/og-bone-check.jpg"')); const j = fs.readFileSync(path.join(__dirname, "og-bone-check.jpg")); A.equal(j.readUInt16BE(0), 0xffd8); A.equal(RIDDER.length, 175840);
});
toets("12 pagina past in dortus.com en is vindbaar (live sinds 24 dec, dus zonder noindex)", () => {
  A.doesNotMatch(HTML, /noindex/);
  for (const s of ['href="/styles.css"', 'class="site-header"', 'class="site-footer"', "https://dortus.com/click-bind/bone-heat-check/", "Content-Security-Policy", "<title>Free Bone Heat Weighting check for your Blender mesh</title>", 'class="skip-link"', '<script defer src="/utm-door.js"></script>']) A.ok(HTML.includes(s), s);
  const css = fs.readFileSync(path.join(__dirname, "pagina.css"), "utf8").replace(/\/\*[\s\S]*?\*\//g, ""); for (const m of css.matchAll(/(^|\})\s*([^{}@]+)\{/g)) for (const s of m[2].split(",")) A.ok(s.trim().startsWith(".bhc"), s);
});
toets("13 de acht bestanden uit de exportproef in Blender 5.3 (exportproef-samenvatting.json)", () => {
  const S = JSON.parse(fs.readFileSync(path.join(__dirname, "exportproef-samenvatting.json"), "utf8")), advies = require("./advies.js"); A.equal(S.bestanden.length, 8);
  const V = require("./exportproef-check.js").oordeel; for (const b of S.bestanden) A.deepEqual(V(b, advies(b.meting)), [], b.bestand);
});
(async () => { let mis = 0; for (const [n, f] of T) { try { await f(); console.log("ok   " + n); } catch (e) { mis++; console.log("FOUT " + n + "\n       " + String(e.message).split("\n").slice(0, 3).join(" ").slice(0, 170)); } } console.log(`${T.length - mis} van ${T.length} goed`); process.exitCode = mis ? 1 : 0; })();
