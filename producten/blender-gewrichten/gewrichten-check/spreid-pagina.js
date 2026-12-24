/* De tweede uitslag op de pagina: hetzelfde figuur met de benen uit elkaar. pagina.js laadt dit alleen als de schakelaar aan staat.
 *   start(naam, buf, meting, mm, teken)  na de eerste uitslag; rekent in een eigen werker
 *   toon(mm)                             bij de schuif
 *   stop()                               bij een nieuw bestand */
"use strict";
window.SpreidPagina = (function () {
  const GEDULD = 180; // seconden
  let blok = null, werker = null, klok = 0, nu = null; // nu = {meting, teken, proef}
  const maak = (tag, tekst, id) => { const e = document.createElement(tag); if (tekst) e.textContent = tekst; if (id) e.id = id; return e; };
  const NAAM = { KNEE: ["knee", "knees"], HIP: ["hip", "hips"] };
  function namen(lijst) { // ["L KNEE", "R KNEE", "L HIP"] wordt "both knees and the left hip"
    const uit = [];
    for (const s of ["KNEE", "HIP"]) { const k = lijst.filter((n) => n.endsWith(s)); if (k.length === 2) uit.push("both " + NAAM[s][1]); else if (k.length) uit.push(`the ${k[0][0] === "L" ? "left" : "right"} ${NAAM[s][0]}`); }
    return uit.join(" and ");
  }
  function bouw() {
    if (blok) return;
    const b = { doos: maak("section", "", "benen"), kop: maak("h3", "", "benenkop"), stand: maak("p", "", "benenstand"), knop: maak("button", "Stop this second try", "benenstop"), wat: maak("div"), zin: maak("p"), rest: maak("p"), beeld: maak("canvas"), onder: maak("figcaption"), stappen: maak("ol"), stand2: maak("p"), hoe: maak("p") };
    b.doos.setAttribute("aria-labelledby", "benenkop");
    b.stand.setAttribute("role", "status");
    b.knop.type = "button"; b.knop.className = "btn btn-line";
    b.knop.addEventListener("click", () => { stop(); blok.doos.hidden = false; einde("With the legs apart: stopped", "You stopped the second try. The result above still stands."); });
    b.beeld.width = 760; b.beeld.height = 860; b.beeld.setAttribute("role", "img");
    const twee = maak("div"), fig = maak("figure"), kant = maak("div");
    twee.className = "twee"; fig.append(b.beeld, b.onder); kant.append(maak("strong", "How to do this in Blender"), b.stappen); twee.append(fig, kant);
    b.wat.append(b.zin, b.rest, twee, b.stand2, b.hoe);
    b.doos.append(b.kop, b.stand, b.knop, b.wat);
    document.getElementById("tip").before(b.doos);
    blok = b;
  }
  function klaar() { if (werker) werker.terminate(); werker = null; clearInterval(klok); klok = 0; }
  function stop() { klaar(); nu = null; if (blok) blok.doos.hidden = true; }
  function einde(kop, zin) { blok.kop.textContent = kop; blok.stand.textContent = zin; blok.knop.hidden = true; blok.wat.hidden = true; }
  const meet = (uitslag) => { if (window.umami) window.umami.track("gewrichten-check-benen", { uitslag }); }; // alleen de soort uitslag

  function start(naam, buf, meting, mm, teken) {
    stop();
    if (!Spreid.nodig(meting, GewrichtenCheck.oordeel(meting, mm))) return;
    let w; try { w = new Worker("werker-spreid.js"); } catch (e) { return; } // zonder werker zou de pagina vastlopen; dan liever geen tweede uitslag
    bouw();
    werker = w; nu = { meting, teken, proef: null };
    blok.doos.hidden = false; blok.wat.hidden = true; blok.knop.hidden = false;
    blok.kop.textContent = "Would it help to spread the legs?";
    blok.stand.textContent = "Trying the same character with the legs apart. You can keep using this page.";
    const t0 = Date.now(), mis = () => { klaar(); einde("With the legs apart: no result", "The second try did not finish on this device. The result above still stands."); };
    klok = setInterval(() => { if (werker === w && Date.now() - t0 > GEDULD * 1000) mis(); }, 1000);
    w.onerror = (e) => { e.preventDefault(); if (werker === w) mis(); };
    w.onmessage = (e) => {
      if (werker !== w) return; // een laat antwoord van een vorig bestand
      const d = e.data;
      if (d.stap) { blok.knop.textContent = `Stop this second try (step ${d.stap} of ${d.van})`; return; }
      klaar();
      if (!d.uit) return mis();
      if (d.uit.soort === "kan-niet") return stop();
      if (d.uit.soort === "stof") { einde("With the legs apart: we can't tell", `Cloth still joins or stretches between the legs, even ${Spreid.HOEKEN.at(-1)} degrees apart: a long coat, a long skirt or very wide trousers. This check can't predict what Pro does then, so don't count on extra joints with this outfit.`); return meet("stof"); }
      nu.proef = d.uit;
      meet(toon(+document.getElementById("hoogte").value * 10) ? "winst" : "niets");
    };
    w.postMessage({ naam, buf });
  }

  function toon(mm) { // true als het echt scheelt
    if (!nu || !nu.proef) return false;
    const p = nu.proef, h = p.hoek, t = Spreid.tweede(nu.meting, p, mm, GewrichtenCheck.oordeel), cm = mm / 10;
    if (!t.winst) {
      einde("With the legs apart: no real difference", `We also tried this character with the legs ${Spreid.HOEKEN.slice(0, -1).join(", ")} and ${Spreid.HOEKEN.at(-1)} degrees apart. At ${cm} cm the check sees ${t.n > t.n0 ? "only one extra joint" : "no extra joints"}, so we don't suggest it.`);
      return false;
    }
    blok.knop.hidden = true; blok.wat.hidden = false;
    blok.kop.textContent = `With the legs ${h} degrees apart: likely ${t.n} of 9`;
    blok.stand.textContent = `Standing straight it was ${t.n0} of 9. Spread the legs first and Pro will likely add ${namen(t.erbij)}.`;
    blok.zin.textContent = "Each leg turns outward by that angle. The neck, shoulders and elbows keep the result above.";
    blok.rest.textContent = t.nogNiet.length ? `Probably still skipped: ${namen(t.nogNiet)}.` : ""; blok.rest.hidden = !t.nogNiet.length;
    blok.beeld.setAttribute("aria-label", `Outline of your character with each leg turned ${h} degrees outward, with nine joint spots. ${t.n} are likely.`);
    blok.onder.textContent = `The same character, each leg ${h} degrees outward. Green: likely. White with a cross: probably skipped.`;
    nu.teken(blok.beeld, p.fijn, t.uit);
    blok.stappen.textContent = "";
    for (const s of [
      "Import and scale your character. Click the rig, switch to Pose Mode and press Numpad 1 for the front view.",
      `Click the left thigh bone (J_Bip_L_UpperLeg). Press R, type ${h} and press Enter. If the foot moves inward, undo and type -${h}.`,
      "Click the foot bone of that leg (J_Bip_L_Foot) and turn it back by the same amount, so the sole is flat again.",
      "Do the same on the other leg, with the opposite signs.",
      "Go back to Object Mode and select the body. You don't need to apply the pose.",
      "Click Make watertight, then Figure from rig.",
    ]) blok.stappen.append(maak("li", s));
    blok.stand2.textContent = `Your print will stand like this: each foot about ${Math.round(p.opzij * mm)} mm further out at ${cm} cm. ` + (p.kleiner.length ? `The check already sees the same knees and hips at ${p.kleiner.join(" and ")} degrees. We suggest ${h} for a clearer gap.` : `At a smaller angle the check saw fewer joints.`);
    blok.hoe.textContent = "This second result is less sure than the first. We compared the check with Pro on characters that stand straight, not on ones with their legs apart.";
    return true;
  }
  return { start, toon, stop };
})();
