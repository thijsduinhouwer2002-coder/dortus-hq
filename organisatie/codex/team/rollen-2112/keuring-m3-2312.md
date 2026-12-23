# Keuring M3: hulppagina "Bone Heat Weighting: failed to find solution", wo 23 dec 2026, aparte keurder
Gekeurd: `m3-bindgids-2312.md`, `m3-bindgids-2312/index.html` en `m3-bindgids.patch`.
**Uitslag: AFGEKEURD. Zes moet-punten, allemaal met tekst hieronder. Plaatsen kan na die zes, de Blender-proef van stap 6 en een blik op telefoon en breed scherm.**
Gelezen met curl: handleiding 4.5, 5.0 en latest (nu 5.3), broncode 4.5 en main, meldingen 45493 en 84609, live site. Niet gedaan: Blender draaien, pagina in een browser bekijken.

## Moet (letterlijk vervangen)
**1. Stap 1, punt 5 werkt niet zoals het er staat.** "Press A again" selecteert alles, en Non Manifold voegt standaard toe aan de selectie (`extend` staat aan in `editmesh_select.cc`). Dan blijft alles geselecteerd en zie je niets.
> `<li>Still failing? Press Alt+A to deselect everything and look for edges with three or more faces: switch to vertex or edge select, choose <em>Select &gt; Select All by Trait &gt; Non Manifold</em>, and leave only <em>Multiple Faces</em> ticked under the edge and vertex options in the panel at the bottom left. Repair those by hand.</li>`

**2. Stap 6, eerste punt: schaal alleen op de meshes toepassen is gevaarlijk.** Voxel Size rekent in de eigen maat van de mesh (`mesh_remesh_voxel.cc`). Hangt de mesh aan een armature met schaal 0.01, wat bij FBX voorkomt, dan blijft die maat 100 keer te groot. 0.01 m wordt dan 100 keer te fijn en Blender kan vastlopen.
> `<li><strong>Make the copy.</strong> In Object Mode select the armature and all meshes of the character, press Ctrl+A and choose <em>Scale</em>. Voxel Size is measured in the mesh&rsquo;s own units, so a rig that still has a scale of 0.01 makes the voxels 100 times too small, and Blender can freeze. Already animated? Work on a copy of the file, because applying the scale does not adjust existing animation. Then select only the meshes, press Shift+D and Enter, and Ctrl+J to join the copies into one object. Call it <em>proxy</em>.</li>`

**3. Stap 6, derde punt: binnenstukken ontbreken.** Zelfde fout als bij V1. Ogen en mondholte kunnen na de remesh als losse stukken binnenin blijven, en dan mislukt heat opnieuw (`huid.py`, `_eilanden`).
> `<li><strong>Remove what is left inside.</strong> Eyeballs or the inside of the mouth can survive as closed pieces inside the body, and they can trigger the same error again. In Edit Mode press Alt+A, hover over the outside of the body, press L and then H to hide it. What you still see is loose. Delete the pieces inside the body and the ones with no bone in them (A, then X &gt; Vertices). Keep a piece that does have a bone in it, such as a head that is not joined to the neck: hover over it and press H first. Press Alt+H to show the body again. Thin single-layer parts such as hair or a skirt can come out with holes or go missing. Those parts then take their weights from the nearest piece of the proxy.</li>`

Zelfde stap in de HowTo-gegevens (`#voxel`, veld `text`):
> `Apply the scale, duplicate and join the character, voxel remesh the copy, delete closed pieces left inside it, parent the copy with Automatic Weights and transfer the weights to the original.`

**4. Stap 6, zesde punt: er komt eerst een keuzelijst.** Transfer Mesh Data opent een menu (`WM_menu_invoke`); klik je dat weg, dan gebeurt er niets. Kopie en origineel liggen ook op elkaar, dus klikken in beeld pakt snel de verkeerde.
> `<li><strong>Transfer.</strong> In the Outliner, Ctrl-click the original meshes and Ctrl-click the proxy last, so the proxy is the active object. Choose <em>Object &gt; Link/Transfer Data &gt; Transfer Mesh Data</em> and pick <em>Vertex Group(s)</em> from the list. Then, in the panel at the bottom left, set <em>Vertex Mapping</em> to <em>Nearest Face Interpolated</em>, <em>Source Layers Selection</em> to <em>All Layers</em> and <em>Destination Layers Matching</em> to <em>By Name</em>. This fills all selected meshes in one go.</li>`

**5. Bewijs bij Click Bind: importstand en knieën ontbreken.** De live pagina noemt de importstand wel. Met de standaardimport gaven twee van de drie VRoid-figuren een kniewaarschuwing (LEESMIJ 0.2.3). Vervang de eerste twee zinnen van de alinea "On the VRoid sample avatar below":
> `On the VRoid sample avatar below, imported with the glTF importer&rsquo;s Bone Dir set to Temperance, Automatic Weights left most of the vertices without weights in Blender 5.3.0. Click Bind gave all 25,152 a weight, and the arm followed the bone. With the importer&rsquo;s default Bone Dir, two of our three VRoid samples also got a weight everywhere, but Click Bind warned about stretching around the knees.`

**6. Twee pagina's op dezelfde zoekzin.** `/click-bind/` heet nu "Bone Heat Weighting failed to find solution? Click Bind for Blender". De gids is het antwoord op de fout, de productpagina op "add-on". Titel van de gids (61 tekens) en beschrijving (151) blijven. Zet in dezelfde patch op `/click-bind/`:
> `<title>Click Bind: Blender add-on to bind a character to its rig</title>`
> `<meta name="description" content="Automatic Weights left your Blender character standing still? Click Bind binds it to the rig it already has, from one button. $14.99, Blender 4.2 and newer." />`

De foutmelding boven aan `/click-bind/` mag blijven staan. En in de nieuwe vraag daar is "Often, yes" niet bewezen:
> `<p>Try that first. Our guide <a href="/click-bind/gids/bone-heat-weighting-failed/" data-umami-event="naar-gids-bone-heat" data-umami-event-pagina="click-bind">Bone Heat Weighting: failed to find solution</a> has the free fixes step by step, using only Blender.</p>`

## Speelden de fouten van V1 hier ook?
| Punt | Hier |
|---|---|
| Voxel Size 0,1 m te grof | Nee, er staat 0.01 m. Of dat genoeg is voor vingers is een GOK: Click Bind maakt handen juist fijner. |
| Binnenstukken | Ja, moet 3. |
| Per mesh herhalen | Nee. Deze route (Object Mode, kopie actief) vult alle gekozen meshes tegelijk, en All Layers / By Name staat hier goed om (`object_data_transfer.cc`). |
| Alternatieven | Ontbreken, zie kan 1. Op onze eigen pagina geen blokkade: "Do I need a paid add-on? No" is al eerlijk. |

## Klopt wel
- Overige menu's en knoppen, uitleg van zichtlijn, normalen, stoppen bij het eerste bot en schaal (4.5 en main gelijk). Beide meldingen staan open en zeggen wat de pagina zegt.
- Prijs $14.99, terugbetaling, 4.2 en nieuwer, 25.152 punten, schoen en "no better on clean models": gelijk aan live of Gumroad.
- HTML sluit, ankers en eigen links goed, FAQ-gegevens gelijk aan de zichtbare tekst, sitemap geldig, patch past op live, utm goed, `check.py` OK.
- Tekening, alleen op code beoordeeld: lijnen, kruis en pijlen kloppen. Op een telefoon staan de drie plaatjes onder elkaar, op een breed scherm naast elkaar, niets loopt eruit. Rond 430 tot 600 px staan er twee naast elkaar en een eronder.

## Kan
1. Onder de stappenlijst van 6, bij "Expect some painting afterwards": `The free add-on <a href="https://github.com/sentfromspacevr/robust-weight-transfer?utm_source=gids-bone-heat&amp;utm_medium=gids&amp;utm_campaign=bron" rel="noopener">Robust Weight Transfer</a> can do the transfer part instead. We have not compared it with Click Bind.` Aanrader.
2. Stap 3, punt 1 aanvullen: `Do step 1 first, or a mesh with split seams falls apart into many small pieces.`
3. Op `/click-bind/` de gratis-vraag onder "What if it doesn't work?" zetten; nu staat hij als tweede en stuurt hij kopers vroeg weg.

## Eerst in Blender draaien (hoofdchat, 4.5 en 5.3)
1. **Blokkeert plaatsen: stap 6 helemaal**, met moet 2, 3 en 4 erin, op VRoid AvatarSample_D. `v1b-gratisstappen-test.py` dekt dit maar half: zijn figuur heeft geen vingers, en hij draagt over via Weight Paint in plaats van Object Mode met meer meshes tegelijk. Kijk of heat lukt, of er 0 lege punten zijn en of vingers los buigen bij 0,01 m. Zo niet: 0,005 m proberen en de maat aanpassen. Lukt het dan nog niet, dan stap 6 eruit.
2. **Stap 5 met terugschalen** (10 en dan 0.1): V1b schaalt terug in de meshgegevens, niet zoals de pagina het zegt.
3. **Stap 1, 2 en 3**: V1b draait ze. Niet getest daar: With Empty Groups met Assign op een bot, en moet 1.
4. Daarna de alinea "Where this comes from" bijwerken met wat echt gedraaid is. Tot dan blijft de eerlijke zin staan.
