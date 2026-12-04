# Keuring blender-gewrichten VRoid-proef, 04-12-2026, automatische keurder
Wat ik keurde: commit eaea801 (proefverslag `proeven/vroid-avatarsample-d.md`, scripts `proef_vroid.py` en `render.py`; de png is niet meegestuurd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Dit is een proef met verslag en geen productwijziging. Ik toets het dus aan de belofte van Pro ("alle ledematen in één keer") en aan wat het verslag zelf beweert.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het verslag zegt eerlijk dat maar 3 van 9 gewrichten lukken (knie L+R, nek) en dat het nog niet goed genoeg is voor een demofilm. De telling klopt met de tabel (2 knieën, 1 nek, 2 ellebogen, 2 schouders, 2 heupen). | Feit | Hoog | n.v.t. |
| 2 | De uitslagen staan als "GEZIEN in het log", maar het log zit niet in de wijziging. Ik kan de cijfers en de redenen van Pro niet nagaan. | Vermoeden | Midden | Het log met de regels `[cj-vroid]`, of een run van het script. |
| 3 | De beweringen over de render (rok weg, "joint_too_thin"-bolletjes bij de ellebogen) steunen op de png, die ik niet zie. | Vermoeden | Laag | De png bekijken met Read. |
| 4 | Bij 200 mm geven de ellebogen "Another part of the mesh is too close", bij 300 mm "too little limb". Punt 1 voor Bram noemt alleen "too little limb". Het zijn twee verschillende oorzaken, en het verslag benoemt dat niet. | Feit | Midden | Bram laat beide meldingen apart uitzoeken. |
| 5 | "Pro 1.2.12, dezelfde zip als in de winkels" (sha e6b59cf9) heb ik niet kunnen controleren. Het ontwerp noemt akkoorden tot 1.2.8. | Vermoeden | Midden | De sha256 naast de zip op Superhive leggen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests of productcode aangeraakt. `architectuur.md` hoeft dus niet bij. | Feit | Hoog | Tests niet aangepast, architectuur.md bijgewerkt |
| 2 | Alle bestanden zijn ruim onder de 400 regels. | Feit | Hoog | Bestandsgrootte |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. De paden `/home/claude/...` zijn alleen een gebruikersnaam van een machine. | Feit | Hoog | Geen persoonsgegevens |
| 4 | "CC0" voor AvatarSample_D heeft geen label GEZIEN/DERDEN/GOK. Punt 1 voor Bram heeft wel "GOK". Als de png in de repo of in beeld op een winkelpagina komt, moet de licentie vaststaan. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | In de scripts staan vaste paden buiten de repo (zip, glb, uitmap). Een ander kan de proef niet herhalen. | Feit | Hoog | Herhaalbaarheid (kan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Afgaand op de tekst, zonder beeld of spel.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een koper met een VRoid-avatar, een heel gangbare bron, krijgt maar 3 van 9 gewrichten. Dat is een teleurstelling na de belofte "full-figure setup". | Eerst de ellebogen herstellen (mogelijk een fout in de richting of de handbotten). Daarna een eerlijke tekst bij schouders en heupen. | Midden |
| 2 | Make watertight laat de rok stilzwijgend weg. Dat is een verrassing die een gebruiker pas na het printen merkt. | Een duidelijke melding "N delen weggelaten, te dun", of een voxelmaat die zich aan de stofdikte aanpast. | Midden |
| 3 | De rustpose met armen omlaag geeft zelfs minder gewrichten (2 van 9). De pose die mensen vaak gebruiken werkt dus slechter dan de T-pose. | Dit in de winkeltekst of de handleiding zetten, of de pose meetesten. | Klein |

## Deel C: is het goed genoeg?
Dit is een interne proef en geen beeld, spel of winkeltekst voor klanten. Er is dus geen blinde test of cijfer nodig. Ik kan zonder beeld ook geen cijfers geven en doe dat niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het log van de run bij het verslag, of een korte uitslagregel per variant. Dan is "GEZIEN" ook voor anderen na te gaan.
- Controleer de sha256 van 1.2.12 en zet er een label bij.
- Zet bij de CC0-bewering een bron (DERDEN) voordat het beeld ergens publiek komt.
- Maak de paden in `proef_vroid.py` instelbaar via omgevingsvariabelen, zoals bij `CJ_HOOGTE`.
- Houd bij het oplossen van #859 de twee ellebogenmeldingen uit elkaar.
- Op een winkelpagina mag de claim "alle ledematen in één keer" niet breder klinken dan wat deze proef laat zien.

---
Automatische keurder, model `claude-sonnet-5-5`, 22755 tokens in, 3831 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
