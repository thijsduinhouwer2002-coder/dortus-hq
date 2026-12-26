// Typen in het dagboek mag nooit een speltoets zijn. Dit bestand laadt als eerste, dus deze luisteraar staat vooraan: zolang er een invulveld openstaat, krijgt de rest van het spel geen toets.
// keyup gaat wel door, anders blijft een looptoets die je net losliet ingedrukt staan.
(() => {
  const veld = () => { const e = document.activeElement; return e?.dataset?.dagboek !== undefined ? e : null; };
  for (const soort of ['keydown', 'keypress']) addEventListener(soort, e => { const v = veld(); if (!v) return; e.stopImmediatePropagation(); if (soort === 'keydown' && !e.isComposing) v.toets?.(e); /* in de schrijfbladzijden is Enter gewoon een nieuwe regel */ if (soort === 'keydown' && !e.isComposing && (e.key === 'Enter' && !v.toets || e.key === 'Escape')) { e.preventDefault(); v.blur(); } }, true);
})();
