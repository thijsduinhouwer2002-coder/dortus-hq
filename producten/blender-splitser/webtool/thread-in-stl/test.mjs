// Node test for /tools/thread-in-stl/: makes the same shapes the page downloads and checks them.
// DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OUT=/pad/uit node test.mjs
import fs from "fs";
const D = process.env.DORTUS, OUT = process.env.OUT || "uit";
const Module = (await import(process.env.MF)).default;
const { addThread, exampleBlock, manifoldToTris, trisToSTL, SIZES } = await import(`${D}/tools/thread-in-stl/draadstl.js`);
const w = await Module(); w.setup();
fs.mkdirSync(OUT, { recursive: true });
let bad = 0;
const ok = (c, t) => { console.log(`${c ? "GOED" : "FOUT"}  ${t}`); if (!c) bad++; };
const block = exampleBlock(w);
const tris = manifoldToTris(block);
const V0 = block.volume();
const ring = (m, z, r0) => { // radius of the material ring at height z around the axis (0,0): smallest distance to any hole wall
  const sl = m.slice(z); const polys = sl.toPolygons(); let best = Infinity;
  for (const poly of polys) for (const [x, y] of poly) { const rr = Math.hypot(x, y); if (rr < r0 && rr < best) best = rr; }
  return best;
};
const cases = [
  { face: "top", kind: "hole", size: "M8", length: 10, clearance: 0.2 },
  { face: "top", kind: "hole", size: "M3", length: 6, clearance: 0.1 },
  { face: "front", kind: "hole", size: "M6", length: 8, clearance: 0.2 },
  { face: "top", kind: "hole", size: "M10", length: 0, clearance: 0.2, through: true },
  { face: "top", kind: "stud", size: "M8", length: 12, clearance: 0 },
  { face: "right", kind: "stud", size: "M6", length: 10, clearance: 0 },
  { face: "bottom", kind: "hole", size: "M5", length: 8, clearance: 0.15 },
];
for (const c of cases) {
  const r = addThread(w, block, tris, c);
  const tag = `${c.face}_${c.kind}_${c.size}${c.through ? "_door" : ""}`;
  fs.writeFileSync(`${OUT}/${tag}.stl`, Buffer.from(trisToSTL(manifoldToTris(r.out))));
  const s = SIZES[c.size];
  ok(r.parts === 1, `${tag}: één deel (${r.parts})`);
  if (c.kind === "hole") {
    ok(r.after < V0, `${tag}: volume omlaag (${(V0 - r.after).toFixed(1)} mm3 eraf)`);
    ok(r.genusAfter === r.genusBefore + (c.through ? 1 : 0), `${tag}: genus ${r.genusBefore} -> ${r.genusAfter} (${c.through ? "door" : "blind"})`);
  } else {
    ok(r.after > V0, `${tag}: volume omhoog`);
    ok(r.genusAfter === r.genusBefore, `${tag}: geen gat erbij`);
    ok(r.miss === 0, `${tag}: pen staat helemaal op het model`);
  }
  // measure on the top side: slice the result at mid depth (hole) or mid stud (stud) and check radii
  if (c.face === "top") {
    if (c.kind === "hole") {
      const z = 16 - Math.min(5, (c.length || 16) / 2);
      // smallest radius of the hole wall = nut minor radius (minor + clearance), largest = major + clearance
      const sl = r.out.slice(z).toPolygons(); let mn = Infinity, mx = 0;
      for (const poly of sl) for (const [x, y] of poly) { const rr = Math.hypot(x, y); if (rr < s.d) { mn = Math.min(mn, rr); mx = Math.max(mx, rr); } }
      const wantMin = (s.d - 1.0825 * s.p) / 2 + c.clearance, wantMax = s.d / 2 + c.clearance;
      ok(Math.abs(mn - wantMin) < 0.05 && Math.abs(mx - wantMax) < 0.05, `${tag}: gatwand ${mn.toFixed(3)} tot ${mx.toFixed(3)} mm, verwacht ${wantMin.toFixed(3)} tot ${wantMax.toFixed(3)}`);
      if (!c.through) {
        const bb = r.tool.boundingBox();
        ok(Math.abs(16 - bb.min[2] - c.length) < 0.01, `${tag}: diepte ${(16 - bb.min[2]).toFixed(2)} mm`);
        // open at the top: the slice just under the surface has a hole in the middle
        const top = r.out.slice(15.9).toPolygons().length;
        ok(top >= 2, `${tag}: gat is open aan de bovenkant (${top} omtrekken)`);
      }
    } else {
      const bb = r.out.boundingBox();
      ok(Math.abs(bb.max[2] - 16 - c.length) < 0.01, `${tag}: pen steekt ${(bb.max[2] - 16).toFixed(2)} mm uit`);
      const sl = r.out.slice(16 + c.length / 2).toPolygons(); let mn = Infinity, mx = 0;
      for (const poly of sl) for (const [x, y] of poly) { const rr = Math.hypot(x, y); mn = Math.min(mn, rr); mx = Math.max(mx, rr); }
      const wantMin = (s.d - 1.0825 * s.p) / 2, wantMax = s.d / 2;
      ok(Math.abs(mn - wantMin) < 0.05 && Math.abs(mx - wantMax) < 0.05, `${tag}: pen ${mn.toFixed(3)} tot ${mx.toFixed(3)} mm, verwacht ${wantMin.toFixed(3)} tot ${wantMax.toFixed(3)}`);
    }
  }
  if (c.face === "front" || c.face === "right") {
    const bb = r.tool.boundingBox();
    if (c.face === "front") ok(Math.abs(bb.max[1] - bb.min[1] - (1 + c.length)) < 0.2, `${tag}: gat loopt langs y (${(bb.max[1] - bb.min[1]).toFixed(2)} mm lang)`);
    else ok(Math.abs(r.out.boundingBox().max[0] - 20 - c.length) < 0.01, `${tag}: pen steekt ${(r.out.boundingBox().max[0] - 20).toFixed(2)} mm uit langs x`);
  }
  // stud on the bolt fits in hole on the nut: stud M8 against hole M8 with clearance 0.2 must not overlap
  r.out.delete(); r.tool.delete();
}
// fit: a stud and a hole of the same size, put together, have no overlap (the clearance leaves a gap)
{
  const h = addThread(w, block, tris, { face: "top", kind: "hole", size: "M8", length: 12, clearance: 0.2 });
  const st = addThread(w, block, tris, { face: "top", kind: "stud", size: "M8", length: 10, clearance: 0 });
  // stud of block 2 flipped into the hole of block 1: stud tip down, sitting 10 mm deep from z = 16
  // turned over (rotate, not mirror: a mirror would make it a left-hand thread). Like screwing it in, try 40
  // positions along one pitch and keep the best; a real thread finds that position by turning.
  const flip = st.out.subtract(block).rotate([180, 0, 0]);
  let best = Infinity, at = 0;
  for (let i = 0; i < 40; i++) {
    const dz = (i / 40) * 1.25, ov = h.out.intersect(flip.translate([0, 0, 32 + dz])).volume();
    if (ov < best) { best = ov; at = dz; }
  }
  ok(best < 0.01, `pen M8 in gat M8 (speling 0,2): kleinste overlap ${best.toFixed(4)} mm3 (bij ${at.toFixed(3)} mm)`);
  // without clearance it is metal-on-metal: tight, so expect a small overlap from the facets (shows the test can fail)
  const h0 = addThread(w, block, tris, { face: "top", kind: "hole", size: "M8", length: 12, clearance: 0 });
  let best0 = Infinity;
  for (let i = 0; i < 40; i++) best0 = Math.min(best0, h0.out.intersect(flip.translate([0, 0, 32 + (i / 40) * 1.25])).volume());
  console.log(`      ter vergelijking zonder speling: kleinste overlap ${best0.toFixed(4)} mm3`);
}
// edge: a hole close to the side warns (rays miss the ring)
{
  const r = addThread(w, block, tris, { face: "top", kind: "hole", size: "M8", length: 8, clearance: 0.2, dx: 17 });
  ok(r.miss > 0, `gat bij de rand: waarschuwing (missers ${r.miss})`);
}
console.log(bad ? `${bad} FOUT` : "ALLES GOED");
