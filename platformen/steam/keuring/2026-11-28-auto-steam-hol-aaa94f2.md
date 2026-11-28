# Keuring steam-hol, 28-11-2026, automatische keurder
Wat ik keurde: commits daad160..aaa94f2 (product steam-hol), alleen de tekst van de wijziging. Beelden, bewijsbestanden, KAART.md en de Hol 2.0 tak heb ik niet gezien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De eerste start is overal 96 px, en het menu gaat tot 240. Code (`proef.gd`, `strook.gd`), toets, LEES-MIJ-EERST en architectuur zeggen hetzelfde. Dit is wat Thijs vroeg (#372). | Feit | hoog | Een run op de Windows-runner met lege save en het logregeltje met de hoogte. |
| 2 | De les opnieuw voor oude saves en de terugkerende Gloop-les (#368, #406) hebben toetsen op de beslislogica. Die toetsen dekken grenzen, "nooit een tweede keer" en welkom 6 s. | Feit | hoog | Het gedrag in het echte spel staat in `bewijs-les-opnieuw/` en `bewijs-welkom-gloopteken/`, die ik niet kon lezen. |
| 3 | `begin_uit_save({})` en `opnieuw_uit_save({})` geven `WELKOM` en `true`, dus ook zonder save. Als een écht nieuw spel hier ook doorheen gaat, slaat een nieuwe speler de kijkstap over. Daar valt de eerste held en komt het eerste goud. | Vermoeden | laag | Een logregel van een run met `vers=1`: staat daar stap 1 (kijken)? Of de code van `laad` laten zien: komt een lege save daar nooit langs? |
| 4 | De code zegt dat 12 beelden per seconde de gelijke stappen van 58% naar 74% brengt, en dat 24 tijdens een moment maar 63% haalt. Haperen is dus kleiner, niet weg. Het commentaar zegt wel dat 24 "precies één stap om het andere beeld" geeft. | Feit (getal uit commentaar, bewijs niet gezien) | midden | `bewijs-fps-12/stappen-*.txt` nalopen en een film op 96 px met een lopende held naast een val. |
| 5 | `ontwerp.md` noemt nog 120 px als standaard en de winkelbelofte "96 tot 160". De code is nu 96 tot 240 met start op 96. De winkeltekst zit niet in deze wijziging. | Feit | hoog | De winkeltekst in `platformen/steam` controleren op "160". |
| 6 | De itch-pagina toont het spel op 240 px ("strook op ware maat"), maar een speler start op 96 px. Het eerste beeld na de download is dus kleiner en grover dan de schermen op de pagina. | Feit | hoog | Eén speelsessie op 96 px naast `schermen/1-op-je-scherm.png`. |
| 7 | De acht Hol 2.0 commits raken in deze wijziging alleen KAART.md (te groot om te lezen) en het ontwerpblad. De code staat op de tak `hol2-proef`. Hol 2.0 staat niet in `ontwerp.md`. | Vermoeden | laag | De wijziging van die tak apart laten keuren. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Twee oude toetsen zijn veranderd: de hoogte per dpi en "Gloop-les nooit een tweede keer". Beide volgen een bewust besluit (Thijs #372, Iris #399) en er zijn nieuwe toetsen bij. Dat is niet aangepast om te slagen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `tekst.gd` (480 regels) is gesplitst in `tekst_kaart.gd` (165). `eerste_minuut.gd` is ongeveer 366 regels. `toets_held.gd` heeft meer dan 1560 regels en `toets_systemen.gd` groeit door. Over `strook.gd` weet ik niets. | Feit voor drie bestanden, vermoeden voor `strook.gd` | midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is bijgewerkt voor Palet, Knop en kaartje, Beeldtempo, Robijnen, Licht om de held, Strook en Tekstvak. Er ontbreekt een regel voor `eerste_minuut.gd` (uitleg_v 2, Gloop-les die terugkomt), voor de nieuwe save-velden `uitleg_v` en `gloop_klik` bij Opslag, en voor de fijne korrel vanaf schaal 4 bij Gangwand en Kamerwand. | Feit | midden | architectuur.md bijgewerkt |
| 4 | In de tekst zie ik geen persoonsgegevens of sleutels. `speeltest/thijs-28nov-scherm*.png` zijn schermafbeeldingen van Thijs zijn eigen scherm. Of er iets persoonlijks op staat kan ik niet zien. | Vermoeden | laag | Geen persoonsgegevens |
| 5 | Het welkom "Heroes want your gold. Trap them first!" is in de code als concept gemarkeerd. Het bericht aan Thijs en de itch-pagina zeggen ook CONCEPT. | Feit | hoog | Spelerstekst Hats alleen als CONCEPT |
| 6 | Nieuwe cijfers dragen GEZIEN of GOK. De verwijzingen naar `bewijs-*` mappen heb ik niet kunnen nalopen, want de beelden en logs zijn niet meegestuurd. | Vermoeden | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 7 | De plakkaart zegt "AI generation: No" en de beelden komen uit een eigen filmopname van het spel, uit Blender en uit code. In de tekst staat geen AI-beeld of -geluid. | Feit (tekst), beelden niet gezien | hoog | Geen AI-beeld of -geluid op Steam |
| 8 | De kop van `strook.gd` zegt nog "standaard 200 px" en "10 fps (20 tijdens een moment)". Dat is nu 96 px en 12 en 24. | Feit | hoog | Code en uitleg gelijk houden |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Klimmen loopt nog op een klok van 0,1 s terwijl het beeld op 12 per seconde loopt, dus één op de zes beelden blijft een klimstap staan. Dat is hetzelfde hikje waar Thijs over klaagde ("het lagt"), nu op de ladder. | Klimstappen op dezelfde klok van 12 zetten als lopen. | klein |
| 2 | De Gloop-regel komt elke 45 s terug zolang je Gloop niet aanklikt. Dat kan na een kwartier irriteren. | Een plafond van twee of drie keer, of alleen terugkomen als de speler goud heeft om te kopen. | klein |
| 3 | Een nieuwe speler start op 96 px, kleiner dan de schermen in de winkel. Er staat nergens in het spel dat Height bestaat. | Eén hint na de eerste minuut op het bord, of een gratis zichtbare knop. | klein |
| 4 | Het zachte palet staat alleen op de grond, helden, Gloop en goud blijven vol. De blinde test noemde de stijl "cheap mobile". Of helden nu loskomen van een gedempte achtergrond of eruit vallen kan ik niet zien. | Een nieuwe blinde test met de grondversie, en kijken naar de helden op 1x. | midden |

## Deel C: is het goed genoeg?
Ik krijg alleen tekst te zien, dus ik geef geen cijfers. Daarom zijn de cijfers hieronder leeg.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen | Iris schreef 8/8/8 voor 3ccb86f en 7/7/7 voor 865530f. Voor de laatste versie 59d5b75 meldt het commit alleen "leuk 8". Het omslag v6 haalde plek 2,0 in de blinde test, met één rechter en twee rondes (plek 1 en plek 3). Daan zijn nakeuring (#358) staat nog open. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen | Zie hierboven; ik kan dit niet beoordelen zonder het te zien. |
| Zou Thijs er trots op zijn? | geen | Thijs zei zelf dat hij het "standaard op die versie" zou uitbrengen, wat bij deze kleine stand past. Zijn oordeel over de nieuwste versie ontbreekt nog. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.
**Kan:**
1. Controleren dat een écht nieuw spel (lege save) nog de kijkstap krijgt. Zie A3.
2. Klimstappen op de klok van 12 zetten. Zie C1.
3. `ontwerp.md`, de kop van `strook.gd` en de winkeltekst bijwerken voor 96 en 240, 12 beelden per seconde. Zie A5 en B8.
4. `architectuur.md` aanvullen met `eerste_minuut.gd`, de save-velden en de fijne korrel. Zie B3.
5. Controleren dat er op de schermen van Thijs in `speeltest/` niets persoonlijks staat. Zie B4.
6. Grote toetsbestanden (`toets_held.gd` en `toets_systemen.gd`) opsplitsen en de grootte van `strook.gd` nakijken. Zie B2.
7. Iris, Daan en Thijs keuren het beeld en het speelplezier. Daan zijn `Akkoord: ja` staat nog niet in `ontwerp.md`, dus live zetten kan nog niet.

---
Automatische keurder, model `claude-sonnet-5-5`, 98447 tokens in, 15959 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
