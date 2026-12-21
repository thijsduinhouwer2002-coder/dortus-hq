# Keuring galerij-2212 (GUMROAD-2112), ma 21 dec 2026 23:20 NL, losse keurder
Wat ik keurde: `galerij-2212.md`, `galerij-2212/gratis-vs-pro-2212-*.jpg`, `galerij-2212/pro-bewijs-r8-*.jpg`, `maak.py`, `r8.py` (nog niet gecommit).

**Akkoord: nee** (nakeuring 23:55 NL, onderaan: stappen nu ja, vergelijkingsbeeld nog nee op één nieuw punt. De tabel hieronder is ronde 1.)

| Onderdeel | Oordeel |
|---|---|
| Vergelijkingsbeeld gratis tegen Pro, beide maten | **nee**, moet 1, 2 en 3 |
| pro-bewijs-r8, beide maten | **ja**, mag r7 vervangen |
| Volgorde, wat eruit gaat, reparatie van links | **ja** |
| Stappen voor Gumroad Pro | **nee**, moet 4 (één regel verplaatsen) |

Superhive zelf heb ik niet opgehaald (geeft 403 met curl, niet omzeild). De live volgorde daar is DERDEN (addonradar), de editor heb ik niet gezien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "One click placed 9 on this robot" klopt. De bronopname toont na de klik op Figure from rig "9 joints · 2 rig · 2 mirror · 5 preset" met de lijst eronder. | feit | hoog | `pro-rig-loop.mp4` rond 11,8 s |
| A2 | **Het label "±20°" staat naast de elleboog, maar hoort bij de nek.** De lijst in dezelfde opname zegt bij Neck "±20°" en bij Left elbow een scharnier van 0 tot 140°. Een koper leest nu dat de elleboog maar 20° buigt. De vier scharnieren hebben geen getal. Het oude beeld heeft dezelfde fout. | feit (de leeswijze is een vermoeden) | hoog | opname op 8,5 s naast de lijst op 11,8 s |
| A3 | **Het beeld toont maar de helft van wat je koopt.** Het zegt wel "Pro plaatst ze voor je", maar niet dat scharnieren met een eindstop bij ellebogen en knieën alleen in Pro zitten (claimlijst B1, B2). Links licht juist een elleboog op bij FREE, dus dat verschil valt helemaal weg. | feit | hoog | beeld naast claimlijst B1 |
| A4 | Leesbaar: op 390 en 320 px lees je FREE, PRO, beide koppen en onderregels. "Results vary by model" is klein maar te lezen. De graden bij de robot niet op 320 px. Duidelijk beter dan het oude beeld. | feit | hoog | zelf verkleind en bekeken |
| A5 | Opmaak: geen afgesneden tekst. De doorgetrokken achtergrond rechts is ook met sterk verhoogd contrast vrijwel naadloos. De robot is vergroot uit de opname (490 px hoog wordt 620, in de 2:1-maat 688) en is iets zacht. | feit | hoog | `maak.py`, uitsnede op groot formaat |
| A6 | r8 verschilt alleen in het tekstvak van r7, in beide maten. De nieuwe alinea past, loopt nergens overheen en de telling klopt: tien delen in beeld. | feit | hoog | beeldverschil gemeten: vak (89,465) tot (570,633) en (99,515) tot (638,706) |
| A7 | Live volgorde Gumroad klopt met deel 3: Pro 7 covers in de genoemde volgorde, Free 1 cover, free-vroid-figure 2 covers. | feit | hoog | curl 23:10 NL, `"covers"` |
| A8 | De oordelen over de live beelden kloppen: rok links en korte broek rechts, "your rigged character into 10 parts", "at every bend" in de video, T-pose zonder "Results vary by model", "Pro: the whole figure" in de GIF op Free. | feit | hoog | alle covers opgehaald en bekeken |
| A9 | **De stappen voor Gumroad Pro staan in de verkeerde volgorde.** Er staan 7 covers en het maximum is 8 (logboek 10 dec). Stap 1 voegt er twee toe. Dat "9 of 9" eerst weg moet, staat pas in stap 4. | feit | hoog | stappen 1 tot 4 naast het aantal covers |
| A10 | De terugvalroute klopt verder. Na "9 of 9" weg, twee erbij, GIF en paneel opnieuw en drie oude weg, staat er: omslag, vergelijking, r8, GIF, paneel. | feit voor de telling, vermoeden voor het gedrag van Gumroad | midden | nieuwe covers kwamen op 12 dec achteraan (logboek) |
| A11 | Paden en bestanden bestaan en hebben de juiste maat. De bewaarde GIF, video, omslag en "9 of 9" zijn exact gelijk aan live, het paneel is per pixel gelijk, "real pose" bijna gelijk. Weghalen is dus terug te draaien. | feit | hoog | sha256 en beeldverschil |
| A12 | Superhive: r8 eerst in de Overview zetten en 1501720 daarna pas weg is de veilige volgorde. | feit | hoog | logboek 22:38 |
| A13 | Links kloppen: Personal op Gumroad Free, itch Free en BOOTH Free; op dortus.com vijf pagina's nagekeken. `/l/free-vroid-figure` mist de option bij Personal, Blender Extensions ook. Beide option-codes bestaan op de Pro-pagina. | feit | hoog | curl per pagina |
| A14 | Hooguit 7 beelden per winkel: Pro 5 of 6, Free 3, Superhive 4 of 5. | feit | hoog | deel 1 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | "Joints from your rig", "One click placed 9 on this robot" en "Results vary by model": verleden tijd, over dit voorbeeld, met de beperking erbij. | feit | hoog | claimlijst A1, A3 |
| B2 | r8 zegt "cut this sample character" en "Results vary by model." Eerlijker dan r7. | feit | hoog | claimlijst A3 |
| B3 | Geen bewering dat wij printten, dat het klikt of een houding vasthoudt. "Rendered and recorded in Blender" staat erop. | feit | hoog | harde regel 5, claimlijst C3 |
| B4 | Geen persoonsgegevens in het stuk; `check.py` geeft OK. | feit | hoog | harde regel 2 |
| B5 | Bronnen staan erbij als GEZIEN of DERDEN met link. | feit | hoog | harde regel 5 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Links een houten pop, rechts een robot. Je vergelijkt twee figuren in plaats van twee versies. Cleave toont links en rechts hetzelfde model in dezelfde ruimte. | zelfde figuur aan beide kanten | midden |
| C2 | De robot vult ruim 40% van de breedte van zijn vak; de rest is leeg grijs. | grotere figuur, of een gebogen knie van dichtbij ernaast | midden |
| C3 | Op Gumroad Free staat hetzelfde beeld straks op plek 2 en nog eens in de beschrijving. | op één van de twee plekken iets anders | klein |

## Deel C: is het goed genoeg?
Vergeleken met de voor-en-na-beelden en het delenbeeld van Cleave (https://addonradar.com/addon/cleave/), naast elkaar op 320 px en groter. Geen blinde test nodig: plek 2, geen omslag.

| Vraag | Vergelijkingsbeeld | r8 | Waarom |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | **7** | 8 | Vergelijking: letters en kleur zijn netjes, maar de beelden zijn een schermopname en een losse pop. Cleave heeft één scène en één model. |
| Zou ik het zelf kopen of bekijken op basis van dit? | **7** | 8 | Ik snap "zelf plaatsen of laten plaatsen". Ik zie niet dat Pro knieën en ellebogen met een eindstop geeft. |
| Zou Thijs er trots op zijn? | **7** | 8 | Grote stap vooruit op het oude beeld, nog geen Cleave. |

De cijfers voor r8 gaan over de gewijzigde alinea. De figuur kreeg op 15 dec al een 8 (`commercie/plaatsrij/keuring-2026-12-15-winkelpagina.md`); die keuring heb ik niet overgedaan. Zelf vind ik de figuur minder mooi dan die van Cleave, maar r8 is op geen punt slechter dan wat er nu staat.

## Moet (blokkeert akkoord)
1. **Vergelijkingsbeeld: haal de misleidende graden weg.** "±20°" bij de elleboog is de nek. Gebruik een beeld zonder losse getallen, of zet elk getal bij het juiste gewricht.
2. **Vergelijkingsbeeld: laat zien wat Pro extra maakt.** Zet scharnieren met een eindstop bij ellebogen en knieën erbij, binnen claimlijst B1 en B2, en laat er liefst één zien.
3. **Vergelijkingsbeeld: breng het naar een 8.** Gebruik links en rechts dezelfde figuur, groter in beeld en scherp op 2400 px.
4. **Stappen Gumroad Pro: maak "verwijder 9 of 9" stap 1.** Daarna pas uploaden. Stap 4 gaat dan over de drie andere beelden.

## Kan (mag later)
- Noem ook de staande GIF in de beschrijving van itch Free (`dortus.com/click-joints/media/gratis-vs-pro-staand.gif`). De kop is goed, maar hij toont 140°. Dit beeld ontbreekt in het stuk.
- De stappen-GIF op plek 4 is niet helemaal "goed": in het paneel staat "8 joints", terwijl r8 en het paneelbeeld 9 noemen, en "Results vary by model" ontbreekt.
- Superhive: het 2:1-paneel staat al in de repo, `producten/blender-gewrichten/winkel/pro-galerij-graden-1920x960.png` (vergeleken met live: gelijk). Opslaan uit de editor hoeft niet. Zet de Superhive-stappen ook in genummerde volgorde.
- `dortus.com/click-joints/press/` heeft ook nog een Pro-link zonder option (`utm_source=press-kit`).
- De tekst van Gumroad Pro zegt nog "A skipped joint tells you why." Dat is verboden volgens claimlijst A2. Valt buiten deze opdracht.

## Wat de hoofdchat nu al kan doen
- r7 vervangen door r8 op Gumroad en Superhive (Overview eerst), en de beelden onder "Eruit" weghalen, met "9 of 9" als eerste. Let op: zonder slepen komt r8 dan achteraan, en moet hij bij het plaatsen van plek 2 opnieuw. Wil je dat niet, doe de Pro-galerij dan in één keer zodra het nieuwe beeld er is.
- Op Gumroad Free "Too far? It turns red." toevoegen.
- De link en de zin op `/l/free-vroid-figure` repareren, en het derde screenshot van itch Free vervangen.
- Plek 2 wacht op het nieuwe vergelijkingsbeeld. Voor de GIF in de beschrijving van Gumroad Free ("Pro: the whole figure") kan de N5-GIF tot die tijd invallen: die is gekeurd met ja (`n5-gif-keuring.md`), maar toont nog 140°.

# Nakeuring ronde 2, ma 21 dec 2026 23:55 NL, dezelfde keurder
Wat ik keurde: de vier moet-punten, `gratis-vs-pro-2212-1920x1080.jpg` en `-2400x1200.jpg` (nieuw), `maak.py` en de stappen in `galerij-2212.md`.

**Akkoord: nee voor het vergelijkingsbeeld, ja voor de stappen.**

| Moet uit ronde 1 | Nu | Bewijs |
|---|---|---|
| 1. Misleidende graden | opgelost | Geen losse getallen meer bij de robot. "Stop 120°" hoort bij de linkerknie: `knie.json` geeft grens 120 en gemeten stop 119,96. |
| 2. Laat zien wat Pro extra maakt | opgelost | "Plus hinges with an end stop", een kniescharnier in de cirkel en "4 hinges + 5 ball joints". |
| 3. Naar een 8 | opmaak opgelost, inhoud niet | Zelfde robot links en rechts, groot en scherp genoeg op 2400 px. Zie het nieuwe punt hieronder. |
| 4. Stappen Gumroad Pro | opgelost | Zie de telling hieronder. |

## Nieuw gevonden: de gewrichten in beeld zijn van een oude versie
Dit zat niet in ronde 1, omdat de bronbeelden nieuw zijn.

| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| N1 | Links staat de kogel van de gratis versie **0.1.3** (30 nov): een kogel op een lange hals. De gratis versie is nu **0.1.14**. Die maakt op dezelfde robot, dezelfde knie en dezelfde instellingen een kogel die diep in de kom valt, op een korte dikke hals, met een nette ronde snede. | feit | hoog | zelf gedraaid in Blender 5.3.0 met `click_joints-0.1.14.zip` en hun eigen `previews.py`; LEESMIJ van `gratis-extensions`; changelog 0.1.13 en 0.1.14; versie live op extensions.blender.org |
| N2 | De oude vorm is juist aangepast omdat bij de eerste klantprint de kogel er niet in ging en de hals brak (commit 316fdc8ec7, 14 dec). Wij zouden dus de vorm uitvergroten die we zelf hebben vervangen. | feit | hoog | git-log |
| N3 | Rechts komt van Pro **1.2.8** (25 nov). Sinds 1.2.21 ligt de as van de knie in het midden en wordt er minder weggesneden, en sinds 1.2.29 hebben schouders en heupen de korte hals. Ook de rechtercirkel toont dus waarschijnlijk niet meer precies wat Pro nu maakt. | feit voor de versies, vermoeden voor hoe groot het verschil in beeld is | hoog / midden | LEESMIJ van `pro-galerij`, `plak-1.2.21.md` |
| N4 | De telling klopt nog wel: Pro **1.2.30** geeft op deze robot "9 joints · 2 rig · 2 mirror · 5 preset", dus 4 scharnieren en 5 kogels. | feit | hoog | zelf gedraaid in 5.3.0. De render erna heb ik gestopt omdat de pc vol zat; het beeld van 1.2.30 heb ik dus niet gezien |

## De rest van het beeld
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| R1 | De doorgetrokken achtergrond raakt de robot en de gewrichten niet: links begint de robot rechts van de strook, rechts ook. Alleen de helderheid rechts is aangepast. | feit | hoog |
| R2 | Rechts zie je bij goed kijken links een smalle strook waar het raster ophoudt, en rechtsonder strepen. Valt op normale grootte nauwelijks op. | feit | hoog |
| R3 | Claimlijst: B1 en B2 kloppen, A3 klopt ("One click on this rig. Results vary by model."). Geen printclaim, "Renders" staat erop. | feit | hoog |
| R4 | Op 390 en 320 px zijn koppen, onderregels en de drie labels te lezen. "Stop 120°" en de kleine graden niet. | feit | hoog |
| R5 | De rechtercirkel is op telefoonformaat lastig te lezen: donkere boog, twee standen van het onderbeen door elkaar, het scharnier zelf klein. Het label maakt het goed. | feit voor wat je ziet | midden |

## Cijfers vergelijkingsbeeld, weer naast Cleave
| Vraag | Ronde 1 | Nu | Waarom |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | **8** | Eén robot, één stijl, duidelijke koppen. De modellen van Cleave zijn mooier, maar ons verschil lees je sneller. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | **8** | Ik zie wat gratis is en wat Pro toevoegt. |
| Zou Thijs er trots op zijn? | 7 | **7** | Niet zolang we de oude, zwakkere hals uitvergroten terwijl de nieuwe er beter uitziet. |

## Stappen nageteld
- **Gumroad Pro:** 7, dan 6 (9 of 9 weg), 7 en 8 (twee erbij), 5 (drie oude weg). Zonder slepen: 3 en weer 5, in de volgorde omslag, vergelijking, r8, GIF, paneel. Nooit meer dan 8. De GIF en het paneel hebben een kopie.
- **Superhive:** hooguit 7 met het uitgelichte beeld erbij. r8 staat in de galerij en in de Overview voordat r7 weggaat. Het paneel staat in de repo.
- Kleine correctie: r7 staat niet in `galerij-2212-bewaard`, maar in `commercie/plaatsrij/winkelpagina-2026-12-15/`. Van het Superhive-beeld "9 of 9" (1493039) vond ik geen 2:1-kopie, alleen 16:9. Het gaat weg om een goede reden, dus dat blokkeert niet.

## Moet
1. **Render het vergelijkingsbeeld opnieuw met de versies die nu te krijgen zijn:** links gratis 0.1.14, rechts Pro 1.2.30, inclusief beide cirkels. De opmaak mag precies zo blijven. Daarna kijk ik alleen nog naar de gewrichten. Niet starten vóór 01:00 NL, de pc zit vol.

## Kan
- Kies voor de rechtercirkel een rustiger beeld: één onderbeen bij de stop, met het scharnier groter.
- "Too far? It turns red." komt uit dezelfde oude reeks (gratis previews r2, 30 nov) en vergroot ook de lange hals uit. Mijn ja uit ronde 1 om hem op Gumroad Free te zetten trek ik in: wacht ook daar op een nieuwe render. Hij staat al op itch Free.
- r8 heeft dezelfde figuur als r7, van vóór deze wijzigingen. Het blijft beter dan r7, dus dat ja blijft staan. Neem hem mee in de volgende renderronde.

## Wat nu al kan
Alles van ronde 1, behalve "Too far? It turns red." op Gumroad Free. Plek 2 op Gumroad Pro, Gumroad Free en Superhive wacht op het nieuwe beeld.
