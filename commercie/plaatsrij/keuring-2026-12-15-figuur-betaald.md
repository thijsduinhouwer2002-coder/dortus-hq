# Keuring betaald figuur G (30 cm, standaard, printgids), 15 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-15-figuur-betaald.md`, `producten/figuren/vroid-betaald/` (beelden hoofd-1600x1200, hoofd-1200x1200, delen-1600x1200; printgids.md en de drie paginabeelden van printgids.pdf; stand/stand_standing.stl en stand_info.json), release `voorbeeldfiguur-G` (uitslag.json, free_README.txt, log.txt met curl), hoofdbeelden ZIPGUY en CGPro (met curl opgehaald en met Read bekeken). Ik heb niets gebouwd of veranderd.
Akkoord: **nee**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "8 points of articulation" klopt: uitslag.json noemt 2 ellebogen, 2 knieën, 2 schouders (Ball ±20°), 2 heupen (Hinge 0 tot 56°), nek overgeslagen. Zelfde in log.txt en README. | feit | hoog | gezien met curl |
| A2 | Release: aangemaakt 14 dec 14:57 UTC, torso, README en uitslag vervangen 15 dec 09:20 UTC. Het concept zegt "15 dec 09:20 UTC": klopt met de assets. | feit | hoog | `updated_at` in de API |
| A3 | Standaard: STL is gesloten (trimesh watertight True), 87,2 cm³, maat 120 x 120 x 215 mm, zoals concept en gids zeggen. Klem 3,2 mm wand, 7 mm hoog, opening 32,28 mm tegen taille 32,74 mm (stand_info.json). Of de klem goed klemt en niet breekt bij 0,9 mm opbuigen is niet getest (concept zegt zelf GOK). | feit (maten), vermoeden (werking) | hoog / laag | echte print |
| A4 | **Tekst belooft meer dan getest is.** "The stand holds her at the waist, so the pose stays", samenvatting "a stand that holds her at the waist", gids stap 5 "so it holds the figure", en "pose her the way you want". Niemand heeft de klem of de wrijving van de gewrichten geprint. | feit (tekst), vermoeden (of het waar is) | hoog | echte print van een codehouder |
| A5 | **Schouders ±20° rond de T-pose.** Het figuur is in T-pose gesneden (delen-beeld toont T-pose) en de schouder draait maar 20° elke kant op. De armen kunnen dus niet langs het lichaam hangen; ze blijven ongeveer horizontaal. Het hoofdbeeld laat dat ook zien (beide armen bijna horizontaal). De tekst "pose her the way you want ... arms out" laat een koper denken aan vrij poseren. Een koper die "armen naar beneden" verwacht, voelt zich bedrogen. | feit (±20°, T-pose), vermoeden (dat ±20° vanuit de T-pose telt) | hoog | in Blender de schouder 20° omlaag draaien en kijken waar de arm uitkomt |
| A6 | **Delenbeeld toont geen 9 losse delen.** Kop "9 parts and a stand", maar de dijen hangen zichtbaar vast onder de rok (ingezoomd: geen ruimte tussen rok en dij, de heupgewrichten zijn niet te zien). Je telt 7 losse stukken. Ook in de gids (pagina 1) staat dit beeld. | feit | hoog | zoom op het beeld; de heup uittrekken in de Exploded view |
| A7 | Extra handen eerlijk weggelaten, tekst noemt geen handen. Klopt met de opdracht. | feit | hoog | concept punt 3, tekst |
| A8 | Printgids Engels: onderdelen, oriëntatie, "suggested settings" ("A starting point, not a guarantee"), montagevolgorde, blok "Made with Click Joints Pro: turn your own character into a poseable figure" met de juiste utm-link (curl geeft 200). Geen bewering dat wij printten, geen "not print tested". | feit | hoog | gelezen, curl |
| A9 | Gids is dun op het lastige deel: geen beeld bij oriëntatie of montage, "Turn the thigh first so the leg bends the right way" zegt niet welke kant. Hoe de tong van een scharnier ligt ten opzichte van de laaglijnen (sterkte) staat er niet. Pagina 3 is voor 80% leeg. | feit | hoog | gids lezen |
| A10 | Winkelconcept compleet volgens opdracht: STATUS WACHT OP ECHTE PRINT bovenaan, titel, prijs $9 (binnen $9 tot $12), droom eerst, tags, bestandslijst, licentiecheck voor de hoofdchat in Chrome. | feit | hoog | concept |
| A11 | **Waarom betalen?** De tekst zegt eerlijk dat de delen gelijk zijn aan de gratis versie. Wat je koopt: één standaard en een PDF. Naast ZIPGUY ($20: 12 paar handen, standaard, wapens, echte print) en CGPro ($5: slicer-instellingen, bouwvideo, echte prints) is $9 voor een standaard plus gids te veel. Een koper die de gratis versie ziet, betaalt niet. Het eigen voorstel (0,15 en 0,25 mm varianten, "fits your printer") is het echte verschil en staat nog niet in het pakket. | vermoeden | midden | verkoop na plaatsing; blik op de gratis pagina's |
| A12 | Standaard 215 mm hoog met een paal van 12 x 9 mm, staand geprint: bovenin kan hij gaan wiebelen (ringing, losse laag), en arm plus klem hangen op 200 mm in de steun. Past niet op een A1 mini (concept noemt dat). | vermoeden | midden | echte print; of standaard in twee delen (voet + paal met pen) |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py`: "Controle openbare repo: OK". Geen persoonsgegevens gezien. | feit | hoog | regel 2 |
| B2 | Geen AI in titel of beeld; render is overal duidelijk een render ("Render in Blender, not a photo of a print." op alle drie de beelden en in gids en tekst). Geen "not print tested". Geen "wij printten" of "het klikt". | feit | hoog | regel 5 |
| B3 | "Beloof niet meer dan getest is" wordt geschonden door A4 en A5 ("so the pose stays", "holds her", "the way you want"). | feit | hoog | regel 5 |
| B4 | Cijfers in het concept met GEZIEN en GOK (gewicht ±105 g GOK, klem GOK, zip ±25 MB GOK). De zin "Gumroad neemt bestanden tot 16 GB" staat zonder bron. | feit | midden | regel 5 |
| B5 | Geen "VRoid" in de titel; bron en CC0 genoemd met link. De licentie van de koper zelf (mag hij prints verkopen?) staat nergens; bij CC0-bron en een betaald bestand hoort één zin. | feit | hoog | eerlijk, duidelijk |
| B6 | Hoofdbeeld en prijs moeten nog door Daan of Lotte, het hoofdbeeld ook door de blinde test. Geen uitslag GESLAAGD gezien. | feit | hoog | CLAUDE.md keuren, skill keuren |
| B7 | Bestanden klein (gids 74 regels, scripts onder 6 KB). | feit | hoog | ±400 regels |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hoofdbeeld: rustig, effen staalblauw, getal op het beeld, standaard logisch geplaatst (paal achter, schoor, klem onder de borst). Maar de render toont de lage polygonen van het VRoid-model (hoekige mouwen, hoekige rokzoom) en een stijve pose met beide armen horizontaal. Het leest als een spelmodel, niet als een verzamelfiguur. | echte printfoto als beeld 1 (staat al in het plan); in de render één arm zichtbaar anders (binnen ±20°) en een iets lagere camera | midden |
| C2 | "STL files · stand included" is dun en grijs, valt weg. | dikker of lichter | klein |
| C3 | Delenbeeld heeft geen pijlen of nummers; een koper ziet niet waar het gewricht zit. Heupen onzichtbaar (A6). | heup uittrekken, kleine labels | klein |
| C4 | Niets extra om mee te spelen (geen handen, geen tweede gezicht, geen accessoire). Bij de toppers verkoopt juist dat het figuur als speelgoed. | spelingvarianten 0,15/0,25 mm als echte meerwaarde, of later een tweede hoofd of handen | midden tot groot |

## Deel C: is het goed genoeg?
Blinde test voor het hoofdbeeld: niet gedaan, dus akkoord hoe dan ook nee.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Naast [ZIPGUY](https://3dzipguy.gumroad.com/l/3dzipguy) (echte PLA-print, 12 paar handen, standaard, wapens uitgestald, "1:12 SCALE" en merk) en [CGPro](https://cgproasmr.gumroad.com/l/XEVKqk) (twee echte prints in kleur, actie in het beeld) is onze render netjes en eerlijk, maar een spelmodel in T-pose-armen zonder echte print en zonder extra's. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 4 | Bekijken ja, kopen nee: dezelfde delen zijn gratis, en $9 voor een standaard en een PDF weegt niet op tegen CGPro voor $5 met video en echte prints. |
| Zou Thijs er trots op zijn? | 6 | Eerlijk, compleet en goed uitgezocht (standaard echt op de torso gemeten), maar het product is nog geen product waar iemand voor betaalt. |

## Moet (blokkeert akkoord)
1. **Beloftes terug naar wat getest is** (A4, B3): weg met "so the pose stays", "holds her at the waist" als feit, "so it holds the figure" en "pose her the way you want". Bijvoorbeeld "a stand with a clip for the waist" en "the clip is about 0.9 mm narrower than the waist, so it is made to grip". Tot een echte print het laat zien.
2. **Schouderbereik eerlijk** (A5): zeg in tekst en gids dat de armen ongeveer 20° rond de uitgestrekte houding bewegen en niet langs het lichaam kunnen hangen. Controleer eerst in Blender of ±20° vanuit de T-pose telt.
3. **Delenbeeld moet 9 losse delen tonen** (A6): dijen zichtbaar los van de torso, zodat "9 parts" klopt met wat je ziet. Ook in de gids.
4. **Een reden om te betalen** (A11): of de spelingvarianten (0,15 en 0,25 mm) in het pakket en dan $9, of de prijs naar $5 (of $5+ betaal wat je wilt). Prijs daarna laten keuren door Daan of Lotte.
5. Blinde test en keuring van het hoofdbeeld door Daan of Lotte; de echte printfoto als beeld 1 (staat al in de status).

## Kan (mag later)
- Gids: één beeld per oriëntatie en bij de heup ("bend direction"), hint over laaglijnen bij scharnieren, pagina 3 benutten (bijv. de Click Joints-blok met een beeld van "your character, same joints").
- Eén zin over de licentie voor de koper (prints voor jezelf, of mag hij ze verkopen; Studio-variant kan later).
- Standaard in twee delen (voet en paal met pen) zodat hij plat print, sterker is en op meer printers past.
- "STL files · stand included" beter leesbaar; render met iets minder stijve armen binnen het bereik.
- Titel: "G" zegt een koper niets; iets als "Poseable Anime Girl Figure, 30 cm, Articulated STL with Stand".
- Bron noemen bij "Gumroad neemt bestanden tot 16 GB" of de zin weglaten.
