# Click Bind Pro | Waar steekt kleding door de huid?

**Advies (GOK).** Laat de gebruiker eerst zien wat er bij bewegen bijkomt. Bied lokaal opnieuw binden alleen aan waar een proef aantoonbaar helpt. Bij een mouw die tegen de romp aandrukt wil ik een waarschuwing en een selecteerbare plek. Een automatische reparatie van alle mouwen zou ik nu niet beloven.

**GEZIEN.** Met de armen omlaag kwamen er 162 kledingpunten binnen de huid bij ten opzichte van de T-pose. Daarvan lagen er 129 op de mouwen (80% afgerond), 26 in de okselzone en 7 bij de zoom of rok. Omhoog kwamen er maar 4 bij. Alleen de okselzone opnieuw binden haalde omlaag 18 van de 26 okselpunten weg. Van alle 162 nieuwe punten bleven er dus 144 over. Dit is een proef op verwante modellen, geen schatting van het percentage klanten met dit probleem.

## Modellen en herkomst

**DERDEN.** VRoid Project, vroege VRoid Studio-voorbeelden uit [OpenGameArt](https://opengameart.org/content/vroid-studio-cc0-models). De inzender vermeldt expliciet [CC0](https://creativecommons.org/publicdomain/zero/1.0/) voor deze bestanden. De ingebouwde VRM-licentie zegt ‘Other’ met een permissieve VRoid-link. De CC0-vermelding komt van de downloadpagina. Gebruik alleen deze archieven, zie ook het [onderscheid tussen versies bij VRoid](https://vroid.pixiv.help/hc/en-us/articles/4402614652569-Do-VRoid-Studio-s-sample-models-come-with-conditions-of-use). Geen gegenereerde AI-modellen.

|Model en bron (DERDEN)|Gemeten kleding (GEZIEN)|Punten kleding / alle gebonden punten (GEZIEN)|Blender-render (GEZIEN)|
|---|---|---:|---|
|[AvatarSample_D](https://opengameart.org/sites/default/files/avatarsample_d_0.zip)|Top met korte mouwen|1424 / 25152|[D voor en na](beelden/pro-d.jpg)|
|[AvatarSample_E](https://opengameart.org/sites/default/files/avatarsample_e.zip)|Jurk met lange mouwen|1249 / 18743|[E voor en na](beelden/pro-e.jpg)|
|[AvatarSample_F](https://opengameart.org/sites/default/files/avatarsample_f.zip)|Jurk met lange mouwen|1249 / 19086|[F voor en na](beelden/pro-f.jpg)|

**GEZIEN.** E en F delen kledingopbouw en materiaalaanduiding. Alle modellen komen uit dezelfde familie. In de beelden staan links de gratis binding en rechts de onderzoeksproef met dezelfde camera en pose. Cycles heeft per model beide helften, tekst en meetbollen in één scène gerenderd. Geen nabewerking. Voor de leesbaarheid alleen huid en geteste kleding in uitsnede, met effen materialen. De bollen staan vóór het model op de geprojecteerde meetposities, ook voor verborgen punten. Roze is nieuw in de okselzone, rood nieuw elders en geel al aanwezig in rust. Bollen kunnen samenvallen.

## Waar zitten de punten?

**GEZIEN, alle tabelcijfers.** L en R zijn de kanten van het personage. De gebieden tellen op tot Gratis. Nieuw vergelijkt dezelfde puntnummers met zijwaarts. Na is het volledige totaal na één lokale gewichtsproef per model.

|Model|Armen|Mouw L|Mouw R|Okselzone|Romp en kraag|Zoom of rok|Gratis|Nieuw|Na|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|D|Omlaag|31|31|12|13|20|107|50|103|
|D|Zijwaarts|12|12|0|13|20|57|0|57|
|D|Omhoog|12|12|0|13|20|57|0|57|
|E|Omlaag|19|22|8|0|5|54|54|46|
|E|Zijwaarts|0|0|0|0|0|0|0|0|
|E|Omhoog|0|0|2|0|0|2|2|2|
|F|Omlaag|25|25|6|0|2|58|58|52|
|F|Zijwaarts|0|0|0|0|0|0|0|0|
|F|Omhoog|0|0|2|0|0|2|2|2|

**GEZIEN.** [Meetpunten per pose](pro-meetpunten.csv) bevat elk Body-punt dat vóór of na binnen lag. Een 1 betekent ja en 0 nee. Importnaden tellen mee. Bij afronden op 5 decimalen in meters zijn de 107, 54 en 58 treffers omlaag respectievelijk 50, 34 en 37 verschillende posities. Het aantal punten is dus geen aantal zichtbare gaten of maat voor de oppervlakte. Dunne doorsnijdingen tussen punten kunnen ontbreken.

## Meetwijze en lokale proef

**GEZIEN.** Blender 4.3.2 headless op Linux. [Gratis ZIP](../../../producten/bind-to-rig/dist/click_bind-0.1.0.zip) uit 2dea6fa, SHA256 `b82d2c21f195615f0da84c4b5a2cb46faa8f3288e3ea460e7579600c3b24ea66`. Uitgepakt en geregistreerd zonder wijzigingen. VRM als GLB via glTF met TEMPERANCE. Op proefkopieën animatie losgemaakt, ruststand hersteld, groepen en modifiers verwijderd. Face, Body en Hair001 samen met de rig geselecteerd. Standaard `bpy.ops.object.click_bind()` eindigde overal met FINISHED en 0 punten zonder gewicht. Beide UpperArm-botten vanuit rust gespiegeld om wereldas Y gedraaid. Links respectievelijk −75°, 0° en +75°, rechts tegengesteld. Geen verdere posecorrecties.

**GEZIEN.** Per pose de vervormde driehoeken van Body-materiaal 0 (huid) vergeleken met alle punten van materiaal 1 (Tops of Onepice). Binnen betekent minstens 1 mm afstand tot de dichtstbijzijnde huiddriehoek aan de binnenkant volgens de normaal, plus in minstens 4 van 5 richtingen een eerste treffer van binnen naar buiten. Open huid, omgekeerde vlakken en zelfcontact kunnen die benadering verstoren. Schoenen, accessoires en losse broek of rok van D vallen buiten de meting.

**GEZIEN.** Voor de gebiedsnamen de originele modellen apart ingelezen. Het zwaarste oorspronkelijke bot met Arm of Sleeve bepaalt mouw, Hips of Skirt bepaalt zoom of rok. Van de rest is de okselzone in rust 78 tot en met 150 mm uit het midden (ondergrens exclusief), hoger dan 135 mm onder de schouder. Overige punten zijn romp en kraag. Deze labels gebruiken informatie die bij een ongebonden klantmodel kan ontbreken.

**GEZIEN.** Alleen nieuwe okselpunten uit de unie van alle poses opnieuw gewogen (D 12, E 10, F 8). Per punt in rust de dichtstbijzijnde huiddriehoek gezocht en de gratis botgewichten van de hoekpunten geïnterpoleerd met barycentrische coördinaten. Geen oorspronkelijke gewichten teruggezet, huid verborgen of geometrie verplaatst als reparatie. Dezelfde gewijzigde binding weer in alle poses gemeten. Geen nieuwe treffers en geen gewijzigde kledinggewichten buiten de zone. Omlaag ging D van 12 naar 8 okselpunten, E van 8 naar 0 en F van 6 naar 0. De 4 nieuwe treffers omhoog bleven.

**GEZIEN.** In een aparte proef ook alle nieuwe mouw- en zoompunten opnieuw gewogen. De totalen bleven gelijk aan de lokale proef. Bij alle 129 nieuwe mouwpunten omlaag lag de dichtstbijzijnde plek op de huid, teruggerekend naar de ruststand, meer dan 60 mm van het kledingpunt. Bij geen van de 26 okselpunten was dat zo.

**GOK.** Dat past bij contact met een ander lichaamsdeel. Controleer eerst of de mouw tegen de romp komt voordat je de mouw aan die romp vastzet. Toon samenhangende plekken, laat de gebruiker er één kiezen en vergelijk de puntnummers in alle poses. Verwerp een voorstel zodra ergens een nieuwe treffer verschijnt of buiten de selectie gewichten veranderen. Test vervolgens op andere rigs en losse kleding zonder oorspronkelijke groepen. Deze proef onderbouwt nog geen koopbereidheid.

## Wat de aanbieders zelf claimen

|Bron (DERDEN, niet zelf getest)|Aanpak|Betekenis voor de proef (GOK)|
|---|---|---|
|[SkinKit](https://superhivemarket.com/products/skinkit)|Losse kleding neemt gewichten van de huid eronder over. Losse uiteinden zoals wijde mouwen krijgen een geleidelijke overgang. Test Pose buigt gewrichten en Rest Pose zet ze terug.|Test apart of de gebruiker ook bij kleding en huid in hetzelfde object een fout kan aanwijzen.|
|[WeightForge Pro](https://superhivemarket.com/products/weight-forge-pro-voxel-skinning-clothing-weight-transfer)|Overzetten via nabijheid, normaalrichting, topologie of een combinatie. Preserve Details beschermt bestaande gewichten. Een live kleurkaart toont vervorming.|Rek en huidcontact zijn verschillende signalen. Toon welk kledingpunt bij welke pose binnenkomt.|
|[RadFit](https://superhivemarket.com/products/radfit--fit-any-outfit-to-any-body)|Duwt stof van de huid af, controleert ook tussen punten, telt doorsnijdingen in maximaal 8 poses en bewaart een correctie alleen als geen pose verslechtert. Kan bedekte huid maskeren.|Grootste overlap. Alleen poses tellen en opnieuw controleren is geen overtuigend onderscheid. Laat bij elke lokale wijziging zien welke punten veranderd zijn en welke ongemoeid bleven.|

**GOK.** Eerst een kleine proef met selecteren, vergelijken en terugdraaien. Als de mouw tegen het lijf blijft drukken, laat de gebruiker dat zien en behoud de bestaande binding. Onderzoek daar apart pasvorm en posecorrecties.
