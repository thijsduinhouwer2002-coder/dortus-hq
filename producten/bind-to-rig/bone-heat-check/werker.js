"use strict";
importScripts("kern.js");
onmessage = (e) => {
  try { postMessage({ uit: BoneHeat.controleer(BoneHeat.lees(e.data.naam, e.data.buf)) }); }
  catch (f) { postMessage({ fout: f.netjes ? f.message : "This file could not be read. Try exporting it again as .glb." }); }
};
