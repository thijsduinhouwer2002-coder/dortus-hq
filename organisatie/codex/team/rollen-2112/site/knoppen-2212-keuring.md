# Keuring knoppen.patch (kerstprijzen in de knoppen), di 22 dec 2026 00:17 NL, onafhankelijke keurder (Claude)
Wat ik keurde: `organisatie/codex/samenwerking/kerst-2212/knoppen.patch` op dortus-site origin/main a415070
Akkoord: **nee**

De prijzen en de techniek kloppen. Het tijdelijke karakter en de gewone prijs ontbreken. Met de drie punten hieronder verwacht ik akkoord. Ik heb die versie als proef lokaal gedraaid, niet gebouwd in de site.

## Moet (blokkeert akkoord)
1. **De gewone prijs en de einddatum staan nergens bij $13.30.** Op beide pagina's leest de kaart "$13.30 once" alsof dat de vaste prijs is. Zet onder elke prijs: `Until Dec 26. Regular price $19.` (Studio: `$49`), en maak van "$19 once" in het Blender-blok `$13.30 once until Dec 26 (regular $19)`. De knoppen blijven kort. Gebruik "Regular price", niet "was": van 3 t/m 6 dec kostte Personal $12 (`commercie/geplaatst.md`), dus "was $19" is over de laatste 30 dagen niet zuiver.
2. **De kerstregel noemt alleen Superhive.** Naast een Gumroad-knop van $13.30 lijkt het of Superhive nog eens 30% extra geeft. Vervang in `index.html` r117 en `click-joints/index.html` r134 `30% off on Superhive ·` door `30% off on Gumroad and Superhive ·`. Link blijft gelijk.
3. **Het script stopt één minuut te laat.** Gumroad verloopt om 05:59:00Z, het script om 06:00:00Z. Om 05:59:30Z toont de site nog $13.30 (GEZIEN in de proef). Zet `end` op `2026-12-27T05:59:00Z`.

Geteste `sale-2212.js` voor punt 1 en 3:
```js
// Expire the Gumroad prices with XMAS30, even on a cached page.
(() => {
  const end = Date.parse('2026-12-27T05:59:00Z');
  if (Date.now() >= end || !document.querySelector('.sale-xmas')) return;
  const changes = [];
  const notes = [];
  document.querySelectorAll('a[href*="gumroad.com/l/click-joints-pro"], p.price, p:has(> a[href*="gumroad.com/l/click-joints-pro"])').forEach(el => {
    for (const node of el.childNodes) {
      if (node.nodeType !== Node.TEXT_NODE) continue;
      const original = node.nodeValue;
      const sale = original.replace('$19 once', '$13.30 once until Dec 26 (regular $$19)').replace(/(?<!regular )\$19(?![\d.])/g, '$13.30').replace(/\$49(?![\d.])/g, '$34.30');
      if (sale !== original) {
        changes.push([node, original]);
        node.nodeValue = sale;
        if (el.matches('p.price')) {
          const note = document.createElement('p');
          note.className = 'note';
          note.textContent = `Until Dec 26. Regular price ${original.trim()}.`;
          el.after(note);
          notes.push(note);
        }
      }
    }
  });
  const restore = () => {
    if (Date.now() < end) return;
    changes.forEach(([node, text]) => { node.nodeValue = text; });
    notes.forEach(note => note.remove());
  };
  setTimeout(restore, end - Date.now() + 100);
  window.addEventListener('pageshow', restore);
})();
```

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | Patch past op a415070 met `git apply --ignore-space-change`. Zonder die optie faalt `index.html` (CRLF). | feit | hoog | losse worktree, daarna opgeruimd |
| A2 | Gumroad: XMAS30 valid true, 30%, expires_at 2026-12-27T05:59:00Z, op Personal en Studio, ook via onze option-links. Basis $19, dus $13.30; Studio $49 wordt $34.30. | feit | hoog | curl 00:12 NL. Kassa niet zelf geopend; de afrekenprijs komt van de hoofdchat |
| A3 | 16 prijzen veranderen: 6 op /, 10 op /click-joints/. Alle 16 gaan over Gumroad Pro of Studio. Geen Superhive-knop, belastingzin of $0 geraakt. | feit | hoog | alle zichtbare bedragen uitgelezen |
| A4 | Onveranderd: $0, JSON-LD 0/19/49 en "Personal to Studio later: $30". | feit | hoog | idem |
| A5 | Zonder JavaScript: $19 en $49. Hoger dan de kassa, dus geen nadeel voor de koper. | feit | hoog | proef zonder JS |
| A6 | Een tab die openstaat springt na de eindtijd terug; een pagina die na de eindtijd laadt toont $19 en $49, ook uit de cache. HTML-cache is 10 minuten. | feit | hoog | proef met verzette klok, curl max-age=600 |
| A7 | Klok te ver vooruit: gewone prijs, onschuldig. Klok achter: na afloop nog $13.30, Gumroad toont dan $19. Zeldzaam, en weg zodra het script op 27 dec verwijderd is. | feit | hoog | proef |
| A8 | Geen JavaScript-fouten. | feit | hoog | proef op beide pagina's |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Kortingsprijs zonder gewone prijs of einddatum ernaast. | feit | hoog | eerlijk (5) |
| B2 | JSON-LD op de gewone prijs is goed: niet te laag, geen verlopen prijs in Google. Google kan $19 tonen terwijl de pagina $13.30 zegt; dat verschil is in het voordeel van de koper. | oordeel | midden | eerlijk (5) |
| B3 | Geen persoonsgegevens, geen linkwijziging, meetvelden gelijk. | feit | hoog | 2 |

## Deel C: uiterlijk
320, 390 en 1280 px in een headless browser: geen tekst buiten een knop, geen horizontale overloop. Op 320 loopt "Get Pro Personal · $13.30" over twee regels en blijft netjes. De voorgestelde regel past op alle drie breedtes op één regel.

| Vraag | Patch nu | Met de moet-punten |
|---|---|---|
| Ziet het er top uit? | 8 | 8 |
| Zou ik kopen op basis van dit? | 7, ik zie geen korting bij de prijs | 8 |
| Zou Thijs er trots op zijn? | 7 | 8 |

Niet naast een pagina van een concurrent gelegd: dit is alleen een prijstekst in een bestaand ontwerp.

## Kan (mag later)
- `/click-joints/docs/` (link "Full comparison") en andere pagina's, zoals /yt/ en de talen, tonen nog $19 of $49. De koper betaalt minder dan daar staat. Docs is de eerste kandidaat.
- Tijdens de actie is Personal plus upgrade $43.30, tegen $34.30 voor direct Studio. De upgradezin klopt, maar "Selling your work? Choose Studio now" helpt de koper.
- Stopt XMAS30 eerder, haal dan ook de regel `sale-xmas` weg: zonder die regel doet het script niets.
- Superhive kon ik met curl niet nazien (Cloudflare 403). Die prijs komt van de hoofdchat.
