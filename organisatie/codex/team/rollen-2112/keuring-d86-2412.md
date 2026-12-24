# Keuring D86 · hulppagina Click Bind (E41) · do 24 dec 2026
**Akkoord: NEE, cijfer 7.** Met de vervangteksten M1 tot M6 letterlijk erin: JA, 8, zonder nieuwe keuring. Wel eerst bekijken op telefoon en computer: ik heb hem niet in een browser gezien en de stappen niet in Blender uitgevoerd.
Gekeurd: `e41-bind-help.patch` op site de35f84 (05:49), naast de code uit `dist/click_bind-0.2.4.zip` en de menubestanden van Blender 4.2.23 en 5.3.0.

## Klopt (GEZIEN)
- Knoppen, meldingen en menunamen kloppen in beide versies: Install from Disk, Enable on Install, Rest/Pose Position, Make Single User, Bone Dir en Temperance, Auto Normalize.
- Alle cijfers gelijk aan D56. Geen "beter dan gratis", kerstkorting of belofte over hulp. Links en ankers goed; interne links terecht zonder utm, de utm van de bezoeker gaat mee naar Gumroad.
- Engels is natuurlijk. 1.635 woorden is lang, maar de snelle links bovenaan vangen dat op.

## Moet, in `click-bind/help/index.html` (oude tekst staat er precies 1 keer)
**M1. Waarschuwing staat pas in stap 1 van het tweede blok; wie naar "Fix" springt, mist hem.** Nieuwe alinea direct onder `<h1 id="kop">...</h1>`:
> `<p><strong>Save a copy first.</strong> Click Bind 0.2.4 removes the bone weights your meshes already have and doesn't keep a backup. Save your file, then choose <em>File &gt; Save Copy</em> and give the copy its own name.</p>`

**M2. Stap 1 klopt niet:** ook de gewichten van overgeslagen hulpbotten gaan weg, zonder iets terug (`kern.py:195-200`). Oud: `Click Bind replaces the weights your meshes have now for the bones it uses.` Nieuw:
> `Save your file, then choose <em>File &gt; Save Copy</em>. Click Bind replaces the weights your meshes have now. Helper bones it leaves out, such as a weapon slot, lose their weights and get no new ones.`

**M3. Ctrl+Z werkt niet meer na sluiten.** Oud: `Press Ctrl+Z until the bind is gone. Your old weights come back.` Nieuw:
> `Press Ctrl+Z until the bind is gone, and your old weights come back. That only works until you close the file. After that, you need the copy you saved.`

**M4. Opnieuw binden loopt vast:** na het poseren sta je in Pose Mode met alleen de rig gekozen, dus is de knop grijs. Schilderwerk gaat ook verloren. Oud: `You can bind as often as you like: each bind replaces the last one.` Nieuw:
> `To bind again, switch back to Object Mode, select the meshes and Shift-click the armature. Each bind replaces the last one, including anything you painted, so leave painting for last.`

**M5. Lijst met meer dan 5 hulpbotten opent dicht** (`__init__.py:122`; de ridder op ons beeld heeft er 21). Oud: `left out</em> in the panel. A ticked bone is left out.` Nieuw:
> `left out</em> in the panel. If the list stays closed, click that line again. A ticked bone is left out.`

**M6. Niet getest:** wij hebben niets met de hand afgemaakt. Oud: `means little enough is wrong to finish it by hand.` Nieuw:
> `means almost every vertex got a weight, most of the mesh moved close to where it should, and nothing stretched far in our test pose.`

## Dezelfde waarschuwing elders
- **/click-bind/:** staat er, maar als laatste zin onder de stappen. Nieuwe eerste stap in `#how`, boven `Install the ZIP`: `<li>Save your file, then choose <em>File &gt; Save Copy</em>. Click Bind removes the bone weights your meshes already have and doesn't keep a backup.</li>`
 En oud: `Existing weights for deform bones are replaced, so keep a copy of the file.` Nieuw: `Ctrl+Z only works until you close the file, so keep that copy.`
- **Superhive-beschrijving:** kopie staat in stap 1, zonder reden. Oud: `Select your meshes and the armature, in Object Mode. Save a copy of your file first.` Nieuw: `Save a copy of your file first: Click Bind removes the bone weights your meshes already have and doesn't keep a backup. Then select your meshes and the armature, in Object Mode.`
- **Superhive-FAQ en Gumroad (live).** Oud: `Click Bind replaces them for deform bones, so save a copy. Ctrl+Z puts your old weights back.` Nieuw: `Click Bind replaces them and doesn't keep a backup, so save a copy of your file first. Helper bones it leaves out lose their weights too. Ctrl+Z puts your old weights back until you close the file.`

## Kan
- Het paneel kapt lange regels af (te zien op ons eigen beeld). Achter `It appears under the button.`: ` Lines cut off? Drag the left edge of the sidebar to make it wider.`
- Deform uitzetten lukt niet in Object Mode. `Select that bone, untick` wordt `Select that bone in Pose Mode, untick`; `Select each bone that` wordt `In Pose Mode, select each bone that`.
- Ctrl+P bij "When free is enough": eerst `Select the meshes, then the armature last.`
- **Plaatsen:** `sitemap.xml` past niet meer op de nieuwste site. Met `git apply -C2 e41-bind-help.patch` past alles (GEZIEN).
