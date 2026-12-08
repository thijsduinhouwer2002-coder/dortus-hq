# Keuring "Try Split Pro on this model" en Split-knop op 360, 2026-12-09, keurder keur3 (aparte keurder, niet de bouwer)
Wat ik keurde: site-repo dortus, tak `splitpro-proberen` (8c4812c) en tak `split-knop-360` (70a0a10), beide vanaf main 0412114. Lokaal samengevoegd in testtak `keurtest` (617770b): beide merges gaan zonder conflict.

**Akkoord `splitpro-proberen`: nee** (één moet-punt, klein, zie onder)
**Akkoord `split-knop-360`: ja**

## Moet (blokkeert akkoord)
1. **tools/split/procard.js, `proCardOff()` (regel ~100) en `endPreview(redraw)` (regel ~150); aanroep vanuit `setPro(true)` in tools/split/app.js regel ~186.** Wie Pro ontgrendelt terwijl de preview open staat (de knop "paste your license key" staat in dezelfde kaart, dus dit is het pad van iemand die al kocht), krijgt `endPreview(false)`: de downloadknoppen en de bestandenlijst van de GRATIS delen komen terug, maar de 3D-weergave blijft het Pro-preview-model tonen, teruggedraaid en ingezoomd op een stuk van het heft (gezien: `keur3/k_1366_ontgrendeld_in_preview.png`, `k_1366_ontgrendeld_view.png`). Een net betalende koper ziet dan een vreemd beeld naast "Download all parts" en kan denken dat dat de Pro-delen zijn (de zip is gratis, getest). Oplossing hoort bij de bouwer: bij ontgrendelen de gratis delen weer tekenen (redraw) of het oude resultaat verbergen met "split again". Geen lek: de zip blijft gratis.

## Kan (mag later)
- Ander bestand laden terwijl de preview open staat: de preview van het OUDE model blijft staan met de zin "Preview of Split Pro" en het nieuwe bestand in de bestandsregel (`k_1366_nieuwbestand_in_preview.png`). Hetzelfde gedrag als op main met een oud resultaat, geen lek; netter is preview en resultaat sluiten in `setModel`.
- Het Pro-model van de preview (`r2`) wordt nooit vrijgegeven (`.delete()` op de manifold-delen) en `group.clear()` ruimt geometrie niet op. Elke "Try" kost een volle extra knip aan geheugen. Op een zwakke telefoon na vaak proberen mogelijk traag. In mijn run kwam één keer de waarschuwing `CONTEXT_LOST_WEBGL` (vermoeden: bij het sluiten van de testbrowser, laag).
- Met "with magnet holes" is in de 3D-weergave haast geen verschil te zien (werkC `proberen_390_preview_magneet.png`): de gaten zijn vage halve maantjes. Een klant die het vakje aanvinkt ziet weinig gebeuren.
- Door het doorzichtige bovendeel schemert een gespiegeld nummer boven het echte nummer (vaag "5-1"-achtig). Leest even verwarrend.
- `split-knop-360`: de regel `max-width: 400px` geldt ook voor 390 breed (iPhone 12 t/m 15): ook daar zijn de printer-snelkoppelingen en de kop "Split your model" nu weg (Split-knop daar 662 in plaats van 798/821). Niet schadelijk (printers staan in de lijst), maar het is meer dan de opdracht noemde; bewust houden of grens op 380px.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Knop "Try Split Pro on this model" in de kaart na een gratis knip; kaart staat direct onder de downloadknoppen, boven de bestandenlijst | feit (code + werkC-test + eigen schermen) | hoog | |
| 2 | Preview knipt hetzelfde model (zelfde schaal, bed, speling, vastgelegd bij de gratis knip) met labels en plat leggen, optioneel magneten 6 x 2 | feit (app.js resplit) | hoog | |
| 3 | Melding "Preview of Split Pro ... Get Split Pro to download these parts" onder de 3D-weergave, op 1366 en 390 | feit (schermen) | hoog | |
| 4 | (a) Omwegen in de preview: zip-knop, 3MF-knop en bestandenlijst verborgen (`[hidden]{display:none!important}` staat op alle 4 pagina's). Verborgen zip toch indrukken geeft de gratis zip; alle 10 blob-links op de pagina zijn de gratis bestanden, README zonder "Labels:"-regel. De Pro-geometrie wordt nergens als bestand gemaakt (`files` blijft de gratis lijst); rechtsklik op de canvas geeft hooguit een PNG | feit (eigen test keur3_rand.mjs) | hoog | Alleen via de ontwikkelaarsconsole, maar dat kon al: de Pro-poort is in de browser |
| 5 | (b) Na "Back to the free parts": downloads en lijst terug, preview-zin weg, Try-knop terug, zip gratis | feit | hoog | |
| 6 | (c) Pro ontgrendelen in de preview: zie moet-punt 1 | feit | hoog | |
| 7 | (d) Opnieuw knippen in de preview: preview netjes dicht, nieuwe kaart, zip gratis. Ander bestand laden: zie kan-punt | feit | hoog | |
| 8 | (e) Printerpagina's (A1 mini, Ender 3, MK4) op 390: kaart, preview, koopknop met eigen utm_source (splittool-a1-mini, splittool-ender-3, splittool-mk4) en utm_medium=proberen; geen paginafouten. Enige consolefout `net::ERR_FAILED` = de door de test geblokkeerde analytics | feit / vermoeden voor de oorzaak | hoog | |
| 9 | Geen kaart als Pro al aan is (localhost, TEST-SPLIT-PRO) | feit (werkC-test, eigen run) | hoog | |
| 10 | Koopknop preview: umami `koop-gumroad-split-pro`, plek `proberen`; event `pro-geprobeerd` vuurt; geen echte Gumroad-verzoeken | feit | hoog | |
| 11 | 2D-tekening van het snijvlak altijd horizontaal leesbaar, ook bij een gedraaid label (staaf) | feit (werkC `proberen_staaf_kaart.png`, `proberen_1366_kaart.png`) | hoog | |
| 12 | Node-test `pro-labels.mjs` op de samengevoegde knip.js (KNIP=keur3/site): alles OK (11 regels) | feit | hoog | |
| 13 | 360x740: Split-knop onderkant op 711 (hoofd) en 685 (printerpagina's), dus in het eerste scherm; was 845 tot 872. Geen horizontale scroll | feit (keur3_360.mjs) | hoog | |
| 14 | 1366x800 desktop: pixel voor pixel gelijk aan main op alle 4 pagina's | feit (beeldvergelijking) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tekst eerlijk: "This is the real output of the tool for your model, shown in place", "numbers are white here so they stand out", "4 of 4 joints numbered": klopt met wat de code doet. Geen claim dat wij printten, geen AI-beeld | feit | hoog | regel 5 |
| 2 | "parts laid flat" in de zin terwijl de weergave ze op hun plek toont: de noot zegt "shown in place", dus eerlijk | feit | midden | regel 5 |
| 3 | Bestanden: procard.js 276 regels, app.js 401 (was langer); geen persoonsgegevens | feit | hoog | ±400 regels |
| 4 | Test niet aangepast; knip.js geeft alleen extra velden terug (turn, cut, low) | feit | hoog | tests |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Sterk: je ziet "1-2" groot en scherp op je eigen model voor je koopt, op 1366 en op 390 goed leesbaar (`keur3/k_1366_preview.png`, `k_390_preview.png`) | | |
| 2 | Magneetgaten nauwelijks zichtbaar | gaten een eigen kleur geven, zoals de nummers | klein |
| 3 | Slechts één verbinding in beeld; wie 5 delen heeft wil misschien 2-3 ook zien | knopje "next joint" | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Nummer haarscherp, wit op paars, rechtop; de vage gespiegelde schaduw en onzichtbare magneetgaten houden het onder 9 |
| Zou ik het zelf kopen op basis hiervan? | 8 | Je ziet het echte resultaat op je eigen model; dat doen concurrenten (LuBan, Meshmixer-knippers) niet in de browser |
| Zou Thijs er trots op zijn? | 8 | Ja, mits het ontgrendel-pad netjes is (moet-punt 1) |

Blinde test niet nodig: dit is geen hoofdbeeld van een winkelpagina.

Schermen en scripts van deze keuring: `C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur3\k_*.png`, `...\scratchpad\kap\keur3_rand.mjs`, `...\scratchpad\kap\keur3_360.mjs`.

## Nakeuring (alleen moet 1), 2026-12-09, keurder keur3
Wat ik keurde: `splitpro-proberen` op 64df682 (`proCardOff(redraw)`, `setPro(true)` roept `proCardOff(true)` aan), lokaal samengevoegd met main 0412114 en `split-knop-360` 70a0a10 in testtak `nakeur` (778934a), zonder conflict.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Pro ontgrendelen (TEST-SPLIT-PRO op localhost) terwijl de preview open staat: preview-zin, balk en kaart weg; de 3D-weergave toont weer de gratis delen in kleur met de nummerbolletjes 1 t/m 5 en de camera staat weer op het hele model; downloads en bestandenlijst passen daar nu bij (`keur3/n_1366_ontgrendeld_in_preview.png`) | feit | hoog |
| 2 | Zip na ontgrendelen is de gratis versie, zoals de lijst ernaast; geen paginafouten (alleen de door de test geblokkeerde analytics) | feit | hoog |
| 3 | Test van de kapitein (`webtool/test/proberen-ontgrendel.mjs`, op mijn samengevoegde clone): bar weg, kaart weg, zip zichtbaar, Pro aan, geen fouten | feit | hoog |

Moet 1 is opgelost. Nieuwe moet-punten: geen. De kan-punten van de eerste keuring blijven staan.

**Akkoord `splitpro-proberen` (64df682): ja**
**Akkoord `split-knop-360` (70a0a10): ja** (ongewijzigd)
