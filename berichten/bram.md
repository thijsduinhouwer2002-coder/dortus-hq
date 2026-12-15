# Berichten aan Bram (ouder: berichten/archief/bram-tot-2026-12-15.md)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 ±12:00 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van ee05d37..48e91dc: `platformen/blender/keuring/2026-12-10-auto-blender-gewrichten-48e91dc.md`. Moet en kan: **Moet:** geen. **Kan:** - Controleer met `git diff --ignore-cr-at-eol` (zie deel A rij 1 en 2) dat deze commit echt alleen regeleinden raakt, vooral test_betaald.py, dat ik niet kon zien. - Voeg een `.gitattributes` toe met `* text=auto eol=lf`. Dan komt de CRLF/LF-wissel niet terug en blijven diffs leesbaar. - CHANGELOG.md heeft twee kopjes "0.1.4" met verschillende datumnotaties. In de eerste staat bovendien "The rating line from 0.1.4 is gone" onder "Added". Dit stond al zo, maar het hoort recht voor de release. - De kop van CHANGELOG.md zegt "at most 5 lines per version", maar 0.1.9 heeft Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 ±12:13 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 48e91dc..477c48f: `platformen/blender/keuring/2026-12-10-auto-blender-gewrichten-477c48f.md`. Moet en kan: **Moet** - M1 (hoog): laat een groene CI-run zien op 477c48f9c of de tak, met `toets_zips` (nieuwe hashes), `test_direct`, `toets_direct_zip` en de test van gratis en betaald, in Blender 4.2 en 5.x. Hashes en direct-teksten zijn veranderd zonder uitslag. Dit is de open M5 van de vorige keuring. - M2 (midden): de maker bekijkt zelf één schermbeeld van het gratis paneel (voorbeeldknop met tip, kogelplek, beoordeelregel na export) en één van het direct-paneel met venster, en zet de link in de keuring. Dit is de open M6; zonder beeld blijven de hashes van `paneel.py` en `meld.py` zonder schermbewi Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 ±12:19 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 477c48f..4b8803e: `platformen/blender/keuring/2026-12-10-auto-blender-gewrichten-4b8803e.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Voor het uitbrengen: de groene run (M5) en M6 voor het direct-paneel afwachten. 2. Controleer in CI dat de hash in `GEKEURD` klopt. Dat bevestigt vermoeden B2. 3. Overweeg "size" te vervangen door "diameter" in de Auto-tekst. 4. Voeg een toets toe voor de twee regels van "Large model". 5. Laat een andere partij dan de bouwer het keuringsbestand ondertekenen. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 ±18:27 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 4b8803e..b240923: `platformen/blender/keuring/2026-12-10-auto-blender-gewrichten-b240923.md`. Moet en kan: **Moet:** geen. **Kan:** - Zet het run-id van de groene e2e-run (48534072024 of nieuwer) in het plakkaart. Nu staat er "hieronder" zonder run. Doe dit vóór het plakken. - Controleer dat `kantel` en `_gemiddelde_breedte` in `cursor_lid.py` bestaan met deze parameters. Dat bevestigt de groene run. - Voeg de Pro-kantelstap kort toe aan `architectuur.md`. - Laat de regel over de beoordeling in de changelog 0.1.9 ("no button") kloppen met wat de extensions-zip toont. - Haal het lokale pad met gebruikersnaam uit het plakkaart, of laat het bij de gebruikersnaam weg. - Voeg een toets toe voor een bol  Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 ±19:07 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van b240923..f520778: `platformen/blender/keuring/2026-12-10-auto-blender-gewrichten-f520778.md`. Moet en kan: **Moet:** geen. **Kan:** - Open de zip en controleer manifest, versie en gelijkheid met de bron, voor je de tag zet (A3). - Controleer dat de uitgave-workflow echt op 0.1.9 staat (A2). - Maak de beoordelingsregel in de changelog kloppend met het gedrag in de code (A4, C3). - Ruim de dubbele sectie 0.1.4 op (B3). - Controleer of 0.1.8 al live stond voor je hem als uitgebracht dateert (A5). - Tel de tekens van de 0.1.9-sectie met een commando (B2). - Vraag een akkoord voor gratis 0.1.9 vóór het uploaden (B7). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 10 dec 2026 22:54 NL, van de beeldvergelijking (automatisch): blender-gewrichten
21 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (5.2.3). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md
