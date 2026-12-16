# Click Bind | Beeldkeuze en onderbouwing

**CONCEPT.** Onderstaande opnames zijn voorstellen. Geen nieuwe beelden gemaakt. Alleen echte Blender-opnamen van eigen werk of toegestane modellen gebruiken. Geen gegenereerde winkelbeelden.

## Wat de koper als eerste ziet

**GEZIEN.** Via curl de eerste grote galerijbeelden op de Superhive-pagina's gecontroleerd en bekeken. De [eerdere meting](README.md) geeft de verkoopklassen. De eerste drie zijn gevestigde aanbieders in respectievelijk rigging en skinning. SkinKit is toegevoegd als directe vergelijking. De plaats van de fouttekst slaat op de zichtbare productbeschrijving.

|Product en omslag|Openingsbeeld en foutmelding|
|---|---|
|[Auto-Rig Pro](https://superhivemarket.com/products/auto-rig-pro) · [beeld](https://assets.superhivemarket.com/store/product/126738/image/xlarge-8c2f231da5b8fcd134fee5a937fc0824.jpg)|Naam en pictogram op blauw. Opent met riggen, retargeten en exporteren. De exacte foutzin niet gevonden in de beschrijving.|
|[Voxel Heat Diffuse Skinning](https://superhivemarket.com/products/voxel-heat-diffuse-skinning) · [beeld](https://assets.superhivemarket.com/store/product/151551/image/xlarge-2c104d731ffa151cc6f075801c68b9cf.webp)|Personage met opgeheven handen en zichtbare rig. Kop over Auto Fusion Skinning. De volledige Blender-fout staat verderop bij de probleembeschrijving.|
|[Adaptive Auto Skinning](https://superhivemarket.com/products/adaptive-auto-skinning) · [beeld](https://assets.superhivemarket.com/store/product/259688/image/xlarge-f7122df262404da9a4179faea6a5635e.png)|Personage met gekleurde gewichten en gespreide vingers. Snelheid voorop. Noemt Automatic Weights in de tekst. Geen vergelijkbare snelheidsclaim voor Click Bind.|
|[SkinKit](https://superhivemarket.com/products/skinkit) · [beeld](https://assets.superhivemarket.com/store/product/266964/image/xlarge-53821c01b6da5478e44c9a83f07b9aaa.png)|Gewichten naast geposeerd personage. Opent met falende Automatic Weights en noemt daarna de letterlijke fout. Geen absolute belofte overnemen.|

## Vijf opnames voor de winkel

**GOK, volgorde en bijschriften.** Begin bij het zichtbare probleem. Maak de armbeweging vergelijkbaar door camera, moment, rig en pose vast te zetten. Laat de echte beperking in dezelfde galerij zien.

1. **Omslag en eerste clip · VRoid AvatarSample_D, T-stand.** Twee gelijke Blender-vensters met dezelfde rig en opgeheven arm. Links blijft de mesh in rust, rechts gaat de mouw mee. Groot genoeg voor mobiel. Tekst “Automatic Weights” en “Click Bind”. Alleen de vergelijking met de gratis versie, geen oud prototype. Gebruik de foutbalk uitsluitend als Blender die werkelijk toont.
2. **Bediening · eigen rommelige figuur met open jas.** Laat de losse delen en het skelet in Object Mode zien. Selecteer, open de zijbalk en klik op Bind to rig. Eindig op de echte melding. Bijschrift “Select the meshes and the armature.”
3. **Meetbewijs · AvatarSample_D, dezelfde T-stand als de omslag.** Toon de echte telling van beide runs en het aantal ongebruikte botten in het paneel. Gebruik “Unweighted vertices” als maat. Noem dit geen meting van goede vervorming.
4. **Detail · AvatarSample_D, A-stand.** Beide handen in beeld, vingers langzaam buigen. Laat Fine hands en een eventuele terugvalmelding zien. Geen vergelijking met de optie uit zonder aparte proef. Bijschrift “Check both hands in Pose Mode.”
5. **Grenzen · AvatarSample_D en CesiumMan.** Laat in totaalbeeld de schoen bij een gebogen knie en eventuele meebewegende romp zien. Sluit af met dezelfde rustige pose van CesiumMan bij beide methoden. Bijschrift “On clean meshes, try Automatic Weights first.” Bij gebruik van CesiumMan de licentie en vereiste naamsvermelding opnemen. Zonder gecontroleerde beeldrechten alleen AvatarSample_D gebruiken.

## Controle van de Engelse claims

**GEZIEN** in de vastgelegde versie [LEESMIJ](https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/b98d12efd49241addf56b2778bd1fbea288f9133/producten/bind-to-rig/LEESMIJ.md) en [meetbestand](https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/b98d12efd49241addf56b2778bd1fbea288f9133/producten/bind-to-rig/proef/testset/avatar_d-verslag.json). In Blender 5.3.0, versie 0.1, had AvatarSample_D zonder eigen gewichten in T-stand 25.152 punten zonder gewicht bij Automatic Weights en 0 bij Click Bind. Er waren nog 655 punten met ongewenste invloed volgens de gebruikte maat. Maximaal 4 vervormende botten per punt. De Engelse cijfers gaan uitsluitend over deze meting en deze instelling. Op CesiumMan, Fox en RiggedFigure geen aangetoond voordeel. De schoen en romp blijven aandachtspunten.

**GEZIEN.** De [nakeuring van de code](../../../producten/bind-to-rig/keuring/2026-12-16-codex-punten.md#L54-L62) is akkoord. De [controle vooraf](../../../producten/bind-to-rig/click_bind/controle.py#L14-L26) weigert gedeelde meshdata, een Mirror-modifier en een vergrendelde vertexgroep die bij een vervormend bot hoort. De optie heet “Keep left and right apart”. De VRoid-proef gebruikte de [glTF-import met botinstelling TEMPERANCE](../../../producten/bind-to-rig/LEESMIJ.md). Andere importinstellingen kunnen andere aantallen geven. De teksten doen geen uitspraken over specifieke generators of bouwpakketten.
