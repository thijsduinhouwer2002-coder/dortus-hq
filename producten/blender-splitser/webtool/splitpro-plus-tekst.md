# Split Pro plus: nieuwe tekst voor Gumroad en de knop (8 dec 2026, splitpro-bouwer)

Code: repo dortus, tak `splitpro-plus` (tools/split/), commit e2e17af. De hoofdchat zet dit op Gumroad nadat de tak op main staat; eerder niet, want dan belooft de pagina iets wat de live tool nog niet doet.

## Gumroad, Split Pro: nieuwe beschrijving (Engels, vervangt de huidige)

> Split Pro unlocks three extras in the free STL splitter on dortus.com/tools/split/:
> - Matching numbers engraved on both cut faces of every joint. Where piece 2 meets piece 3, both faces say 2-3, so you know which part goes where. Same numbers as the file names and the build order in the README.
> - Holes for disc magnets instead of pins. Pick your magnet size; the tool puts matching holes on both sides of every cut, two per cut where they fit so parts cannot turn, and tells you how many magnets you need.
> - Every part laid on its biggest flat face, ready for your slicer.
>
> Everything still runs in your browser. Your model is never uploaded. One payment, no subscription.
> A cut face too small for a label gets none; the page and the README name that joint (for example: no room for a number on joint 3-4).
> Every printer is different: print two small parts first and check that the fit and the numbers come out the way you want.
> Want your own cut lines? That is Click Cuts for Blender.

Eerste regel van de samenvatting (Gumroad "Summary", als die er is): `Engraved joint numbers, magnet holes and parts laid flat, in the free browser STL splitter. $19 once.`

## Knop en vak in de tool (al in de code op de tak)
- Nieuw vinkje in het Split Pro-vak: "Engrave matching numbers on both cut faces of every joint (like 2-3), so you know which part goes where".
- Na het knippen in de samenvatting: "4 of 4 joints labelled on both cut faces".
- FAQ "Can I choose where it cuts, or add magnets?": "Split Pro ($19 once) adds holes for disc magnets in this tool, two per cut where they fit, engraves matching numbers on both cut faces of every joint, and can lay every part on its biggest flat face. To draw your own cut lines, use Click Cuts for Blender."
- De kaart "Part numbers engraved on every cut face, In Click Cuts for Blender" verdwijnt als het Pro-vak zichtbaar is (net als die voor magneten en plat leggen).
- Onder het vinkje een beeld: `tools/split/pro-labels.png` (twee snijvlakken van het voorbeeldzwaard met 1-2, getekend uit de echte uitvoer van de tool, geen render van een print). Ook bruikbaar als extra beeld op Gumroad; hoofdbeeld blijft voor Daan of Lotte en de blinde test.
- Een vlak zonder plek voor een label: pagina en README noemen de verbinding: "no room for a number on joint 3-4 (piece_03 and piece_04)".
- Gratis README wijst nu naar Split Pro (utm_source=webtool-zip, utm_medium=split-gratis) in plaats van voor nummers naar Click Cuts.
- Koopknop blijft "Get Split Pro, $19 once".

## Wat getest is (GEZIEN, 8 dec)
- Node, `test/pro-labels.mjs`: staaf 40 x 40 x 300 mm en het voorbeeldzwaard (1030 mm, A1): elke verbinding een label (zwaard 4 van 4, met pennen, met magneten, met magneten plus plat), alle delen waterdicht, label op beide vlakken leesbaar van buiten (niet gespiegeld), label raakt geen pengat; smal staafje 10 x 10 mm: 0 labels, verbinding 1-2 genoemd, geen crash.
- Chromium, `test/pro-labels-pagina.mjs`: vinkje dicht zonder Pro, open met testcode, knippen op hoofdpagina (1366) en Prusa MK4-pagina (390), "4 of 4 joints labelled", zip met README, geen consolefouten. trimesh: alle 5 STL's uit de zip waterdicht.
- Beeld: `kijken/labels-snijvlakken.png` (snijvlakken van buiten bekeken, 0,3 mm onder het vlak: 1-2, 2-3, 3-4, 4-5 op beide kanten).
- Niet getest: geprint. We beweren dus niet hoe goed 0,6 mm diepe cijfers van 3,5 tot 8 mm uit een printer komen.
