# Nakeuring bundel printfoto's (5 mails, #882), za 5 dec 2026, Daan
Wat ik keurde: `commercie/outreach/bundel-printfoto-2026-12-05.md` (commit 1fb9448), issue #898, alleen de vier moet-punten van de eerste keuring (`keuring-printfoto-2026-12-05-daan.md`).
**Akkoord: ja voor mail 1 (nianhere), 3 (Oehrchen) en 5 (Tengu craft); nee voor mail 2 (I'm Yowawerts) en 4 (Moonlight Jewel).**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## De vier moet-punten
| # | Moet | Stand | Bewijs |
|---|---|---|---|
| 2 | Bron eerlijk | gedaan, alle vijf (EN "a sample avatar from an early VRoid Studio alpha (0.14), released under CC0", JP 初期のVRoid Studio（α版 0.14）) | GEZIEN in het bestand |
| 3 | Geen "press one button" bij de kit, geen "the same with yours" | gedaan. "made the joints from the avatar's rig" (mail 2) en "if you want to try it on your own VRoid avatar" (mail 3) beloven geen uitkomst, alleen een licentie om te proberen. Mag. | GEZIEN |
| 4 | Delen en maten van de nieuwe kit | gedaan. 30 cm, 10 delen, ellebogen en knieën 0-135°, heupen 0-60°, nek en schouders ±20°, 0,2 mm, fittest 0,10-0,30 mm, "very thin loose bits ... left out": alles letterlijk gelijk aan `proeven/932-kit/voorbeeld_README.txt` en `avatarsample_d_30cm_uitslag.json` (10 stl, 20 fit_test, overgeslagen null) | GEZIEN |
| 1 | Kit goed genoeg om naar buiten te gaan | half. Zie hieronder. | GEZIEN exploded.jpg |

## Moet 1: wat de ontvanger straks print (`avatarsample_d_30cm_exploded.jpg`, zelf bekeken en ingezoomd)
- Beter dan de afgekeurde kit van #891: haar is heel (geen gesmolten pony meer), heupen zijn nu scharnieren, bovenarmen zijn de pofmouwen van de avatar en geen blokken.
- Nog fout, en dat print de maker gewoon mee: (a) onder de romp hangen losse rafels van de rok, dunne scherven langs de heupscharnieren; (b) rond beide ogen zit een gerafelde rand, alsof de oogvlakken half zijn weggesneden; (c) rechts in het haar losse plukjes en snippers; (d) dijen zijn hoekige kegels.
- README gekeurd (#950) en het blindtestbeeld GESLAAGD gaan over tekst en beeld, niet over de vorm van deze STL's. Die blinde test was bovendien tegen dienstverleners, met een beeld dat een dienst verkoopt.
- Oordeel: voor een maker die we om een eerlijk oordeel vragen ("also what doesn't fit") is dit een eerlijke proefkit. Voor de twee grote kanalen (315K en 1,3M, DERDEN) is het een kans die we maar één keer hebben; daar wil ik pas heen met een kit zonder rafels.

## Wat de hoofdchat moet doen voor versturen (mail 1, 3, 5)
1. `[KITLINK]`: precies de uitvoer van run D (3769b67, 10 delen, 20 fit_test, README zoals in de repo). Niet de oude zip in `gratis-kit/`.
2. `[FOTOLINK]`: NIET `kit-1280x720.jpg`. Dat beeld verkoopt de dienst ("No Blender? We make your print kit", "Files within 5 days"); in een mail over een gratis kit leest dat als een verkooppraatje en het klopt niet met het aanbod. Gebruik `exploded.jpg` van run D (toont precies wat in de kit zit), of laat "Photo: [FOTOLINK]" weg.
3. Elke link met zijn eigen utm_source staat al goed (pf-nianhere, pf-oehrchen, pf-tengucraft, utm_medium=avatar).

## Moet (blokkeert mail 2 en 4)
1. Nieuwe run van het leverscript waarin de rokrafels onder de romp en de rand rond de ogen weg zijn, met een nieuwe exploded.jpg. Daarna één regel in #898 of een nieuw keurissue van de hoofdchat; ik kijk dan alleen naar de kit, de tekst is goed.

## Cijfers (mail 1, 3, 5)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 8 | tekst persoonlijk per video, eerlijk, maten kloppen; naast JointLab en Cleave uit de lat valt de kit zelf nog terug, maar het aanbod is gratis en vraagt om kritiek |
| Zou ik als maker printen? | 8 | 30 cm, 9 gewrichten, fittest erbij, gratis Pro |
| Zou Thijs er trots op zijn? | 8 | bron eerlijk, niets beloofd wat niet getest is |

Mail 2 en 4: 6 (de kit, niet de tekst).

KLAAR
