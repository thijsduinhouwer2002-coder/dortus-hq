# PRO-MELDING-1812-C, ma 21 dec 2026 10:11 NL (date -u 09:11 plus 1 uur), specialist melding-c

Alleen in deze map, zonder Blender, geen productwijziging, niets gecommit.

## Wat
- `terugvinden.py`: nieuwe functie `export_selectie`, een spiegel van `producten/blender-gewrichten/click_joints/exporteer.py`
  regel 32: `[o for o in context.view_layer.objects if o is not None and o.get("cj_deel") and o.visible_get()]`.
  Hier is `visible` het veld voor `visible_get()`; ontbreekt het veld, dan telt het object niet als zichtbaar.
- Per gewricht nu drie velden: `plaatsing_records` (zoals B, alle ruwe records van de figuur), `plaatsing_export` (alleen records
  op de exportselectie) en `plaatsing`. Verschillen die twee, dan wordt `plaatsing` ONZEKER, komt de naam in het nieuwe veld
  `niet_in_export` en staat er een waarschuwing met de dragers buiten de export en de oorspronkelijke reden letterlijk.
  De tekstuitslag toont dan `[alle records GEPLAATST, export OPEN]`. `redenen` en `nog_open` (alleen OPEN) blijven zoals in B.
- Nieuw `proef_c.py` en `uitslag-c.txt`.

## Waarom
Versie B telde een Neck-record op een verborgen object of op een mesh zonder `cj_deel` als GEPLAATST. De export neemt dat object
niet mee, dus het gewricht ontbreekt in de STL of 3MF terwijl de melding stil verdween. Nu is het ONZEKER, niet GEPLAATST.

## Proeven
- `python3 proef_c.py`: exit 0, TOTAAL 21/21 regels goed; 18 echte Neck-meldingen (12 uit week-test-50698169906, 6 uit
  blender-gewrichten-e2e-49894228522, uit commit dc9d159cc4) x 6 situaties x 2 volgordes = 216/216. Verwacht: zonder OPEN,
  andere figuur OPEN, verborgen ONZEKER, geen deel ONZEKER, zichtbaar GEPLAATST, beide GEPLAATST.
- Regressie: `proef.py` 10/10 exit 0, `proef_b.py` 21/21 exit 0 (uitslag-b.txt byte-gelijk), `toets_schouderdelen.py` exit 0.

## Grens (eerlijk)
- Codex' `samenwerking/groei/toets_nek_zichtbaar.py` geeft nu exit 1 bij "verborgen": die toets leest het eerste element uit
  `nek["plaatsing"]` en verwacht daar de oude B-waarde GEPLAATST. Het tweede element (de gewenste uitkomst ONZEKER) is wat
  `plaatsing` nu zelf zegt. Met B gaf de toets 216 akkoord. Niet aangepast: niet mijn bestand. Leest de toets
  `plaatsing_records` voor het eerste element, dan klopt hij weer.
- Alle objecten in één view layer, zoals de proef zegt. Een zichtbaar record bewijst geen fysieke verbinding.
