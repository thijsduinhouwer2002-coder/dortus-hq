# Keuring kits kogelsteel (D en G, opening 0,98), 15 dec 2026, aparte keurder (keurder-kits-kogelsteel)
Wat ik keurde: commercie/plaatsrij/2026-12-15-kits-kogelsteel.md, de README's van gratis D, gratis G en betaalde D (uit de releases), de 4 beelden, AvatarSample_G_uitslag.json, de 5 BOOTH-zips in dortus-uitgaven/kits-kogelsteel-2026-12-15, en de live teksten op dortus.com, Gumroad en BOOTH (curl).
Akkoord: nee

De kits zelf zijn goed. Het nee komt door het per-platform-overzicht: er ontbreekt een plek (dortus.com) en op drie plekken staat nog oude tekst ("hips 0 to 60", "firm, even pressure", fit test zonder openingen) waarvoor de plakkaart geen vervangende tekst geeft.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Gratis D: 10 STL's in parts, 26 in fit_test; gratis G: 9 en 26; betaalde D: 10 en 26. De fit test heeft 5 kogels, 5 scharnieren en 3 openingskogels (0_96, 0_98, 1_00), elk A en B. Klopt met de README's. | feit (ls) | hoog | |
| 2 | Maten zelf nagemeten met meet_stl.py: D nek 8,49/8,32 (0,980), D linkerschouder 10,48/10,28 (0,980), D rechterschouder 10,98/10,76 (0,980), G linkerschouder 7,99/7,82 (0,979), G rechterschouder 8,49/8,32 (0,980); steel 5,66 / 7,06 / 6,66 / 4,78 / 5,66. Gelijk aan de tabel van 15 dec 08:37. (De treffers in de onderarmen zijn de ronde scharniereinden, geen kogels.) | feit | hoog | |
| 3 | Heupen: D links 0 tot 56, rechts 0 tot 60; G beide 0 tot 56. Gelijk in README's en uitslag.json. | feit | hoog | |
| 4 | Geen "0.85", geen "firm", geen "email" in de gratis README's; de betaalde houdt "reply to our email" zoals bedoeld. De README's op de release zijn byte voor byte gelijk aan wat ik keurde (sha256 f099ec52... en 6cf412d5..., curl). De gratis zip van D staat live (200, 17.956.780 bytes). | feit | hoog | |
| 5 | dortus.com /avatar/free-kit/ en /ja/avatar/free-kit/ linken naar deze release-zip, maar staan niet in het overview. Daar staat nog: "Hips: hinges that bend 0° to 60°" / "股関節：ヒンジ（0°〜60°）", "firm, even pressure", de fit test met alleen 5 kogels en 5 scharnieren, en "ZIP, 15 MB" (nu 18,0 MB). | feit (curl) | hoog | |
| 6 | Gumroad free-vroid-figure: tekst zegt "Hips: hinges that bend 0° to 60°", "firm, even pressure" en de oude fit test. De plakkaart zegt alleen "nalezen"; er moet vervangende tekst bij. | feit (curl) | hoog | |
| 7 | BOOTH 9318023: tekst zegt "股関節：ヒンジ（0°〜60°）" en de oude fit test (5 en 5). Plakkaart noemt bij BOOTH alleen de zips, niet de tekst. | feit (curl op items/9318023.json) | hoog | |
| 8 | Printables 1944474 en Cults3D gaven met curl geen tekst (Cloudflare/JS, 5 kB). Waarschijnlijk staat ook daar "0° to 60°" en "firm" (zelfde bron plak-gratis-avatarkit.md). | vermoeden | midden | hoofdchat leest de tekst in Chrome voor het vervangen |
| 9 | De BOOTH-zips bevatten de gratis D-README, maar zip 1 en 2 hebben head en torso als .3mf terwijl de README "Body_head.stl" en "Body_torso.stl" noemt, en geen enkele zip heeft exploded.jpg terwijl de README zegt "Look at exploded.jpg first". | feit (zipfile) | hoog | |
| 10 | Updateregel: "the neck under each ball is thicker". Bij D heet ook een gewricht "Neck"; een lezer kan denken dat alleen de nek is aangepast. Inhoudelijk klopt het: alle vijf stelen zijn dikker (4,95 naar 5,66; 6,47 naar 6,66; 6,17 naar 7,06; 4,64 naar 4,78). | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Nergens "klikt", "fits" als belofte, "we printed" of "not print tested". "We don't print or ship anything, and we can't promise how a part prints on your printer" staat in alle drie. De zin "it takes some even pressure to push the ball past the rim" beschrijft het ontwerp, geen getest resultaat; aanvaardbaar, net als het eerder gekeurde "firm". | feit | hoog | 5 |
| 2 | Gratis README zegt eerlijk "This free kit comes in 0.20 mm and 98% only" en dat alleen Click Joints Pro een andere opening of speling maakt. Geen verborgen Pro-belofte. | feit | hoog | 5 |
| 3 | Geen persoonsgegevens in README's of plakkaart. De klantnaam "Jim" staat in de plakkaart (voornaam, geen mailadres); zelfde als in eerdere bestanden. | feit | midden | 2 |
| 4 | Cijfers in de plakkaart dragen GEZIEN. | feit | hoog | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een printer zonder Blender die op de fit test ziet dat 96% beter past, heeft geen gratis weg. | Kan later: zeg dat ze via de feedbacklink kunnen laten weten welke opening paste (geen belofte van een nieuwe kit). | klein |
| 2 | De nieuwe 98%-zin is helder: wat de rand doet, recht indrukken, niet draaien. | | |
| 3 | Beelden (D exploded, G exploded, G render geposeerd, G render uit elkaar): alle delen aanwezig (D 10, G 9 met hoofd aan de romp), kogels op de schouders (en nek bij D) zichtbaar, geen losse stukken of gaten die nieuw zijn. Het haar is rafelig en de rok van D heeft twee boogjes bij de heupscharnieren; dat was er al. | | |

## Deel C: is het goed genoeg?
Geen nieuw hoofdbeeld, dus geen blinde test nodig; de beelden blijven zoals gekeurd.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Zelfde beelden als de gekeurde versie; README helder en eerlijk. |
| Zou ik het zelf downloaden? | 8 | Gratis, CC0, fit test met openingen is een echte verbetering na de printfeedback. |
| Zou Thijs er trots op zijn? | 8 | Ja, mits de oude "0 to 60"- en "firm"-teksten op de winkels ook weg zijn. |

## Moet (blokkeert akkoord)
1. Overview aanvullen met dortus.com /avatar/free-kit/ en /ja/avatar/free-kit/: heupen ("left 0° to 56°, right 0° to 60°" / JA idem), "firm, even pressure" vervangen door de 98%-zin, fit test met de drie openingen, ZIP 18 MB. De maker zet dit zelf live en controleert met curl.
2. Voor Gumroad free-vroid-figure, BOOTH 9318023 (JA), Printables 1944474, Thangs en Cults3D: kant-en-klare vervangende zinnen in de plakkaart (heupen, de 98%-zin in plaats van "firm", de fit test met 26 bestanden en drie openingen), in Engels en voor BOOTH in het Japans. "Nalezen" is niet uitvoerbaar voor de hoofdchat. Deze nieuwe winkelzinnen kort laten nakeuren.

## Kan (mag later)
1. BOOTH-zips: README noemt Body_head.stl en Body_torso.stl (in de zip zijn het .3mf) en verwijst naar exploded.jpg dat niet in de zips zit. Een korte regel bovenaan ("On BOOTH: head and torso are .3mf; the exploded picture is on the item page") of exploded.jpg in zip 5 (fit test, 1,8 MB, ruimte genoeg onder 3,8 MB).
2. Updateregel: "the neck under each ball" wordt "the stem under each ball", zodat het niet over het nekgewricht lijkt te gaan.
3. Printables G (1957720) heeft nooit publiek gestaan met 85%; daar mag de updateregel weg of zonder "(was 85%)".
4. Gratis README: één zin dat je via de feedbacklink kunt laten weten welke opening of speling op jouw printer paste.
