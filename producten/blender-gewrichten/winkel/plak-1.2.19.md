# Plakkaart Click Joints Pro 1.2.19 (SCHARNIER, wo 9 dec 2026)

**STOP: niet plakken tot de e2e in Actions groen is in 4.2, 5.2 en 5.3 (run 48190089096 op 466f4585: stap Betaalde build groen in 4.2, 5.2 en 5.3, rest nog bezig om 00:56 NL).** Ook pas na een ja op deze kaart.

**Vervangt `plak-1.2.18.md`, die niet meer apart plakken.** Live is nog 1.2.16 (curl wo 9 dec ±00:25 NL: Gumroad 2x "Version 1.2.16", BOOTH 8x "Version 1.2.16", GEZIEN). 1.2.19 = alles van 1.2.18 plus één reparatie aan Place hinge. Werkwijze: loop `plak-1.2.18.md` stap voor stap, met de vervangingen hieronder. Alle voorwaarden van 1.2.18 gelden nog (ook: VRChat-FBX nog niet gekeurd). Prijzen en andere teksten niet aanraken.

**Waarom (geld):** een betalende koper meldde op 8 dec problemen met het scharnier. Op een gewone mens (MakeHuman, CC0) weigerde Place hinge met View direction elke knie met "Too little limb past this joint". Dat is gerepareerd. Effect op verkoop: GOK.

## 1. De zip
| | |
|---|---|
| Bestand | `click_joints_pro-1.2.19.zip` |
| Commit | `466f45859d2f59c1ff1ea3e1d77a1f59da401252` (tak `place-hinge-weigert` en `claude/blender-place-hinge-1.2.19`, NIET op main: main wacht op Thijs, klaar in wt-schaal als 56782aa0 en 096978ff). Bevat de mm-fix van #1182; de eerdere 1.2.19-bouw van 39217af4 niet (die maakte een STL in mm in een meterscene 10 keer te groot), die nooit gebruiken |
| Inhoud-hash | **`8ecc8346c7cde87a141392e14e42515a07343421cabc72b77743409342381d3d`** (59 bestanden, GEZIEN; zelfde rekenwijze als `pro-zip-vast.sh inhoud`, die op 960392af precies ee1b0e7a van 1.2.18 gaf) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.19"` (GEZIEN). Bestanden met LF (git archive met core.autocrlf=false), `betaald/` zit erin. De gratis build van dezelfde commit heeft geen `betaald/` (GEZIEN) |
| Getest | toets `toetsen_place_om` op de 1.2.19-zip in Blender 4.2.23: KLAAR 0 FOUT; `toetsen_schaal` met de fix: KLAAR 0 FOUT, op main zonder fix 4 FOUT (GEZIEN, wo 9 dec). Plus de e2e-run hieronder |

**Niet de uitgave-workflow gebruiken:** `click-joints-pro-uitgave.yml` eist een e2e-run van main, en 466f4585 staat nog niet op main.

**Zo kom je eraan:** `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 466f45859d2f59c1ff1ea3e1d77a1f59da401252 1.2.19 click_joints_pro-1.2.19.zip 8ecc8346c7cde87a141392e14e42515a07343421cabc72b77743409342381d3d`. De laatste regel moet `GELIJK aan de geteste zip` zijn. Of gebruik het artefact `click-joints-pro-zip-e2e-5.3.0` van de groene tak-run hieronder (run op 466f4585). De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).

## 2. Vervangingen in plak-1.2.18.md
- Overal `1.2.18` wordt `1.2.19` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad 2b:** de kop `What's new in 1.2.18` wordt `What's new in 1.2.19`. Zet als eerste regel in dat blok:
```
- Place hinge with View direction: a knee on an ordinary human figure is no longer refused with "too little limb past this joint". When the other side is too short, the same hinge is placed mirrored (parts A and B swapped) and the message says so. Tested on a MakeHuman figure at 300 mm in Blender 4.2. An elbow can still be refused.
```
- **Superhive 3a:** begin de update log met: `1.2.19 (<datum>): Place hinge with View direction no longer refuses a knee on an ordinary human figure ("too little limb"); it places the same hinge mirrored and says so (MakeHuman figure, 300 mm, Blender 4.2; an elbow can still be refused). Also included from 1.2.18:`. Daarna de 1.2.18-tekst zonder het begin `1.2.18 (8 Dec 2026): ` (die versie is nooit uitgebracht).
- **Superhive 3b:** de kop `New in Pro 1.2.18` wordt `New in Pro 1.2.19`, met als eerste regel: `Place hinge no longer refuses a knee on an ordinary human figure with View direction: it places the hinge mirrored and tells you (tested on a MakeHuman figure at 300 mm; an elbow can still be refused).`
- **itch.io 4:** `Version 1.2.19. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.19 erbij, 1.2.16 verbergen.
- **BOOTH 5:** beide versieregels worden `Version 1.2.19`. De Japanse zinnen van 1.2.18 blijven, met `Version 1.2.18` erin zoals ze daar staan. Nieuw, onder de Make figurine-zin:
```
Version 1.2.19：View direction で Place hinge を使うと、普通の人型フィギュアの膝で「too little limb past this joint」と断られることがなくなりました。反対側が短すぎるときは、同じヒンジを逆向きに（パーツAとBを入れ替えて）配置し、そのことをメッセージで知らせます。MakeHuman のフィギュア、高さ300 mm・Blender 4.2でテスト。肘ではまだ断られることがあります。
```
  (Japans van SCHARNIER: de keurder kijkt het extra na. Twijfel: alleen de versieregels veranderen.)
- **Blendkit 6:** `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.19-blendkit.zip`, verwacht inhoud-hash `a2c4560594bb77fd532cff196f1e30337f701f25a37ea4de99652f30f751440b` (59 bestanden, GEZIEN eigen bouw).
- **Controle 7:** dezelfde curl-regels met `1\.2\.19`, plus `grep -o "mirrored" | wc -l` op Gumroad (minstens 1).

## Waar de nieuwe zin vandaan komt
| Zin | Bron (GEZIEN) |
|---|---|
| Knie niet meer geweigerd, gespiegeld geplaatst, melding | `betaald/scharnier_om.py`. Commits 8bb99c5c en 39217af4. Toets `e2e/toetsen_place_om.py`: faalde vóór de reparatie (1 FOUT), slaagt erna. MakeHuman 300 mm in Blender 4.2.23: knie op het gewrichtspunt geplaatst, 0–135. Keuring: reparatie 8bb99c5c akkoord ja (aparte keurder, 9 dec), deze kaart en zip akkoord ja (aparte keurder, 9 dec) |
| Elleboog kan nog weigeren | dezelfde proef: elleboog "overlap before they move" of TIGHT_KORT |

Nergens "print tested", "we printed" of AI. Klanten niet mailen.

## e2e
Run op tak `claude/blender-place-hinge-1.2.19` (zelfde inhoud als `place-hinge-weigert`; die naam start de e2e, `place-hinge-weigert` niet). De eerste push gaf geen run (nieuwe tak op een commit die al gepusht was); deze commit start hem. Run-id en uitslag hieronder zodra bekend.
- Run **48187344715** (commit 87c3605e), gestart wo 9 dec ±00:30 NL. Tussenstand wo 9 dec ±00:36 NL (GEZIEN, Actions-API): de stap "Betaalde build" is **rood in 4.2.23 en 5.3.0**, 5.2.3 nog bezig. Dat is dezelfde stap die op main al rood is (zie hieronder). Het log kon ik zonder sleutel niet lezen, dus de oorzaak is nog niet bekend. **De STOP-regel blijft staan.** Lezen: `python3 organisatie/controle/actions.py 48187344715`.
- Let op (GEZIEN, Actions-API): de e2e op main is sinds 8 dec 06:18 rood in alle drie de versies, op de stap "Betaalde build (twee zips uit één bron, weigering naast de gratis)" (laatste run 48173459021, op 4aca1455). Wordt deze run ook rood op die stap, zoek dan eerst uit of dat al op main fout ging, voordat je het aan 1.2.19 toeschrijft. Groen in 4.2, 5.2 en 5.3 blijft de eis.
- Run **48190089096** (commit 466f4585, met de mm-fix en de bijgewerkte gekeurde lijst): stap 9 "Betaalde build" **groen in 4.2.23, 5.2.3 en 5.3.0** (GEZIEN, Actions-API, wo 9 dec ±00:56 NL). De rest van de run liep nog. De STOP-regel gaat pas weg als de hele run groen is.
- Run 48187344715 (87c3605e) was rood op toets_zips (gesloten.py, gewricht.py, schaal.py van #1182 zonder keuring); dat is opgelost met 6a624905 en 466f4585.
