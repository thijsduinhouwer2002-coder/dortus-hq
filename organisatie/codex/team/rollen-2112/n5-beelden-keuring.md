# Keuring N5 beelden (A1 in het plaatje), 21 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: `n5-proef/beelden/gumroad-free-cover-2026-12-21-1920x1080.jpg`, `n5-proef/beelden/click-joints-free-vs-pro-1920.jpg`, de twee oud-naast-nieuw-beelden en `n5-proef/beelden/maak.py`, tegen `commercie/filmpjes/recept/vervang/gratis-pro/2026-12-12-gratis-16x9-en-1920x1080.jpg` en `dortus-site/click-joints/press/click-joints-free-vs-pro-1920.jpg`. Bekeken met Read, uitsneden op volle resolutie en metingen met PIL in de scratchmap (niet in de repo).
Akkoord: ja voor het perskitbeeld. Gumroad-cover: tekst en tekstwerk akkoord, live als hoofdbeeld pas na een blinde test met uitslag GESLAAGD op dit nieuwe bestand (zie Moet 1).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Cover: "Pro: the whole figure in one click" is vervangen door "Pro: joints from your rig in one click", letterlijk de toegestane A1-zin uit `claimlijst.md` r11 | Feit (gezien in beeld en in `maak.py` r22) | hoog | |
| 2 | Cover: geen A3-claim (geen "all 9", "every joint", "9 of 9") en geen C3-woord ("printed", "clicks", "snap", "holds a pose") in het beeld. "Made with Pro" en "Render" blijven, zoals in het gekeurde origineel | Feit | hoog | |
| 3 | Cover: alleen het tekstvak is anders. Verschil boven 6 grijswaarden alleen in x 1138 tot 1823, y 696 tot 757. De regel is gemaakt met hetzelfde recept (`opmaak_winkels.py` r117, zelfde letter SBS 40, wit, rand 5), dus letter, dikte, kleur en zwarte rand zijn gelijk; op 2x vergroot geen verschil te zien | Feit (gemeten) | hoog | |
| 4 | Cover: de nieuwe regel staat gecentreerd op dezelfde as als de oude (midden x 1481,5 tegen 1481,0), zelfde hoogte (inkt y 707 tot 745). Hij is breder (x 1147 tot 1816 tegen 1175 tot 1787) en steekt links en rechts iets buiten de witte "Click Joints FREE"-knop, maar blijft ruim binnen het beeld (rechts ongeveer 97 px marge). Geen resten van de oude tekst | Feit | hoog | |
| 5 | Perskit: kop rechts is "Pro: joints from your rig", de ondertitel "One click on your rigged character" is onveranderd. Samen zeggen ze "joints from your rig, in one click": dat is A1-toegestaan en zegt niet dat alle gewrichten geplaatst worden. Geen A3- of C3-woorden | Feit | hoog | |
| 6 | Perskit: tekstwerk gemeten. Kleur van de letters (158,232,195) tegen oud (159,233,196): gelijk binnen JPEG-ruis. Achtergrond na overschilderen (18,23,27), gelijk aan het origineel, ook naast de scheidingslijn (x 963 ongewijzigd). Letterhoogte: P-schacht 29 px breed in beide, P van y 37 of 38 tot 81 (1 px, onzichtbaar). Midden van de kop x 1441,0, precies als oud en recht boven de ondertitel (x 1122 tot 1757). Op 2x vergroot zelfde letter (Segoe UI Bold) en zelfde rand: geen naad, geen restpixels van "the whole figure" | Feit (gemeten) | hoog | |
| 7 | Perskit: buiten het tekstvak alleen JPEG-ruis van het opnieuw opslaan (hoogste verschil 8 van 255, gemiddeld 0,07). Niet te zien | Feit | hoog | |
| 8 | Keuze kop plus bestaande ondertitel in plaats van de volle zin: klopt. De kop is nu 708 px breed tegen 635 px voor de ondertitel; de volle zin met "in one click" zou in deze lettermaat ver over de rechterhelft lopen of een kleinere letter vragen dan de linkerkop, en "one click" staat al in de ondertitel. Dubbel "rig" en "rigged" leest iets herhalend, maar is niet fout | Feit (breedte gemeten), oordeel over leesbaarheid is mijn vermoeden | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen AI-beeld: cover is dezelfde render (pixels buiten het tekstvak gelijk), perskit dezelfde Blender-opname ("Recorded in Blender" blijft). Alleen tekst met PIL | Feit | hoog | CLAUDE.md harde regel 5 |
| 2 | Geen persoonsgegevens in beeld of in `maak.py` (paden naar renders: "staan bij Thijs") | Feit | hoog | harde regel 2 |
| 3 | De robot in het perskitbeeld toont alle gewrichten geplaatst. Dat is een echte opname van één voorbeeld, ongewijzigd, en de kop belooft geen "alle"; geen claimprobleem, wel de plek waar A1 zou terugsluipen als iemand de kop ooit weer verandert | Vermoeden | midden | claimlijst A1 en A3 |
| 4 | De Gumroad-cover is een hoofdbeeld. De blinde test GESLAAGD (`organisatie/blindtest/uitslag/click-joints-gratis-gumroad-gratispro-hoofdbeeld-2026-12-12-2101.md`) hoort bij het oude bestand, niet bij dit nieuwe | Feit | hoog | skill keuren, deel C; CLAUDE.md "hoofdbeeld door de blinde test" |
| 5 | Zelfde A1-tekst staat nog in de itch gratis cover 630x500, het BOOTH-vierkant, de perskit-zip en clip 6; die vallen buiten deze opdracht en staan eerlijk genoemd in `n5-scan-2112.md` | Feit | hoog | claimlijst A1 "elke pagina en winkel" |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Cover: een koper ziet bijna niets anders; de nieuwe regel is iets breder dan de Free-regel erboven en dan de knop, waardoor het tekstblok rechts iets minder strak oogt | Niets nodig; mag later met lettermaat 38 als het blok strakker moet | klein |
| 2 | Cover: "joints from your rig" is minder dromerig dan "the whole figure" maar zegt eerlijk wat Pro doet; voor de doelgroep (VRoid, weinig Blender) is "rig" wel een vakwoord | Mag later: "Pro: joints placed from your rig in one click" of vergelijkbaar, alleen als het binnen A1 blijft en past | klein |
| 3 | Perskit: kop en ondertitel lezen als één zin; voor pers is dit duidelijk | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Gelijk aan het origineel, dat in de blinde test plek 1 haalde tegen JointLab, NB Figure Joints en Cut Flex (links in de uitslag hierboven); het tekstwerk is niet van het origineel te onderscheiden |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Zelfde beeld, eerlijkere Pro-regel; de droom (figuur op het bureau, "Your avatar. In your hand.") blijft de blikvanger |
| Zou Thijs er trots op zijn? | 8 | Geen zichtbare naad of rest, kleur en letter exact; alleen de wat langere regel |

## Moet (blokkeert akkoord)
1. Gumroad-cover: draai na de commit de blinde test opnieuw op dit nieuwe bestand (set `click-joints-gratis-gumroad-gratispro-hoofdbeeld.json` met het nieuwe pad). Pas bij GESLAAGD als hoofdbeeld live zetten (ook op itch of free-vroid-figure als die hetzelfde beeld tonen). Het perskitbeeld heeft dit niet nodig en mag live.

## Kan (mag later)
1. Cover: Pro-regel iets kleiner (38) zodat hij niet breder is dan de knop erboven.
2. Rest van A1 in beelden oppakken: itch gratis cover, BOOTH-vierkant ("全身をワンクリック"), perskit-zip, clip 6.
3. Perskit: bij een volgende versie "rig"/"rigged" niet twee keer onder elkaar.
