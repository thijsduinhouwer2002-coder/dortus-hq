# Keuring blender-gewrichten: keuringen #870, #873 en #879 van Daan, 04-12-2026 21:03 NL, automatische keurder
Wat ik keurde: commit 8e251221d (e48d114..8e25122), alleen keuringsbestanden, een proefscript en vier keuringsbeelden. Ik las alleen de tekst. De vier jpg's zag ik niet en ik draaide niets.
Akkoord: nee

## Deel A: doet het wat beloofd is?
(Getoetst: kloppen de drie keuringen met elkaar en met hun eigen bewijs?)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | #870 zegt "1.2.14 mag uit (#874)". #879 keurt dezelfde zip (e9a2223, 1.2.14) met nee: 4 van 8 deelnamen kloppen niet op de avatar. Dat staat nergens in #870. De changelogregel "elk deel is named after what it is" is dan onwaar. | feit (tekst van beide keuringen) | hoog | Een regel in #870 of #874 dat de uitgave pas gaat na moet 1 tot 3 van #879, of dat de changelogregel eruit gaat. |
| A2 | `pose.py` installeert `click_joints_pro-1.2.12.zip`, terwijl #870 zegt dat de proef op de zip van 1.2.14 draaide. Het script slaat de installatie ook over als de add-on al aanstaat. Het is dus niet zeker welke versie is bekeken. | feit (script) vs vermoeden (welke versie echt draaide) | midden | Het zippad in `pose.py` op 1.2.14 zetten, of in het log tonen welke versie draaide. |
| A3 | #870 A4 zegt "Deelnamen kloppen meteen bij de pose". Het controleerde alleen shin en forearm. #879 laat zien dat dit niet voor head, body en upper arm geldt. | feit | hoog | Zin versmallen tot "scharnierdelen". |
| A4 | De metingen (knie y -54,5 mm, elleboog y +29,4 mm) en de tabel in #879 zijn met elkaar consistent: x negatief is links, de avatar kijkt naar +Y. De beelden kon ik niet zien, dus "laars naar de rug" is voor mij een bewering. | feit voor de cijfers, vermoeden voor de beelden | midden | Iemand opent `pose-75-zij.jpg` en bevestigt het. |
| A5 | De #873-keuring zegt "blinde test GESLAAGD" voor het hoofdbeeld, zonder verwijzing naar de uitslag in `organisatie/blindtest/`. | vermoeden | laag | Het uitslagbestand noemen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er zijn geen persoonsgegevens of sleutels te zien. Alleen een lokaal pad `/home/claude/...` in `pose.py`. | feit | hoog | geen persoonsgegevens |
| B2 | Er is geen test aangepast en geen bestand groter dan 400 regels. Het grootste is 57 regels. | feit | hoog | tests en bestandsgrootte |
| B3 | De vergelijking met de concurrent in #873 is "GOK, niet opnieuw nagekeken". In #870 staat "Dummy 13" zonder link. Bij een cijfer hoort een link naar het beste voorbeeld. | feit | hoog | cijfers met GEZIEN/DERDEN/GOK, deel C van het formulier |
| B4 | #873 heeft bovenaan geen regel "Akkoord:", maar twee deelakkoorden (BOOTH ja, pagina nee). Dat is te volgen, maar het wijkt af van het formulier. | feit | hoog | formulier |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Deze wijziging bevat zelf geen klantbeeld of winkeltekst. Ik geef daarom geen eigen cijfers en neem Daans oordelen niet over zonder de beelden te zien.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Daans bevinding dat een koper een STL "Body head" ziet die een arm is, is terecht streng. | Moet 1 van #879 uitvoeren voor de uitgave. | midden |
| C2 | De rok die een korte broek met sliertjes wordt is een eerlijke vondst. De BOOTH-tekst dekt het met "失われます". | Op de avatar-pagina een eerlijk beeld tonen. | midden |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. A1: maak de uitgavestand eenduidig. #870 zegt "mag uit" en #879 zegt nee op dezelfde zip. Leg vast dat 1.2.14 pas uitkomt na moet 1 tot 3 van #879, of dat de changelogregel over deelnamen eruit gaat. Anders belooft de uitgave meer dan getest is.
2. A2: zet in `pose.py` het juiste zippad (1.2.14) of toon de geteste versie in het log. Zo is #870 te herhalen en zeker op de zip die uitkomt.

**Kan**
- A3: versmal de zin in #870 A4 tot scharnierdelen.
- A5: noem de uitslag van de blinde test in #873.
- B3: voeg links naar het beste voorbeeld van de concurrent toe bij de cijfers.
- B4: zet in #873 een eindoordeel bovenaan.
- Neem de kan-punten van Daan over: een e2e-nepfiguur met een scheenbot met rol naar voren (#870 B1), kortere kop in het BOOTH-blok, een tweede beeld met een gebogen figuur.

---
Automatische keurder, model `claude-sonnet-5-5`, 25466 tokens in, 4966 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
