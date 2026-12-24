# Keuring D48 Bone Heat-check, do 24 dec 2026, D55
Wat ik keurde: `producten/bind-to-rig/bone-heat-check/` (stand 24 dec, niet live). **Akkoord: nee. Cijfer 6,5** (rekendeel 8,5, pagina en advies 5,5). Niet in een browser gezien (geen Chrome), dus voor beeld geen cijfer.
## A. Klopt het?
| # | Bevinding | Zekerheid |
|---|---|---|
| 1 | `test.js` en `test-klein.js` zelf gedraaid: 13/13 lege punten, 10/10 fout, 4/4 goed. "How sure is this?" klopt met die cijfers. | GEZIEN, hoog |
| 2 | 20 van de 22 modellen gelezen, geen crash, hooguit 4,2 s rekentijd. De .fbx en de samengeperste Tripo_Ranger krijgen een nette melding. | GEZIEN, hoog |
| 3 | **Vinkje "I exported this .glb from Blender" geeft fout advies.** Bij 11 van de 16 "fail"-modellen wordt het "We found no hidden parts" en verdwijnt de stap samenvoegen. Ook bij Knight, waar Blender echt de fout gaf. Wie een model met dubbele punten inlaadt, vastloopt en weer exporteert, vinkt dit eerlijk aan. | GEZIEN, hoog |
| 4 | **Meshes zonder koppeling aan het skelet worden stil overgeslagen.** RobotExpressive: 12 van 14 meshes (6.106 punten: romp, hoofd, armen, benen) niet bekeken, zonder dat het er staat. | GEZIEN, hoog |
| 5 | **De tip helpt niet na Ctrl+Z.** Botten tellen alleen mee als de mesh in het bestand aan het skelet hangt. Skelet erbij maar niet gekoppeld: hij rekent zonder botten. Nergens staat hoe je een .glb maakt. | code en eigen proef, hoog |
| 6 | **Dood spoor zonder verborgen delen.** De tekst zegt "bones first: see the last step", maar de lijst begint dan met normalen (Meshy). Een knoop op een lijf als .obj, precies de tekening in onze gids, geeft alleen "Check the bones". | GEZIEN, hoog |
| 7 | Stap 2 telt de delen van voor stap 1: VRoid D zegt 417, na samenvoegen zijn het er 62. | GEZIEN, hoog |
| 8 | Kapot: leeg, afgekapt, verkeerde soort, zonder driehoeken: netjes. Onwaar: een binaire .stl die is afgekapt of extra bytes heeft, zegt "No faces found". Een afgekapte tekst-.stl krijgt gewoon een uitslag. | GEZIEN, hoog |
| 9 | 100 MB .glb met kleine mesh: goed, 0,1 s. Zwaar .stl: 6 MB (126.000 driehoeken) kost 7,7 s; 100 MB wordt dus minuten en ruim 1 GB (GOK, niet gedraaid). Valt de werker om, dan rekent `pagina.js` opnieuw op de pagina zelf en die hangt. | tijd GEZIEN, rest code |
| 10 | Schaal -1 zonder skelet: "1 closed part is inside out", met Shift+N als raad. Het bestand is niet binnenstebuiten; Shift+N lost dit waarschijnlijk niet op. | eerste GEZIEN, tweede vermoeden |
| 11 | Volgorde wijkt af van de gids (samenvoegen voor splitsen). Dat is hier juist, maar staat er niet bij. | hoog |
## B. Privacy, telefoon, toetsenbord, schermlezer
- Geen enkel netwerkverzoek in de code: alleen eigen scripts en drie gewone links. "Nothing is uploaded" klopt.
- Toetsenbord goed. Schermlezer niet: na het rekenen wordt de statusregel leeg en is er niets te horen. Telefoon: indeling past volgens de css; `accept` kan .glb en .vrm grijs maken (vermoeden), zes eigen tools laten het weg.
- Click Bind: rustig en onderaan, maar zonder prijs en grens. Stijl past niet: eigen letter en kleuren, geen kop, voet of knoppen van dortus.com.
## Moet, met exacte tekst
1. Vinkje aan en verborgen delen alleen zonder samenvoegen. Kop: `Check for doubled points first`. Uitleg: `As the file is now, ${n} parts cannot see a bone. With the doubled points merged, we found none. We cannot tell whether the export made those doubles or whether they are in your scene.` Stap 1 blijft Merge the doubled points, met erbij: `Blender shows how many points it removed. Zero? Then the export made them, and you can go to the next step.`
2. Tip: `How to make the file: in Blender, select the mesh and its armature and choose File > Export > glTF 2.0. Under Include, tick Selected Objects. Do this before you undo the failed parenting: only then does the file say which bones belong to the mesh.` Eerst in Blender nadoen (punt 3 in LEESMIJ).
3. Overgeslagen meshes in `#cijfers`: `Not checked: ${n} meshes that are not bound to the armature (${namen}).` Kop dan: `We found no hidden parts in the meshes we could check`.
4. Geen verborgen delen: `see the last step` wordt `see step 1`, en Check the bones gaat bovenaan. Bij meer dan 1 deel (`randen.delen`) stap 2 Separate the loose parts: `This mesh has ${n} loose parts. We found none that is blocked, but this fix is quick, and it worked on both models we made for this error.`
5. Stap 2 na samenvoegen: `After merging, this mesh has ${som van randen.delen} loose parts.` De zin "In our check, every part..." alleen tonen als dat na samenvoegen is nagerekend.
6. Onder de stappen: `No error does not mean that every point has a weight. In Edit Mode, in vertex select, choose Select > Select All by Trait > Ungrouped Vertices. Nothing selected is what you want.` En: `The order follows your file, so it can differ from our guide.`
7. `<h2 id="kop" tabindex="-1">` en voor scrollIntoView `$("kop").focus({ preventScroll: true })`.
8. Kapotte .stl: `This .stl file is damaged or cut off. Try exporting it again.` Boven 500.000 driehoeken stoppen: `This model has more than 500,000 triangles, too many for this page. Export only the mesh that fails.` Na een fout in de werker alleen op de pagina rekenen als de werker nooit startte.
9. Click Bind: `Rather not do the voxel copy by hand? We make Click Bind ($14.99), a Blender add-on that does it with one button. Your character needs a rig that already fits. It is not better on every character, so try the free steps first.`
**Kan:** `accept` weg; onderschrift `Two sides of your model` (VRM 0.x staat achterstevoren); .fbx of .blend: `Open it in Blender and choose File > Export > glTF 2.0.`; "Most .glb files" niet bij .stl; bij schaal onder nul: `Apply the scale first: Ctrl+A > Scale.`
## Live zetten (na nakeuring van 1 tot 9 en een blik in de browser, breed en telefoon)
- Pad `/click-bind/bone-heat-check/`, niet onder /tools/ (dat is 3D-printen). Kop, voet, icoon, beveiligingsregel en `/styles.css` van de gids; `pagina.css` alleen onder `.bhc`, want `:root`, `body`, `h1` en `main` botsen. `noindex` weg, canonical en og-regels erbij.
- Titel `Free Bone Heat Weighting check for your Blender mesh`. Beschrijving `Drop your .glb, .obj or .stl and see which parts can make Automatic Weights fail in Blender, with the free fixes in order. Your file is not uploaded.`
- Sitemap: `<url><loc>https://dortus.com/click-bind/bone-heat-check/</loc><lastmod>DATUM</lastmod></url>`, plus een regel in `llms.txt`.
- Engelse gids, boven de lijst met stappen: `<p>Not sure which fix you need? <a href="/click-bind/bone-heat-check/" data-umami-event="naar-bone-heat-check" data-umami-event-pagina="gids-bone-heat">Drop your model in the free check</a>. It stays on your computer.</p>`
- Meten: `bone-heat-check-klaar` met `{ soort, botten: "ja"/"nee", verborgen: "ja"/"nee" }`, nooit de bestandsnaam. Link naar Click Bind: `naar-click-bind`, pagina `bone-heat-check`, zonder utm.

# Nakeuring, do 24 dec 2026, D55. **Akkoord: nee, nog drie kleine punten. Cijfer 7,5**
Zelf gedraaid: `test-klein`, `test-keuring` (21 van 21), `test.js` (cijfers ongewijzigd), ruim 50 eigen bestanden, een eigen nagespeelde pagina en `exportproef-check.js` op de uitvoer die al klaarstond in `dortus-uitgaven/bone-heat-exportproef`. Piek van mijn eigen bestanden 162 MB. Geen browser gezien.
| Punt | Uitslag |
|---|---|
| 1 vinkje | Goed: "Check for doubled points first", samenvoegen blijft staan. Staat wel standaard uit, zie B. |
| 2 uitleg en 3 niet-gekoppeld | **Tekst staat er, maar de aanname klopt niet (die was van mij).** Zie A. |
| 4, 5, 6 advies | Goed: botten op 1, daarna splitsen; telling na samenvoegen; controle op lege punten. |
| 7 schermlezer | Goed: de uitslag is zichtbaar en krijgt dan de focus. |
| 8 grenzen | Goed: 500.001 driehoeken stopt (.stl en .obj), 151 MB en .obj van 61 MB worden niet geopend, omgevallen werker rekent niet opnieuw. Kapotte .stl krijgt de juiste melding. |
| 9 Click Bind | Klopt met de meting: 44/5/49 tegen Surface Heat, bruikbaar 45 tegen 40 voor de voxelkopie. "The free ways" is te ruim, want Automatic Weights haalde er 8: maak er `the two best free ways, a voxel copy and Surface Heat` van. |
## Moet voor live
**A. De mesh waar het om gaat, wordt nu overgeslagen.** GEZIEN bij Knight-ruw-gekoppeld: Blender gaf de fout en exporteerde juist `Knight_Body` zonder koppeling. De check zegt dan "Not checked: Knight_Body". Zijn de andere meshes goed, dan leest de bezoeker "We found no hidden parts in the meshes we could check".
- Oplossing: de botten staan wel in het bestand, ook na Ctrl+Z (alle 4 de ctrlz-bestanden hebben een skin). Geef een mesh zonder skin de botten van de skin in het bestand, en houd zijn punten op hun plek in de scene. Alleen meshes die aan een bot hangen (wapen, hoed) blijven "Not checked".
- Zelf nagerekend op alle 8 bestanden: niets overgeslagen, Knight ruw 20 verborgen delen (echt fout), CesiumMan 0 (echt goed), na samenvoegen overal 0. Dat past bij wat Blender deed.
- Tip wordt: `How to make the file: in Blender, select the mesh and its armature and choose File > Export > glTF 2.0. Under Include, tick Selected Objects.` De zin over undo weg. `exportproef-check.js` eist nu nog dat botten na Ctrl+Z ontbreken: die eis omdraaien.

**B. Vinkje vooraf aan** als `asset.generator` met `Khronos glTF Blender I/O` begint. Nu krijgt Knight-samen, dat in Blender zonder fout en zonder lege punten koppelde, de kop "will probably fail", terwijl de bezoeker precies onze uitleg volgde. Met het vinkje aan staat er "Check for doubled points first", en dat klopt.

**C. `<script defer src="/utm-door.js"></script>` in de kop**, zoals op de gids en /click-bind/. Zonder die regel raakt de herkomst van een bezoeker kwijt die hier binnenkomt en later koopt.

Klaar als `exportproef-check.js` geen MIS geeft, `test.js` dezelfde 17 uitslagen houdt, en iemand de pagina breed en op een telefoon heeft bekeken (kop met drie links: geef "How sure is this" de klasse `nav-hide-sm` als hij niet past).
**Kan:** `.bhc #stand:empty` niet op `display: none` (een schermlezer kan de eerste melding missen; vermoeden); een tekst-.stl op een regel of zonder `endsolid` heet nu "damaged"; de extensie Surface Heat uit de link is door ons niet zelf geinstalleerd, onze meting gebruikte een eigen bouw uit de broncode.
