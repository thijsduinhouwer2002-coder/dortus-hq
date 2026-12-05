# Keuring leverkit proef A (VRoid-avatar naar printkit, #932), 5 dec 2026, Daan
Wat ik keurde: commit a2ab137, `proeven/932-kit/voorbeeld_README.txt`, de vier exploded.jpg en uitslag.json, `levering/maak_kit.py`, Gumroad-tekst in `commercie/kansen/avatar-kit-dienst.md`.
Akkoord: nee (README mist hoe je de kit in elkaar zet; redenen bij "Skipped" zijn add-on-taal). Beelden D en E: leverbaar. Alles hieronder is snel te doen, de zet (di 8 dec) haalt het.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het bevestigt of weerlegt |
|---|---|---|---|---|
| 1 | D: 10 delen, 9 gewrichten, elk lid een eigen deel, kogels op nek en schouders, scharnieren met knokkels op ellebogen, heupen en knieën (GEZIEN, beeld) | feit | hoog | |
| 2 | E: 9 delen, rechterschouder overgeslagen (bovenarm zit aan de romp), rest heel (GEZIEN, beeld en json) | feit | hoog | |
| 3 | F: nek en beide schouders weg, hoofd en bovenarmen vast aan de romp: armen kunnen niet omhoog, hoofd draait niet (GEZIEN) | feit | hoog | |
| 4 | Shino: beide dijen één blauw deel met één scharnier, rechterheup weg: benen kunnen niet los bewegen; dat is een fout deel, geen overgeslagen gewricht (GEZIEN) | feit | hoog | |
| 5 | Gumroad belooft "Ball joints at the shoulders ... where your avatar has room" en geld terug als we niet tevreden zijn: D en E houden zich daaraan, F en Shino niet zonder meer | feit | hoog | |
| 6 | README zegt niet hoe de delen in elkaar gaan (kogel klikt met druk in de kom, scharnier: hoe?), niet welk bestand waar hoort, geen printtip. Een koper zonder Blender is vaak ook nieuw met zo'n kit. Elke kit op Printables met gewrichten (zie `organisatie/lat/dummy13-gewrichten.md`) zegt minstens hoe het in elkaar gaat | feit (mist) | hoog | |
| 7 | "Skipped"-reden komt rechtstreeks uit de add-on: "no room on this 19 mm bone for a ball joint next to the elbow or give the elbow a smaller range". Een klant kan niets met "give the elbow a smaller range" en de zin loopt niet | feit | hoog | uitslag.json van E en F |
| 8 | Belooft niet meer dan getest: graden en "end stop" staan ook op Gumroad, "we can't promise how a part prints", geen "not print tested", niets over klikken als zeker | feit | hoog | |
| 9 | Bron en licentie: opengameart CC0 plus VRoid Hub-licentie (aanpassen, commercieel, verspreiden toegestaan) volgens de bouwer; voor proefbeelden genoeg | vermoeden (niet zelf met curl nagelopen) | midden | curl op de opengameart-pagina |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, cijfers in het issue met GEZIEN | feit | hoog | |
| 2 | Geen AI in de tekst, geen belofte van printen of klikken | feit | hoog | |
| 3 | `maak_kit.py` 226 regels | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ogen zijn ringen zonder pupil, pony en rokzoom hebben voxeltandjes (D, E, F), E en F hebben een zaagrand aan de rok en strepen aan de binnenrok | rokzoom gladmaken of in README eerlijk zeggen dat randen wat schuren vragen | midden |
| 2 | exploded.jpg heeft geen namen: koper moet zelf raden welk STL welk kleurvlak is | namen in het beeld of in README een lijst bestand per lid | klein |
| 3 | "717 loose bits" klinkt eng voor een klant | "Some very thin loose bits of hair and clothing were left out because they are too thin to print. exploded.jpg shows exactly what is in the kit." | klein |
| 4 | Een ruimere hoogte kan een overgeslagen schouder redden: mooie, eerlijke uitweg | bij elke overgeslagen schouder of nek: "Want it? Reply and we make the kit again at 40 cm." (alleen als dat echt helpt, zelf proberen op E) | klein |

## Deel C: goed genoeg?
Geen eerste beeld voor de winkel (exploded.jpg gaat alleen in de zip), dus geen blinde test nodig. Wel: het productbeeld op Gumroad moet nog door de blinde test (voorwaarde 3 van de kaart).
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op niveau van de beste? | 7 | Kits op Printables (Dummy 13, https://www.printables.com/model/872458) leggen uit hoe je ze in elkaar zet; onze README niet. Beeld D is netjes en eerlijk. |
| Zou ik het kopen op basis hiervan? | 7 | Ja voor D, maar na het printen sta ik met 10 delen en geen uitleg. |
| Zou Thijs trots zijn? | 7 | Op D wel, op de "give the elbow a smaller range"-zin niet. |

## Antwoord op de vragen
1. README: toon klopt met Gumroad, belooft niet te veel. Maar zie moet 1 tot 3.
2. D en E: ja, leveren. Regel voor de kijker vóór elke levering (zet in KAART):
   - Elk lid een eigen deel en hooguit één van nek/schouders weg: leveren, met de reden in klantentaal.
   - Nek en een schouder of beide schouders weg (zoals F): niet zomaar leveren. Eerst zelf opnieuw op 40 cm proberen; helpt dat niet, mail de koper met de keus: deze kit zoals hij is (met exploded.jpg erbij) of geld terug.
   - Twee leden in één deel of een stuk weg (zoals Shino): nooit leveren. Handwerk alleen als het binnen één run lukt; anders geld terug.
3. Licentie: goed voor proefbeelden.

## Moet (blokkeert akkoord)
1. README krijgt een kort deel "Putting it together": kogel in de kom drukken tot hij klikt (klikopening 0,85 keer de kogel, staat in architectuur.md), hoe het scharnier erin gaat, volgorde, en wat je doet als het te strak zit (fit test, of mail en we maken hem opnieuw). Alleen wat waar is voor onze vormen.
2. Redenen bij "Skipped" in klantentaal, zonder add-on-advies. Bijvoorbeeld: "Right shoulder: the upper arm is too thin at 30 cm for a ball joint, so it is part of the body."
3. "we make the kit again" wordt "we'll make the kit again".
4. De leverregel hierboven (punt 2) staat in `producten/blender-gewrichten/KAART.md` bij "kijk vóór elke levering naar exploded.jpg".

## Kan (mag later)
- Deel C 1 tot 4.
- Script merkt zelf twee dijen in één deel (een deel met twee heup- of beenbotten) en stopt dan met een melding.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
