# Keuring kits E en G opnieuw (30 cm), 18 dec 2026, aparte keurder (Claude)
Wat ik keurde: `organisatie/codex/team/kits-eg-opnieuw/verslag.md` met de ruwe cijfers, de STL's in `dortus-lokaal/kits-eg-2026-12-17/` (w-E, w-G, oud-D/E/G), de 15 losse renders in `beelden/`, `voor-na-E-G.jpg` en de README's van w-E en w-G.

**Akkoord kit E: ja** (als vervanging van de kit van 14 dec; zie kan-punten).
**Akkoord kit G: nee** (beeld is beter, maar 7 gewrichten terwijl de winkels er 8 beloven).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | E achterhaar: oud heeft duidelijke gaten en spleten tussen de lokken en een gat bovenop het hoofd (E-oud-voor.png, dat is de achterkant). Nieuw is het achterhaar dicht, alleen de groeven van de lokken. Ook het gat bovenop (bij de kuif) en de gaatjes bovenop in het vooraanzicht zijn weg. | feit (gezien met Read) | hoog | een print |
| A2 | E kraag en hals: oud loopt de neksnede als een dunne lijn over een kale hals, de kraag ontbreekt bijna helemaal. Nieuw staat er een dichte kraagplaat met de strik, geen gaten. De zijkanten van de kraag bij de schouders zijn wel rafelig (getande plaatjes), net als bij D. Onder het achterhaar zit een plat blokje aan het hoofddeel (snede onder het haar). | feit | hoog | uitsnede kraag D, E oud, E nieuw naast elkaar (eigen crop) |
| A3 | G achterhaar: oud heeft spleten en losse rafels tussen de lokken en een gat onderaan; nieuw is het haar dicht, de punten zijn getand maar niet open. De paardenstaart heeft nog open ruimte tussen de strengen, maar dat zijn losse strengen, geen gaten in een wand (ook zo bij oud). | feit | hoog | |
| A4 | G kraag voorkant: oud heeft rafelige randen aan de kraag en losse plukjes bij de ogen en de pony; nieuw is de kraag strak en de pony dicht. | feit | hoog | |
| A5 | Naast kit D (lat): E nieuw en G nieuw zitten op het niveau van D. Geen gaten in haar of kraag te zien, rafelige randen op dezelfde plekken als bij D. | feit | midden (Workbench-grijs, geen print) | |
| A6 | Open randen 0 in alle delen van E nieuw en G nieuw (stlc-E.txt, stlc-G.txt, meting-*.json). Zelf nagemeten op E hoofd en G romp: 0. | feit | hoog | |
| A7 | Cijfers nagemeten met een eigen script (zelfde methode, numpy unique op float32, buiten de repo): E hoofd nieuw 259.308 driehoeken, 0 open, 6 raak, V-E+F -26; G romp nieuw 818.820, 0, 20, -48; G romp oud (uit de zip) 799.804, 0, 26, -146. Alle drie gelijk aan het verslag. | feit | hoog | |
| A8 | Gewrichten (uitslag.json en README): E nieuw 8 (nek nu ±30 in plaats van ±20, rechterschouder vast zoals oud). G nieuw 7: linkerschouder is nu ook vast. De oude G-zip heeft 9 delen met beide bovenarmen los en een README met 8 gewrichten. | feit | hoog | |
| A9 | G met 8 gewrichten staat niet alleen op Cults3D en Thangs. Ook de betaalde figuur (`commercie/plaatsrij/2026-12-15-figuur-betaald.md`, `producten/figuren/vroid-betaald/printgids.md`, hoofdbeeld met de pil "8 points of articulation", `opmaak_betaald.py`) zegt 8 en noemt beide schouders als kogel. Een G met 7 als vervanging maakt die teksten en dat hoofdbeeld onwaar. | feit (grep in repo) | hoog | winkelpagina's met curl nalopen |
| A10 | Raakranden: E kit van 9 naar 20, G van 33 naar 21 (allemaal dubbele driehoeken volgens stlcontrole). D heeft er 27 en staat al live. Het verslag zegt zelf dat de hoofdchat op pro-raakranden wacht voor de winkels. | feit | hoog | slicer-check of de fix van pro-raakranden |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elk cijfer in het verslag staat als GEZIEN (eigen run); drie heb ik nagemeten en ze kloppen. | feit | hoog | cijfers GEZIEN/GOK |
| B2 | Nergens staat dat iets geprint is of dat het klikt; het verslag zegt letterlijk "Niet beweerd: dat iets geprint is, dat het klikt of dat het printbaar is". De README's zeggen "Print the fit test first", geen bewering over een print door ons. | feit | hoog | regel 5 |
| B3 | Niets geplaatst, workflow die in de live release schrijft niet gedraaid, code van Codex niet aangepast (stlcontrole.py omzeild via stlc.py). | feit | hoog | regel 6 |
| B4 | Geen persoonsgegevens in verslag of README's. Avatars CC0 met bronlink. | feit | hoog | regel 2 |
| B5 | README G zegt bij de linkerschouder "the upper arm sits too close to the body"; dat past bij de reden in uitslag.json. Eerlijk. | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Bij G zie je in het vooraanzicht één los bovenarmdeel rechts en een vastgegroeide arm links: een koper ziet dat de figuur scheef beweegt. | linkerschouder terug (andere plek of hoek) | midden |
| C2 | E: plat blokje onder het achterhaar aan het hoofddeel valt op van achteren. | snede of afronding onder het haar | midden |
| C3 | Kraagranden bij de schouders getand, bij E, G en D. In grijs Workbench zichtbaar, in een print waarschijnlijk minder (vermoeden). | kraagrand gladder (schil 3 voxels gaf in kraag-meting dikkere kraag) | midden |

## Deel C: is het goed genoeg?
Geen klanthoofdbeeld gekeurd, dus geen blinde test nodig. Lat is kit D (16 dec, live). Met een handgesculpte figuur van een concurrent heb ik hem niet naast elkaar gelegd. Een VRoid-remesh blijft gestreept, en dat geldt ook voor D.

| Vraag | E | G | Waarom |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | 8 | Beide zonder zichtbare gaten, gelijk aan D; duidelijk beter dan de oude kits die nu live staan. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | 7 | E: ja, net als D. G: een arm minder beweeglijk dan beloofd, de kit is minder dan de winkel zegt. |
| Zou Thijs er trots op zijn? | 8 | 7 | E: gaten weg, nek beweegt verder. G: beter haar, maar hij verliest een gewricht en het klopt niet met zijn winkels. |

## Moet (blokkeert akkoord)
- **G1 (moet, G):** G nieuw heeft 7 gewrichten, alle winkelteksten (gratis op Cults3D en Thangs, en de betaalde figuur met hoofdbeeld en printgids) zeggen 8 met beide schouders als kogel. Niet vervangen zoals hij nu is. Kies: (a) G opnieuw bouwen zodat de linkerschouder weer een kogel krijgt (de oude kit kon dat met dezelfde avatar), of (b) alle teksten, de printgids en het hoofdbeeld naar 7 en dan opnieuw laten keuren door Daan of Lotte (hoofdbeeld en prijsproduct). (a) heeft voorrang, want (b) maakt het product minder.
- **G2 (moet, G):** de betaalde figuur gebruikt G. Vervangen van de gratis G mag de betaalde kit niet ongemerkt raken; kopers hebben 8 gewrichten gekocht.

Voor E geen moet-punten.

## Kan (mag later)
- **K1 (E en G):** raakranden: E gaat van 9 naar 20. Dat is niet erger dan D (27, al live), maar de hoofdchat wil eerst de fix van pro-raakranden. Plaats E pas na die fix, of meld bewust dat E net als D raakranden heeft.
- **K2 (E):** plat blokje onder het achterhaar (C2).
- **K3 (E en G):** getande kraagranden bij de schouders (C3).
- **K4 (README):** "reply to our email and we'll make the kit again" is een belofte van handwerk bij een gratis kit; checken of de hoofdchat die wil houden (stond ook al in de oude kits).
- **K5 (verslag):** `stlcontrole.py` stopt op `NameError: args` in `__main__`; aan Codex melden, niet zelf aanpassen.
