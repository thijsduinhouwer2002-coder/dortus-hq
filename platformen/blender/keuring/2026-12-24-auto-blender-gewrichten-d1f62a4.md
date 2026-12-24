# Keuring Click Joints 0.1.16: Join into one na een geweigerde snede, 24-12-2026, automatische keurder
Wat ik keurde: commit d1f62a4b3 (af4b085..d1f62a4), alleen de diff als tekst, niets gedraaid
Akkoord: ja

## Deel A: doet het wat beloofd is?
Toetsmaat: de commitbelofte "knop Join into one ook na een geweigerde snede". `ontwerp.md` zegt er niets over.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Na een geweigerde snede telt `na_weigering` de losse stukken en zet `cj_gesloten` en `cj_stukken` op het object. `stukken_regels` geeft dan de regels, en de melding noemt de knop. | Feit (uit de diff) | hoog | De groene e2e-run met de nieuwe stappen in `toetsen_wegwijs.py`. |
| 2 | De knop zelf staat niet in de diff. `paneel.py` is niet gewijzigd, dus ik neem aan dat die knop bij `cj_stukken` ≥ 2 verschijnt. | Vermoeden | midden | Een schermafbeelding van stap 1 na een weigering, of een blik in `paneel.py`. |
| 3 | De test controleert de tekst van `stukken_regels` en de melding, maar niet dat de knop echt getekend wordt. | Feit | hoog | Een toets op de paneelregels of een scherm. |
| 4 | `context.scene["cj_niet_gesneden"]` wordt na `_plaats` met indexeren gelezen. Dat gaat alleen goed als de sleutel altijd bestaat. | Vermoeden | midden | De toets "na een gelukte snede wordt er niet geteld" slaagt, dus waarschijnlijk wordt de sleutel leeg gezet en niet verwijderd. Zeker weten kan pas met de run. |
| 5 | Nieuw: een al gesneden deel (`cj_deel`) toont geen "Join into one" meer. De reden (speling niet afronden) klopt en wordt getoetst. | Feit | hoog | De run. |
| 6 | In Pro blijft `AAN[0]` uit, dus er komt geen melding. Dat is getoetst. | Feit | hoog | De run. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn tests bij gekomen en geen test is versoepeld. Alleen `del arm["cj_stukken"]` is toegevoegd, en dat dient een nieuwe stap. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | In `toets_zips.py` zijn twee hashes in `GEKEURD` door de bouwer vervangen. Het commentaar zegt "apart gekeurd", maar verwijst nergens naar een keuringsbestand. Of de hashes kloppen met de bestanden kan ik niet nagaan. | Vermoeden | midden | Poort van de gekeurde zip |
| 3 | `architectuur.md` is niet bijgewerkt, terwijl er een nieuwe functie `na_weigering` is en `gewricht.py` een nieuw gedrag heeft. In het stuk dat ik zag (afgekapt) staat `wegwijs.py` niet. | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | De regelaantallen van `gewricht.py` en `wegwijs.py` zijn niet meegestuurd. De wijziging is klein (+7 en +16 regels). | Vermoeden | laag | Bestanden onder ±400 regels |
| 5 | De changelog heeft 5 regels voor 0.1.16 en blijft ruim onder de 1024 tekens, geschat op ±700. Hij is geschreven vanuit de gebruiker. | Feit (geschat) | midden | Changelog: hooguit 5 regels |
| 6 | Het commentaar "robot van 100 stukken, 24 dec" in de docstring heeft geen GEZIEN-label. Het is geen cijfer dat naar buiten gaat. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 7 | Geen persoonsgegevens, sleutels of AI-beeld en -geluid in de diff. Geen spelerstekst van Hats. | Feit | hoog | Persoonsgegevens, Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding "Nothing was cut. This may be why: ... Try Join into one." helpt iemand die niet weet waarom elk gewricht "Too thin" is. Dat is een goede hulp. | De melding zegt niet waar de knop staat. Voeg "in step 1" toe. | klein |
| 2 | Na een geweigerde snede komen er mogelijk twee meldingen achter elkaar: de fout en deze waarschuwing. Vermoeden: de waarschuwing kan de echte weigeringsreden in de statusbalk wegdrukken. Bekijk het in Blender. | Controleer in Xvfb welke melding de gebruiker ziet. | klein |
| 3 | `is_gesloten` en `losse_stukken` draaien nu na elke weigering. Op een zwaar model (200K driehoeken of meer) kan dat merkbaar wachten zijn. Er is geen meting. | Meet de duur op de 261K-arm in de e2e. | klein |

## Deel C: is het goed genoeg?
Dit is een kleine gedragswijziging zonder nieuw beeld voor een klant. Er is geen blinde test nodig. Cijfers geef ik niet, want ik kan niets zien of spelen en heb geen concurrentvoorbeeld naast het resultaat gelegd. Kijken naar het paneel na een weigering blijft aan Daan of Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet de melding duidelijker: noem "in step 1" bij de knop (C1).
2. Controleer op een scherm of de knop na een weigering echt verschijnt en welke melding de gebruiker ziet (A2, A3, C2).
3. Verwijs in het commentaar van `toets_zips.py` naar dit keuringsbestand en laat de e2e bevestigen dat de twee hashes kloppen (B2).
4. Werk `architectuur.md` bij met `na_weigering` en de nieuwe regel voor `cj_deel` (B3).
5. Meet de duur van `na_weigering` op een groot model (C3).

---
Automatische keurder, model `claude-sonnet-5-5`, 23773 tokens in, 6509 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
