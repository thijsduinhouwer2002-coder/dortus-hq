# Keuring N3 dortus.com A1 en A2 (27 zinnen) en claimscan.py --alle/--alleen-zinnen, 21 dec, keurder
Wat ik keurde: sectie "dortus.com: alle Click Joints-pagina's, `--zinnen` en nalezen met de hand" onderaan `n3-claimscan-2112.md` (werkboom, nog niet gecommit) en de diff in `organisatie/controle/claimscan.py`
Akkoord: nee

Kort: het werk klopt grotendeels. Alle 27 zinnen staan live, de regels kloppen, de A2-grond in rig.py klopt, de voorstellen zijn eerlijk en de lijst is ongewijzigd. Twee gaten maken het nee: een duidelijke A1-zin op /click-joints/gids/ ontbreekt, en de tabel noemt niet dat de DE-, FR-, PT- en ID-zinnen ook in meta description, og:description en JSON-LD staan (en ZH 17 en 18 in de FAQ-JSON-LD). Wie alleen de tabel volgt, laat die staan.

Eigen curl: 24 pagina's om 21:03 UTC (alle 200), in mijn kladmap `keur-a1a2`. Tekst uit HTML gehaald (tags weg), en per zin gezocht.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle 27 zinnen staan live, niet alleen een steekproef: 27 van 27 letterlijk gevonden op de genoemde pagina (curl 21:03 UTC). Bij 22 en 23 heb ik het deel "that joint is skipped and the list says so" gezocht. | Feit | hoog | |
| 2 | Regel A1 klopt voor 1 tot 19 (vertalingen van "whole figure in one click" / "from its rig", 全身, 캐릭터 전체, 整个角色, 全身关节; 19 "every joint from your rig" is terecht als grens A3 gemerkt). A2 klopt voor 20 tot 27. | Feit (getoetst aan claimlijst A1, A2) | hoog | |
| 3 | "If a bone is not recognised, that joint is skipped and the list says so" is onwaar volgens rig.py: r1072 `lijst = gewrichten(arm, self.meer)` neemt alleen herkende botten; alleen de lus over die lijst vult `overgeslagen` (r1161, 1372, 1380; r1387 is losse delen); r1419 toont "Skipped:". Een niet herkend bot komt dus nooit in de lijst. Kleine uitzondering: herkent hij geen enkel bot, dan komt er wel een melding (r1073 tot 1075, "No shoulders, elbows, hips, knees or neck found"). Per gewricht is er geen melding. | Feit (code gelezen, niet in Blender gedraaid) | hoog | Een Blender-run met een rig met één hernoemd bot |
| 4 | Voorstellen 1 tot 12 (DE, FR, PT, ID) zeggen hetzelfde als de toegestane EN-zinnen uit A1 ("places the joints from your rig in one click. Results vary by model.") en passen in de zin eromheen (vous in FR, -mu in ID, zoals de pagina). Niet groter dan de waarheid. Ik ben geen moedertaalkeurder: taalkeuring blijft nodig, zoals de maker zelf zegt. | Vermoeden (betekenis), feit (past in de context) | midden | Taalkeurder per taal |
| 5 | Voorstellen 13 tot 18 (JA, KO, ZH): "places the joints / main joints in one click/at once, results vary by model". Gelijk aan de toegestane EN-zinnen (A1, en de docs-lijn "places the main joints at once"). 13 laat "tot printdelen" weg; dat is kleiner, niet groter. Geen moedertaalkeurder. | Vermoeden | midden | Taalkeurder |
| 6 | Voorstellen 20 tot 24: "may skip that joint without a warning, so check every joint; you can try it by hand". Eerlijk. "may" is zwakker dan de code (een niet herkend bot wordt altijd overgeslagen), maar door de uitzondering in punt 3 is "may" verdedigbaar en nooit groter dan de waarheid. Het stuk met de hand volgt A6 ("try"). | Feit | hoog | |
| 7 | Voorstellen 25 tot 27 (KO, ZH) halen de reden-belofte weg en voegen de slotzin toe. Nodig: ko/avatar, zh-hans/avatar en zh-hant/avatar hebben nu helemaal geen slotzin (gezocht op 경고, 提示, 警告: geen treffer in die zin). Betekenis gelijk aan "some joints may be skipped, so check every joint before you print, even if you see no warning". Geen moedertaalkeurder. | Feit (slotzin ontbreekt), vermoeden (vertaling) | midden | Taalkeurder |
| 8 | De bewust blijvende zinnen zijn terecht: "Joints it tries but cannot place … with the reason" (docs) klopt door "tries" (geprobeerde gewrichten komen in `overgeslagen` met reden); heupen en ellebogen die worden geprobeerd krijgen een reden; "9 of 9" en 「9つの関節がすべて入りました」 zijn een meetuitslag (A3); "the panel tells you why" gaat over de wandcontrole; 「すべての関節が自動で入るとは限りません」 is een beperking. | Feit (code en pagina) | hoog | |
| 9 | **Gemist (A1):** /click-joints/gids/ zegt "Click Joints Pro does your whole rigged character in one click: see Pro." Dat is de verboden A1-vorm "whole figure in one click". Stond ook al in de kopie van 20:58 (`site-alle/click-joints_gids.txt`). Niet in de tabel en niet bij "bewust laten staan". | Feit | hoog | |
| 10 | **Gemist als plek:** zin 1, 4, 7 en 10 (DE, FR, PT, ID) staan ook in `<meta name="description">`, `og:description` en JSON-LD `description` (r9, r24, r46 van de pagina's, als "Gratis zum Ausprobieren; Pro baut die ganze Figur mit einem Klick." enz.). Zin 17 en 18 staan ook in de FAQ-JSON-LD (r45 op zh-hans en zh-hant). De tabel noemt één plek per zin. Claimlijst A1 zegt uitdrukkelijk "ook de FAQ en JSON-LD". De meta description is wat Google toont. | Feit | hoog | |
| 11 | Grensgevallen die de tabel niet noemt, geen duidelijke A1: home "Recorded in Blender: one click on Figure from rig, every joint gets a type and a bend range." (beschrijft een opname; "every joint" kan gelezen worden als: alles komt erin); docs #from-rig "Reads the rig and places a joint on each main bone" (zegt eigenlijk "elk hoofdbot", wat een niet herkend bot niet waarmaakt; de zin erna met "tries" verzacht het); /click-joints/ meta "Pro builds the figure from a VRoid, VRChat or Mixamo rig" (zonder "whole"); KO 「어깨, 목, 고관절, 팔꿈치, 무릎에 관절을 한 번에 넣습니다」 en ZH 「一次放好肩、颈、髋、肘、膝的关节」 (放好 = af geplaatst, alle vijf genoemd). | Vermoeden | midden | Beslissing van wie de claimlijst beheert |
| 12 | Opdracht: /click-joints/es/ overgeslagen, niets geplaatst, lijst ongewijzigd. Klopt. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `claimzinnen.json` sha256 = 2a13482056201ebf74010afd6492db34683c5bf9c24fe85ca5d27fbd53dff29a, gelijk aan de opdracht. | Feit | hoog | lijst niet veranderen |
| 2 | `claimscan.py --lijst`: exit 0, zelfde lijst. `claimzinnen_proef.py`: exit 0, N5 0 van 25, A1 3 van 3, A2 8 van 8, toegestaan 0 van 4, patches oud/nieuw zoals verwacht. | Feit | hoog | tests niet aangepast |
| 3 | `--map site-alle --alle --alleen-zinnen`: exit 1, 9 alarmen op 42 pagina's, zoals in het verslag. Gewone run en `--zinnen` zonder `--alle` lezen nog `claimwoorden.json` (exit 2 op deze map omdat de namen anders zijn, zoals het hoort). De diff is klein (10 regels erbij), raakt de functiescan en de lijst niet. | Feit | hoog | |
| 4 | Met `--alle` krijgt elke pagina product "gratis". Onder `--alleen-zinnen` maakt dat niets uit (zin_scan kijkt niet naar product). Met `--alle` zonder `--alleen-zinnen` kan de functiescan Pro-pagina's als gratis behandelen en vals alarm geven. | Vermoeden (code gelezen, niet gedraaid) | midden | |
| 5 | `check.py`: "Controle openbare repo: OK". Geen productcode gewijzigd (`git diff -- producten/` leeg; de losse bestanden onder producten zijn van eerder, bv. grof_net.py van 13 dec). Geen persoonsgegevens in de sectie. | Feit | hoog | regels 2 en 6 |
| 6 | Cijfers en zinnen zijn GEZIEN met tijd (curl 20:58 UTC); "Uitslag 27, lijst vond 8" is na te gaan. Dat er nu 28 zijn (punt A9) maakt "27" onjuist. | Feit | hoog | regel 5 |

## Deel C: beeld en plezier
Kort, met opzet: dit is een interne lijst met voorstellen, geen klanttekst die nu live gaat. De voorstellen lezen gewoon, verkopen nog steeds het gemak ("in one click") zonder te veel te beloven. Geen cijfers, want er is niets te zien voor een klant. Elke vertaalde vervangzin moet vóór plaatsen nog langs een taalkeuring en de gewone keuring voor klanttekst.

## Moet (blokkeert akkoord)
1. Voeg aan de tabel toe: /click-joints/gids/ "Click Joints Pro does your whole rigged character in one click: see Pro." (A1), met een voorstel volgens de toegestane A1-zin, bv. "Click Joints Pro places the joints from your rigged character in one click: see Pro." Pas het totaal aan (28).
2. Zet bij zin 1, 4, 7, 10 dat ze ook in meta description, og:description en JSON-LD description staan (r9, r24, r46), en bij 17 en 18 dat ze ook in de FAQ-JSON-LD staan (r45), met de vorm zoals daar ("Gratis zum Ausprobieren; …"). Anders blijft A1 in het Google-fragment staan.

## Kan (mag later)
1. Grensgevallen uit A11 voorleggen aan wie de claimlijst beheert (home "every joint gets a type and a bend range", docs "places a joint on each main bone", meta "/click-joints/" "builds the figure", KO/ZH met alle vijf gewrichten en 放好).
2. In voorstel 20 tot 23 kan "Pro skips that joint without a warning" in plaats van "may skip": dat is wat de code doet. "may" is ook goed.
3. `--alle` zonder `--alleen-zinnen` een waarschuwing laten geven, of het product uit de bestandsnaam halen, zodat de functiescan geen Pro-pagina als gratis leest.
4. Voor versie 2 van de lijst: patroon "whole rigged character", en de toegestane vorm met "tries" (staat al in het verslag).
