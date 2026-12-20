# PRO-MELDING-1812 vervolg B, zo 20 dec 2026 22:43 NL (date -u 21:43 plus 1 uur), specialist pro-melding

Alleen in deze map, zonder Blender, geen productwijziging, niets gecommit.

## Wat gewijzigd
- `terugvinden.py`: per overgeslagen item nu een gestructureerde reden (soort gewricht, los stuk of onbekend; sleutel; kant uit
  het eerste woord van de naam) en de actuele plaatsing uit de ruwe records (`cj_gewrichten` van elk object van dezelfde
  figuur), vóór elke afronding. Niet via `figuur_gewrichten`, want die rondt punt af op 3 decimalen en houdt dan alleen
  het eerste record. Uitkomst per item: GEPLAATST (zelfde sleutel en zekere kant, of nek), ONZEKER (zelfde sleutel maar
  record zonder zekere kant, zoals de handmatige "Shoulder"), OPEN of n.v.t. (los stuk). Een kant wordt nooit uit een
  punt of plek afgeleid. Dubbele dragers tellen één keer (dedup op de hele recordinhoud, `dragers` telt de objecten).
  Nieuw in de uitslag: `nog_open`, `ruwe_records`, per item `bewijs`. Onleesbare `cj_gewrichten` geeft een waarschuwing.
  Ook keuring A6: een objectnaam met " (" voor de vaste los-stuk- of lijmreden wordt niet meer afgeknipt.
  Het oude veld `nu_geplaatst` (naamvergelijking) is ongewijzigd gebleven, zodat oude afnemers hetzelfde zien.
- `proef.py`: alleen een optioneel uitvoerpad als eerste argument, zodat `uitslag.txt` van de eerste versie blijft staan.
  Verwachtingen niet aangeraakt.
- Nieuw `proef_b.py`, uitvoer in `uitslag-b.txt`.

## Proeven (python3 proef_b.py, exit 0)
19 nieuwe gevallen plus 2 regressies, TOTAAL 21/21 goed:
- 6b: handmatige "Shoulder" na G wordt ONZEKER voor Left shoulder (niet OPEN, niet links gegokt); met record
  "Left shoulder" GEPLAATST; nek met NECK-record GEPLAATST.
- Beide kanten: alleen links, alleen rechts, beide, één handmatige "Shoulder" (beide ONZEKER), andere sleutel (beide OPEN).
- Botsende punten x 0,1231 en 0,1234 (y = z = 0, zelfde figuur), in beide volgordes, voor links plus rechts en voor links
  plus handmatige "Shoulder": Pro's `figuur_gewrichten` (letterlijk uit figuur.py geladen) houdt telkens maar één record,
  de nieuwe toets ziet er twee en geeft in beide volgordes dezelfde uitkomst. Controle: 0,1231 en 0,1241 blijven in Pro beide.
- Dubbele dragers (A, B, Shift+D): één record, 3 dragers.
- Andere figuur: record op Body.001 telt niet voor Body.
- Leeg rapport: nul meldingen, niets open. Ontbrekend rapport: ontbreekt, niets als open gemeld.
- Los stuk met haakjes in de objectnaam, en onleesbare records.
- Regressie: oude `proef.py` 10/10 goed (uitslag naar een tijdelijk pad), `samenwerking/groei/toets_schouderdelen.py` exit 0.

## Grenzen (eerlijk)
- Oude proef 6 geeft `nu_geplaatst` (naam uit de meegegeven lijst) naast OPEN (geen ruwe records in die testscène). Dat is de
  testscène, niet een fout; in Pro komen de records uit dezelfde objecten.
- Records zeggen alleen dat een snede er ooit was, niet dat beide delen er nog zijn (zie toets_schouderdelen: alleen het laatste paar).
- Onafhankelijke herkeuring van deze versie is nog niet gedaan; die vraagt de rij en doet de hoofdchat of Codex.
