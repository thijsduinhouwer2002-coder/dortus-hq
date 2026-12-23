# M56 · Perskit actueel, met Click Bind erbij · wo 23 dec 2026
**Uitslag: patch klaar op site-HEAD 1535905, nog te keuren door een aparte keurder.** Pagina: dortus.com/click-joints/press/ (adres blijft gelijk).

Plaatsen: `git -c core.autocrlf=false apply m56-perskit-2312.patch`. Raakt drie bestanden: de pagina, `click-joints-press-images.zip` (daardoor 2,2 MB) en de datum in `sitemap.xml`. Alle regeleindes LF, net als in HEAD. Past schoon op een verse kopie.

| Onderdeel | Oud | Nieuw |
|---|---|---|
| Gratis versie | 0.1.11, 886 downloads (11 dec) | 0.1.14, 1.309 downloads (GEZIEN 23 dec, Blender Extensions) |
| Pro | 1.2.25 | 1.2.30 (GEZIEN: Gumroad, BOOTH, itch.io) |
| Studio op BOOTH | "¥7,800" | weg: BOOTH verkoopt alleen Personal (¥3,000) en stuurt voor Studio naar Gumroad |
| Gratis paststrip | "free STL download" | weg; de fit tests staan nu alleen bij Pro |
| Teksten om over te nemen | geen | Click Joints: 1 zin, 50 en 150 woorden. Click Bind: 1 zin en 50 woorden. Met kopieerknop, woorden geteld |
| Beelden | 6, oude stijl | 10: driemaal de hond, avatar en robot (liggend, staand, vierkant), 2 VRoid-figuren, 3 uit Blender, 2 van Click Bind. Elk met onderschrift |
| Zip | 6 beelden | dezelfde 10, met `captions.txt` (1,1 MB) |
| Film | gratis versie, 19 s | ook Pro, 30 s, liggend en staand |
| Click Bind | niets | 0.2.3, $14.99 / ¥1,500, testuitslag, winkels, bundel $27 |
| Wat het niet kan | verspreid | eigen blok voor beide producten |
| Artikelen | Digital Production | ook MoguLive, 14 dec |
| Deelplaatje | oude stijl | `og-droom-1200.jpg` |
| "Every change runs automated tests", "not on a printer" | stond er | weg; er staat nu per model wat Pro in Blender plaatste |

## Gecontroleerd (GEZIEN)
- Prijzen en versies met curl op Gumroad (drie producten), BOOTH (twee), itch.io en Blender Extensions. Beperkingen en testcijfers komen uit de live docs, de Click Bind-pagina en Gumroad.
- HTML sluit, alle interne links en ankers bestaan, zip opent. Bekeken op 1280 en 375 px: niets steekt uit.
- Kerstprijs werkt nog via `sale-2212.js`: knop toont $13.30. Feiten en kopieerteksten noemen de gewone prijs, met die uitleg erbij.
- Meting: `press-boven` en `press-feiten` blijven; nieuw zijn Click Bind, bundel en `pers-zip`. De kopieerknoppen zijn wel gezien, niet aangeklikt.

## Voor de keurder en de hoofdchat
- **Superhive niet gekeken** (403). Er staat alleen een link en "with its own update terms", zonder prijs. Digital Production noemde daar $12 en $45 (DERDEN, 10 dec): graag een keer in Chrome nakijken.
- "A free Pro licence to review it" stond al live en is gebleven, alleen voor Pro. Agentregel 8 zegt geen gratis Pro aanbieden: wil je dat ook hier, haal die woorden weg.
- Dat alle beelden renders of schermbeelden zijn en geen foto's van prints, staat boven de beelden en in de zip.
- Click Bind heeft op de site maar een beeld in de nieuwe stijl. Het tweede (`pose-1600.jpg`) is de oude stijl.
- MoguLive noemt nog Studio voor ¥7,800, overgenomen van onze oude perskit. Een korte correctiemail kan, dat beslist de hoofdchat.
- De downloadteller is een momentopname met datum erbij; bij een volgende versie meenemen.
- Oude persbeelden blijven op de server staan, zodat bestaande links werken.
