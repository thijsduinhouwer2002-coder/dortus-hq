# Keuring PRO-MELDING-1812-C, ma 21 dec 2026 10:13 NL (date -u 09:13 plus 1 uur), keurder

Gekeurd: ongecommitte wijziging in `terugvinden.py`, nieuw `proef_c.py`, `uitslag-c.txt`, `log-c.md` (specialist melding-c).
Alleen gelezen en gedraaid, met PYTHONUTF8=1. Eigen hulpscripts in de scratchmap buiten de repo. Niets gecommit.
Logs: de twee CI-logs uit commit dc9d159cc4 (`git show`), in een tijdelijke map.

## 1. Proeven draaien: JA
| Proef | Exit | Uitkomst |
|---|---|---|
| proef_c.py | 0 | TOTAAL 21/21, 216/216 controles, 0 FOUT |
| proef_b.py | 0 | TOTAAL 21/21, 0 FOUT |
| proef.py | 0 | TOTAAL 10/10, 0 FOUT |
| samenwerking/groei/toets_schouderdelen.py | 0 | beide volgordes "naam gevonden True paar aanwezig True" |
| samenwerking/groei/toets_nek_zichtbaar.py zonder map | 1 | IndexError op sys.argv[1]: de toets vraagt een logmap |
| toets_nek_zichtbaar.py met logmap | 1 | `ValueError: ('verborgen', ('GEPLAATST', 'ONZEKER'), ('ONZEKER', 'ONZEKER'))`, zie punt 4 |

Bijwerking: `proef.py` schrijft `uitslag.txt` opnieuw, en die afwijkt van HEAD (HEAD bevat nog de uitvoer van versie A,
zonder de `[OPEN: ...]`-labels van B). Dat bestaat al sinds B en komt niet door C. Ik heb `uitslag.txt` na mijn run teruggezet
met `git checkout --`; `git status` toont daarna alleen de vier bestanden van C.

## 2. Spiegel van exporteer.py regel 32: JA
- exporteer.py r32 (alleen gelezen): `return [o for o in context.view_layer.objects if o is not None and o.get("cj_deel") and o.visible_get()]`
- terugvinden.py: `return [o for o in objecten if o is not None and o.get("cj_deel") and o.get("visible", False)]`
- Zelfde drie voorwaarden in dezelfde volgorde. `cj_deel` ontbreekt, is `""`, `False` of `None`: in beide valt het object af
  (zelfde Python-waarheid). `visible` ontbreekt of is `None`: hier niet in de selectie. In Blender bestaat `visible_get()` altijd,
  dus dat is een voorzichtige keuze die alleen naar ONZEKER kan duwen, nooit naar GEPLAATST. Eigen randgevallen R3, R7 en R10 bevestigen dit.
- De spiegel filtert niet op figuur, net als r32; `ruwe_records(selectie, fig)` doet dat daarna. Klopt.
- proef_c.py controleert de tekst van r32 zelf (regel "GOED exporteer.py r32 ..."), dus een latere wijziging in exporteer.py valt op.

## 3. Zes situaties, beide volgordes, 18 echte Neck-meldingen, eigen randgevallen: JA
- uitslag-c.txt en mijn eigen run: 12 regels van 18/18 (zonder OPEN, andere figuur OPEN, verborgen ONZEKER, geen deel ONZEKER,
  zichtbaar GEPLAATST, beide GEPLAATST), elk in "basis eerst" en "dragers eerst".
- Reden letterlijk: eigen controle, los van `item()`: voor alle 18 meldingen is `redenen == [melding zonder "Neck (" en slot-")"]`,
  staat die tekst letterlijk in de waarschuwing en is plaatsing ONZEKER bij een verborgen drager. 18/18.
- Eigen randgevallen (10 stuks, elk in twee volgordes, met Neck plus Left shoulder in één rapport), C 20/20 goed:
  - R1 twee dragers met hetzelfde record, één verborgen: GEPLAATST (zichtbare telt), niet_in_export leeg.
  - R2 verborgen drager van een andere figuur: OPEN, staat in nog_open.
  - R3 `cj_deel = ""`: beide ONZEKER, in niet_in_export.
  - R4 gewricht met kant, Left shoulder alleen op verborgen drager: ONZEKER; Neck zonder record blijft OPEN.
  - R5 verborgen "Left shoulder" plus zichtbaar vaag "Shoulder": ONZEKER (export ONZEKER, alle records GEPLAATST).
  - R6 zichtbaar Left shoulder met ander punt dan het verborgen record: GEPLAATST (zelfde sleutel en kant in de export).
  - R7 MESH zonder sleutel `cj_deel`: ONZEKER.
  - R8 het object met het rapport zelf verborgen, record zichtbaar: GEPLAATST (het rapport telt los van zichtbaarheid, terecht).
  - R9 zichtbare drager met kapotte JSON plus geldig record verborgen: ONZEKER en de waarschuwing over onleesbare cj_gewrichten.
  - R10 `visible = None`: ONZEKER.
- Ter vergelijking met versie B (HEAD): R3, R4, R5, R7, R9 en R10 gaven daar GEPLAATST, dus 12 van 20 stil verdwenen. C repareert precies die.
- Nooit stil: in elk ONZEKER-geval staat het gewricht in `niet_in_export`, er is een waarschuwing met naam, dragers buiten de export
  en reden, en `tekst()` toont `[alle records ..., export ...]`. Omdat de exportrecords een deelverzameling zijn van alle records,
  kan de export nooit beter uitkomen dan alle records; een verschil betekent altijd "slechter in de export" en wordt ONZEKER.

## 4. toets_nek_zichtbaar.py geeft exit 1: terechte gedragswijziging, geen regressie
- De toets zet `status = nek["plaatsing"]` als eerste element en verwacht daar de B-waarde (GEPLAATST bij verborgen); het tweede
  element is wat de toets zelf als gewenste uitkomst berekent (ONZEKER). C geeft nu in `plaatsing` precies die gewenste ONZEKER.
  De opdracht van Codex zei letterlijk: "markeer verschil als ONZEKER".
- Bewijs: dezelfde toets met de HEAD-versie (B) van terugvinden.py: "216 controles akkoord". Een kopie in de scratchmap waarin
  alleen `nek["plaatsing"]` is vervangen door `nek["plaatsing_records"]`, tegen C: "216 controles akkoord".
- Het origineel heb ik niet gewijzigd.

## 5. Productcode of bestaande test aangepast om te laten slagen: NEE
- `git status`: in pro-melding alleen `M terugvinden.py` en nieuw proef_c.py, uitslag-c.txt, log-c.md. proef.py, proef_b.py,
  uitslag-b.txt, toets_nek_zichtbaar.py, toets_schouderdelen.py en exporteer.py ongewijzigd. (Ongevolgde bestanden onder
  producten/, zoals betaald/grof_net.py, komen niet van C en vallen buiten deze keuring.)
- `git diff --ignore-cr-at-eol` op terugvinden.py: 25 regels erbij, 0 eraf. Bestaande logica van A en B is niet aangeraakt.

## Moet
1. terugvinden.py heeft nu CRLF-regeleinden, HEAD heeft LF en core.autocrlf staat uit. Daardoor toont `git diff` 237 erbij en
   212 eraf terwijl de echte wijziging 25 regels is. Terugzetten naar LF voor de commit (bijv. `sed -i 's/\r$//'` of dos2unix),
   anders wordt de geschiedenis van het hele bestand onleesbaar.
2. Codex laten weten dat toets_nek_zichtbaar.py `plaatsing_records` moet lezen voor het eerste element (eigen bestand van Codex),
   zodat die toets weer 216 akkoord geeft. Tot dan exit 1 en dat is verwacht.

## Mag
- uitslag-c.txt heeft ook CRLF; LF maken voor gelijkheid met de rest.
- proef.py overschrijft uitslag.txt met afwijkende inhoud ten opzichte van HEAD (oud, uit B). Eén keer opnieuw vastleggen of de
  proef laten schrijven naar een tijdelijke plek.
- proef_c.py haalt de verwachte reden uit `t.item(melding)`, dezelfde functie als het prototype. Mijn losse controle laat zien dat
  dat goed gaat, maar een onafhankelijke uitsnede in de proef zelf maakt hem sterker.
- Grens blijft: alles in één view layer; een zichtbaar record bewijst geen fysieke verbinding. Staat eerlijk in log-c.md.

## Eindoordeel: AKKOORD
Het doel is gehaald: een record buiten de zichtbare exportselectie laat een ontbrekend gewricht niet meer stil verdwijnen, de
reden blijft letterlijk bewaard en een verschil wordt ONZEKER. Akkoord onder voorwaarde van moet-punt 1 (LF) voor de commit.
