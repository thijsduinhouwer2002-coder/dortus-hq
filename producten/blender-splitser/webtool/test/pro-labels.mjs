// Split Pro: labels engraved on both cut faces. Runs tools/split/knip.js (repo dortus, tak splitpro-plus) in Node.
// Gebruik: KNIP=file:///pad/naar/dortus/tools/split/knip.js node pro-labels.mjs [zwaard.stl]
// Toetst: elke verbinding een label, delen blijven waterdicht, label leesbaar van buiten (niet gespiegeld),
// label raakt geen pengat, zonder Pro geen label.
import Module from 'manifold-3d';
import fs from 'fs';
const K = await import(process.env.KNIP || new URL('../../../../../dortus/tools/split/knip.js', import.meta.url).href);
const wasm = await Module(); wasm.setup();
const { Manifold } = wasm;
let fail = 0;
const ok = (c, msg) => { console.log((c ? 'OK   ' : 'FOUT ') + msg); if (!c) fail++; };
const watertight = (m) => { const s = m.status(); return (s === 'NoError' || s === 0 || (s && s.value === 0)) && m.genus() >= 0; };

// 1. Staaf 40 x 40 x 300 mm langs Z op een bed van 180: één snede, twee delen
{
  const bar = Manifold.cube([40, 40, 300]);
  const free = await K.splitModel(wasm, bar, [180, 180, 180], {});
  const r = await K.splitModel(wasm, bar, [180, 180, 180], { labels: true });
  ok(r.parts.length === 2 && r.joins.length === 1, `staaf: 2 delen, 1 verbinding (${r.parts.length}, ${r.joins.length})`);
  ok(r.labelCount === 1, `staaf: 1 label (${r.labelCount})`);
  ok(free.labelCount === 0, 'zonder labels-optie: 0 labels');
  const [p1, p2] = r.parts.map((p) => p.original);
  const lo = p1.boundingBox().min[2] < p2.boundingBox().min[2] ? p1 : p2, hi = lo === p1 ? p2 : p1;
  const fl = [free.parts[0].original, free.parts[1].original];
  const vfree = fl[0].volume() + fl[1].volume(), vlab = p1.volume() + p2.volume();
  ok(vlab < vfree - 5, `staaf: er is materiaal weggegraveerd (${(vfree - vlab).toFixed(1)} mm3)`);
  ok(watertight(p1) && watertight(p2), 'staaf: beide delen waterdicht na graveren');
  const t = lo.boundingBox().max[2];
  // engraved area = full section minus section 0.3 mm inside; "1-2": the "2" has more area than the "1"
  const holeArea = (part, z, full) => {
    const cut = wasm.CrossSection.difference(part.slice(full), part.slice(z));
    const polys = cut.toPolygons();
    let left = 0, right = 0;
    const cx = 20; // centre of the bar; pins avoided so the label sits off centre, use the label's own box
    const bb = cut.bounds(); const mid = (bb.min[0] + bb.max[0]) / 2;
    for (const poly of polys) {
      let a = 0, sx = 0;
      for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const c = poly[j][0] * poly[i][1] - poly[i][0] * poly[j][1]; a += c; sx += (poly[j][0] + poly[i][0]) * c; }
      a /= 2; const x = sx / (6 * a || 1);
      if (x > mid) right += Math.abs(a); else left += Math.abs(a);
    }
    return { left, right, area: cut.area() };
  };
  const L = holeArea(lo, t - 0.3, t - 2), H = holeArea(hi, t + 0.3, t + 2);
  ok(L.area > 5 && H.area > 5, `staaf: label op beide snijvlakken (${L.area.toFixed(1)} en ${H.area.toFixed(1)} mm2)`);
  // bottom part: face looks up (+Z), seen from above x runs to the right, so the "2" (more area) is at +x
  ok(L.right > L.left, `onderdeel: label leesbaar van boven ("2" rechts: ${L.right.toFixed(1)} > ${L.left.toFixed(1)})`);
  // top part: face looks down (-Z), seen from below x is mirrored, so the "2" sits at -x in model coordinates
  ok(H.left > H.right, `bovendeel: label leesbaar van onder ("2" links in modelmaat: ${H.left.toFixed(1)} > ${H.right.toFixed(1)})`);
  // label stays clear of pin holes: slicing the free part (holes only) and the labelled part at the same depth
  // must give the same holes plus a label that does not overlap them
  const holesOnly = wasm.CrossSection.difference(fl.find((m) => m.boundingBox().min[2] < 1).slice(t - 2), fl.find((m) => m.boundingBox().min[2] < 1).slice(t - 0.3));
  const labOnly = wasm.CrossSection.difference(lo.slice(t - 0.3), lo.slice(t - 0.3)); // empty, sanity
  const engraved = wasm.CrossSection.difference(lo.slice(t - 2), lo.slice(t - 0.3));
  const overlap = wasm.CrossSection.intersection([wasm.CrossSection.difference(engraved, holesOnly).offset(0.5, 'Round'), holesOnly]).area();
  ok(labOnly.isEmpty() && overlap < 0.5, `label raakt geen pengat (overlap ${overlap.toFixed(2)} mm2 met 0,5 mm rand)`);
}

// 1b. Smal staafje 10 x 10 x 300: wel een pen, geen plek voor een label; geen crash, verbinding genoemd
{
  const r = await K.splitModel(wasm, Manifold.cube([10, 10, 300]), [180, 180, 180], { labels: true });
  ok(r.joins.length === 1 && r.labelCount === 0 && r.unlabelled.join() === '1-2', `smal staafje: 0 labels, verbinding 1-2 genoemd (${r.labelCount}, ${r.unlabelled})`);
  ok(r.parts.every((p) => watertight(p.original)), 'smal staafje: delen waterdicht');
}

// 2. Echt model (zwaard 1030 mm) met pennen en met magneten
const stl = process.argv[2];
if (stl && fs.existsSync(stl)) {
  const buf = fs.readFileSync(stl);
  const m = K.toManifold(wasm, K.parseSTL(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.length)));
  for (const extra of [{}, { magnets: true }, { magnets: true, flat: true }]) {
    const r = await K.splitModel(wasm, m, [256, 256, 256], { labels: true, ...extra });
    const tag = JSON.stringify(extra);
    ok(r.labelCount === r.joins.length, `zwaard ${tag}: ${r.labelCount} labels voor ${r.joins.length} verbindingen (${r.parts.length} delen) ${r.notes.join(' ')}`);
    ok(r.parts.every((p) => watertight(p.onBed)), `zwaard ${tag}: alle delen waterdicht`);
    if (process.env.UIT) {
      fs.mkdirSync(process.env.UIT, { recursive: true });
      r.parts.forEach((p, i) => fs.writeFileSync(`${process.env.UIT}/zwaard${extra.magnets ? '-mag' : ''}${extra.flat ? '-plat' : ''}_${i + 1}.stl`, Buffer.from(K.meshToSTL(p.onBed))));
    }
  }
}
console.log(fail ? `${fail} FOUT` : 'alles OK');
process.exit(fail ? 1 : 0);
