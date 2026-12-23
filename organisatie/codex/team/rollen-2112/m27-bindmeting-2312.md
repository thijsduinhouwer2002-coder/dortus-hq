# M27 · Is Click Bind beter dan gratis? De meting staat klaar · wo 23 dec 2026
**Uitslag: nog geen. Het script is klaar, maar het is NIET in Blender gedraaid.** Zonder Blender getest zijn de rekenmaten, het oordeel, de reserves en alle bot- en objectnamen van 24 figuren (`test_zonder_blender.py`: 0 fout, GEZIEN). Het laden, splitsen en binden zelf is ongetest: doe eerst de proefrit.

## Draaien (hoofdchat, Git Bash, geen andere Blender open)
```bash
cd /c/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m27-bindmeting-2312
PY=/c/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/5.3/python/bin/python.exe
$PY -B -X utf8 draai.py --alleen riggedfigure   # proefrit; daarna ook beul (.blend) en vroid-d (zwaarst)
$PY -B -X utf8 draai.py                         # alles, met oordeel; exitcode 0 door, 1 stop, 2 geen oordeel
$PY -B -X utf8 draai.py --heur BLENDER          # bijmeting met de standaardimport, telt niet mee
```
- **Duur (GOK):** 20 tot 40 minuten. Hij stopt een figuur na 15 minuten en gaat na een onderbreking verder waar hij was. Draai hem op de achtergrond.
- **Geheugen:** een Blender-start per figuur. VRoid piekte eerder op 483 MB (GEZIEN, 15 dec, `LEESMIJ.md`); met splitsen tot ongeveer 1 GB (GOK). Hij start niet onder 1.200 MB vrij. De piek komt per figuur in de json.
- **Uitvoer:** `dortus-uitgaven/bindmeting-2312/`, buiten de repo. Bronbestanden blijven onaangeroerd.
- Moet er na de proefrit iets aan het script veranderd worden: alleen fouten, nooit de grenzen of de lijst. Gooi dan die map leeg en begin opnieuw.

## Wat hij doet
Per figuur gaan de gewichten van de maker eraf en komen er drie manieren: Automatic Weights, **splitsen** (By Loose Parts en opnieuw Ctrl+P; blijft meer dan 1% leeg, dan eerst Merge by Distance, zoals onze gids) en Click Bind 0.2.4 uit de zip met de standaardknoppen. Vaste houding: linkerarm 65 graden omhoog, rechterdij 40 naar voren, knie 80 terug. Genoteerd: foutmeldingen, punten zonder gewicht, foute punten (meer dan 2% van de hoogte naast de plek van de maker, als deel van wat hoort te bewegen), extra rek boven die van de maker, en rekentijd. Naden die opengaan tellen als rek. Ook `pp` en `tv`, de maten van [Adaptive Auto Skinning](https://jessyleite.dev/posts/automatic-skinning-benchmark-comparison-1-4-4/); hun 84,0% is op andere figuren, dus niet naast elkaar zetten.

## Beslisgrens, vast voor de eerste run (staat in `maat.py`)
| Per figuur, tegen de BESTE gratis uitkomst | |
|---|---|
| Mislukt | geweigerd, of meer dan 1% punten zonder gewicht |
| **WINST** | gratis mislukt en Click Bind bruikbaar; of minstens 5 procentpunt minder foute punten; is dat gelijk, dan minstens 2% van de hoogte minder rek |
| **VERLIES** | hetzelfde andersom; ook als Click Bind vastloopt |
| **GELIJK** | al het andere. Beter maar onbruikbaar (rek boven 10% of foute punten boven 25%) is ook gelijk |

**DOORGAAN alleen als alle drie kloppen, anders STOPPEN met bouwen:** minstens 60% winst (12 van 20, het getal van M15), hooguit 15% verlies (3 van 20), en minstens de helft winst op de tien nieuwe figuren. Onder 16 geldige figuren: geen oordeel. Tijd en "beter dan alleen Automatic Weights" beslissen niets.

## Figuren (`figuren.json`, met licentie per figuur)
- **10 bekend** (hier is eerder op gemeten): VRoid D en F, KayKit Barbarian, Knight en Skeleton Mage, CesiumMan, RiggedFigure, Michelle, Soldier, Xbot.
- **10 nieuw** (geen spoor van in de proeven van Click Bind): barbaar, beul, dwerg, bosmonster, imp, trol, scifi-soldaat, Quaternius Knight en Mike, Seed-san. Reserves in vaste volgorde: VRoid E, KayKit Mage, VRoid G; nieuw: tps-soldaat.
- Bewust weg: Meshy Survivor (geen licentie), Tripo Ranger (alleen testen), klantbestanden, Fox (vier poten), regelrigs van Blender Studio. Michelle, Soldier en Xbot (Mixamo): alleen lokaal meten, geen beeld naar buiten.
- Zwakke plek: twintig figuren van tien makers of bronnen, bijna alles mensvormig; een enkele houding. Bij AI-figuren zegt de uitslag weinig.

## Surface Heat (gratis), niet gedownload
Ja, wettig en gratis. [GitHub](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning): `LICENSE` is MIT, de kop van het Python-bestand zegt GPL 2 of later; beide staan gebruik toe. Kant-en-klaar voor Windows: [zip van de maker](https://www.mesh-online.net/shd-blender-addon.zip), 3,1 MB, 2 april 2022, geeft 200 (GEZIEN). Er zit een los .exe in: eerst scannen. Of er in die zip een eigen licentie zit, is niet bekeken. De add-on werkt alleen met venster; ons script roept het programma zelf aan: `draai.py --shd <map surface_heat_diffuse_skinning>` (ongetest, pad in de zip nog controleren). Dan telt hij mee als gratis manier. **Zonder deze ronde is DOORGAAN niet definitief,** want dit hulpmiddel bond in de meting van AAS alle 202 figuren (DERDEN).
