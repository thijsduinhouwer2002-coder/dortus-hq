# Keuring itch-devlog Pro demo (gratis Click Joints), 2026-12-11, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-itch-devlog-pro-demo.md` (titel, tekst, bijschrift) en het beeld `dortus-uitgaven/winkelbeelden/kit-d-upload/kit-d-1920x1080.jpg` (zelf bekeken met Read). Vergeleken met de vorige devlog 1849575 (curl), het live Pro-demo-blok op dortus.com/click-joints (curl) en de keuring `keuring-2026-12-11-pro-demo.md`.
Akkoord: ja

## Deel A: doet het wat beloofd is?
(opdracht hoofdchat: haak "Send us your character, we'll show you Pro on it"; beeld gratis VRoid-figuur met vermelding renders; links Cults3D, Printables, Pro met utm_source=itch-devlog; slot "reply and tell me what you're making"; hooguit 150 woorden; geen korting, geen v1.3, niet beweren dat wij printten)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Titel is letterlijk de haak. | feit | hoog | kaart r. 11 |
| A2 | Tekst is 118 woorden (wc op het tekstblok, links meegeteld), onder 150. | feit | hoog | wc -w |
| A3 | Beeld is het gratis VRoid-figuur (kit D). Op het beeld staat "Rendered in Blender."; het bijschrift "Renders from Blender, not a photo of a print." maakt het extra duidelijk. | feit | hoog | beeld bekeken, kaart r. 7 |
| A4 | Links: Printables 1944474 en de Cults3D-url staan letterlijk zo in `geplaatst.md` (6 dec 19:34, 11 dec 09:15, 11 dec 10:0x). Beide geven met curl 403 (Cloudflare), dus niet met curl nagelopen. Pro-link `click-joints-pro?utm_source=itch-devlog&utm_medium=pro-demo` geeft 200, dezelfde slug als de vorige devlog. | feit | hoog (Pro), midden (Printables, Cults3D) | hoofdchat ziet de links in Chrome bij plaatsen |
| A5 | "$19 once" klopt: Gumroad price_cents 1900, recurrence null (curl). | feit | hoog | curl Gumroad |
| A6 | Slot "Reply below and tell me what you're making." volgt de opdracht; itch-devlogs hebben een reactievak ("Leave a comment" op 1849575). | feit | hoog | curl vorige devlog |
| A7 | Geen korting (FREE2PRO niet herhaald), geen v1.3-functie, geen "printed" of "clicks". | feit | hoog | tekst |
| A8 | Pro-demo-zinnen volgen het gekeurde, live blok (zelfde droomzin, mail naar thijs@dortus.com, onderwerp "Pro demo", "the ones you would place by hand", gratis). | feit | hoog | curl dortus.com/click-joints |
| A9 | "10 parts, 9 joints, 30 cm" staat op het beeld en in `geplaatst.md` (kit D). | feit | hoog | beeld, logboek |
| A10 | "The picture above is a free VRoid sample avatar done this way" kan lezen alsof dit figuur een demo voor iemand was. Het is met Pro gemaakt, dus "made with Pro" is preciezer. | vermoeden (lezing) | midden | een lezer vragen wat "done this way" betekent |
| A11 | Het live blok zegt eerlijk "Not every model gets every joint automatically; we show you that too". De devlog laat die zin weg en zegt in alinea 1 "places the joints and hinges for you". Alinea 2 ("the ones you would place by hand") vangt het grotendeels op, maar de Mixamo-koper kreeg 2 gewrichten. | feit | midden | `keuring-2026-12-11-pro-demo.md` A2 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "AI" in titel of tekst. | feit | hoog | regel 5 |
| B2 | Beeld is geen AI-beeld: een VRoid-voorbeeldavatar (VRoid Studio is een tekenprogramma voor personages, geen beeldgenerator), CC0 van opengameart, gerenderd in Blender; bron en licentie staan op het beeld. In orde. | feit | hoog | regel 5, beeld |
| B3 | Niet beweerd dat wij printten of dat het klikt; bijschrift zegt juist "not a photo of a print". | feit | hoog | regel 5 |
| B4 | thijs@dortus.com is het zakelijke adres en staat al op dortus.com; geen persoonsgegevens. `check.py` op de kaart: OK. | feit | hoog | regel 2 |
| B5 | Elk link naar buiten heeft utm_source=itch-devlog. Bron `itch-devlog` staat in `meters/bronnen.py` (nog niet gecommit), niet in `meters/bronnen.md` zoals de kaart zegt. | feit | hoog | meten |
| B6 | Beeld is als hoofdbeeld al door de blinde test: `blindtest/uitslag/click-joints-kit-d-printables-2026-12-06-1441.md` GESLAAGD, zelfde bestand (md5 gelijk aan `ontwerp/pro-avatar-kit-d/beelden/kit-d-1920x1080.jpg`). | feit | hoog | blinde test |
| B7 | Pro-verwijzing op itch mag (eigen winkel, niet extensions.blender.org). | feit | hoog | masterplan 6.1/6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Sterke haak voor wie de gratis versie al heeft: de grootste twijfel ("werkt het op mijn personage?") wordt weggenomen, gratis. | niets | |
| C2 | Wie een model moet mailen wil weten wat ermee gebeurt. Het live blok zegt "Your model stays yours: we only use it for your demo and never share it"; de devlog niet. | Halve zin toevoegen: "We only use it for your demo." | klein |
| C3 | Drie oproepen (mail, gratis kit, Pro kopen) plus reageren in 118 woorden: druk, maar elk heeft een eigen regel en de volgorde is logisch. | niets nodig | |
| C4 | "Hi," en "Dortus" zoals de vorige devlog; "we" en "me" door elkaar, maar dat staat zo in de opdracht. | niets nodig | |

## Deel C: is het goed genoeg?
Beeld: blinde test GESLAAGD (B6).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Beeld is het sterkste dat we hebben (blinde test gewonnen); tekst kort en concreet, beter dan de vorige devlog 1849575, die met techniek begint. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Een gratis proef op je eigen model is een lage drempel; ik zou mailen. |
| Zou Thijs er trots op zijn? | 8 | Droom eerst, eerlijk over renders, geen korting nodig. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, liefst voor plaatsen want het is klein)
1. Eerlijkheidszin uit het live blok toevoegen (A11), bijvoorbeeld na "...place by hand.": "Not every model gets every joint automatically; we show you that too." Blijft onder 150 woorden.
2. "done this way" vervangen door "made with Pro" (A10).
3. Privacyzin (C2): "We only use it for your demo."
4. Kaart: bron `itch-devlog` staat in `meters/bronnen.py`, niet in `bronnen.md` (B5); bronnen.py nog committen.
5. Printables- en Cults3D-link bij plaatsen even in Chrome aanklikken (curl geeft 403).
