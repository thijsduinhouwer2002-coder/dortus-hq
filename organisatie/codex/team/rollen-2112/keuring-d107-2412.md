# Keuring D107 · Click Bind 0.2.5, nakeuring voor uitgave · do 24 dec 2026
Wat ik keurde: `concept-025/dist/click_bind-0.2.5.zip`, sha `571f574c...4db94b`, 13 bestanden, gelijk aan de bronmap. **Akkoord: JA, cijfer 8 voor de zip.** De teksten: JA met V1 tot V8 letterlijk erin, zonder nieuwe keuring.
GEZIEN = zelf gelezen, in het logboek gezien of nagedraaid. Zelf geen Blender gestart. **Logboek 08:52:** alle 34 uitslagen van 0.2.5 OK (17 in 4.2, 17 in 5.3), codex, paneel en hulplijst goed; `fouten` goed om 09:02. Proef zonder Blender zelf gedraaid: goed.
## 1. De moet-punten van D90: alle vier opgelost
- **1a:** oude en nieuwe mesh krijgen allebei een fake user, en de melding zegt dat. f1 slaat op, heropent en gaat terug. Zelf nagedaan: heen en terug met schilderwerk ertussen, beide versies zijn er nog.
- **1b en 3c:** bot of Empty als ouder wordt gemeld. Bij een gezichtsrig is "turn off Deform" nu het eerste advies. **3a:** alleen een heel los stuk blijft aan de socket. **3b:** rig vervangen werkt vanaf 75% gelijke botnamen.
- **Twee laatste herstellingen goed.** Zwaard: alleen een gedeelde rand maakt stukken een geheel; deelt een prop toch een rand met de huid, dan gaat hij mee zoals in 0.2.4, met kopie. Afrondfout: ouder en plaats blijven alleen staan als het figuur al goed hangt. Geen nieuwe kans op verlies gevonden.
- Nog open, geen blokkade: na een fout tijdens het schrijven is er geen eigen stap voor Ctrl+Z (kopie is er wel); het paneel noemt na Ctrl+Z een kopie die weg is.
## 2. Wat merkt iemand die van 0.2.4 komt?
| Werkte, nu anders | Melding genoeg? |
|---|---|
| Nieuwe rig met veel extra botten (zelfde lijf plus vingers): onder 75% gelijk, dus **weigert** (zelf nagedaan) | Ja, hij zegt welke modifier weg moet. Bij 20 kledingstukken is dat 20 keer. Voor 0.2.6: tellen op de kleinste rig |
| Oude rig met andere botnamen: bindt, maar de oude blijft erbij | Ja, waarschuwing met naam |
| Gelinkt figuur: weigert | Ja, met menupad. Library override niet in Blender beproefd |
| Rig wel actief, niet geselecteerd: knop grijs | Ja, naam staat in het paneel |
| Figuur uit 0.2.4 opnieuw binden: een keer een kopie erbij (zelf nagedaan) | Ja |

De lange regels in een smal paneel vallen weg; de hulppagina zegt al dat je het breder kunt trekken. De nieuwe meldingen ontbreken daar nog: V2.
## 3. Zip klaar voor de winkel: ja
Versie 0.2.5, GPL-3.0-or-later plus COPYING, manifest verder gelijk aan 0.2.4, Blender keurt hem goed in 4.2 en 5.3. Geen paden, namen, testbestanden, interne opmerkingen of Nederlands in schermtekst en commentaar. Alleen namen in de code zijn Nederlands, zoals in 0.2.4. `LEESMIJ.md` in concept-025 zegt nog "nog niet in Blender gedraaid"; zit niet in de zip.
## 4. Teksten: sitepatch past op de site van nu, alle zeven winkelwissels vinden hun oude zin (curl 24 dec)
- **V1 CHANGELOG, vierde punt 0.2.5, laatste zin:** `If the two rigs share only some bone names, it stops and explains what to do. This also happens when your new rig has many extra bones, such as fingers.`
- **V2 hulppagina, na de rij "has a Mirror modifier":** `<tr><th scope="row">is linked from another file</th><td>Select the mesh and choose <em>Object &gt; Relations &gt; Make Local &gt; Selected Objects and Data</em>, or bind it in the original file.</td></tr><tr><th scope="row">also follows rig &hellip;, and both rigs have &hellip;</th><td>Is that your old rig? Remove its Armature modifier in the <em>Modifiers</em> tab and bind again. Is it a face rig you want to keep? Turn off <em>Deform</em> on the bones it names, in that other rig.</td></tr><tr><th scope="row">Rig &hellip; is active but not selected</th><td>Shift-click the rig you want.</td></tr>`
  **Na de rij "Helper bones skipped":** `<tr><th scope="row">Old weights saved as mesh: &hellip;</th><td>Your old weights are in that copy. <a href="#first">Go back</a> by picking it in the <em>Object Data</em> tab. Each time you paint and bind again, you get another copy.</td></tr><tr><th scope="row">Still follows rig &hellip; too</th><td>If that is your old rig, remove its Armature modifier. If not, leave it.</td></tr><tr><th scope="row">Taken off its bone: &hellip;</th><td>That object was attached to a bone and now bends with the skin. To keep it stiff, press Ctrl+Z and bind without it.</td></tr>`
- **V3 "4.2 LTS, 4.3 and 5.3":** 0.2.5 draaide niet in 4.3. Overal (site, perskit, Gumroad, Superhive en FAQ): `We tested version 0.2.5 on 4.2 LTS and 5.3.` Perskit: `Tested in 4.2 LTS and 5.3.`
- **V4 site:** "we tested undo, redo and the Adjust Last Operation panel" geldt voor een oudere versie; bij 0.2.5 is alleen Ctrl+Z getoetst (g1). Draai `proef/undo.py` op deze zip, of schrijf: `Ctrl+Z undoes the whole bind; we tested that in Blender 5.3 and 4.2 LTS.`
- **V5 site en perskit, als BOOTH ook 0.2.5 heeft:** `version 0.2.5 on Gumroad and BOOTH. It works offline.` (de zin over BOOTH zonder kopie weg) en `Click Bind 0.2.5 on Gumroad and BOOTH, GPL-3.0`. Anders de patch laten zoals hij is.
- **V6 winkelwissel 5, na de eerste zin:** `Helper bones it leaves out lose their weights too; a loose prop weighted fully to a socket bone, such as a sword, stays there.` **Wissel 6:** de langere tekst uit D99 klopt met de code. **Wat is nieuw, vierde punt erachter:** `If the two rigs share only some bone names, it stops and explains what to do.`
- **V7 bundel (ontbrak in d98).** Stap 1: `Bind. Save your file. If your meshes already have bone weights, Click Bind first saves them in a copy of the mesh, in the same file, and then replaces them. Then select your meshes in Object Mode, Shift-click the armature last, and press Bind to rig.` En `Click Bind replaces the weights ... save a copy first.` wordt: `Click Bind replaces the weights your character has now and keeps the old ones in a copy of the mesh.`
- **V8 BOOTH (ontbrak; geen moedertaalspreker).** Stap 1: `1. ファイルを保存してください。メッシュにすでにウェイトがある場合、Click Bind は元のウェイトを同じファイル内のメッシュのコピー（名前に「before Click Bind」が付きます）に保存してから、新しいウェイトに置き換えます`. In 内容物 `click_bind-0.2.5.zip`. Engels: `Save your file first. Click Bind saves the weights your meshes already have in a copy of the mesh, then replaces them.` Vervangt ook 13.1 en de kopiezin in 13.2 (M6) van het plakpakket.
## 5. Uitgavelijst
1. Teksten van nu bewaren (Gumroad, bundel, BOOTH, site). Zip-sha nakijken. V1 tot V8 verwerken; `undo.py` draaien als de meting klaar is, anders V4.
2. **Gumroad:** 0.2.5 erop, 0.2.4 eraf, klanten niet mailen. Bestand zelf downloaden en sha vergelijken.
3. Gumroad-tekst: wissels 3 tot 7, V3 en V6. Curl: `Version 0.2.5` wel, `keep a backup` en `0.2.4 ·` niet. In wissel 3 blijft 0.2.4 staan, dat hoort.
4. **Bundel:** kijken of hij het nieuwe bestand geeft (niet gezien), dan V7. Curl: `keep a backup` nul keer.
5. **BOOTH 9410457:** 0.2.5 aan, 0.2.3 uit maar niet wissen, V8. Curl: `click_bind-0.2.5.zip` wel, `0.2.3.zip` niet.
6. **Site:** `d99-bind-025.patch`, dan V2 tot V5. Pas na stap 2. Curl op verkooppagina, hulppagina en perskit; op 360 breed kijken.
7. **Superhive: laten liggen, niet intrekken.** Volgens `geplaatst.md` (16 dec) ligt daar **0.1.0**, niet 0.2.4, en is bewerken dicht. Status van vandaag: niet gekeken.
8. Superhive goedgekeurd: dezelfde dag meteen 0.2.5 (0.2.4 overslaan), dan d99-tekst en FAQ met wissels 1, 2, 3, 5, 6, V3 en V6. In de herinnering van 30 dec "0.2.4" vervangen door "0.2.5".
9. Plakpakket: bladen 02, 03, 08 en 13 en `velden.json` melden straks KIJKEN en noemen 0.2.4 en "keep a backup"; bijwerken, anders plakt iemand de oude tekst terug.
10. `geplaatst.md`: een regel per winkel, met sha.
11. **Weg terug:** zip 0.2.4 (`dist/`, sha 916269c2) en op BOOTH 0.2.3 weer aan, **samen met** de oude tekst uit stap 1; site met git revert. Nooit de oude zip onder de tekst over een kopie. Gemaakte kopieën blijven gewoon in de bestanden van klanten staan.
12. Na 24 uur: mail en Gumroad nakijken op "also follows rig" en "nothing changed".
