// node test-klein.js   zelfgemaakte vormen met een bekend antwoord
"use strict";
const A = require("assert"), K = require("./kern.js"), advies = require("./advies.js"), enc = (s) => new TextEncoder().encode(s).buffer;
const HOEK = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]], VLAK = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]];
const doos = (n, m = [0, 0, 0], g = 1, vl = VLAK) => HOEK.map((h) => "v " + h.map((c, k) => m[k] + (c - 0.5) * g).join(" ")).join("\n") + "\n" + vl.map((f) => "f " + f.map((i) => i + 1 + n * 8 + "/1/1").join(" ")).join("\n") + "\n";
const doe = (t) => { const r = K.controleer(K.lees("a.obj", enc(t))); return [r.stukken[0], r]; };
let [s, r] = doe(doos(0));
A.deepEqual([s.delen, s.dubbel, s.randen.open, s.randen.veel, s.randen.tegen, s.randen.binnen, s.blind.delen], [1, 0, 0, 0, 0, 0, 0]); A.equal(advies(r).slecht, false);
[s] = doe(doos(0, [0, 0, 0], 1, VLAK.map((f) => f.slice().reverse()))); A.equal(s.randen.binnen, 1);
[s] = doe(doos(0, [0, 0, 0], 1, VLAK.slice(1))); A.equal(s.randen.open, 4); A.equal(s.randen.binnen, 0);
[s] = doe(doos(0, [0, 0, 0], 1, [VLAK[0].slice().reverse(), ...VLAK.slice(1)])); A.equal(s.randen.tegen, 4);
const m = K.lees("a.obj", enc(doos(0) + doos(1, [0, 0, 0.52], 0.02))); m.stukken[0].botten = [{ naam: "bot", a: [0, 0, -0.2], b: [0, 0, 0.2] }]; // knoopje op een doos, bot in de doos
r = K.controleer(m); s = r.stukken[0]; A.deepEqual([s.delen, s.blind.delen, s.blind.punten, s.blindGesplitst], [2, 1, 8, 0]); A.equal(advies(r).slecht, true);
A.equal(K.controleer(m, { zonderBotten: true }).stukken[0].blind.delen, 0); // bekend gebrek: zonder botten mist hij dit knoopje
[s] = doe(doos(0) + doos(1, [3, 0, 0])); A.equal(s.blind.delen, 0); // los ernaast
[s] = doe(doos(0) + doos(1)); A.equal(s.dubbel, 8); A.equal(s.randen.delen, 1); A.equal(s.randen.dubbel, 12);
[s] = doe(doos(0) + "f 1 1 2\n"); A.equal(s.driehoeken, 12);
const facet = VLAK.flatMap((f) => [[0, 1, 2], [0, 2, 3]].map((d) => d.map((i) => HOEK[f[i]])));
const ascii = "solid a\n" + facet.map((t) => "facet normal 0 0 0\nouter loop\n" + t.map((p) => "vertex " + p.join(" ")).join("\n") + "\nendloop\nendfacet").join("\n") + "\nendsolid a";
const bin = new DataView(new ArrayBuffer(84 + 50 * 12)); bin.setUint32(80, 12, true); facet.flat(2).forEach((v, i) => bin.setFloat32(96 + Math.floor(i / 9) * 50 + (i % 9) * 4, v, true));
for (const b of [enc(ascii), bin.buffer]) { const q = K.controleer(K.lees("a.STL", b)).stukken[0]; A.deepEqual([q.punten, q.driehoeken, q.delen, q.randen.open, q.randen.binnen], [8, 12, 1, 0, 0]); }
for (const [n, b] of [["a.glb", enc("geen model, wel lang genoeg")], ["a.fbx", enc("x")], ["a.obj", enc("v 0 0 0")], ["a.stl", new ArrayBuffer(3)], ["a.obj", enc("v 0 0 0\nv 1 0 0\nf 1 2 9")]]) A.throws(() => K.lees(n, b), (e) => e.netjes === true, n);
console.log("test-klein: alles goed");
