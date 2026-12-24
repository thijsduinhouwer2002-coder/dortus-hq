# Click Bind 0.2.5 (concept) op 34 nieuwe figuren · 23 dec 2026
> **Correctie 24 dec, 01:00:** de telling hieronder was scheef. Click Bind moest bruikbaar zijn om te winnen, Surface Heat niet. Met een regel voor allebei: op deze 34 figuren zit 0.2.4 15 keer dichter bij het origineel, 2 gelijk, 17 niet, en 0.2.5 18, 2 en 14; bruikbaar 13 en 16 tegen 12. "Slechter dan gratis" klopt dus niet, "beter dan gratis" ook niet: het is een ruil. Zie `../laatste-ronde-2412/UITSLAG.md`.

**De reparatie helpt, maar Click Bind is nog steeds niet beter dan gratis. En de belofte "goed voor losse, stijve delen" houdt geen stand.** Alles GEZIEN, zelf gedraaid in Blender 5.3.0, zelfde maat en grenzen als M27 (`maat.py` niet veranderd). Lijst en code stonden vast voor de eerste meting. Geen figuur kwam eerder in onze metingen voor.

| Tegen gratis Surface Heat | 0.2.4 (nu te koop) | 0.2.5 (concept) |
|---|---|---|
| Alle 34: winst / gelijk / verlies | 10 / 7 / 17 | **13 / 7 / 14** |
| Losse, stijve delen (10) | 1 / 2 / 7 | **1 / 1 / 8** |
| Robots (7) | 3 / 2 / 2 | 4 / 2 / 1 |
| VRoid en anime (4) | 1 / 1 / 2 | 3 / 1 / 0 |
| Kleding in lagen (7) | 2 / 1 / 4 | 2 / 2 / 3 |
| Wezens (3) | 2 / 0 / 1 | 2 / 0 / 1 |
| Gladde huid (3) | 1 / 1 / 1 | 1 / 1 / 1 |

- **0.2.5 tegen 0.2.4:** 8 beter, 24 gelijk, 2 slechter (mix-vampire en ut-skelet).
- Meer dan 1% punten zonder gewicht: 2 figuren bij 0.2.4, 0 bij 0.2.5.
- Tegen de handmethode uit onze gids (voxelkopie): 0.2.5 haalt 2 / 20 / 12.
- Tijd, middelste figuur: Surface Heat 0,34 s, 0.2.4 3,5 s, 0.2.5 4,8 s. Er liepen twee metingen tegelijk.

## Waarom losse delen eerder zo goed leken
Van de 5 figuren in de eerste meting kwamen er 3 van dezelfde maker (KayKit), en daar was Click Bind op gebouwd. Bij figuren van andere makers gaat "Separate parts" vaak niet vanzelf aan.

**Aanwijzing, geen bewijs:** zet je "Separate parts" zelf op On, dan is het op deze 17 robots en losse figuren 8 / 5 / 4 in plaats van 5 / 3 / 9. vuena-robot gaat van 83 naar 0% fout, sm-golem van 43 naar 7%, warrior juist van 27 naar 37%. Dit is achteraf bekeken. De volgende stap is dus: beter herkennen wanneer het aan moet. Daarna meten op weer andere figuren, want deze 34 zijn nu gebruikt.

## Wat er in de code veranderde
1. **Lijf los van het skelet** (`kern.py`, `huid.py`): mislukt de berekening, of mist de hulphuid een stuk van het figuur, dan probeert Click Bind andere maten en daarna dikkere vlakken. Het beste resultaat blijft. Wat dan nog leeg is, volgt het dichtstbijzijnde bot.
2. **"Separate parts" dat schaadt** (`delen.py`): gewicht wordt alleen nog weggehaald bij een bot dat duidelijk van een ander deel is. Een los stukje zonder bot houdt zijn gewicht als dat voor meer dan 95% ergens anders vandaan komt.

Op de 30 figuren van de eerste meting (daar is op bijgesteld, dus geen bewijs): vroid-a van 66 naar 16% fout, vroid-victoria van 60 naar 9%, seed-san van 44 naar 11%, mix-clown van 48 naar 12%. Alicia werd slechter: van 2 naar 6%.

## Tests
- Nieuw: `proef/herstel_025.py`. 0.2.4 haalt 1 van 4, 0.2.5 haalt 4 van 4.
- `codex.py` 13 van 13, `fouten.py` en `paneel.py` goed. Alles in Blender 5.3.0 en 4.2.0. `hulplijst.py` goed in 5.3.0.
- Na de meting zijn twee kleine punten van de controleur verwerkt (losse punten tellen niet mee, duidelijke melding bij een mesh zonder vlakken). Daarna alle 34 opnieuw gebonden: zelfde cijfers.
- **Niet getest:** met een venster (Ctrl+Z, F9), en met de standaardimport van Blender.

## Kanttekeningen
- Bij vuena-robot en vuena-knight beweegt de arm niet in onze proefhouding, omdat hun armbotten recht omlaag wijzen. Daar telt alleen het been. Zonder die twee: losse delen 1 / 1 / 6. De controleur bootste een geheven arm na: het blijven verliezen.
- De grens tussen "robot" en "losse delen" is met de hand gekozen. Bij andere indelingen op stijfheid blijft Click Bind vaker verliezen dan winnen.
- De groepen zijn klein. 13 tegen 14 is een gelijkspel, geen bewijs voor een van de twee.
- Al in 0.2.4 en niet hersteld: bij een gespiegeld object (schaal -1) gaat "Separate parts" niet vanzelf aan.
- Van veel figuren is de licentie onbekend of niet-commercieel: alleen lokaal meten, geen beeld naar buiten. Modellen staan niet in de repo.
