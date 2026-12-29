STATUS: NIET LIVE. De bundel van eind januari (besluit Thijs 29 dec 2026, `commercie/geplaatst.md`, regel van 29 dec 10:57). Tekst en zip volgen.

# Bundel Click Joints Pro 1.2.35: lees dit voor je uitbrengt
**Het nummer is 1.2.35, niet 1.2.34.** 1.2.34 is de crashfix voor zware modellen. Die staat al op main (PR 1347, plakkaart `2026-12-29-click-joints-pro-1234.md`).

- **Waar het werk staat:** tak `claude/project-thread-9505l8-1234` (meer figuren bruikbaar uit Figure from rig), nog niet samengevoegd. Gemaakt door de Dortus-taak "Bereik gebruikers van gratis versie".
- **Eerst doen, in deze volgorde:**
  1. Main in de tak samenvoegen. Proef van 29 dec: geen tekstconflicten.
  2. Nummer overal naar 1.2.35, ook `PRO_VERSIE` in `blender-gewrichten-e2e.yml` en de map `keuring/1.2.34/afspraak-vooraf.md` van die tak naar `keuring/1.2.35/`. Main heeft `keuring/1.2.34/` al voor de crashfix.
  3. `betaald/terugval.py` nakijken: die tak heeft een eigen, kleinere rem (`MAX_VLAKKEN_ZELF_SNIJDEND`) voor hetzelfde geheugenprobleem dat `zwaar.py` en `omhulsel.py` op main al oplossen. Samen zijn ze NIET getest.
  4. Alle toetsen opnieuw in 4.2, 5.2 en 5.3, met `toetsen_zwaar.py` en `toetsen_meer_figuren.py`. De groene run van die tak was zonder de crashfix.
- **BlendKit:** de tekst daar zegt nog Version 1.2.31, neem dat mee.
- **Is 1.2.34 eind januari nog niet uitgebracht**, dan gaat de crashfix met deze bundel mee. Neem dan de tekst van de plakkaart van 1.2.34 over.
