/* Zet de meting om in gewone taal. Los van de pagina, zodat het in node te testen is. */
(function (root, maak) {
  if (typeof module === "object" && module.exports) module.exports = maak();
  else root.Advies = maak();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  const g = (n) => n.toLocaleString("en-US"), mv = (n, e, m) => g(n) + " " + (n === 1 ? e : m || e + "s");
  // eigen: de gebruiker heeft het bestand zelf uit Blender geexporteerd; dubbele punten langs naden zijn dan van de export
  return function advies(r, eigen) {
    const som = (f) => r.stukken.reduce((a, s) => a + f(s), 0), b = (s) => (eigen ? s.blindGelast : s.blind);
    const blind = som((s) => b(s).delen), blindPt = som((s) => b(s).punten), gelast = som((s) => s.blindGelast.delen), groter = som((s) => s.blindGelast.groter);
    const split = som((s) => s.blindGesplitst), dubbel = eigen ? 0 : som((s) => s.dubbel), delen = eigen ? som((s) => s.randen.delen) : som((s) => s.delen);
    const R = (k) => som((s) => s.randen[k]), stappen = [], weten = [];
    let kop, uitleg;
    if (blind) {
      kop = r.rig ? "Automatic Weights will probably fail on this mesh" : "Automatic Weights may well fail on this mesh";
      uitleg = (r.rig ? `${mv(blind, "part")} of this mesh cannot see the nearest bone, because something else is in the way.` : `${mv(blind, "part")} seem to lie behind another part of the mesh. The file has no bones we can use, so this is an estimate.`)
        + ` Blender then gives those ${mv(blindPt, "point")} no weight, and often it stops with the Bone Heat error and leaves much more without weights.`;
    } else {
      kop = "We found no hidden parts in this mesh";
      uitleg = (r.rig ? "Every loose part can see its nearest bone." : "No loose part seems to lie behind another one. The file has no bones we can use, so this is an estimate. It can miss small closed parts, such as a button on a coat.") + " If you still get the error, look at the bones first: see the last step.";
    }
    if (blind && dubbel && gelast < blind) stappen.push({ t: "Merge the doubled points", w: `${mv(dubbel, "point")} ${dubbel === 1 ? "sits" : "sit"} on top of another point, so the mesh is cut open along its seams. Merging them should bring the hidden parts from ${g(blind)} down to ${g(gelast)}.`,
      h: ["Select the mesh (or all meshes of the character), press Tab for Edit Mode and press A to select everything.", "Press M and choose By Distance. Keep the distance small, so lips and fingers do not melt together.", "Press Tab, select the mesh, Shift-click the armature, press Ctrl+P and choose With Automatic Weights."] });
    if (blind && (gelast || !dubbel || gelast >= blind)) stappen.push({ t: "Separate the loose parts", w: `This mesh is made of ${mv(delen, "loose part")}. As separate objects they no longer block each other.` + (r.rig && !split ? " In our check, every part of this file can see a bone once it stands alone." : ""),
      h: ["In Edit Mode press A, then P, and choose By Loose Parts.", "In Object Mode select all parts, Shift-click the armature last, press Ctrl+P and choose With Automatic Weights.", "Want one mesh again? Select all parts, Shift-click the body last and press Ctrl+J."] });
    if (blind && gelast && groter < gelast) stappen.push({ t: "Make the mesh and the rig bigger", w: `Some faces are so small that Blender's calculation skips them. At 10 times the size, the hidden parts that are left should go from ${g(gelast)} to ${g(groter)}.`,
      h: ["In Object Mode select the mesh and the armature. Press S, type 10 and press Enter.", "Parent with Automatic Weights.", "Worked? Select only the armature, press S, type 0.1 and press Enter."] });
    if (R("binnen") || R("tegen")) stappen.push({ t: "Turn the faces outwards", w: [R("binnen") ? `${mv(R("binnen"), "closed part")} ${R("binnen") === 1 ? "is" : "are"} inside out.` : "", R("tegen") ? `At ${mv(R("tegen"), "edge")} two neighbouring faces point in opposite directions.` : ""].filter(Boolean).join(" ") + " This rarely gives the error, but it can make the weights wrong without any warning.",
      h: ["In Edit Mode press A, then Shift+N (Mesh > Normals > Recalculate Outside).", "Turn on Face Orientation in the Viewport Overlays menu. Red on the outside of a closed body is still wrong: select it and use Mesh > Normals > Flip."] });
    if (R("nul") || R("dubbel") || R("veel")) stappen.push({ t: "Clean up faces that do not add up", w: [R("nul") ? `${mv(R("nul"), "face")} with no surface` : "", R("dubbel") ? `${mv(R("dubbel"), "face")} on top of the same face` : "", R("veel") ? `${mv(R("veel"), "edge")} shared by three or more faces` : ""].filter(Boolean).join(", ") + ".",
      h: ["In Edit Mode press A and choose Mesh > Clean Up > Degenerate Dissolve, then Delete Loose.", "For the edges: Select > Select All by Trait > Non Manifold, and leave only Multiple Faces ticked. Repair those by hand."] });
    if (blind && (split || gelast || !r.rig)) stappen.push({ t: "Still failing? Use a voxel copy", w: "Make a simple closed copy, let Blender weight that, and copy the weights to your character. It is the most work, and it helps with characters made of many layers.", link: true, h: [] });
    stappen.push({ t: blind ? "Then check the bones" : "Check the bones", w: "This page cannot see everything about your rig.", h: ["Bones that move the mesh should lie inside it, in the middle of the arm, leg or finger.", "Select each control bone (IK targets, poles) and untick Deform in the Bone tab.", "Select the mesh first, then Shift-click the armature, then Ctrl+P."] });
    if (R("open")) weten.push(`${mv(R("open"), "open edge")}. Hair, skirts and clothes often have them. They do not cause the error on their own.`);
    if (!eigen && dubbel && !(blind && gelast < blind)) weten.push(`${mv(dubbel, "point")} on top of another point. Most .glb files have these along the seams.`);
    if (r.maat < 0.1) weten.push(`The model is very small: ${r.maat.toPrecision(2)} units at its longest. Faces this small can drop out of the calculation.`);
    else if (r.maat > 50) weten.push(`The model is very large: ${g(Math.round(r.maat))} units at its longest. That does not cause the error, but check that the rig has the same size.`);
    return { slecht: blind > 0, kop, uitleg, delen, blind, blindPt, stappen, weten };
  };
});
