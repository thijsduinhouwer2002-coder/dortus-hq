# Keuring Click Joints leverscript proef A (#932), 05-12-2026 16:53 NL, automatische keurder
Wat ik keurde: commit a2ab137a4 (levering/maak_kit.sh, levering/maak_kit.py, KAART.md, architectuur.md, uitslagen en voorbeeld_README in proeven/932-kit/)
Akkoord: ja

Ik zag alleen tekst. De vier exploded.jpg's zijn niet meegestuurd, dus over beeld en speelplezier zeg ik niets.

## Deel A: doet het wat beloofd is?
(Getoetst tegen de beschrijving in KAART.md en architectuur.md; de opdracht zelf is afgekapt en noemt #932 niet.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script levert wat de kaart zegt: `parts/` (STL in mm), `fit_test/`, `exploded.jpg` en `README.txt`, en het zipt dat. | Feit (code) | hoog | Een run op een .vrm en `unzip -l` op de zip. |
| 2 | De getallen in KAART.md kloppen met de vier uitslag.json's: D 9 gewrichten en 10 delen in 300 s, E 8 en 496 s, F 6 en 327 s, Shino 6 en 272 s. Bij alle vier is `open` leeg. | Feit (json) | hoog | Een nieuwe run op dezelfde bestanden. |
| 3 | Alleen AvatarSample_D haalt 9 van 9. De andere drie slaan gewrichten over (schouders, nek, heup). Bij Shino ontbreekt de rechterheup, waardoor de dijen één deel zijn. | Feit (json, KAART) | hoog | Exploded.jpg van Shino bekijken. |
| 4 | `ok` in `main()` en het woord KLAAR kijken alleen naar delen, open delen, fouten en fit test. Een kit met samengegroeide benen of veel overgeslagen gewrichten krijgt dus ook KLAAR. De kaart benoemt dit zelf en eist een menselijke blik op exploded.jpg. | Feit (code) | hoog | Een run op Shino: die geeft KLAAR terwijl de kit niet goed is. |
| 5 | In de voorbeeld_README staat "Nothing was skipped." direct gevolgd door "717 loose bits ... left out". Voor een klant leest dat tegenstrijdig. | Feit (tekst) | hoog | Zinnen samenvoegen of de bits apart noemen. |
| 6 | In de json van E en F staat nog Blender-advies dat een klant niet kan opvolgen ("or give the elbow a smaller range"). De regex voor "place it by hand" lijkt dat niet te raken. Of de README van E en F hetzelfde laat zien, weet ik niet. | Vermoeden | midden | `README.txt` uit een run op E lezen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests aangepast of verwijderd. Het script krijgt geen eigen toets, alleen de KLAAR/MISLUKT-controle in de shell. | Feit | hoog | Tests niet aangepast om te slagen: ok. |
| 2 | `maak_kit.py` is 226 regels. De andere bestanden zijn kleiner of bestaan al. | Feit | hoog | Onder ±400 regels: ok. |
| 3 | `architectuur.md` heeft een nieuw deel "Levering proef A" en KAART.md is bijgewerkt. | Feit | hoog | architectuur.md bijgewerkt: ok. |
| 4 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden. Klantbestanden blijven buiten de repo en het .vrm wordt na levering gewist, volgens de tekst en het script. | Feit | hoog | Geen persoonsgegevens: ok. |
| 5 | De cijfers in KAART.md staan als GEZIEN en de bronnen zijn gegeven. De VRoid Hub-licentie is per bestand genoemd. Dat Sendagaya Shino CC0 is, staat er niet; alleen de VRoid Hub-licentie. | Feit en vermoeden | midden | GEZIEN/DERDEN/GOK: ok. Licentie van Shino nog eens nalezen. |
| 6 | Het script bouwt Pro uit main, die nog niet is uitgebracht. Dat is bedoeld, want het is een proef. | Feit | hoog | Geen regel geschonden. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De README is duidelijk: eerst de fit test printen, dan de delen, met een eerlijke slotzin. Ik kan niet zien of de spelingsgetallen echt op de fit-teststukken staan. | Een foto van een fit-teststuk in de README of op de pagina. | klein |
| 2 | Een klant met AvatarSample_E, F of Shino krijgt een kit met 6 tot 8 van 9 gewrichten. Dat is minder dan de belofte van de avatar-lijn ("all 9 in Blender 5.2 and 5.3"). | Overgeslagen gewrichten bovenaan de README zetten en de belofte voor andere avatars niet op 9 van 9 laten staan. | klein |
| 3 | Het opengewerkte beeld is het eerste wat de klant ziet. Ik kon het niet bekijken. | Daan of Iris keurt exploded.jpg per levering, zoals de kaart al zegt. | klein |
| 4 | De hele run duurt 272 tot 496 s per avatar. Voor een dienst met mail erbij is dat prima. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven | Ik kan de beelden niet zien en er is geen blinde-testuitslag. Dit is geen winkelbeeld maar een leverproef. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Idem. |
| Zou Thijs er trots op zijn? | niet gegeven | Idem. |

Dit akkoord geldt voor het script en de proefuitslag. Het geldt niet voor een kit die een klant krijgt: voor elke levering moet iemand eerst exploded.jpg bekijken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Kan: README-zin "Nothing was skipped." laten vervallen als er snippers zijn weggelaten, of de twee zinnen samenvoegen (A5).
- Kan: de README van E en F nalezen op Blender-advies dat de klant niet kan opvolgen, en de regex voor de overgeslagen-tekst aanpassen (A6).
- Kan: het script laten melden of dat het niet KLAAR is als de dijen één deel zijn of als meer dan een paar gewrichten zijn overgeslagen, in plaats van altijd KLAAR (A4).
- Kan: een kleine toets in de e2e voor `maak_kit.py` op AvatarSample_D, zodat het script niet stil stuk gaat als Pro verandert.
- Kan: de licentie van Sendagaya Shino nalezen, want alleen de VRoid Hub-regel is genoemd (B5).
- Kan: de belofte aan avatarmakers niet op "9 van 9" zetten, want bij drie van de vier testavatars lukte dat niet (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 31866 tokens in, 6737 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
