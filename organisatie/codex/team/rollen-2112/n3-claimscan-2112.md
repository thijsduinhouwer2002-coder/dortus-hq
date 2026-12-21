# N3 claimscan: oplossing A als meedraaiende controle (TIEN-2112)

Gemaakt ma 21 dec 2026, 21:06 tot 21:15 NL (date -u 20:06 plus 1 uur). Geen productcode aangeraakt, niets gedownload (alleen pagina's gelezen met curl, opgeslagen in de kladmap, niet in de repo). Niet gecommit.

## Wat er is
- `organisatie/controle/claimwoorden.json`: de woordenlijst, vooraf vastgelegd. Hierin staan 4 functies (fit_test_strip, figure_from_rig, load_sample_character, make_watertight), de Pro-woorden, de patronen voor zinnen die geen belofte zijn, en 28 pagina's met hun product (gratis of pro).
  - Vastgelegd om 20:08:31 UTC met sha256 `86f3beae08fd7367fd01140eaa837ff60bf84e6a39fb6c996f6c84194f5abdad`, vóór de eerste live run om 20:08:51 UTC. Elke latere wijziging komt hieronder als bijstelling achteraf.
- `organisatie/controle/claimscan.py`:
  - Leest de knoppen (bl_label) uit `producten/blender-gewrichten/click_joints`. De gratis versie is de bron zonder `betaald/` (net als `e2e/maak_zip.sh`), Pro is alles.
  - Bepaalt met git of een los bestand nog vers is. De strip-STL is van 22 nov en dus ouder dan `default=0.98` van 14 dec.
  - Splitst elke opgehaalde pagina in zinnen en meldt elke zin die een functie belooft die niet in het pakket van die context zit.
  - Gebruik: `--lijst` (id en url, om met curl op te halen), `--map <map>` (scannen), `--pakket` (alleen de pakketlijst), `--venster N` (proef, zie onder).
  - Exit 0 = stil, 1 = alarm, 2 = niet alles gelezen (pagina ontbreekt, minder dan 10 zinnen, of een fout), 3 = alarm en niet alles gelezen. Aangepast na de keuring, zie onder.
- Regressie op de N5-proefset (`n5-proef/claimscan_regressie.py`, uitslag in `n5-proef/claimscan-regressie.txt`, gedraaid met de code na de keuring): K3 oude tekst 3 van 3 gevonden, nieuwe tekst 0 van 4 vals alarm. JA-gidsen 7 van 7 gevonden, 0 van 7 vals alarm. Van de zinnen die moeten blijven gaf 0 van 4 vals alarm.

## Live run, 21 dec 20:08:51 UTC
- 28 pagina's opgehaald met curl: itch (gratis en Pro), Gumroad (gratis en Pro), BOOTH (gratis en Pro, json), extensions.blender.org, en 21 pagina's van dortus.com in EN, DE, ES, FR, PT, ID, JA, ZH en KO.
- 27 gaven 200. Superhive gaf 403 en telt als niet opgehaald.
- Uitslag met de vooraf vastgelegde regel: **41 alarmen op 27 pagina's**.
- Zelf nagelopen met de zinnen ervoor op de pagina: **0 echt verouderd, 40 vals alarm, 1 twijfelgeval.** De keurder kwam bij 9 nagelopen alarmen op hetzelfde uit.

| Soort | Aantal | Waarom vals |
|---|---|---|
| "Figure from rig" op dortus.com (EN, DE, ES, FR, PT, ID, JA) | 34 | Staat in een Pro-blok, prijstabel of stappenplan voor Pro. De volgende zin zegt vaak "Pro liest das Rig" of "Pro が…". Pro heeft de knop. Een zin alleen is te weinig context. |
| "Fit test strip" in de Pro-kolom of het Pro-blok (/click-joints/ 1, docs 1, extensions.blender.org 1) | 3 | De Pro-knop bestaat. Op extensions.blender.org staat de zin in de alinea "Click Joints Pro". |
| "Fit test strip" als kopje boven de melding "The free fit test strip is being updated" (/click-joints/ 1, docs 1) | 2 | Geen belofte. `geen_belofte` kijkt alleen naar de zin zelf, niet naar het kopje erboven (keurder A15). |
| /click-joints/ "Print the Fit test strip first … Click Fit test: ball" | 1 | **Twijfelgeval** (keurder A16). Staat op de pagina van het gratis product, alleen een bijschrift 4 zinnen hoger noemt Pro. Geen verouderde belofte, maar een gratis lezer vindt de knop "Fit test: ball" niet. Vraag voor de site. |
| /ja/avatar/free-kit/ 「まずフィットテストを印刷してください。」 | 1 | Gaat over de map `fit_test` in de gratis kit (26 bestanden, gemaakt na de rand 0,98 volgens `strip-nieuw.md`), niet over de oude strip. De woordenlijst kan die twee niet uit elkaar houden. |

Nog een feit uit dezelfde run: de K3-correcties staan live.

| Pagina | `fit-test` | `Fit test strip` | nieuwe zin aanwezig |
|---|---|---|---|
| itch gratis | 0 | 0 | 1 |
| Gumroad gratis | 0 | 0 | 2 |
| BOOTH gratis | 0 | 0 | 1 |

Op itch en BOOTH bleef de scanner terecht stil. **Gumroad las hij in deze run niet:** de beschrijving staat daar in het attribuut `data-page`, en de scanner haalde alleen de titel eruit (1 zin). Dat vond de keurder (A1), en het is na de keuring gerepareerd, zie onder.

## Bijstelling achteraf (geen bewijs, op dezelfde data getuned)
- `--venster N` laat ook de N zinnen vóór de zin meetellen voor de Pro-context. De standaard blijft 0, zodat de vooraf vastgelegde regel blijft gelden.
- Uitslag: venster 3 gaf 28 alarmen, venster 6 gaf 18 en venster 10 gaf 7. Alle alarmen bleven vals.
- Een groter venster verbergt ook echte treffers zodra er ergens hoger op de pagina "Pro" staat. Op een gratis winkelpagina die Pro noemt, is dat bijna altijd zo. Dat risico kan ik hier niet meten: de K3-proefzinnen zijn losse regels zonder pagina eromheen.

## Oordeel over oplossing A
- **Als meedraaiende controle over dortus.com: nu niet bruikbaar.** De precisie op live tekst is 0 van 41. Met exit 1 bij elke run negeert iedereen hem binnen een dag.
- **Wat wel werkt:** de pakketkant (knoppen per build en de versheid van losse bestanden uit git) en de scan van losse zinnen (10 van 10 treffers, 0 van 15 vals alarm in N5).
- Het zwakke punt is de context. Op welk product slaat een zin? Dortus.com mengt gratis en Pro op één pagina.
- Daarmee is de weerlegging uit `n3-n5-2112.md` voor A deels uitgekomen. De tijdwinst bestaat alleen waar de context vaststaat.
- Voorstel, niet uitgevoerd:
  1. Laat de scan alleen meedraaien over de winkelteksten van het gratis product (itch, Gumroad en BOOTH gratis, extensions.blender.org). Daar is de context één product. Gumroad wordt sinds de reparatie na de keuring echt gelezen.
  2. Laat hem draaien bij `uitbrengen`, na het bouwen van de zip, en niet in `check.py`: hij heeft netwerk nodig.
  3. Voor dortus.com is een markering in de HTML nodig, bijvoorbeeld `data-product="pro"` op Pro-blokken. Dat is sitewerk en vraagt een besluit.
- Op de gratis winkelteksten gaf deze run 1 alarm met venster 0 (extensions.blender.org, vals). Met venster 6 waren het er 0. Dat is te weinig om iets te bewijzen.

## Keuring en reparatie
- Aparte keurder, één keuring: `n3-claimscan-keuring.md`. **Akkoord: nee**, met één moet-punt.
- Het moet-punt: Gumroad was blind, en een bijna lege pagina telde als "stil" (A1, A2).
- Gerepareerd in `claimscan.py`, alleen de lezer en de exitcodes. De woordenlijst is niet veranderd, de sha256 is nog steeds `86f3beae…5abdad`.
  - Tekstvelden uit `data-page` (Gumroad) worden nu meegelezen. Gumroad gratis geeft nu 30 zinnen, waaronder de nieuwe K3-zin. Gumroad Pro geeft 119 zinnen.
  - Minder dan 10 zinnen telt als niet gelezen (exit 2).
  - Alarm samen met een niet gelezen pagina geeft exit 3, zodat Superhive niet meer wegvalt.
  - Een fout geeft exit 2, en lijkt dus niet meer op een alarm.
- Eigen toets na de reparatie:
  - "Print the Fit test strip first." in de live Gumroad-pagina geplant: 1 alarm. Ongewijzigde pagina: 0 alarmen.
  - Live run opnieuw: nog steeds 41 alarmen, Gumroad gratis en Pro stil, exit 3 (Superhive 403).
  - De regressie hierboven blijft gelijk.
- Na de live run is `claimscan.py` vóór de keuring ook gewijzigd met `--venster` (keurder B2). Met venster 0 gaf dat dezelfde uitslag.
- Kan-punten die nog open zijn:
  - `Studio` raakt ook "VRoid Studio" (A11).
  - EN en JA verschillen bij "fit test" (A12).
  - Alt-teksten, meta, ld+json en BOOTH-varianten worden niet gelezen (A7, A8).
  - De versheid hangt aan één regel code (A6).
  - De zichtbare knopteksten (`text=`) staan niet in de pakketlijst (A4).
  - Deze punten veranderen de woordenlijst of de vastgelegde regel. Daarom niet nu: ze komen pas bij een volgende, opnieuw vooraf vastgelegde ronde.
- Geen nakeuring gedaan. De opdracht vroeg om één keuring.

## Na plaatsing (21 dec 20:28:43 UTC, alleen winkelteksten)
- Opdracht van de hoofdchat: draai claimscan alleen op de winkelteksten, nadat de A1-zinnen op Gumroad Free en BOOTH gratis vervangen waren.
- 5 pagina's opgehaald met curl, alle 200. Kopieën staan in de kladmap, niet in de repo.
- Commando: `python -I organisatie/controle/claimscan.py --map <kladmap>`. Exit 2, omdat de andere 23 pagina's uit de lijst bewust niet zijn opgehaald.
- De woordenlijst is niet gewijzigd (sha256 `86f3beae…5abdad`).

| Pagina | Zinnen gelezen | Claimscan-alarmen |
|---|---|---|
| itch gratis (click-joints) | 119 | 0 |
| itch Pro (click-joints-pro) | 249 | 0 |
| Gumroad Free (click-joints-free) | 33 | 0 |
| BOOTH 9296940 (gratis, json) | 56 | 0 |
| BOOTH 9296907 (Pro, json) | 21 | 0 |

**Let op: 0 alarmen betekent hier weinig voor A1.** De woordenlijst kent alleen functies (Fit test strip, Figure from rig en twee andere). "Whole figure" (A1) en "tells you why" (A2) staan er niet in.

Daarom heb ik apart, buiten claimscan, op dezelfde zinnen gezocht naar A1- en A2-woorden uit `claimlijst.md`. In het Engels: whole figure, every joint, all joints, tells you which of why, with the reason. In het Japans: 全身, すべての関節, 理由, フィギュア全体. Elke treffer heb ik in zijn context gelezen.
- **Gumroad Free:** geen A1 of A2 meer. "places hinges and ball joints in one click" met daarna "Results vary by model." De vervanging staat live.
- **BOOTH gratis:** de enige treffer is de K3-zin 「フィギュア全体をプリントする前に…」. Dat is geen belofte. Geen 理由 meer.
- **BOOTH Pro:** geen treffers.
- **itch gratis en itch Pro:** nog 2 echte A1-zinnen, zie hieronder. Ze waren niet in deze plaatsingsronde meegenomen.
- Geen A1- of A2-belofte (bewust laten staan):
  - "Want a whole figure that moves?": een vraag.
  - "Before printing the whole figure…": de K3-zin.
  - "check every joint…": de toegestane slotzin.
  - itch Pro "under 0.8 mm the joint is not cut, and the panel tells you why": gaat over de wandcontrole, niet over overslaan.
  - itch Pro "Fit test strip: five small joints…": de Pro-knop bestaat.

### Echte verouderde beloftes, met vervangzin
Beide vervangzinnen komen letterlijk uit gekeurde zinnen, dus er is geen nieuwe tekstkeuring nodig: claimlijst A1, `claims-hero-keuring.md` r49 en r51, en de Gumroad Free-zin die de hoofdchat net plaatste.

| # | Pagina, plek | Staat nu live (GEZIEN, curl 20:28 UTC) | Vervangzin |
|---|---|---|---|
| 1 | itch Pro, https://thijs-dortus.itch.io/click-joints-pro, blok "Free, Pro or Studio?", eerste punt onder "Pro Personal ($19): everything in Free, plus" | `Figure from rig: the whole figure in one click, end stops from your rig` | `Figure from rig: joints from your rig in one click, end stops from your rig` |
| 2 | itch gratis, https://thijs-dortus.itch.io/click-joints, tweede zin van de beschrijving, na "Your own avatar as a figure on your desk, in one click: that is Click Joints Pro." | `It reads your VRoid, VRChat or Mixamo rig and gives the whole figure hinges and ball joints to 3D print.` | `It reads your VRoid, VRChat or Mixamo rig and places hinges and ball joints in one click, ready to 3D print. Results vary by model.` (gelijk aan Gumroad Free) |

Controle na plaatsen, met `curl -sL <url> | grep -c '<patroon>'`:

| Pagina | Patroon | Nu | Na plaatsen |
|---|---|---|---|
| itch Pro | `the whole figure in one click` | 1 | 0 |
| itch Pro | `joints from your rig in one click, end stops` | 0 | 1 |
| itch gratis | `gives the whole figure` | 1 | 0 |
| itch gratis | `places hinges and ball joints in one click` | 0 | 1 |

Terugdraaien: de oude zin letterlijk terugzetten. Dan gelden weer de tellingen onder "Nu".

Les voor claimscan: A1 en A2 gaan over wat de functie doet, niet over welke functie er is. Een functielijst vindt ze dus niet. Wil je ze meenemen, dan moet er een tweede lijst met verboden zinnen uit `claimlijst.md` bij komen. Die lijst eerst vooraf vastleggen.
