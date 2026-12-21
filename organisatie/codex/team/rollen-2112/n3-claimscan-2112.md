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

## Verboden zinnen A1 en A2: `--zinnen` (21 dec, 21:40 tot 21:50 NL)
- `organisatie/controle/claimzinnen.json`: 11 patronen voor A1 (EN, DE, ES, FR, PT, ID, JA) en 9 voor A2 (EN, JA), elk met een paar toegestane zinnen die stil moeten blijven.
  - Bron: `claimlijst.md` A1, A2 en de tabel A2-live, de vertalingen van A1 uit de run van 20:08 UTC, en de JA-vormen uit `site/ja-a2-keuring.md` r23.
  - **Vastgelegd om 20:43:57 UTC, sha256 `2a13482056201ebf74010afd6492db34683c5bf9c24fe85ca5d27fbd53dff29a`.** Dat was vóór de eerste proef (20:44:29) en vóór de live run (20:44:50). Daarna niet gewijzigd.
- `claimscan.py --zinnen` leest die lijst en toetst elke zin los, zonder pakket of context. Een zin met een toegestaan patroon blijft stil.
- Proef: `n5-proef/claimzinnen_proef.py`, uitslag in `n5-proef/claimzinnen-proef.txt`.

| Proef | Uitslag |
|---|---|
| N5-proefset (K3 oud en nieuw, JA-gidsen oud en nieuw, de 4 zinnen die moeten blijven): hier staat geen A1 of A2 in | 0 van 25 met alarm |
| Verboden zinnen letterlijk uit claimlijst A1 | 3 van 3 gevonden |
| Verboden zinnen letterlijk uit claimlijst A2 en A2-live | 8 van 8 gevonden |
| Toegestane zinnen uit claimlijst A1 en A2 | 0 van 4 met alarm |
| `claims-hero.patch`, oud tegen nieuw | oud 3 van 3 met treffer, nieuw 0 van 3 met alarm |
| `site/ja-a2.patch`, oud tegen nieuw | oud 9 van 18 met treffer, nieuw 0 van 18 met alarm |

Van de 9 oude JA-regels zonder treffer zijn er minstens 3 echte A1- of A2-zinnen die de lijst mist:
- 「入らなかった関節はその理由も表示されるので」 (A2)
- 「スキップした関節の理由が表示される」 (A2)
- 「キャラクター全体をスケルトンからワンクリックで仕上げます」 (A1)

De vaste JA-patronen vragen 一覧, パネル of リスト vlak bij 理由, of 全身 of フィギュア全体. De andere 6 missers gaan over iets anders (A6 "met de hand", het demo-aanbod, of JSON-LD zonder A1 of A2). **Ik heb de lijst niet bijgesteld:** dan was de vastlegging vooraf weg. Bijstellen kan in een volgende ronde, opnieuw vooraf vastgelegd.

**Live, 5 winkelpagina's (curl 20:44:50 UTC, alle 200), `claimscan.py --map <kladmap> --zinnen`:**

| Pagina | Zinnen | Alarmen (functies en zinnen) |
|---|---|---|
| itch gratis | 121 | 0 |
| itch Pro | 257 | 0 |
| Gumroad Free | 33 | 0 |
| BOOTH 9296940 | 56 | 0 |
| BOOTH 9296907 | 21 | 0 |

De uitkomst is 0, zoals verwacht. De itch-vervangingen van de hoofdchat staan live: `gives the whole figure` 0 en `the whole figure in one click` 0. itch Pro zegt nu "Figure from rig: joints from your rig in one click, with end stops from the rig".

**Toch nog een echte A2-zin live, gemist door de lijst.** Bij het nalezen met de hand van alle zinnen met reason, 理由, whole, 全体, every joint, all joints en tells you:

| Pagina | Staat nu live (GEZIEN, curl 20:44 UTC) | Waarom A2 | Vervangzin (voorstel, eerst keuren) |
|---|---|---|---|
| itch Pro, https://thijs-dortus.itch.io/click-joints-pro | `Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.` | "any joint it skipped" belooft een reden bij elk overgeslagen gewricht. Een bot dat niet herkend wordt, staat niet in de lijst (claimlijst A2, Cat Pilot). | `Click Figure from rig and check the list: each joint it placed, with its range.` Alleen inkorten, geen nieuwe belofte. De slotzin "some joints may be skipped, so check every joint … even if you see no warning" staat al op de pagina. |

Na plaatsen geeft `curl -sL https://thijs-dortus.itch.io/click-joints-pro | grep -c 'a reason for any joint it skipped'` 0 (nu 1).

Andere zinnen die ik bewust laat staan:
- "hips are skipped with a reason": gaat over geprobeerde heupen, en die krijgen wel een reden.
- "the panel tells you why": de wandcontrole.
- "and tells you; under 0.8 mm": de Tight-maat.
- 「体全体を動かせるフィギュアにしたいなら」: een vraag, geen belofte.

Les:
- De gemiste itch-zin zegt "a reason for any joint it skipped". Dat is dezelfde belofte als A2, maar in andere woorden.
- Een lijst met verboden zinnen vindt alleen wat al eens is afgekeurd. Een nieuwe formulering ziet hij niet.
- Met de hand nalezen bleef nodig: daarin vond ik 1 echte A2-zin op 5 pagina's.

Keuring `--zinnen`: `n3-claimzinnen-keuring.md` (aparte keurder, één keuring), **Akkoord: ja**, geen moet-punten. Verwerkt uit de kan-lijst:
- De live run hierboven gaf exitcode 2, omdat de andere 23 pagina's bewust niet zijn opgehaald. "0" in de tabel gaat over het aantal alarmen.
- BOOTH via `.json` leest alleen de beschrijving. Bij Pro zijn dat 21 zinnen tegen ongeveer 200 in de html. De keurder haalde de html van beide BOOTH-pagina's door dezelfde scan: ook 0 alarmen.

Open, voor een volgende versie die weer vooraf wordt vastgelegd:
- Toegestaan zet nu een hele zin stil, ook als er een verboden stuk in staat (keurder A4).
- `tells you (which|why)` is te breed, zonder "skip" ernaast (A3).
- Een paar vormen ontbreken: entire, complete, whole character, "reason for any joint", "shows you why", en de 3 JA-zinnen.
- BOOTH als html ophalen.
- Op itch gratis de slotzin gelijktrekken met die van Gumroad (keurder A12).

## dortus.com: alle Click Joints-pagina's, `--zinnen` en nalezen met de hand (21 dec, 21:55 tot 22:15 NL)
- Pagina's:
  - Uit https://dortus.com/sitemap.xml (65 adressen) elke pagina met click-joints of avatar in het pad: 37 stuks.
  - Daarbij: /, /tools/joint/, /click-bind/, /yt/ en /tt/.
  - Overgeslagen: /click-joints/es/, want daar werkt rol-site nu aan.
  - Totaal 42 pagina's in EN, DE, FR, PT, ID, JA, ZH-Hans, ZH-Hant en KO.
  - Opgehaald met curl om 20:58:15 UTC, alle 42 gaven 200. De kopieën staan in de kladmap, niet in de repo.
- Lijst ongewijzigd: `claimzinnen.json` sha256 `2a134820…dff29a`. Er is geen versie 2 gemaakt.
- Nieuw in `claimscan.py`, alleen het inlezen, niet de lijst:
  - `--alle` scant elke `.txt` in de map, niet alleen de pagina's uit `claimwoorden.json`.
  - `--alleen-zinnen` slaat de functiescan over.
  - De proef `claimzinnen_proef.py` geeft daarna dezelfde uitslag als eerst.
- Commando: `python -I organisatie/controle/claimscan.py --map <kladmap> --alle --alleen-zinnen`, exit 1.
- **Uitslag: 9 alarmen op 5 pagina's.** Daarvan zijn 8 echt (A1 op DE, FR, PT en ID) en 1 vals:
  - De vals alarm staat op docs: "Joints it tries but cannot place are listed in the message after Skipped: with the reason."
  - Door "tries" klopt die zin met de code: alleen geprobeerde gewrichten komen in Skipped.
- **Met de hand nagelezen:**
  - Op alle 42 pagina's elke zin met woorden voor heel, alle, elk, reden, waarom, overgeslagen en één klik, in alle 9 talen. Dat waren 240 kandidaten.
  - Daarvan waren 54 de toegestane slotzin. De andere 186 heb ik gelezen.
  - Resultaat: **28 echte A1- of A2-zinnen. De lijst vond er 8 van.** Eerst waren het er 27: zin 28 vond de keurder, ik had hem gemist.

Tekst na tekstextractie: in de HTML kunnen er tags tussen staan, zoals `<em>` of een link. De vervangzinnen zijn voorstellen en nog niet gekeurd. Voor DE, FR, PT, ID, JA, KO en ZH is een taalkeuring nodig. Niets geplaatst.

| # | Pagina | Zin nu (GEZIEN, curl 20:58 UTC) | Regel | Lijst? | Voorstel |
|---|---|---|---|---|---|
| 1 | /click-joints/de/ (ook in meta description, og:description en JSON-LD description, r9, r24, r46: "Gratis zum Ausprobieren; Pro baut die ganze Figur mit einem Klick.") | Pro baut die ganze Figur mit einem Klick. | A1 | ja (alleen de zichtbare zin) | Pro setzt die Gelenke aus deinem Rig mit einem Klick. Die Ergebnisse hängen vom Modell ab. |
| 2 | /click-joints/de/ | Pro baut die ganze Figur aus dem Rig. | A1 | nee | Pro setzt die Gelenke aus dem Rig. |
| 3 | /click-joints/de/ | Figure from rig: die ganze Figur mit einem Klick | A1 | ja | Figure from rig: Gelenke aus deinem Rig mit einem Klick |
| 4 | /click-joints/fr/ (ook in meta, og en JSON-LD, r9, r24, r46: "Gratuit pour commencer ; Pro fait la figurine entière en un clic.") | Pro fait la figurine entière en un clic. | A1 | ja (alleen de zichtbare zin) | Pro place les articulations depuis votre squelette en un clic. Les résultats varient selon le modèle. |
| 5 | /click-joints/fr/ | Pro fait la figurine entière à partir du squelette. | A1 | nee | Pro place les articulations à partir du squelette. |
| 6 | /click-joints/fr/ | Figure from rig : la figurine entière en un clic | A1 | ja | Figure from rig : les articulations depuis votre squelette en un clic |
| 7 | /click-joints/pt/ (ook in meta, og en JSON-LD, r9, r24, r46: "Grátis para começar; o Pro faz o boneco inteiro com um clique.") | O Pro faz o boneco inteiro com um clique. | A1 | ja (alleen de zichtbare zin) | O Pro coloca as articulações a partir do seu rig com um clique. Os resultados variam conforme o modelo. |
| 8 | /click-joints/pt/ | O Pro faz o boneco inteiro a partir do rig. | A1 | nee | O Pro coloca as articulações a partir do rig. |
| 9 | /click-joints/pt/ | Figure from rig: o boneco inteiro com um clique | A1 | ja | Figure from rig: articulações do seu rig com um clique |
| 10 | /click-joints/id/ (ook in meta, og en JSON-LD, r9, r24, r46: "Gratis untuk mulai; Pro membuat figure utuh dengan satu klik.") | Pro membuat figure utuh dengan satu klik. | A1 | ja (alleen de zichtbare zin) | Pro memasang sendi dari rig-mu dengan satu klik. Hasilnya tergantung model. |
| 11 | /click-joints/id/ | Pro membuat figure utuh dari rig-nya. | A1 | nee | Pro memasang sendi dari rig-nya. |
| 12 | /click-joints/id/ | Figure from rig: figure utuh dengan satu klik | A1 | ja | Figure from rig: sendi dari rig-mu dengan satu klik |
| 13 | /click-joints/creators/ (JA-regel) | Click Joints Proは、VRoid・Mixamo・Rigifyのリグを読み取り、ワンクリックで全身を3Dプリント用のパーツにします。 | A1 | nee | Click Joints Proは、VRoid・Mixamo・Rigifyのリグを読み取り、ワンクリックで関節を入れます。結果はモデルによって違います。 |
| 14 | /ja/avatar/gids/vroid-figure-after-pixivfactory/ | Pro は Figure from rig のボタンひとつで、リグから全身に関節を入れます。 | A1 | nee | Pro は Figure from rig のボタンひとつで、リグから関節を入れます。結果はモデルによって違います。 |
| 15 | /ko/avatar/ | Pro(한 번 결제, 개인용)는 스켈레톤을 읽어 캐릭터 전체를 한 번의 클릭으로 끝냅니다. | A1 | nee | Pro(한 번 결제, 개인용)는 스켈레톤을 읽어 한 번의 클릭으로 관절을 넣습니다. 결과는 모델에 따라 다릅니다. |
| 16 | /zh-hans/avatar/ | Pro（19 美元，一次性付款，个人使用）根据骨架一键完成整个角色。 | A1 | nee | Pro（19 美元，一次性付款，个人使用）根据骨架一键放置关节。结果因模型而异。 |
| 17 | /zh-hans/avatar/ (ook in de FAQ-JSON-LD, r45) | Pro（19 美元，一次性付款）用 Figure from rig 根据骨架一次放好全身关节，… | A1 | nee | …用 Figure from rig 根据骨架一次放置主要关节，… (rest van de zin blijft) |
| 18 | /zh-hant/avatar/ (ook in de FAQ-JSON-LD, r45) | Pro（19 美元，一次付清）用 Figure from rig 依照骨架一次放好全身關節，… | A1 | nee | …用 Figure from rig 依照骨架一次放置主要關節，… (rest blijft) |
| 19 | /click-joints/gids/ (linktekst naar de gids) | Articulated figure in Blender: every joint from your rig | A1 (grens A3) | nee | Articulated figure in Blender: the joints from your rig (de kop van de gids zelf zegt dit al niet meer; dit volgt `claims-scan.md` B) |
| 20 | /avatar/gids/mmd-model-3d-print/ | If a bone is not recognised, that joint is skipped and the list says so; then you put the 3D cursor on the knee or elbow and click a preset to add the joint by hand. | A2 | nee | If a bone is not recognised, Pro may skip that joint without a warning, so check every joint; you can try it by hand: put the 3D cursor on the knee or elbow and click a preset. |
| 21 | /avatar/gids/vrchat-avatar-3d-print/ | If a bone name is not recognised, that joint is skipped and the list says so; then you put the 3D cursor … by hand. | A2 | nee | als 20, met "bone name" |
| 22 | /avatar/gids/vrm-to-stl/ | idem als 21 | A2 | nee | als 21 |
| 23 | /avatar/gids/vtuber-model-3d-print/ | idem als 21 | A2 | nee | als 21 |
| 24 | /click-joints/gids/ai-3d-model-poseable/ | If Pro does not recognise a bone name, that joint is skipped and the list says so. | A2 | nee | If Pro does not recognise a bone name, that joint may be skipped without a warning, so check every joint before you print. |
| 25 | /ko/avatar/ | 목록에서 관절마다 몇 도까지 굽혀지는지, 건너뛴 관절은 그 이유를 볼 수 있습니다. | A2 | nee | 목록에서 관절마다 몇 도까지 굽혀지는지 볼 수 있습니다. 일부 관절은 경고 없이 건너뛸 수 있으니 프린트 전에 모든 관절을 확인하세요. |
| 26 | /zh-hans/avatar/ | 列表会显示每个关节能弯多少度，以及跳过某个关节的原因。 | A2 | nee | 列表会显示每个关节能弯多少度。有些关节可能被跳过而没有提示，打印前请检查每个关节。 |
| 27 | /zh-hant/avatar/ | 清單會顯示每個關節能彎幾度，以及略過某個關節的原因。 | A2 | nee | 清單會顯示每個關節能彎幾度。有些關節可能被略過而沒有提示，列印前請檢查每個關節。 |

| 28 | /click-joints/gids/ (r73) | Click Joints Pro does your whole rigged character in one click: see Pro. | A1 | nee | Click Joints Pro places the joints from your rigged character in one click: see Pro. |

Meta, og en JSON-LD: de scanner leest geen `<head>` en ook geen attributen. Daarom ving hij bij 1, 4, 7, 10, 17 en 18 alleen de zichtbare zin. Wie vervangt, moet elke plek meenemen, anders blijft A1 in het Google-fragment staan. Dat is de grens van claimlijst A1: "ook de FAQ en JSON-LD".

Het zwaarst weegt A2 op 20 tot 24. "that joint is skipped and the list says so" zegt precies het omgekeerde van wat de code doet. Een bot dat niet herkend wordt, komt nooit in de lijst (claimlijst A2, `rig.py` r1072, Cat Pilot). Op dezelfde pagina's staat ook de juiste slotzin "even if you see no warning". De pagina spreekt zichzelf dus tegen.

Bewust laten staan, met de reden:
- "Joints it tries but cannot place are listed … with the reason" (docs): klopt door "tries".
- "Why were the hips skipped? Pro lists the reason" en "Hips are then skipped with a reason": geprobeerde heupen krijgen wel een reden.
- "On a smaller figure the elbows may be skipped; the list says so": geprobeerde ellebogen, idem.
- "Pro places the main joints at once" en 「主な関節をまとめて入れ」: toegestaan in de docs-lijn.
- "VRoid sample avatar: 9 of 9 joints" en 「9か所すべての関節が入り」: een meetuitslag bij één voorbeeld (A3 toegestaan).
- "the panel tells you why" en "the message tells you": de wandcontrole en de voxelmaat, niet overslaan.
- 「すべての関節が自動で入るとは限りません」: een beperking, geen belofte.

Wat de lijst mist, als input voor een versie 2 (nog niet gemaakt, eerst vastleggen):
- A1:
  - "aus dem Rig", "à partir du squelette", "a partir do rig", "dari rig-nya": de vorm "whole figure from its rig" in vertaling.
  - JA 「全身」 vóór of na 「ワンクリック」, en 「全身に関節」.
  - KO 「캐릭터 전체」.
  - ZH 「整个角色」 en 「全身关节」/「全身關節」.
  - "every joint from your rig" en "whole rigged character" (zin 28).
- A2:
  - "is skipped and the list says so" bij een bot dat niet herkend wordt.
  - KO 「건너뛴 관절은 그 이유」.
  - ZH 「跳过某个关节的原因」/「略過某個關節的原因」.
  - "a reason for any joint it skipped" (itch Pro, eerder).
- De vals alarm van "tries but cannot place" vraagt een toegestaan patroon met "tries".

Keuring van deze tabel: `n3-dortus-a1a2-keuring.md` (aparte keurder, één keuring). Uitslag: **Akkoord: nee**, met 2 moet-punten. Allebei verwerkt, zonder nakeuring:
- Zin 28 is toegevoegd.
- Bij 1, 4, 7, 10, 17 en 18 staan nu de extra plekken in meta en JSON-LD.

Kan-punten die open blijven:
- Grensgevallen voorleggen aan wie de claimlijst beheert:
  - home "every joint gets a type and a bend range"
  - docs "places a joint on each main bone"
  - KO en ZH met 放好
- Bij 20 tot 23 mag ook "Pro skips that joint without a warning". Dat is wat de code doet.
- `--alle` zonder `--alleen-zinnen` leest elke pagina als gratis. Gebruik ze daarom samen.
