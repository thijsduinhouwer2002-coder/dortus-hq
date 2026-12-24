"use strict";
importScripts("lezer.js", "gewrichten.js", "spreid.js");
onmessage = (e) => {
  try { postMessage({ uit: Spreid.reken(e.data.naam, e.data.buf, BoneHeat.lees, GewrichtenCheck, (stap, van) => postMessage({ stap, van })) }); }
  catch (f) { postMessage({ mis: true }); }
};
