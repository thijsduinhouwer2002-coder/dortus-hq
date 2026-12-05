# Keuring bundel printfoto's (5 mails, #882), za 5 dec 2026, Daan
Wat ik keurde: `commercie/outreach/bundel-printfoto-2026-12-05.md` (commit 5906c5d), issue #898.
**Akkoord: nee**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Alle vijf mails sturen de gratis kit uit `gratis-kit/`. Die kit is in #891 afgekeurd (vr 4 dec 23:58: gesmolten pony, blokarmen, T-houding, bron fout) en sindsdien niet veranderd: laatste commit op `gratis-kit/` is 8c6fe87 van 23:25, vóór die keuring (GEZIEN git log). Er is geen blinde-testuitslag voor de kit (GEZIEN `organisatie/blindtest/uitslag/`). | feit | hoog |
| 2 | "AvatarSample_D, the free CC0 sample avatar from VRoid Studio" (EN, 5 keer) en 「VRoid Studio のサンプルアバター」 (JP): onjuist. Volgens de enige bron (opengameart, GEZIEN in #891) komt deze D uit een alpha (0.14.0) en heeft hij niets te maken met de D in de huidige Studio. Precies moet-punt 1 van #891. | feit | hoog |
| 3 | Mail 2 zet de Pro-zin "press one button and a rigged character becomes a printable, poseable figure" direct voor "This one is 300 mm...". Dat leest als: deze kit kwam uit één klik. Niet waar: het script vereenvoudigt eerst haar en doet een voxel-remesh (moet-punt 2 van #891). Mail 1, 3, 4 en 5 zeggen "you can do the same with any rigged character / your own VRoid avatar": zelfde probleem, groter beloofd dan getest. | feit | hoog |
| 4 | Pro 1.2.15 met heupen is klaar om te plaatsen (24b7328) en de Short is al opgenomen met 8 gewrichten mét heupen (0a5afe5). "8 parts" en "The hips are not a joint in this set" beschrijven dan een verouderde, zwakkere kit. | feit | hoog |
| 5 | Wel goed: maten (300 mm, 8 delen, 0 tot 135°, kogel schouders en nek, 0,2 mm) kloppen met plakkaart en log; de twee zinnen van dortus.com/avatar/ en de Pro-zin staan live (curl za 5 dec, GEZIEN); geen bewering dat wij printten of dat het klikt, geen AI; adressen niet in de repo, alleen "adres op <url>" met de zin; elke link eigen `utm_source` en `utm_medium=avatar`; code via `/[CODE]` zoals het sjabloon. | feit | hoog |
| 6 | Mail 3: "prints a VRoid model in a fixed pose" is een aanname uit een zoekfragment, niet bekeken. | vermoeden | midden |
| 7 | Japans: natuurlijk en beleefd. Alleen de slotzin 「先に Fit test strip を印刷してください。プリンターごとに違います。」 is kort en bevelend. Beter: 「プリンターによって仕上がりが変わるため、先に Fit test strip を印刷することをおすすめします。」 | feit | midden |

## Deel B: regels
| # | Bevinding | Regel |
|---|---|---|
| 1 | Gratis code, vanaf thijs@dortus.com, 5 stuks, versturen door hoofdchat: binnen harde regel 4. | 4 |
| 2 | Geen persoonsgegevens, cijfers met DERDEN/GOK/GEZIEN. In orde. | 2, 5 |
| 3 | Wat een klant (hier: maker met tot 1,3M volgers, DERDEN) als eerste ziet, is de kit. Zonder GESLAAGD in de blinde test kan die niet naar buiten. | blinde test |

## Deel C: wat ziet de ontvanger
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kit is het product hier. Een maker die hem print, krijgt een gesmolten pony en blokarmen zonder heupen, en we vragen om foto's met naam. Dat zijn de foto's die we juist niet openbaar willen. Eén slechte kans bij Moonlight Jewel of Yowawerts krijg je niet terug. | eerst een goede kit (1.2.15, heupen, haar heel, gebogen pose) | groot |
| 2 | Tekst zelf is goed: kort, persoonlijk per video, eerlijk ("also what doesn't fit", "No obligation"). Beter dan de bundels van 29 nov die 0 van 15 codes opleverden. | zo houden | |
| 3 | De mail ziet geen beeld. Eén link naar een foto van de geposeerde figuur (#876) maakt het in twee seconden duidelijk. | link naar het galerijbeeld | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 5 | tekst 8, maar het aanbod is een afgekeurde kit; naast JointLab en Cleave uit de lat (geposeerde figuren) valt dit weg |
| Zou ik als maker printen op basis hiervan? | 6 | aanbod helder, maar zonder beeld en met heupen vast |
| Zou Thijs er trots op zijn? | 4 | onjuiste bron onder zijn naam aan grote makers |

## Moet (blokkeert)
1. Niet versturen zolang de kit niet door de nakeuring van #891 is (alle vier moet-punten daar, ook de blinde test). Liefst opnieuw gemaakt met 1.2.15 (heupen).
2. Bron eerlijk in alle vijf: "AvatarSample_D from an early VRoid Studio alpha (0.14), released under CC0" (JP: 「初期のVRoid Studio（α版 0.14）のサンプルアバター AvatarSample_D（CC0）」), niet "the sample avatar from VRoid Studio".
3. Geen "press one button" bij de kit en geen "the same with any rigged character / your own VRoid avatar" zolang de kit voorbewerking nodig had. Wel kan: "Pro made the joints; we simplified the hair first."
4. Delen, heupen en maten aanpassen aan de nieuwe kit.

## Kan
1. JP-slotzin zoals in A7.
2. Mail 3: "fixed pose" weg of eerst nakijken.
3. Link naar een foto van de geposeerde figuur.

Eén nakeuring mag, alleen op deze vier moet-punten.
