// Los in een zin lijkt "O." in dit lettertype op "0.", dus in alle gesprekken staat er "Oh."
(() => {
  const gehad = new Set(), beter = t => t.replace(/(^|[\s"'])O\.(?=$|[\s"'])/g, '$1Oh.');
  const loop = o => { if (!o || typeof o !== 'object' || gehad.has(o)) return; gehad.add(o); for (const k of Object.keys(o)) { const v = o[k]; if (typeof v === 'string') { const n = beter(v); if (n !== v) try { o[k] = n; } catch (e) { /* vast: laten staan */ } } else loop(v); } };
  for (const n of ['GESPREK', 'LOS', 'TOON', 'WAT', 'BOEK', 'RUZIE', 'BAND']) loop(D[n]);
})();
