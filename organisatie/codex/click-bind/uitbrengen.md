# Click Bind uitbrengen | donderdag 17 december 2026

**GEZIEN op 16 december 2026.** De [ZIP](../../../producten/bind-to-rig/dist/click_bind-0.1.0.zip) valideert en installeert lokaal. De beelden voor Blender Extensions liggen klaar. Er is niets geüpload. **GOK** voor het invullen is 15 minuten haalbaar met werkende Blender ID, tweestapsverificatie en het definitieve pakket. Moderatie volgt daarna.

**Eerst naar de bouwer.** De ZIP bevat geen volledige GPL-tekst. Zorg dat ontvangers de licentie meekrijgen, bij voorkeur als `COPYING` in de ZIP. Controleer ook de rechthebbende en verwijder de oude `bl_info` bij herbouw. Zie [pakketcontrole](#pakketcontrole) voor het onderscheid tussen licentie, advies en technische vereisten. Geen van deze wijzigingen is hier uitgevoerd. Gebruik na herbouw alleen de opnieuw gevalideerde ZIP.

## Blender Extensions invullen

**GEZIEN.** [Open de uploadpagina](https://extensions.blender.org/submit/) met een [Blender ID](https://id.blender.org/) met [MFA](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/views/submit.py). De publieke pagina’s zijn via een tekstweergave gelezen omdat directe toegang een blokkade gaf. De velden zijn gecontroleerd in de openbare [uploadcode](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/templates/extensions/submit.html) en het [vervolgformulier](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/templates/extensions/draft_finalise.html). Geen ingelogde sessie getest. De live server beslist over naam en ID.

**GOK, eerste 3 minuten.** Open de map [dist](../../../producten/bind-to-rig/dist/) en [winkel](../../../producten/bind-to-rig/winkel/) lokaal. Gebruik bij een bestaand concept dat concept. Anders onderstaande route volgen.

|Veld of knop (GEZIEN)|Invullen of kiezen|
|---|---|
|File|Alleen `click_bind-0.1.0.zip` uit dist. Geen repo-ZIP of extra map eromheen.|
|Terms of Service|Thijs leest de [voorwaarden](https://extensions.blender.org/terms-of-service/) en vinkt persoonlijk akkoord aan als maker of beheerder.|
|Upload Extension|Opent het concept. Controleer de uitgelezen velden in de [manifesttabel](#pakketcontrole). Bij een conflict met een bestaand ID eerst controleren of het een eigen eerdere upload is.|
|Assign Team|Alleen indien getoond. Kies het bestaande Dortus-team als dat de uitgever is, anders `None`.|
|Support|Leeg laten. Geen geverifieerde openbare Click Bind-supportpagina gevonden in het pakket.|
|Website en bovenste versiegrens|Niets toevoegen. Geen eindversie invullen zolang geen incompatibele versie bekend is.|
|Description|Hele Engelse blok hieronder, inclusief Usage. Markdown toegestaan.|
|Initial Version → Release notes|Optioneel. Voorstel in het volgende blok.|

**GOK, volgende 5 minuten.** Kopieer Description uit [winkel-gratis.md](winkel-gratis.md). Het eerste blok is ongewijzigd. De release notes en bijschriften zijn aparte voorstellen.

```markdown
“Bone Heat Weighting: failed to find solution for one or more bones”

Click Bind runs Blender’s Automatic Weights on a temporary mesh built from the selected parts, then transfers the weights back to the original vertices.

Try it on a character with open edges, overlapping shells or separate pieces. You need an armature that already fits the character.

### Usage

Save a separate copy first. Binding replaces existing weights for deform bones. Click Bind stops before binding if a selected object shares mesh data, has a Mirror modifier or has a locked vertex group for a deform bone.

1. In Object Mode, select the character meshes and the armature.
2. In the 3D Viewport, press **N** and choose **Click Bind → Bind to rig**.
3. Check the report for unweighted vertices and unused bones. In Pose Mode, raise an arm and bend a knee to check the result.

If Automatic Weights already works on a clean mesh, keep using it. Click Bind did no better on our clean test models. Clothing can still follow the wrong bone.
```

**Release notes**

```text
Initial release. Bind selected character meshes to an existing armature using a temporary voxel surface. Check the report for unweighted vertices and unused bones.
```

**GOK, volgende 5 minuten.** Kies de bestanden uit de huidige winkelmap. Sla de map `oud/` over.

|Veld (GEZIEN)|Bestand (GEZIEN)|Caption om te kopiëren (voorstel)|
|---|---|---|
|Icon|Leeg. Optioneel PNG van 256 × 256. De vierkante Gumroad-JPG is ongeschikt.| |
|Featured image|[1-hoofdbeeld-1920x1080.jpg](../../../producten/bind-to-rig/winkel/1-hoofdbeeld-1920x1080.jpg)| |
|Previews → File|[3-meetbewijs.jpg](../../../producten/bind-to-rig/winkel/3-meetbewijs.jpg)|`VRoid AvatarSample_D, same rig. Unweighted vertices before and after binding.`|
|Volgende preview|[2-clip-arm-omhoog.mp4](../../../producten/bind-to-rig/winkel/2-clip-arm-omhoog.mp4)|`Raising the same arm with Automatic Weights and Click Bind.`|
|Volgende preview|[4-handen.jpg](../../../producten/bind-to-rig/winkel/4-handen.jpg)|`Finger bend in Pose Mode after binding with Click Bind.`|
|Volgende preview|[5-grenzen.jpg](../../../producten/bind-to-rig/winkel/5-grenzen.jpg)|`The shoe still deforms. Both methods work on the clean example. CesiumMan by Cesium, CC BY 4.0, posed and rendered for this comparison. https://creativecommons.org/licenses/by/4.0/`|

**GEZIEN.** [Formulier](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/templates/extensions/draft_finalise.html) en [validatie](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/forms.py) vragen voor indiening een featured image van minstens 1920 × 1080 in 16:9, JPEG, PNG of WebP, plus minstens 1 aparte preview. Voor [previews](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/templates/extensions/manage/components/add_previews.html) zijn JPEG, PNG, WebP en MP4 toegestaan. Geen aparte harde pixelmaat voor screenshots gevonden. De gekozen beelden zijn allemaal 1920 × 1080, de clip is H.264 van 6,5 seconden. [Bijschriften](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/extensions/models.py) zijn optioneel, maximaal 255 tekens. Als de video niet verwerkt wordt, volstaan de stilstaande beelden. Vermeld bij het laatste beeld de maker en licentie. De modellen zelf horen niet in de ZIP.

**GOK, laatste 2 minuten.** Kies **Save Draft**, controleer op afgesneden tekst, afspeelbare clip en juiste versie. Controleer dat het meetbewijs als aparte preview is opgeslagen. Thijs kiest na akkoord **Submit for Approval**. Bewaar de aanvraaglink en controleer de [wachtrij](https://extensions.blender.org/approval-queue/) op feedback. Behandel de inzending vanaf dat moment als openbaar.

**GEZIEN, reviewduur.** De [publicatieroute](https://extensions.blender.org/about/) geeft geen vaste termijn. Bij [BeamLab](https://extensions.blender.org/approval-queue/beamlab/#activity-25805) begon de reviewaanvraag op 29 november 2026 om 02:41, volgde [feedback](https://extensions.blender.org/approval-queue/beamlab/#activity-25983) op 3 december om 12:36 en [goedkeuring](https://extensions.blender.org/approval-queue/beamlab/#activity-26135) op 5 december om 12:32. Dat is ruim 6 dagen inclusief aanpassing. Dit ene voorbeeld is geen gemiddelde. **GOK** plan morgen de inzending en beloof geen livegang op dezelfde dag.

## Pakketcontrole

**GEZIEN.** [Blender-handleiding](https://docs.blender.org/manual/en/latest/advanced/extensions/getting_started.html#manifest), [bron van die handleiding](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/advanced/extensions/getting_started.rst), [servervalidator](https://projects.blender.org/infrastructure/extensions-website/src/branch/main/files/validators.py) en [ons manifest](../../../producten/bind-to-rig/click_bind/blender_manifest.toml). Alle 9 verplichte velden staan ook in de ZIP. Waarden worden uit het pakket gelezen.

|Manifestveld (GEZIEN)|Waarde in bron en ZIP (GEZIEN)|Controle|
|---|---|---|
|schema_version|`1.0.0`|Goed|
|id|`click_bind`|Geldig patroon. Uniciteit pas zeker bij upload.|
|version|`0.1.0`|Geldige semantische versie|
|name|`Click Bind`|Geen Blender in de titel|
|tagline|`Bind to rig when Bone Heat Weighting fails to find a solution`|61 van maximaal 64 tekens, geen slotteken|
|maintainer|`Dortus`|Naam aanwezig. E-mailadres niet verplicht.|
|type|`add-on`|Goed|
|blender_version_min|`4.2.0`|Toegestane ondergrens. Deze controle testte die versie niet afzonderlijk.|
|license|`["SPDX:GPL-3.0-or-later"]`|Juiste aanduiding voor een add-on|
|tags (optioneel)|`["Rigging", "Animation"]`|Beide op de [toegestane lijst](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/advanced/extensions/tags.rst)|

**GEZIEN, ontbrekende optionele velden.** `website`, `support`, `blender_version_max`, `platforms`, `wheels`, `build`, `copyright` en `[permissions]` ontbreken. Zonder platformfilter is het pakket voor alle platformen zichtbaar. Geen externe modules meegeleverd. De code gebruikt onder meer NumPy uit Blender. Geen eigen netwerk-, bestands-, klembord-, camera- of microfoontoegang gevonden. Geen toestemming verzinnen. Voor toekomstig netwerkgebruik zijn doel, toestemming en respect voor `bpy.app.online_access` nodig.

**GEZIEN, aandacht vóór distributie.** [Voorwaarden over rechten](https://extensions.blender.org/terms-of-service/) vragen credit voor rechthebbenden bij meegeleverde beschermde code of materialen. Het copyrightveld is technisch optioneel. Alleen bij bevestigde rechten en jaartal is `copyright = ["2026 Dortus"]` passend. De ZIP bevat geen volledige licentietekst. [GPL sectie 4](https://spdx.org/licenses/GPL-3.0-or-later.html) schrijft bij doorgifte van bronkopieën voor dat ontvangers de licentie meekrijgen. De manifestcode is alleen een aanduiding. De [conversiehandleiding](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/advanced/extensions/addons.rst) adviseert `bl_info` te verwijderen. Het staat nog in [__init__.py](../../../producten/bind-to-rig/click_bind/__init__.py#L7) met een stelliger “Fixes” dan de tagline. Geen lokale validatiefout.

**GEZIEN, technische proef.** ZIP uit `2dea6fa`, 13.096 bytes. CRC goed. Manifest en alle 6 Python-bestanden zijn byte voor byte gelijk aan de bron, inclusief `__init__.py` aan de root. Geen modellen, bytecode, verborgen downloads of extra archief. Blender 4.3.2 accepteerde `blender -b --command extension validate producten/bind-to-rig/dist/click_bind-0.1.0.zip` vanuit de reporoot. Installatie met inschakelen in een geïsoleerd profiel gaf `Installed "click_bind"`. De [winkelmeting](../../../producten/bind-to-rig/winkel/meting/avatar-meting.json) in Blender 5.3.0 bevestigt de claim over 25.152 punten. Alleen voor de gecontroleerde ZIP geldt deze SHA-256.

```text
b82d2c21f195615f0da84c4b5a2cb46faa8f3288e3ea460e7579600c3b24ea66
```

**GEZIEN, grenzen.** [Blender-regels](https://extensions.blender.org/terms-of-service/) en [licenties](https://projects.blender.org/blender/blender-manual/src/branch/main/manual/advanced/extensions/licenses.rst) vragen leesbare Python, GPL-3.0-or-later en CC0 voor meegeleverde assets. Geen Blender-logo of suggestie van officiële steun. Volledig bruikbaar, gedocumenteerd en onderhouden. Geen op afstand geladen code, verplichte of optionele externe downloads voor functies, andere vereiste extensies of betaalde extra’s in de interface. Geen reclame, donatieknoppen of updatepromotie in Blender. De pagina en beelden tonen alleen meegeleverde functies. Een financieringslink mag in de webbeschrijving, hier weggelaten. Geen winkel- of Pro-link toevoegen.

## Superhive | gratis

**GEZIEN, eerst controleren.** [Gratis producten](https://support.superhivemarket.com/article/281-offering-free-products) vereisen een actief betaald makersabonnement. Een gratis makersaccount volstaat niet. [De uploadhandleiding](https://support.superhivemarket.com/article/41-how-to-upload-products) vereist ook een werkende uitbetaalmethode. Accountstatus onbekend. Geen abonnement afsluiten zonder Thijs.

**GEZIEN, beelden nog niet compleet.** [Afwijzingsgronden](https://support.superhivemarket.com/article/186-why-products-get-rejected) vragen minimaal 5 beelden in 2:1, elk minimaal 1200 px breed. Gebruik de twee maten van het hoofdbeeld niet als verschillende scènes. Er ontbreken 4 aparte galerijbeelden in de juiste verhouding. Maak versies van meetbewijs, handen en grenzen en een echte schermafbeelding van het paneel met rapport. Geen uitgerekte beelden. De bestaande kop bevat “Free Blender add-on”. Laat het gebruik van “Blender” als ontwerpelement en de hoeveelheid tekst controleren vóór inzending. De [richtlijnen](https://support.superhivemarket.com/article/253-general-product-guidelines-for-uploading-products) verbieden Blender-branding als ontwerpelement en raden overlays op het hoofdbeeld af.

|Veld (GEZIEN)|Invoer of voorstel|
|---|---|
|Profiel → Add New Product|Add-on, categorie Rigging indien aangeboden|
|Featured Image|[1-hoofdbeeld-2400x1200.jpg](../../../producten/bind-to-rig/winkel/1-hoofdbeeld-2400x1200.jpg) na bovenstaande controle. Alternatief [1200 × 600](../../../producten/bind-to-rig/winkel/1-hoofdbeeld-1200x600.jpg). Beide JPG onder 5 MB.|
|Product Images|De nog te maken galerij hierboven. Geen lokale MP4 in het URL-veld voor demo’s.|
|Software Version en Files|Blender vanaf `4.2.0` volgens manifest. Bestand `click_bind-0.1.0.zip`. Wacht op de scan.|
|License en Pricing Variation|[GPL](https://support.superhivemarket.com/article/247-understanding-the-gnu-gpl-license), één gratis variant `Click Bind`, prijs `$0.00`.|
|Documentation|Plak de schriftelijke handleiding hieronder op de productpagina zelf. Een externe link alleen volstaat niet.|
|Publish on date|Minstens 2 weken vooruit volgens de handleiding. Bij indienen op 17 december 2026 is 31 december 2026 de vroegste kalenderdatum. Gebruik zo nodig een latere datum.|
|Submit for Review|Pas na oplossing van de punten hierboven en akkoord. De handleiding noemt doorgaans 3 tot 5 dagen review.|

**Product name**

```text
Click Bind | Automatic weights for messy Blender characters
```

**Short description**

```text
“Bone Heat Weighting: failed to find solution” in Blender? Click Bind calculates weights on a temporary voxel mesh and transfers them to your character.
```

**Description**

```markdown
“Bone Heat Weighting: failed to find solution for one or more bones”

Click Bind is a free Blender add-on for characters that won’t bind cleanly to an existing armature. Try it on a VRoid avatar with overlapping clothing or separate meshes.

### Same character, same rig, different bind

We imported VRoid AvatarSample_D in a T-pose with Blender's glTF importer (bone heuristic set to TEMPERANCE) and removed the original weights. In our Blender 5.3.0 test, Automatic Weights left 25,152 vertices unweighted. Click Bind left none. The arms moved with the rig, but the shoe still tore when we bent the leg. A weight on every vertex doesn’t guarantee a good pose.

### How it works

Click Bind builds a temporary voxel surface from your selection. Blender calculates automatic weights on that surface. Click Bind smooths the weights and transfers them back to each original mesh, with up to four deform bones per vertex.

**Smooth** controls how much the weights blend across neighboring vertices. **Fine hands** tries a finer surface around detected hands. **Keep left and right apart** reduces some left-to-right weight spill. An arm can still pull the torso along with it.

### Try it

Save a separate copy first. Existing weights for deform bones will be replaced. Click Bind stops before binding if a selected object shares mesh data, has a Mirror modifier or has a locked vertex group for a deform bone.

In Object Mode, select the meshes and their armature. Choose **Object → Parent → Click Bind: bind to rig** or **Sidebar → Click Bind → Bind to rig**.

Check the report for unused bones and unweighted vertices. Try a shoulder lift and a deep knee bend before animating. If Blender already binds your clean mesh well, use that result. Our tests on clean meshes showed no improvement.

**Image credits:** VRoid AvatarSample_D (CC0, VRoid Project). CesiumMan by Cesium, from the Khronos glTF Sample Models, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
```

**Suggested tags**

```text
Blender, rigging, skinning, automatic weights, bone heat weighting, armature, weight painting, VRoid
```

**Documentation · aanvullend voorstel**

```text
Install and bind
Save a separate copy of your file. In Blender, open Edit → Preferences → Add-ons, open the menu at the top right and choose Install from Disk. Select click_bind-0.1.0.zip and make sure Click Bind is enabled.

Start with an armature that fits your character. In Object Mode select the meshes and the armature. In the 3D Viewport press N, open Click Bind and choose Bind to rig. This replaces deform-bone weights. Shared mesh data, a Mirror modifier or a locked deform-bone group will stop the operation.

Smooth adjusts weight blending. Fine hands tries a finer surface around detected hands. Keep left and right apart limits cross-body weight spill.

Check the report for unweighted vertices and unused bones. Pose an arm, fingers and a knee. A fully weighted mesh can still deform badly. If the result is worse, return to your saved copy. To remove the extension, open Preferences, find Click Bind and use its removal menu.
```

## Gumroad | gratis met vrije bijdrage

**GEZIEN.** [Producteditor](https://gumroad.com/help/article/149-adding-a-product), [vrije prijs](https://gumroad.com/help/article/133-pay-what-you-want-pricing) en [beeldformaten](https://gumroad.com/help/article/60-adding-a-cover-image). Gebruik de [productlijst](https://gumroad.com/products) van het bestaande account.

|Veld (GEZIEN)|Invoer of voorstel|
|---|---|
|New product → Digital product|Product name, Summary en Description hieronder. Kies geen abonnement.|
|Amount|USD `0`. Controleer dat **Allow customers to pay what they want** aan staat, dus `$0+`. Suggested Amount leeg. Geen betaalde versies.|
|URL|Voorstel `click-bind` indien vrij. Anders automatisch toegewezen URL behouden.|
|Content|Upload de definitieve `click_bind-0.1.0.zip` als download. Geen licentiesleutels of extern downloadformulier.|
|Cover → Upload images or videos|[1-hoofdbeeld-1920x1080.jpg](../../../producten/bind-to-rig/winkel/1-hoofdbeeld-1920x1080.jpg), dan [3-meetbewijs.jpg](../../../producten/bind-to-rig/winkel/3-meetbewijs.jpg), [4-handen.jpg](../../../producten/bind-to-rig/winkel/4-handen.jpg), [5-grenzen.jpg](../../../producten/bind-to-rig/winkel/5-grenzen.jpg). De richtmaat is 1280 × 720, dezelfde verhouding. MP4 staat niet op de lijst met coverformaten.|
|Thumbnail|[1-hoofdbeeld-1200x1200.jpg](../../../producten/bind-to-rig/winkel/1-hoofdbeeld-1200x1200.jpg), vierkant, boven het minimum van 600 × 600.|
|Save changes|Controleer in de voorvertoning dat nul toegestaan is, de credits leesbaar zijn en het downloadbestand klopt. Laat publicatie aan de hoofdchat.|

**Product name**

```text
Click Bind | Free Blender add-on for failed automatic weights
```

**Summary**

```text
“Bone Heat Weighting: failed to find solution” in Blender? Try binding the character to its existing rig using a temporary mesh.
```

**Description**

```markdown
“Bone Heat Weighting: failed to find solution for one or more bones”

You raise the arm bone. The arm stays put.

We imported VRoid AvatarSample_D in a T-pose with Blender's glTF importer (bone heuristic set to TEMPERANCE), removed the original weights and tried the same rig twice. Blender’s Automatic Weights left all 25,152 vertices without weights. With Click Bind, every vertex got a weight and the arms followed the rig. The shoe still tore when we bent the leg.

**When to try it**

Use Click Bind if your character has separate pieces, overlapping surfaces or open edges. You’ll need a skeleton already lined up with the character.

**Your first bind**

Save a separate copy of the file. Click Bind replaces existing weights for deform bones. Click Bind stops before binding if a selected object shares mesh data, has a Mirror modifier or has a locked vertex group for a deform bone.

Install the ZIP from disk in Blender. In Object Mode, select your meshes and armature. Press **N** in the 3D Viewport, open **Click Bind** and choose **Bind to rig**.

Read the report, then try the pose that gave you trouble. Check the shoulders, fingers and shoes. You may still need to paint weights by hand.

Already getting good results with Automatic Weights? Stick with it. Our clean test models showed no advantage with Click Bind.

**Download contents**

Free Blender extension ZIP. Bring your own character and rig.

**Image credits:** VRoid AvatarSample_D (CC0, VRoid Project). CesiumMan by Cesium, from the Khronos glTF Sample Models, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
```
