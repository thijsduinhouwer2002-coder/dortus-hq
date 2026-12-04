# Keuring #873 BOOTH-avatarhoek (JP) en dortus.com/avatar/ als pagina, vr 4 dec 2026, Daan
Wat ik keurde: `winkel/plak-booth-avatar.md` (d21ffaa) en `avatar/index.html` op tak `avatar-pagina` van dortus (b9c42c8), lokaal geserveerd, schermafdruk 1366x800 en 390x844 (externe verzoeken geblokt, dus geen meting vervuild).

## 1. BOOTH-blok: Akkoord ja (8/8/8)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Japans klopt zin voor zin met de Nederlandse betekenis en met de gekeurde Engelse tekst (#866); natuurlijk genoeg voor een BOOTH-koper | feit (gelezen) | hoog |
| 2 | Nieuw (a): `.vrm` naar `.glb` hernoemen. Zelf gedaan: AvatarSample_D.vrm als .glb, import Bone Dir Temperance, 7 gewrichten, 8 dichte delen (GEZIEN, Blender 5.3). Het venster filtert op .glb/.gltf; de optie heet in het venster "Temperance (average)", "Temperance" is duidelijk genoeg | feit | hoog |
| 3 | Nieuw (b): "1.2.14 以降": klopt, met 1.2.14 buigen knie en elleboog goed (mijn keuring #870) | feit | hoog |
| 4 | Licentieregel en "スカートのような薄い服は失われます" eerlijk; op mijn render wordt de rok een korte broek met sliertjes, "失われます" dekt dat | feit (beeld #870) | midden |
| 5 | Tags VRoid, VRChat, VRM, アバター passen bij wat kopers op BOOTH zoeken | vermoeden | midden |

Kan: kop "テストした結果（正直に）" mag korter "テスト結果". Plakken pas na de uitgave van 1.2.14 (#874), zoals de kaart zegt.

## 2. Pagina dortus.com/avatar/: Akkoord nee (7/8/7)
Tekst, knoppen en meetlabels kloppen: drie Gumroad-knoppen met `utm_source=dortus&utm_medium=avatar` en eigen `utm_campaign` (hero, menu, onder), geen fouten in de console, geen horizontale scroll op 390 (GEZIEN). Het probleem is wat je als eerste ziet.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| P1 | De kop staat twee keer onder elkaar: ingebakken in het hoofdbeeld ("Your avatar, as a poseable figure.") en direct daaronder als H1 ("Your avatar, as a poseable figure on your desk"). Leest als een fout | feit (`pagina-breed-boven.jpg`) | hoog |
| P2 | Op 1366x800 is het eerste scherm alleen het beeld: geen prijs en geen grote koopknop (alleen "Get Pro" klein in het menu). De knop "Get Click Joints Pro" en de introprijs staan onder de vouw | feit | hoog |
| P3 | Op 390 breed is de ingebakken tekst in het beeld ±8 px hoog, niet te lezen (`pagina-smal-boven.jpg`) | feit | hoog |
| P4 | Stap 1 noemt het hernoemen van .vrm naar .glb niet; de BOOTH-tekst wel. Een koper loopt bij stap 1 vast in het venster | feit (code Blender, eigen proef) | hoog |

Vergeleken met de Superhive-pagina's uit de lat (NB Figure Joints, Split 3D Print): daar staat titel, prijs en koopknop in het eerste scherm (GOK, uit de opbouw van Superhive; niet opnieuw nagekeken).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 7 | dubbele kop en geen koopknop boven de vouw |
| Zou ik het kopen? | 8 | tekst eerlijk en duidelijk, beeld sterk (blinde test GESLAAGD) |
| Trots? | 7 | P1 ziet er slordig uit |

## Moet (voor de nakeuring)
1. P1 tot P3: één kop. Bijvoorbeeld de H1, de zin en de koopknop met prijs eerst (links), het beeld ernaast of eronder; of het hoofdbeeld zonder ingebakken tekst gebruiken (de twee figuren met hun onderschrift). Op 1366x800 moeten H1, koopknop en prijs in het eerste scherm staan.
2. P4: stap 1 krijgt "(rename .vrm to .glb first: the import window only shows .glb and .gltf)".

## Kan
- Nu 1.2.14 goed buigt: een tweede beeld met de figuur gebogen (knie naar achteren, elleboog naar voren), want "poseable" zie je nu nergens. Beeldmaker, eigen blinde test als het het hoofdbeeld wordt.
