# Droomvideo in de winkelgalerij (Click Joints Pro), 12 dec

STATUS: GEPLAATST 11 dec (galerijen): Gumroad (cover 1 droombeeld, 3 droom-MOV, techniek weg), itch (cover, droom-GIF klein, techniek weg), BOOTH (beeld 1 vierkant-ja, droom-GIF ja, 3 tot 7 weg), Superhive (2x1 vooraan, 4 technische weg; uitgelicht beeld nog oud, Daan niet gevraagd). Open: YouTube-embeds (1080p eerst niet vermeld op YouTube) en itch-trailer. Was: GEKEURD 8/9/8

Masterplan stap 1: de droom in de winkels zelf. Zelfde verhaal en tekst als de Short (uit4 / uit4_ja), nu liggend 16:9, figuur groter en rechts, tekst links, label "Render" (JA "レンダー") linksonder. Eigen render (Blender, Cycles, 1920x1080), eigen muziek, gratis VRoid-voorbeeldavatar (CC0). Geen AI-beelden.

## Bestanden (marketing/wachtrij/)
| Bestand | Maat | Wat |
|---|---|---|
| 2026-12-12-droom-16x9-en-1080p.mp4 | 1920x1080, 10,7 s, 4,6 MB, met geluid | hoofdversie Engels |
| 2026-12-12-droom-16x9-en-720p.mov | 1280x720, 10,7 s, 2,8 MB | voor Gumroad-cover (MOV, onder de 3,8 MB van de Chrome-upload) |
| 2026-12-12-droom-16x9-en.gif | 720x405, 6,1 s lus, 4,5 MB | van "9 joints" tot "Strike a pose" |
| 2026-12-12-droom-16x9-en-klein.gif | 600x338, 6,1 s, 2,2 MB | als de grote te zwaar is |
| 2026-12-12-droom-16x9-ja-1080p.mp4 | 1920x1080, 10,7 s, 4,8 MB | Japans (BOOTH, eventueel YouTube-embed) |
| 2026-12-12-droom-16x9-ja.gif / -ja-klein.gif | 720x405 4,4 MB / 600x338 2,2 MB | Japans, voor BOOTH |
| 2026-12-12-eerste-16x9-en-1920x1080.jpg / -ja- | 1920x1080 | stilstaand eerste beeld (eindkaart) |
| 2026-12-12-eerste-2x1-en-2400x1200.jpg / -ja- | 2400x1200 | Superhive (2:1) |
| 2026-12-12-eerste-itch-cover-en-630x500.jpg / -ja- | 630x500 | itch-cover (315:250) |

Werkbestanden en bouwscript: dortus-uitgaven/werk-droomvideo/maak_l.sh (staat bij Thijs).

## Wat elke winkel neemt (opgezocht 11 dec)
- **Gumroad**: cover mag PNG, JPEG, MOV of GIF, of een YouTube/Vimeo-link; tot 15 covers; beeld liefst minstens 1280x720; beeldcovers kleiner dan 50 MB; GIF wordt niet verkleind. Gumroad schrijft: "We recommend using an image as your first cover and putting your videos in the product description instead" (bij video als eerste cover verdwijnen de bolletjes van de carrousel). DERDEN: https://gumroad.com/help/article/60-adding-a-cover-image (curl). GEZIEN: Chrome-upload haalt hooguit ±3,8 MB (geplaatst.md, 30 nov).
- **itch.io**: cover 315:250, best 630x500; screenshots elke maat, 3 tot 5 aanbevolen; video alleen als YouTube/Vimeo-link (trailer bovenaan de screenshots). DERDEN: https://itch.io/docs/creators/getting-started en https://itch.io/docs/creators/design (curl). Of een GIF als screenshot mag en tot welke maat staat er niet; GOK: GIF werkt, daarom ook de kleine van 2,2 MB (de upload van 10 dec lukte niet).
- **Superhive**: galerij neemt alleen beelden, 2:1, 1200 px of breder; GIF niet als uitgelicht beeld; video alleen als YouTube-embed in de Overview. GEZIEN in geplaatst.md (3 dec, 8 dec, 10 dec, 30 nov). Geen openbare hulppagina gevonden.
- **BOOTH**: hulppagina (booth.pixiv.help, curl op de zoek-API) noemt geen maat of formaat voor productbeelden; video alleen als YouTube-embed (Embedded Widget). GEZIEN: Japanse GIF 960x540 staat sinds 10 dec als tweede beeld van 9296907.

## Plek per winkel (voorstel, de hoofdchat plaatst)
| Winkel | Bestand | Plek |
|---|---|---|
| Gumroad Pro | eerste-16x9-en-1920x1080.jpg | nieuwe eerste cover of na de loop-GIF; Daan beslist over plek 1 (hoofdbeeld) |
| Gumroad Pro | droom-16x9-en-720p.mov | cover 2 mag (na een beeld); Gumroad zelf raadt video liever in de beschrijving aan, daar staat de heldenfilm al |
| itch Pro | droom-16x9-en.gif (of -klein) | eerste screenshot |
| itch Pro | eerste-itch-cover-en-630x500.jpg | alleen als cover als Daan dat wil (hoofdbeeld) |
| Superhive Pro | eerste-2x1-en-2400x1200.jpg | galerijbeeld; mp4 1080p eerst op YouTube (niet vermeld) en dan als embed in de Overview |
| BOOTH Pro 9296907 | droom-16x9-ja.gif | beeld 3 (na de Japanse loop-GIF); eerste-16x9-ja als stilstaand beeld; ja-1080p kan als YouTube-embed |

Hoofdbeeld (plek 1) vervangen gaat langs Daan of Lotte en de blinde test; de galerijplekken niet.

## Nieuwe volgorde per winkel: wat weg moet (aanvulling hoofdchat 11 dec)
Lijn: eerste plek de droomvideo liggend, dan droom en echte renders, techniek (mm, speling, robot met oude telling "4 hinges, 5 ball joints") eruit. De film "gratis tegen Pro" niet in de Pro-galerij. Huidige stand GEZIEN met curl op 11 dec ±18:40 (Gumroad covers uit de paginadata, Superhive en itch uit de HTML, BOOTH uit items/9296907.json); de beelden zelf bekeken.

**Gumroad Pro** (nu 9 covers)
| Nu | Beeld | Wat |
|---|---|---|
| 1 | loop-GIF "Your character as a poseable figure" (Blender, 4 stappen) | blijft, wordt plek 2 |
| 2 | video, Blender-opname "Your avatar as a poseable figure" | blijft, wordt plek 5 |
| 3 | "Click Joints Pro / Rig in. Joints out." met "0.10 to 0.30 mm clearance" | **weg** |
| 4 | robot "Rig in. Parts out." (4 hinges, 5 ball joints) | **weg** |
| 5 | "Every joint and how far it bends, in one view" (graden) | blijft, achteraan (plek 6) |
| 6 | robot "Every joint knows its limit" (0.20 mm) | **weg** |
| 7 | "Find the fit for your printer" (0.10 tot 0.30 mm) | **weg** |
| 8 | "One figure. 10 printable parts." | blijft, wordt plek 4 |
| 9 | "VRoid sample avatar: 9 of 9 joints placed by Pro" | blijft, wordt plek 3 |

Nieuw: plek 1 = droom-16x9-en-720p.mov (Gumroad raadt zelf een beeld als eerste cover aan; wil je dat volgen, dan plek 1 eerste-16x9-en-1920x1080.jpg en de MOV op plek 2). Daarna 6 covers in totaal plus de droom.

**Superhive Pro** (uitgelicht beeld plus 8 galerijbeelden; video kan alleen als YouTube-embed)
- Uitgelicht beeld (loop-poster): blijft tot Daan en de blinde test anders zeggen.
- Galerij nieuw: 1 eerste-2x1-en-2400x1200.jpg, 2 "Your avatar, in a real pose", 3 "One figure. 10 printable parts.", 4 "VRoid sample avatar: 9 of 9 joints", 5 graden in één beeld.
- **Weg:** "Every joint knows its limit" (robot, 0.20 mm), "Rig in. Parts out." (robot), "Find the fit for your printer" (mm), "Free: one joint at a time / Pro: the whole figure" (de film gratis tegen Pro). Daarna 5 galerijbeelden, de checklist vraagt er 4.
- Overview: de droom 16:9 (1080p, eerst niet vermeld op YouTube) als eerste embed, boven GBSOitt9sl4. De lange video 4-3l3MZZWPc ("Ball Joints for 3D Printed Action Figures") is techniek: naar onderen of weg.

**itch Pro** (cover plus 5 screenshots, trailer GBSOitt9sl4)
- Cover (630x500, "Rig in. Joints out." met kniegraden): techniek; vervangen door eerste-itch-cover-en-630x500.jpg, maar de cover is het hoofdbeeld, dus eerst Daan.
- Screenshots nieuw: 1 droom-16x9-en.gif (of -klein), 2 loop-GIF "Your character as a poseable figure", 3 eerste-16x9-en-1920x1080.jpg.
- **Weg:** "Find the fit for your printer", "Every joint knows its limit", "Click Joints Pro / Rig in. Joints out." (0.10 tot 0.30 mm), "Rig in. Parts out." (robot).
- Trailer: de droom 16:9 op YouTube (niet vermeld) in plaats van GBSOitt9sl4, want die staat boven de screenshots.

**BOOTH Pro 9296907** (7 beelden)
| Nu | Beeld | Wat |
|---|---|---|
| 1 | あなたのアバターを可動フィギュアに (VRoid, Japans) | hoofdbeeld; blijft tenzij Daan de droom-GIF op 1 wil |
| 2 | Japanse loop-GIF (4 stappen) | blijft, wordt plek 3 |
| 3 | "Rig in. Joints out." Japans, kniegraden | **weg** |
| 4 | "Click Joints Pro / Rig in. Joints out." Engels, 0.10 tot 0.30 mm | **weg** |
| 5 | robot "Rig in. Parts out." | **weg** |
| 6 | robot "Every joint knows its limit" | **weg** |
| 7 | "Find the fit for your printer" | **weg** |

Nieuw: plek 2 = droom-16x9-ja.gif (plek 1 als Daan ja zegt), plek 4 = eerste-16x9-ja-1920x1080.jpg. De Japanse droom 16:9 kan als YouTube-embed bovenaan de beschrijving, naast de Short 6-5rpiggTlg.

## Keuring
Aparte keurder, 11 dec: 1 droom en verhaal 8, 2 eerlijk en regels 9, 3 klaar om te plaatsen 8. MOET: niets. Akkoord ja.
KAN (niet gedaan): bij 4,5 tot 5,5 s ("Say hi.") vallen de schoenen net onder de rand, zoals in de gekeurde Short; de GIF's missen de eindkaart; in eerste-16x9 en de itch-cover raken de zolen de onderrand; een eerste beeld met de gewrichtsbolletjes kan de eerste indruk sterker maken (idee voor Daan en de blinde test). Gumroad-advies hierboven is na de keuring letterlijk overgenomen.

## Hoofdbeelden (blinde test plus Daan, 11 dec 18:50)
Blinde test (Gemini, 2 rondes, 3 concurrenten; Mistral 402, deed niet mee): alle kandidaten GESLAAGD met plek 1,0 tot 1,5, dus geen onderscheid. Uitslagen: organisatie/blindtest/uitslag/click-joints-pro-gumroad-droom-hoofdbeeld-2026-12-11-1833.md, -itch-droom-cover-2026-12-11-1840.md, -booth-droom-hoofdbeeld-2026-12-11-1827.md. Daan besliste (A droom in pose, B figuur in delen met bolletjes, huidig):

| Winkel | Cijfers A / B / huidig | Akkoord Daan: bestand | Plek |
|---|---|---|---|
| Gumroad Pro | 8 / 4 / 6 | marketing/wachtrij/2026-12-12-eerste-16x9-en-1920x1080.jpg | cover 1; loop-GIF naar plek 2 |
| itch Pro | 8 / 4 / 6 | marketing/wachtrij/2026-12-12-eerste-itch-cover-en-630x500.jpg | cover (vervangt "Rig in. Joints out.") |
| BOOTH Pro 9296907 | 8 / 4 / 7 | marketing/wachtrij/2026-12-12-eerste-vierkant-ja-1200x1200.jpg | beeld 1; huidig beeld 1 naar beeld 2 |

B (bolletjes) nergens live: uitvergroot zijn de dijen half doorzichtig en houden de onderbenen op zonder voeten. Daan vroeg te bevestigen dat de avatar de CC0-sample is: ja, VRoid AvatarSample_D (CC0), zelfde render als de gekeurde Short. KAN: itch-cover figuur raakt rechts de rand, schoenen net afgesneden; de oude itch-cover heeft geen label Render, dus niet elders hergebruiken.
