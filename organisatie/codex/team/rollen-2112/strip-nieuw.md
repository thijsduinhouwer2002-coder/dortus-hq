# UUR-1725: nieuwe Fit test strip met de huidige code (komrand 0.98)

Rol 4 Product, ma 21 dec 16:35 NL. Alleen gelezen en lokaal gemeten. Niets gestart, niets gedownload (alleen GitHub-metadata met curl), niet gecommit.

## 1. Kan een bestaande workflow de strip maken via een opdrachtbestand? Nee (GEZIEN)
- Het script is `commercie/blender-click-joints/testprint/maak_strip.py`. Het installeert `/tmp/click_joints_betaald.zip` (eerst `bash e2e/maak_zip.sh betaald` vanuit `producten/blender-gewrichten`), zet de scène op mm, drukt `click_joints.testkaart(soort="KOGEL")` met de standaardinstellingen, graveert 10 tot 30 in het platte eind, legt A voor en B gekanteld erachter, en schrijft `fit-test-strip.stl` in de uitmap (`-- <uitmap>`).
- Invoer: alleen de uitmap. In een verse scène gelden de standaarden, dus nu `opening` 0.98 (`eigenschappen.py:30-33`) en de kraagspleet aan (0.1.14). Het script zet niets op 0.85. Een nieuwe run geeft dus vanzelf de huidige komrand (GOK tot gemeten, zie 4).
- `git grep` op `.github/workflows/`: geen enkele workflow roept `maak_strip.py` of `testprint/` aan.
- `organisatie/controle/opdracht.py` TOEGESTAAN: van de Blender-workflows bestaan alleen `blender-gewrichten-e2e.yml` en `click-joints-pro-film.yml`. Geen van beide neemt een script of uitmap als invoer: e2e heeft geen `workflow_dispatch`-invoer, pro-film alleen `staand`. `blender-gewrichten-proef.yml`, `blender-chris-figuur.yml`, `click-joints-render.yml` en `click-joints-film-plak.yml` staan wel op de lijst, maar het bestand bestaat niet meer.
- `click-joints-kogelmaat.yml` en `printkit-d.yml` maken wel teststrips (via `levering/maak_kit.py`), maar staan niet op TOEGESTAAN. printkit-d schrijft bovendien in een openbare release. Die mogen dus niet via een opdrachtbestand.

## 2. Er bestaat al een pasproef met de huidige code (GEZIEN)
`levering/maak_kit.py` (`fit_test()`, r163) maakt per kit een map `fit_test/`. Daarin zitten 5 kogelparen en 5 scharnierparen (0.10 tot 0.30) en 3 kogelparen met een opening van 96, 98 en 100%, elk als losse STL, met dezelfde knop `testkaart`.
- In de release `printkit-d-30cm`: `AvatarSample_D_fit_test.zip`, 2.166.095 bytes, 16 dec 20:21 UTC (GitHub API, GEZIEN). Gemaakt door run 49894467333 op eb48e31528 (Blender 5.2.3). Die is van na de rand 0.98 (14 dec) en de kraagspleet (15 dec). Deze zip zelf heb ik niet gedownload of gemeten.
- Lokale kopie van dezelfde code in Blender 5.3.0: `C:/Users/thijs/dortus-lokaal/printkit-d-30cm-2026-12-16/AvatarSample_D_fit_test.zip`. Gemeten met `organisatie/codex/team/rollen-2112/fit_paar.py` (trimesh, bolpassing, `python -I fit_paar.py <map>`):

| Paar | Waterdicht | Kogel r | Kom r | Speling | Mond (methode, zie 4) |
|---|---|---|---|---|---|
| ball 0.10 | ja | 6,000 | 6,099 | 0,100 | 0,973 × kogel |
| ball 0.15 | ja | 6,000 | 6,149 | 0,150 | 0,973 |
| ball 0.20 | ja | 6,000 | 6,199 | 0,200 | 0,977 |
| ball 0.25 | ja | 6,000 | 6,249 | 0,250 | 0,963 |
| ball 0.30 | ja | 6,000 | 6,299 | 0,300 | 0,961 |
| opening 0.96 | ja | 6,000 | 6,199 | 0,200 | 0,949 |
| opening 0.98 | ja | 6,000 | 6,199 | 0,200 | 0,978 |
| opening 1.00 | ja | 6,000 | 6,199 | 0,200 | 0,987 |

Kogeldeel 20 × 20 × 44,5 mm, komdeel 20 × 20 × 26,2 tot 26,8 mm (de oude strip had 29 mm). Ter vergelijking, de oude strip met dezelfde methode: mond 0,849 tot 0,850.

Snelste route voor kopers, zonder Blender: de docs-link "No Pro yet? Download the fit test strip" laten wijzen naar deze zip in de release (of de 10 kogel-STL's op dortus.com zetten). Dan wel de docs-tekst aanpassen (andere maat, 26 bestanden, ook scharnieren en openingen) en laten keuren. Nadeel: losse bestanden zonder ingegraveerd getal in het platte eind; het getal zit in de bestandsnaam en op de staaf (README). Of het getal in reliëf goed print, heb ik niet nagekeken.

## 3. Nieuwe strip als één STL: kleinste route (voorstel, NIET uitgevoerd)
Een eigen workflow die alleen een artefact maakt of op de tak `schermen` zet, en die toevoegen aan TOEGESTAAN. Schets:

```yaml
# .github/workflows/click-joints-strip.yml
name: Click Joints Fit test strip (huidige code, alleen schermen)
on:
  workflow_dispatch:
permissions:
  contents: write
jobs:
  strip:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    defaults: {run: {working-directory: producten/blender-gewrichten}}
    steps:
      - uses: actions/checkout@v4
      - name: Blender 5.2.3
        run: |   # zelfde download en apt-regels als printkit-d.yml r29 tot 37 (zonder de avatar)
          ...
      - name: Strip maken en meten
        run: |
          bash e2e/maak_zip.sh betaald
          /tmp/blender/blender -b --factory-startup --python ../../commercie/blender-click-joints/testprint/maak_strip.py -- /tmp/strip 2>&1 | tee /tmp/strip.log
          grep -q "MAAT_MM" /tmp/strip.log && [ -s /tmp/strip/fit-test-strip.stl ]
          pip install -q trimesh numpy && python3 -I ../../organisatie/codex/team/verkoop-2112/fit_meet.py /tmp/strip/fit-test-strip.stl | sed "s/^/::notice title=strip::/"
      # daarna de stap "Schermafbeeldingen openbaar zetten" uit blender-gewrichten-e2e.yml, met map blender-gewrichten/strip-nieuw
      # (alleen .stl en .log; nooit een zip of .py)
```
In opdracht.py komt erbij: `"click-joints-strip.yml",  # Fit test strip uit de huidige code, alleen naar schermen, kost niets`. Zonder invoer, dus de regel over env-doorgifte is vanzelf in orde. Artefacten zijn zonder sleutel niet te downloaden (GOK). Daarom de tak `schermen`: de STL is dan met curl te lezen.

Dit is een wijziging aan de workflows en aan de controle. Dat beslist de hoofdchat, met keuring.

## 4. Controle na afloop (voor elke route)
1. `curl -sI` op de nieuwe plek geeft 200; sha256 is anders dan 5c196e43 (de oude strip).
2. `fit_meet.py` (strip, één bestand) of `fit_paar.py` (losse paren):
   - 10 delen (5 kogel, 5 kom), alle 10 waterdicht;
   - onderkant op z 0, eenheid mm, maat ongeveer 140 × (±50) × 44,5 mm, met nieuwe maten in de docs-tekst;
   - kogel r 6,000, kom r 6,100 / 6,150 / 6,200 / 6,250 / 6,300 (±0,002), dus speling 0,10 tot 0,30;
   - mond **0,96 tot 0,98 × kogel** met deze methode, niet 0,85. Grens van de methode (GEZIEN in tabel 2): de bol stopt iets vóór de rand. Daardoor geeft opening 0.98 een gemeten 0,961 tot 0,978, en 0.96/1.00 geven 0,949/0,987. De volgorde klopt, maar de absolute waarde ligt ±0,01 tot 0,02 te laag. Eis dus "ruim boven 0,85 en gelijk aan de kit-paren", niet precies 0,980.
3. `meet_strip.py`: cijfers in de eerste laag, smalste groef minstens 0,8 mm (keuring Daan A3).
4. Zelf kijken: een render of contactblad naast de oude strip; B gekanteld met het platte eind op het bed.
5. Docs- en productpaginatekst ("140 × 52 × 45 mm, 10 parts") nalopen, en de Engelse correctie in `verkoop-2112/fit-test.md` vervalt zodra de nieuwe strip live is.

## 5. Blokkade lokaal
Blender lokaal draaien kan niet. Het geheugen was bij het nakijken 2,8 GB vrij van 15,6 GB (GEZIEN, Win32_OperatingSystem), terwijl Blender met Pro ±6 GB vraagt (opgave hoofdchat). Ook de opdracht verbiedt Blender op de HP.

## Kort
- Via een opdrachtbestand kan het nu niet: geen toegestane workflow draait maak_strip.py.
- Een pasproef met de huidige code bestaat al als zip in de release printkit-d-30cm. Een lokale build daarvan is gemeten: speling 0,10 tot 0,30, rand ±0,97.
- Voor een nieuwe strip als één STL: een eigen workflow die alleen naar `schermen` schrijft plus een regel in TOEGESTAAN, besluit van de hoofdchat.
