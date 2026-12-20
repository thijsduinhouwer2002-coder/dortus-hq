# Keuring PRO-MELDING-1812 vervolg B, zo 20 dec 2026 22:47 NL (date -u 21:46 plus 1 uur), onafhankelijke keurder

Gekeurd: de ongecommitte versie in deze map (terugvinden.py en proef.py volgens `git diff`, nieuw proef_b.py, uitslag-b.txt, log-b.md),
bestanden van 22:42 tot 22:45. Ik heb niets gebouwd of gewijzigd. Mijn eigen proef stond buiten de repo, in de scratchpad (rand.py).
Kanttekening: door proef_b.py te draaien is uitslag-b.txt opnieuw geschreven; de inhoud is gelijk aan die van de maker (diff leeg).

## 1. Proeven zelf gedraaid: JA
- `python proef_b.py`: exit 0, `TOTAAL: 21/21 goed` (19 B-gevallen plus 2 regressies; de ingebedde oude proef zegt zelf 10/10).
- `python proef.py <tijdelijk pad>`: exit 0, `TOTAAL: 10/10 goed`. md5 van uitslag.txt voor en na gelijk (e0885083...), dus de eerste uitslag blijft staan.
- Ik heb de gevallen in proef_b.py gelezen, niet alleen de uitslag. Ze toetsen wat de rij vraagt: 6b, beide kanten, botsende punten
  in beide volgordes (met Pro's eigen `figuur_gewrichten` via ast uit figuur.py geladen, zonder productwijziging), dubbele dragers,
  andere figuur, leeg en ontbrekend rapport. De controle 0,1231 tegen 0,1241 bewijst dat de proef de afronding echt raakt.

## 2. terugvinden.py kritisch gelezen: JA, de kant wordt nooit gegokt
- `sleutel_kant` haalt de kant alleen uit het eerste woord, en alleen bij precies "Left" of "Right" plus één woord. Nergens uit
  punt, plek, deelnaam of volgorde. Bewijs (rand.py): record "Shoulder" geeft voor Left en Right shoulder ONZEKER; ook
  "left shoulder", "Shoulder.001", "Shoulder Left" en naam None met preset SHOULDER geven ONZEKER, nooit GEPLAATST.
- Een overgeslagen "Shoulder" zonder kant met alleen een "Left shoulder"-record: ONZEKER (niet GEPLAATST). Zonder record: OPEN.
- Toetsing per figuur, sleutel en kant op ruwe records vóór afronding: `ruwe_records` leest elk record uit `cj_gewrichten` van
  elk object met `cj_figuur == fig`, ontdubbelt alleen op de hele recordinhoud, nooit op afgerond punt. Vergeleken met
  figuur.py r89-100: daar is de sleutel `round(c, 3)` van het punt en wint het eerste record. Hier niet. Sleutel komt uit het
  veld `preset` dat Pro altijd schrijft (figuur.py r195, `"preset": sleutel`), dus de soort is zeker; de kant uit `naam`.
  Zelfde objectkeuze als Pro (geen filter op type), dus geen afwijking in welke records meetellen.

## 3. Eigen randgevallen (16, uitgevoerd tegen terugvinden.py)
| Geval | Uitkomst | Oordeel |
|---|---|---|
| record "left shoulder" (kleine letters) | Left en Right ONZEKER, waarschuwing "kant niet gegokt" | goed, voorzichtig |
| record "Shoulder.001" | beide ONZEKER | goed |
| record "Shoulder Left" (kant achteraan) | beide ONZEKER | goed, niet gegokt |
| record zonder veld preset, naam "Shoulder" | beide ONZEKER | goed |
| record naam "Left shoulder" met preset ELBOW | beide OPEN (preset wint) | verdedigbaar, Pro schrijft dit nooit |
| overgeslagen item "left shoulder" (kleine letters) | n.v.t., soort onbekend, valt stil uit nog_open, geen waarschuwing | zie mag 1 |
| overgeslagen "Shoulder" zonder kant, record Left | ONZEKER | goed |
| twee figuren met dezelfde cj_figuur | records samengevoegd; alleen de waarschuwing "2 verschillende rapporten" als de rapporten verschillen | grens van het gegeven, Pro heeft hem ook |
| cj_gewrichten "", "null", dict, None | waarschuwing "onleesbare cj_gewrichten: plaatsing onvolledig", items wel OPEN | zie mag 2 |
| lijst met rommel ([1, "x", null, record]) | rommel overgeslagen, record telt | goed |
| record met punt "x" (geen lijst) | geen crash, telt op naam | goed |
| drie botsende records (Left 0,1231, Right 0,1234, Shoulder 0,1232) in alle 6 volgordes | altijd Left en Right GEPLAATST, 3 ruwe records | goed, volgorde-onafhankelijk |
| drie "Shoulder"-records op bijna hetzelfde punt | beide ONZEKER, 3 records | goed |
| zelfde record twee keer in één lijst | 1 record | goed |
| zelfde record, andere JSON-vorm (0 tegen 0.0, andere veldvolgorde) | 2 records, plaatsing gelijk | alleen de telling, Pro schrijft één vorm |
| `geplaatst` zegt Left shoulder, geen record | nu_geplaatst True naast OPEN, waarschuwing "melding verouderd" | zie mag 3 |
| nek-item, record "Left neck" | GEPLAATST | goed (nek heeft geen kant) |
| onevenwichtige haakjes in reden | geen crash, namen goed | goed |

Geen crash in welk geval ook. Geen enkel geval waarin een kant gegokt wordt.

## 4. Tests aangepast om te slagen? NEE. Productcode gewijzigd? NEE
- `git diff proef.py`: alleen het uitvoerpad wordt een optioneel argument (`sys.argv[1]`), geen verwachting geraakt.
- `git status producten/`: geen gewijzigde bestanden. Alleen ongevolgde bestanden die er al stonden (grof_net.py van 13 dec 10:16,
  beelden, itch), niet uit deze run. toets_schouderdelen.py en kits-eg-opnieuw/G-uitslag.json ongewijzigd.
- `check.py`: "Controle openbare repo: OK". `__pycache__/` staat in .gitignore.

## Moet
Geen.

## Mag
1. Een overgeslagen item met een naam die `sleutel_kant` niet kent (bijvoorbeeld "left shoulder") wordt n.v.t. en valt stil uit
   `nog_open`. Pro schrijft die namen nu met hoofdletter, dus geen bewezen schade, maar een waarschuwing "onbekende naam" bij
   soort "onbekend" (niet los stuk) is eerlijker.
2. Bij onleesbare `cj_gewrichten` staan items toch als OPEN in `nog_open`. De waarschuwing staat er, maar ONZEKER of een vlag
   per item past beter bij "nooit meer beweren dan bewezen".
3. `nu_geplaatst` (oude naamvergelijking) en `plaatsing` kunnen elkaar tegenspreken (alleen bij een meegegeven lijst die niet
   uit dezelfde objecten komt; in Pro niet). Laat de waarschuwing "melding verouderd" volgen uit `plaatsing`, of zet in de tekst
   welke van de twee leidend is.
4. GEPLAATST betekent "er staat een record met deze sleutel en kant", niet dat de snede nog bestaat (overgeërfde records). De
   log zegt dat eerlijk; in een paneeltekst liever "record found" dan "placed".

## Eindoordeel: AKKOORD
De versie doet wat rij PRO-MELDING-1812 kolom 5 vraagt, alleen in team/pro-melding/, zonder Blender en zonder productwijziging.
Kant nooit gegokt, toetsing op ruwe records vóór afronding, volgorde-onafhankelijk, 21/21 en 10/10 zelf herhaald.
