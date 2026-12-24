# V30 · BlendKit plakblad · do 24 dec 2026 · CONCEPT, niets geplaatst, nog niet door een ander gekeurd
**Klaar:** een nieuwe pagina voor Click Bind (deel A) en nieuwe tekst en beelden voor Click Joints Pro (deel B). Alles in `C:/Users/thijs/Projects/dortus-uitgaven/blendkit-2412/` (MAP). Elk tekstblok staat los in `MAP/tekst/`: kopieer daaruit, niet uit dit blad. B1 tot B4 (Pro) staan alleen daar (`click-joints-pro-B1.txt` enzovoort).
**AI (eerst Thijs):** hun uitleg noemt geen AI-vraag in het formulier (GEZIEN: uploadpagina, regels, voorwaarden, 24 dec). Het formulier zelf zag ik niet. Staat er toch een vraag over AI: niet invullen, op concept opslaan, eerst Thijs. Hun regels weigeren "AI generators"; dat zijn wij niet. Voor modellen schrijven ze wel "Say no to AI"; dus die winkel is er gevoelig voor.
**Zip:** gewoon de vaste 0.2.5, niets aangepast. Pro kreeg een ander id omdat de gratis versie `click_joints` al had; `click_bind` vond ik niet op BlendKit. Weigert hij toch met "already exists": stoppen en melden, niet zelf het id veranderen.

## A. Click Bind, nieuw
1. Chrome, ingelogd: Profiel > My Assets > **Upload Add-on**. Eerst kijken of er al een concept Click Bind staat.
2. **Name:** `Click Bind: Another Way to Bind a Character When Automatic Weights Fail`
3. **Short description:** `Bone Heat Weighting failed? One click can get your character moving on the rig you already have`
4. **Tags:** `Rigging`, `Skinning`, `WeightPaint`, `AutomaticWeights`, `BoneHeat`, `Character`, `Armature`. **Category:** Rigging (GEZIEN in hun lijst).
5. **Featured image:** `MAP/click-bind/1-hoofd-1200x1200.jpg` (staat al als tegel op Gumroad).
6. **Zip:** `MAP/click-bind/click_bind-0.2.5.zip`. Het formulier moet zelf 0.2.5 en `click_bind` tonen.
7. **Blokken** 01 tot 16 toevoegen, zie hieronder. Gebruik voor koppen hun eigen bloksoort heading: `##` in een tekstblok valt bij hen weg (GEZIEN op onze Pro-pagina).
8. **Status:** For Sale. **Price:** 14.99. Meedoen aan hun sales: **uit** (zoals bij Pro). Eerst **Save as draft**, nalezen, dan **Save** (nu nog niet openbaar). Keuring door BlendKit: "up to a few days".

**Blokken, in deze volgorde** (KOP = bloksoort heading, TEKST = text, BEELD = images; de nummers zijn ook de bestandsnamen in `MAP/tekst/`; het merkteken `[..]` niet plakken)
```
[01 KOP] Raise the arm bone, and the arm follows.
[02 TEKST] 
That was the plan, until Blender said "Bone Heat Weighting: failed to find solution". Click Bind tries another way to bind the body, clothes and hair to the rig you already have. So you can try a pose before you paint weights by hand.

It won't save every model. In our test, 45 of 98 characters came out as a usable start: a bind you can pose and touch up, not a finished job. Below you see which types do best.

Main image: one avatar that bound well, on the same rig both times. Left Automatic Weights, right Click Bind. It is not one of the 98. Of the 13 VRoid and anime avatars in our test, 4 were a usable start.
[03 BEELD] 3-pose-1600x1600.jpg
[04 KOP] Three steps to your first pose
[05 TEKST] 
1. **Select.** Save your file. In Object Mode, select your meshes, then Shift-click the armature that already fits them.
2. **Click Bind to rig.** Press **N** in the 3D Viewport and open the **Click Bind** tab. Also under Object > Parent.
3. **Pose.** Read the report, then try the pose that gave you trouble.
[06 BEELD] 2-paneel-1600x1600.jpg
[07 KOP] What the button does
[08 TEKST] 
- **The voxel copy, in one click.** It builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back to your own meshes. By hand, that is a list of steps.
- **Loose parts.** Arms, tunic or helmet as separate pieces? It tries to keep each piece with its own bones. It does not always pick the right bone.
- **Fine hands.** Each hand it finds gets a finer surface, so fingers can bend apart.
- **Control bones stay out.** IK targets and weapon slots it recognizes get no weight. You can add them back in the panel.
- **Your old weights are saved first,** in a copy of the mesh in the same file.
- **A report every time:** vertices without weight, bones that got nothing, and a warning where a part stretches far. It does not catch every pinch.
[09 BEELD] 4-handen-1200x1200.jpg
[10 KOP] Will it work on your character?
[11 TEKST] 
We removed the weights from 98 rigged characters, bound them again in Blender 5.3 and compared one pose with the original weights. A usable start with Click Bind:

- **Best odds:** one smooth skin, 9 of 13.
- **About half:** robots and characters built from separate hard parts, 22 of 46.
- **Expect more work:** creatures 4 of 9, layered clothing 6 of 17, VRoid or anime avatars 4 of 13.

On the same 98, Automatic Weights gave a usable start on 8, a voxel copy (made by a script) on 40, and the free add-on Surface Heat Diffuse Skinning on 30. We used eight of these characters while building Click Bind. We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.

You pay for the voxel copy route in one click plus a report, not for a closer match. So try the free routes first, certainly with a VRoid or anime avatar: separate the loose parts, or weight a voxel copy by hand. Each gave a usable start on 6 of those 13. If an arm and a knee pose well after that, you don't need Click Bind.
[12 BEELD] 5-grenzen-1200x1200.jpg
[13 KOP] Good to know
[14 TEKST] 
- You need a rig that already fits. Click Bind does not build one. Not for scanned statues.
- Expect some weight painting around knees, shoes, skirts and shoulders. On three VRoid samples, a deep knee bend pinched the leg above the knee and stretched the shoe.
- On five of the 98 characters it left 90% or more of the vertices without a weight. The report tells you.
- On our laptop, about 17 seconds was typical. Very detailed characters can take much longer: one had not finished after 15 minutes.
- It changes nothing and tells you why if a mesh is linked from another file, shares its data with another object, also follows a second rig that has only some of the same bone names, has a Mirror modifier, or has a locked vertex group for a deform bone.
- Blender 4.2 or newer. We tested version 0.2.5 on 4.2 LTS and 5.3.
- Works offline. No account, licence key or extra download.
[15 KOP] Help
[16 TEKST] 
Guide with every click and every message: https://dortus.com/click-bind/help/?utm_source=blendkit&utm_medium=listing&utm_campaign=bind-2412

Questions or a bug? Email thijs@dortus.com with your Blender version and the lines from the report.

Version 0.2.5. GPL-3.0-or-later. Made by Dortus. Images: AvatarSample_D by VRoid Project, CC0. Knight by Kay Lousberg (KayKit), CC0.
```
**Controle A:** na goedkeuring uitgelogd in Chrome: prijs $14.99 (met hun korting $12.74, GOK), versie 0.2.5, vijf beelden heel, hulplink werkt. Zelf de zip downloaden kan alleen na kopen: niet doen. Regel in `commercie/geplaatst.md`.
**Terug A:** My Assets > Click Bind > status **Draft** of **Private**. Niets verwijderen.

## B. Click Joints Pro, bestaande pagina
Bewerken: https://www.blendkit.com/creators/addons/update/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/ . De zip is al 1.2.30 (GEZIEN 24 dec), **zip niet aanraken**. Naam, tags, categorie, prijs $19 en sales uit blijven. Oude tekst per blok en oude beelden: `MAP/terug/`. Er zijn 8 blokken; vervang per blok de inhoud, dan hoeft er niets te verschuiven. Koppen staan daarom vet in de tekst.

| Veld | Nu live (GEZIEN) | Wordt |
|---|---|---|
| Featured image | donkerpaars, "Rig in. Joints out." | `MAP/click-joints-pro/1-hoofd-1200x1200.jpg` |
| Korte regel | One button reads your rig: hinges with end stops ... | `Turn your rigged character into a 3D-printable figure you can pose, with up to nine joints from your rig` |
| Blok 1, YouTube | GBSOitt9sl4 (oud) | `https://www.youtube.com/watch?v=Yte--ysR1ZI` (zelfde als Gumroad en Superhive) |
| Blok 2, tekst | Rigged? One button. ... | B1 |
| Blok 3, beeld | knie, paars | `2-poses-1200x1200.jpg` |
| Blok 4, tekst | What you get ... | B2 |
| Blok 5, beeld | klik, paars | `3-knop-1200x1200.jpg` |
| Blok 6, tekst | Fit test strip ... | B3 |
| Blok 7, twee beelden | strip en bereik, paars | `4-gewrichten-1200x1200.jpg` en `5-delen-1200x1200.jpg` |
| Blok 8, tekst | Good to know ... Version 1.2.12 | B4 |

**Controle B:** uitgelogd in Chrome: `1.2.12` nul keer, `1.2.30` wel, prijs $19, video speelt, vijf nieuwe beelden. Hun pagina kan even oud blijven (cache).
**Terug B:** blokken uit `MAP/terug/` terugzetten en opslaan. Ging er iets mis voor het opslaan: tabblad sluiten.

## Eerlijk
- Alleen het hoofdbeeld wordt vierkant gesneden; beelden in de blokken staan heel (GEZIEN in de code van onze Pro-pagina). Vierkant is daar dus veilig, niet verplicht.
- Geen belofte van geld terug: hun regels noemen geen teruggave voor add-ons, en wij kunnen daar zelf niets terugstorten (GOK).
- Beelden 2 tot 5 van Click Bind zijn nieuwe uitsneden van gekeurde beelden (`MAP/maak_vierkant.py`), zelf bekeken, niet apart gekeurd.
- **Kans op nee bij Click Bind: ongeveer 1 op 3 (GOK).** Hun regel: "one-function add-ons will only be accepted if they are proved to be crucial". Tekst 08 en 11 geven daarom de functies en de cijfers. Ervoor pleit: SkinReady Lite, ook een knop voor gewichten, staat er al.
- **Sterke gratis buur:** [SkinReady Lite](https://www.blendkit.com/asset-gallery-detail/12caaa87-a473-4cf3-9d08-3f023a5459d3/) is gratis en belooft "Works where bone heat fails" (GEZIEN). Wij hebben hem niet geprobeerd. Verwacht dus weinig verkoop; het is een extra plek, geen doorbraak.
- Hun regels vragen een test in de nieuwste LTS. 0.2.5 is getest in 4.2 LTS en 5.3, niet in 5.2 LTS. De tekst zegt alleen wat getest is.
- Pro opslaan geeft misschien een nieuwe keuring; de oude pagina blijft dan waarschijnlijk staan (GOK, bij zip-wissels bleef hij live).
