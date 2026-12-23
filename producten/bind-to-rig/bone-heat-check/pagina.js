"use strict";
(function () {
  const $ = (id) => document.getElementById(id), GROOT = 150 * 1024 * 1024;
  let laatste = null, beurt = 0;
  const maak = (tag, tekst) => { const e = document.createElement(tag); if (tekst) e.textContent = tekst; return e; };
  const zeg = (tekst, mis) => { $("stand").textContent = tekst; $("stand").className = mis ? "mis" : ""; };

  function reken(naam, buf, klaar) {
    const hier = () => setTimeout(() => {
      try { klaar({ uit: BoneHeat.controleer(BoneHeat.lees(naam, buf)) }); }
      catch (f) { klaar({ fout: f.netjes ? f.message : "This file could not be read. Try exporting it again as .glb." }); }
    }, 30);
    let w; // op de achtergrond, zodat de pagina blijft werken; lukt dat niet (bestand los geopend), dan gewoon hier
    try { w = new Worker("werker.js"); } catch (e) { return hier(); }
    w.onmessage = (e) => { w.terminate(); klaar(e.data); };
    w.onerror = () => { w.terminate(); hier(); };
    w.postMessage({ naam, buf });
  }
  async function pak(f) {
    if (!f) return;
    const nr = ++beurt;
    $("uit").hidden = true;
    if (f.size > GROOT) return zeg("This file is over 150 MB. Export only the mesh and the armature, without textures.", true);
    zeg("Checking " + f.name + " ...");
    let buf;
    try { buf = await f.arrayBuffer(); } catch (e) { return zeg("Your browser could not open this file.", true); }
    reken(f.name, buf, (a) => {
      if (nr !== beurt) return;
      if (a.fout) return zeg(a.fout, true);
      zeg("");
      laatste = a.uit;
      $("eigen").checked = false;
      $("eigenrij").hidden = !(a.uit.soort === "glb" && a.uit.stukken.some((s) => s.dubbel));
      toon();
      $("uit").hidden = false;
      $("kop").scrollIntoView({ block: "start" });
    });
  }
  function toon() {
    const eigen = $("eigen").checked, a = Advies(laatste, eigen);
    $("kop").textContent = a.kop;
    $("uitleg").textContent = a.uitleg;
    $("cijfers").textContent = `${laatste.stukken.length === 1 ? "1 mesh" : laatste.stukken.length + " meshes"}, ${a.delen.toLocaleString("en-US")} loose part${a.delen === 1 ? "" : "s"}, ${laatste.punten.toLocaleString("en-US")} points, ${laatste.driehoeken.toLocaleString("en-US")} triangles, ${laatste.rig ? "with bones" : "no bones"}.`;
    const ol = $("stappen"); ol.textContent = "";
    for (const s of a.stappen) {
      const li = maak("li"), ul = maak("ul");
      li.append(maak("strong", s.t), maak("span", s.w));
      s.h.forEach((h) => ul.append(maak("li", h)));
      if (s.h.length) li.append(ul);
      if (s.link) { const l = maak("a", " All seven steps are in our guide."); l.href = "https://dortus.com/click-bind/gids/bone-heat-weighting-failed/#voxel"; li.append(l); }
      ol.append(li);
    }
    const u = $("weten"); u.textContent = "";
    a.weten.forEach((t) => u.append(maak("li", t)));
    $("wetenvak").hidden = !a.weten.length;
    teken(eigen);
  }
  function teken(eigen) {
    const c = $("beeld"), x = c.getContext("2d"), op = laatste.soort === "stl" ? 2 : 1, diep = op === 2 ? 1 : 2;
    const lo = [1 / 0, 1 / 0, 1 / 0], hi = [-1 / 0, -1 / 0, -1 / 0], S = laatste.stukken.map((s) => ({ P: eigen ? s.beeld.puntenGelast : s.beeld.punten, m: (eigen ? s.blindGelast : s.blind).masker }));
    S.forEach((s) => s.P.forEach((v, i) => { const k = i % 3; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; }));
    const f = Math.min(...[0, diep].map((k) => (c.width / 2 - 40) / (hi[k] - lo[k] || 1)), (c.height - 40) / (hi[op] - lo[op] || 1));
    x.clearRect(0, 0, c.width, c.height);
    [0, 1].forEach((rood) => {
      x.fillStyle = rood ? "#d9480f" : "#8a97ad";
      const d = rood ? 4 : 2;
      S.forEach((s) => { for (let i = 0; i < s.m.length; i++) if (s.m[i] === rood) [0, diep].forEach((k, n) => {
        x.fillRect(c.width * (n ? 0.75 : 0.25) + (s.P[i * 3 + k] - (lo[k] + hi[k]) / 2) * f - d / 2, c.height / 2 - (s.P[i * 3 + op] - (lo[op] + hi[op]) / 2) * f - d / 2, d, d);
      }); });
    });
  }
  $("kies").addEventListener("change", (e) => { pak(e.target.files[0]); e.target.value = ""; });
  $("eigen").addEventListener("change", toon);
  ["dragover", "dragleave", "drop"].forEach((t) => window.addEventListener(t, (e) => {
    e.preventDefault();
    $("vak").classList.toggle("over", t === "dragover");
    if (t === "drop") pak(e.dataTransfer.files[0]);
  }));
})();
