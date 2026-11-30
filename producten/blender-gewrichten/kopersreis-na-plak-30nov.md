# Kopersreis Pro na het plakken van 30 nov (Iris, #698), di 1 dec 2026 ±00:45 tot 01:15 NL

Rol: nieuwe koper, van YouTube-Short naar kassa, langs Gumroad Pro en Superhive Pro. iPhone 13 en laptop 1366x768, met curl en Playwright (nooit WebFetch). Tot de knop "Pay" of "Added! View Cart", niets gekocht. Schermfoto's en scripts in `keuring-iris/kopersreis-na-plak/`.

De Short zelf kon ik niet openen: YouTube stuurt deze cloudsessie naar een inlogscherm (GEZIEN, `accounts.google.com/ServiceLogin`). De beschrijving van de Shorts haal ik dus uit de wachtrij (`marketing/wachtrij/2026-12-15-yt-short-pro-rig-export.md` en `2026-12-14-yt-short-pro-mixamo-stil.md`, letterlijk geplakt volgens geplaatst.md 30 nov 21:00). Dat de live tekst gelijk is: GOK.

## De reis, stap voor stap

| Stap | Telefoon | Laptop | Klopt? |
|---|---|---|---|
| 1. Short wnbd8g0cFg8 (vandaag 12:00) en kZ2sTZCJ4fk (wo 12:00): link in de tekst | `duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=youtube-short`, kale link | idem | **nee**, zie drempel 1 |
| 2a. Kale link (uit de Short) | "Choose an option", $19, geen code (GEZIEN `tel-kaal-kassa.jpg`) | idem (GEZIEN curl) | **nee**: koper betaalt $19 of moet zelf CYBER25 overtypen uit de tekst |
| 2b. Link van dortus.com/yt (heldenfilm, zoekvideo's) | eerste scherm: saleband, kop, knop "Get Click Joints Pro, $14.25 (was $19)" (GEZIEN `tel-yt-1.jpg`) | idem | ja |
| 3. Gumroad met CYBER25 en Personal voorgekozen | vaste balk onderin "$19 $14.25" en "I want this!" meteen in beeld (GEZIEN `tel-gum-1.jpg`) | "I want this!" bovenaan | ja |
| 4. Gumroad kassa | US$19.00, korting US$-4.75, Total US$14.25 (GEZIEN) | idem (GEZIEN) | ja |
| 5. Superhive | "Add to cart" vast onderin, Personal voorgekozen, $7.80 doorgestreept $12 (GEZIEN `tel-sh-1.jpg`, `lap-sh-1.jpg`) | prijsblok rechts in beeld | prijs ja |
| 6. Superhive winkelwagen | "Added! View Cart" (GEZIEN `tel-sh-kassa.jpg`) | idem | ja |

## Klopt elke tekst met wat er live is?

| Plek | Wat er staat (GEZIEN curl 00:50) | Klopt? |
|---|---|---|
| Gumroad Pro | "1.2.12" 8x, zip `click_joints_pro-1.2.12.zip` | ja |
| Gumroad Pro, installeerstappen | "Coming from the free version: turn the free one off first ... untick Click Joints" | **nee**: drie alinea's lager staat "Also in 1.2.9: enabling Pro turns the free Click Joints off for you". Twee tegenstrijdige zinnen op één pagina |
| Gumroad sale | "25% off with code CYBER25 ... Tuesday December 1 (until 23:59 CET). Personal is $14.25", omslag met badge "-25% CYBER25 until Dec 1" | ja, tot vannacht 23:59; wo 2 dec moet alles weg (terugzet-takken staan klaar, geplaatst.md 30 nov) |
| Superhive Overview | "New in Pro 1.2.12" | ja |
| Superhive, versieblok rechts | "Lite (same code as the free version) ... the free Click Joints 0.1.1 on extensions.blender.org", $1.95 doorgestreept $3 | **nee**: gratis is 0.1.3, en Lite had "Click Joints Free" $0 moeten zijn (#417) |
| Superhive, Versions-tekst | "Update log 1.2.8 (25 Nov 2026): More bones now gives ankles..." | **nee**, oud; 1.2.12 hoort hier |
| Superhive sale | "Cyber Sale: 35% off, Friday November 27 to Wednesday December 2. No code needed. Personal is $7.80" | ja (sale van Superhive zelf loopt tot 2 dec, balk bovenaan zegt hetzelfde) |
| dortus.com/yt | "$14.25 (was $19)", "through December 1" | ja |

## Is de film het eerste wat je ziet?

Nee, op geen van beide winkels (GEZIEN, positie van de film gemeten in schermhoogtes):

| Winkel | Telefoon | Laptop | Wat staat erboven |
|---|---|---|---|
| Gumroad | 2,3 schermen omlaag | 1,4 schermen | Subscribe-blok, sale-omslag, titel, prijsopties |
| Superhive | 1,4 schermen | 1,3 schermen | lange titel, galerij met het hoofdbeeld; de tweede dia in de galerij is de oude video 4-3l3MZZWPc, niet de heldenfilm |

Op Gumroad kan de film niet als cover (geplaatst.md 30 nov 21:00); op Superhive kan een YouTube-video wel in de galerij (die oude video staat er al als dia 2). De heldenfilm als dia 1 in de Superhive-galerij zou de film op beide toestellen in het eerste scherm zetten (GOK, zo werkt dia 2 nu al).

## Drempels

| # | Wat | Issue |
|---|---|---|
| 1 | **Shorts van vandaag en morgen linken kaal naar Gumroad**: $19, "Choose an option", geen code. Wie via de Short komt, mist op de laatste saledag de $14.25 die dortus.com/yt wel geeft, en heeft een extra tik. Ook de utm wijkt af (`youtube-short` tegen `youtube`/`short` op /yt), dus de meting op /yt ziet deze kopers niet | nieuw issue Bram, plus melding hoofdchat (alleen de hoofdchat kan in YouTube Studio) |
| 2 | Gumroad: "turn the free one off first" tegenover "Pro turns the free off for you" | aanvulling #680 |
| 3 | Superhive: Lite "0.1.1" $1.95 in plaats van Free $0 (0.1.3); Versions-tekst nog "Update log 1.2.8" | aanvulling #680 |
| 4 | Heldenfilm nergens in het eerste scherm; op Superhive staat de oude video als dia 2 | aanvulling #680 |

#680 blijft open: Gumroad toont nog "turn the free one off first" en Superhive nog Lite, precies de twee punten van "Klaar als".

## Naast de beste concurrent

ND en Blendkit (lat `organisatie/lat/click-joints-pro.md`) sturen elk kanaal met een eigen utm naar één pagina waar prijs en knop meteen in beeld staan. Onze weg via dortus.com/yt doet dat nu ook (eerste scherm: prijs plus knop, kassa $14.25 in 2 tikken, GEZIEN). De Shorts slaan die weg over en geven de dure, ongemeten route.

## Cijfers (GOK)

Weg Short naar kassa: 4 (kale link, $19, keuze nodig). Weg film of zoekvideo via /yt naar kassa: 8 (prijs en knop in het eerste scherm, korting in de kassa). Teksten in de winkels: 6 (1.2.12 staat, maar twee oude zinnen en Lite 0.1.1 ondermijnen het vertrouwen van een koper die de gratis al heeft).
