# Keuring bundel 8 dec (4 mails), ma 7 dec 2026 ±01:55 NL, Daan
Wat ik keurde: `commercie/outreach/bundel-2026-12-08.md` (commit 88efc32), issue #1002
Akkoord: **ja voor B1, B2, B4; ja voor B3 met één woordwijziging (zie Moet)**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt wat de mails beloven?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Kitpagina: "10 parts, 9 joints", de hele PrusaSlicer-zin (MK4, 7.5 hours, 134 g, "we did not print this figure ourselves"), "fit_test has five ball joints and five hinges" en "we'd love to see a photo" staan er (curl ma 7 dec ±01:55 NL) | GEZIEN | hoog | curl |
| 2 | Pro-pagina: "Press one button and your rigged character becomes a printable, poseable figure", "stops where your rig stops", "Fit test strip", "four VRoid avatars at 300 mm", "one VRoid sample avatar at 300 mm: all 9 joints" staan er | GEZIEN | hoog | curl |
| 3 | B2 "It is on Superhive as well": klopt, Pro staat op Superhive (`commercie/geplaatst.md` 24 nov, `organisatie/bord.md`) | GEZIEN | hoog | repo |
| 4 | Sketchfab-API: The Archer 10.998 weergaven, 462 likes; viking 16.625 / 263; Robot 1 97.231 / 1.025 ("almost 100,000 views" klopt); Chibi 25.575 / 327. Alle vier isAgeRestricted false. Chibi is CC Attribution, viking en Robot 1 Standard (eigen werk te koop) | GEZIEN | hoog | api.sketchfab.com |
| 5 | Adressen: Kasit, Jose Díaz en PolyOne hebben een mailadres in hun Sketchfab-bio, bij resp. "freelance services", "questions regarding 3D models for sale", "inquiries or collaboration". Usaho3go: blog zegt naast opdrachten ook algemeen "ご用の方は下記メールアドレスまでご連絡ください" (wie iets heeft, mail hier), opdrachten gestopt. Een korte vrijblijvende mail mag | GEZIEN | hoog | curl |
| 6 | B3 "Its walk animation": Robot 1 heeft 25 animaties, tekst "All 'moving' animations are meant to be used with root motion". Een loopanimatie heb ik niet bij naam gezien | GOK dat er een walk is | midden | de animatielijst op de modelpagina in een browser |
| 7 | Elke mail zegt eerlijk dat alleen op VRoid-avatars getest is en belooft niet elk gewricht; nergens "we printed", "clicks" of "not print tested" | GEZIEN | hoog | tekst gelezen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen in het bestand, alleen de plek | GEZIEN | hoog | harde regel 2 |
| 2 | Ontdubbeld: de bundel noemt grep met 0 treffers; geen naam in mijn eerdere keuringen | GEZIEN | hoog | harde regel 4 |
| 3 | Geen AI, geen prijs, eigen `utm_source=mail-<naam>` en `utm_medium=avatar` per link | GEZIEN | hoog | meten |
| 4 | 4 mails voor di 8 dec, ruim onder 20 | GEZIEN | hoog | harde regel 4 |
| 5 | Geen fanart: Chara01 (ontwerp van mina) en "man in coat" (Tommy Shelby) bewust niet genoemd | GEZIEN | hoog | licentie |

## Per mail (naast de goedgekeurde bundel 7 dec als lat: persoonlijk, eerlijk, klikreden)
| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B1 Usaho3go | **ja** | 8 | Beste doel: verkoopt eigen VRChat-avatars (XEBY) in eigen winkel. Eenvoudig Engels past bij een Japanse maker. Slicerzin en fotovraag erin. |
| B2 Kasit Studio | **ja** | 8 | Viking en Commando als action figure is een duidelijke klikreden; Superhive-haak klopt en is echt van hem. Eerlijk over bijl en helm. |
| B3 Jose Díaz | **ja na wijziging** | 8 | Robot als speelfiguur sterk, cijfer klopt, eigen opbouw (eerst Pro, dan kit). Alleen "walk" niet gezien. |
| B4 PolyOne | **ja** | 8 | Zakelijke toon past bij een studio; haak "reden om jullie gerigde packs te kiezen" is voor hen, niet voor ons. Eerlijk over korte ledematen. |

Middenstukken verschillen echt per mail (B1 korte opbouw met slicer, B2 eerst wat de add-on doet, B3 eerst Pro dan kit, B4 zakelijk): geen sjabloon.

## Moet (blokkeert)
- B3: vervang bij versturen "Its walk animation made me think" door "Its animations made me think". Verder niets; geen nieuwe keuring nodig.

## Kan (mag later)
- B1: de zin "Your avatars have a clear style" is algemeen; iets over de Archer zelf (kleur, silhouet) zou persoonlijker zijn.
- Bundelkop: het adres van Usaho3go staat ook in de algemene tekst onderaan de blog, niet alleen bij opdrachten.
