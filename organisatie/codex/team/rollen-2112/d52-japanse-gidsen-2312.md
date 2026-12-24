# D52: drie Japanse VRoid-gidsen verbeterd, nacht van 23 op 24 dec 2026
Status: CONCEPT, nog niet apart gekeurd, niets live. Patch: `d52-japanse-gidsen-2312.patch`, na D46 en D49 (basis 39bd2ea). Volgorde met D47-1, D47-2 en D45 maakt niet uit (beide volgordes getest).
A = `ja/click-joints/vroid`, B = `ja/avatar/gids/vroid-figure-3d-print`, C = `ja/avatar/gids/vroid-figure-after-pixivfactory`. Ook 3 datums in de sitemap (24 dec). Prijzen ongewijzigd.

## Waar een beginner vastliep, en wat er nu staat
1. **B, stap 3:** na omzetten naar mm is de avatar 1,5 mm hoog, en dat stond er niet. Nu: "dat klopt", dan S, 200, Enter. A en C: S, 0.2, Enter (1,5 m wordt 30 cm).
2. **B, volgorde:** eerst alles samenvoegen en daarna een houding kiezen kan niet, want de kopie volgt de botten niet meer (broncode). Nu eerst de houding.
3. **B, schaal toepassen:** nu met alles geselecteerd; anders klopt de dikte in mm niet (broncode Blender).
4. **B, rok:** kleding zit in de mesh Body (GEZIEN in voorbeeld D, E en F). Nu staat erbij hoe je de rok eerst losmaakt.
5. **B, Voxel:** een maat ontbrak. Nu 0,5 mm om te beginnen; te klein maakt Blender heel traag.
6. **A, gratis versie:** "herhaal dit" miste twee stappen: Exploded view uit en het volgende deel aanklikken. Nu 5 stappen.
7. **Alle drie of A en B:** standaardkubus weghalen, .vrm zichtbaar maken in Windows (GEZIEN bij support.microsoft.com), achteraanzicht, knop voor online toegang.
Eerste stap naar gratis staat nu bovenaan alle drie. B legde alleen Pro uit, nu ook gratis. A is de gids met elke klik; B gaat over standbeeld en dikte; C is kort en verwijst naar A.

## Nederlandse vertaling van de nieuwe zinnen
- **Alle, eerste stap.** A: maak met de gratis versie en het voorbeeldfiguur eerst twee kniegewrichten, 9 stappen. B: begin gratis, zelfde oefening; nog geen personage of nieuw in Blender: ga naar A. C: zelf gewrichten proberen: ga naar de gratis versie.
- **A en B, noot:** menu's staan als Japans (English), knoppen van Click Joints in het Engels; sommige, zoals Export STL, verschijnen in het Japans.
- **A, openen:** hernoem .vrm naar .glb. A en Delete halen weg wat er al staat, anders zit je personage in de kubus. Bestand > Importeren > glTF 2.0, rechts Bone Dir op Temperance, dan de importknop; niets te zien: tandwiel. Dit is de geteste manier; de VRM-add-on is niet met Click Joints getest.
- **A, grootte:** klik rechtsboven op Armature (het skelet), S, 0.2, Enter. Klik het lichaam aan, N, Item, Dimensions Z ongeveer 0,3 m. Te klein in beeld: Frame Selected.
- **A, installeren en dichtmaken:** zip van BOOTH niet uitpakken, Install from Disk; of zoek op joints en sta online toegang toe. Make watertight maakt van lichaam, gezicht en haar een gesloten kopie, het origineel blijft verborgen. Gezicht en haarpunten worden wat grover. Bewaar een kopie voor je begint.
- **A, gratis:** vooraanzicht (rug te zien: Back), Shift + rechtsklik op de knie, Place joint (kan minuten duren), Exploded view uit, volgend deel aanklikken. Too thin: er is niets gesneden, kies een dikkere plek. De nek lukt soms niet als het haar de rug raakt.
- **A, Pro en export:** Pro leest de botten en plaatst de hoofdgewrichten; kan 10 minuten of langer duren. Sla op, Export STL, map click_joints naast je bestand. Te strak of te los: terug naar je kopie, Clearance wijzigen, gewrichten opnieuw.
- **B, stap 2 en 3:** als A, maar in mm: Unit Scale 0.001, Length Millimeters, S 200, daarna alles kiezen en Scale toepassen.
- **B, stap 4:** standbeeld: kies eerst de houding. Haar dikker met Solidify (1 tot 2 mm). Rok eerst losmaken: Tab, A, P, By Material; met Pro mag je dit overslaan, dat geeft dunne kleding zelf wat dikte. Dan gratis Make watertight, of met de hand Join en Remesh. Kijk het na: dunne stof kan verdwijnen.
- **B, 5a:** Pose Mode, bot aanklikken, R; bot niet te zien: In Front. Terug naar Object Mode, samenvoegen, STL exporteren met Selection Only.
- **B, 5b:** met de hand kan het een dag kosten; Click Joints doet het met knoppen. Gratis: Shift + rechtsklik, Place joint, een kogelgewricht. Pro: als voorheen, korter.
- **C:** wij zijn geen printdienst, er komt geen figuur per post; we maken een add-on voor printbestanden. Kop "Eerlijk: wat niet lukt" is nu "Soms lukt iets niet". Nieuw in Blender: er is een gids met elke toets. Dubbele alinea over rechten weg (staat in de vragen).

## Getest en niet getest
Op verse kopie: patches passen, html sluit, geen dubbele id's, interne links en ankers goed (lokaal 200), BOOTH 200, vragen gelijk aan de JSON, sitemap geldig (77 adressen). Menunamen uit de taalbestanden van 4.2.23 en 5.3.0.
NIET: stappen in Blender nagedaan, pagina in een browser bekeken, Japanner laten lezen. blender.org/download gaf curl 403 (oude link). Extensions en Gumroad niet opgevraagd (oude links).
Twijfel: 「控えを残す」 (kopie bewaren) en 「穴をふさぐ」 (gaten dichten) als kopjes; en met de hand modifiers toepassen kan bij het gezicht weigeren door shape keys (GOK).

## Na de keuring (24 dec): moet 1 tot 7 en de vier woorden verwerkt
Ook overgenomen: paneelplek in B, pin bij gratis in C, en twee eerlijke zinnen die sinds 98271e2 live staan (ogen en haar; zoom die scheurt). Zelf toegevoegd, in de geest van moet 2: ook bij latere stappen kies je lichaam, haar of deel in de lijst rechtsboven als het skelet wordt gepakt.
Live is nu 98271e2: gebruik daar `d57-japans.patch` en dan `d57-gidsen.patch` (versie 01:44), waarin alles hierboven al zit. Deze D52-patch hoort bij de oude basis 39bd2ea. Beide getest op een kopie; m61 schoon op deze drie pagina's.
