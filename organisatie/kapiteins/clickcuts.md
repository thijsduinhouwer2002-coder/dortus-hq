# Kapitein Click Cuts

**bevroren 9 dec, koers Click Joints**

**Meter:** checkout-opens en verkopen van Click Cuts per winkel (Gumroad, itch.io, BOOTH, Superhive zodra live).
**Stand 8 dec (GEZIEN via hoofdchat):** 0 checkout-opens in 30 dagen op Gumroad, 0 verkopen, 0 reviews. Superhive in review sinds 27 nov (herinnering 8 dec 22:44).

**Hypothese:** niemand komt bij de knop omdat (1) we nergens gratis te vinden zijn waar Blender-makers zoeken (extensions.blender.org: gratis concurrenten halen 2.680 tot 8.700 downloads) en (2) de grootste groep met te grote modellen, cosplay (helmen, maskers, pantser), dunne schalen print, en daar zette Click Cuts 0 pennen. Gratis Pin Cut op Extensions geeft een ingang; pennen op dunne wanden geeft een reden om te kopen die geen concurrent heeft.

## Positie tegen concurrenten (curl, 8 dec ±23:45 NL; vorige meting 23 nov in `producten/blender-splitser/concurrentie.md`)
| | Prijs | Verkopen nu (23 nov) | Video | Reviews | Dunne schalen |
|---|---|---|---|---|---|
| CatPin ([GR](https://alexsokol.gumroad.com/l/catpin.json), [SH](https://superhivemarket.com/products/catpin)) | $19,50 (was $30) | GR 2.206 (2.042), SH 600+ (400+) | ja, 6 mp4 | GR 89, 4,8 | niets, "user remains responsible for wall thickness" |
| Cleave ([SH](https://superhivemarket.com/products/cleave)) | $19,55 | 600+ (300+) | ja, ook 20 min uitleg | SH 5, GR 8 | niets |
| Dovetail Key ([SH](https://superhivemarket.com/products/dovetail-key)) | $18 | 900+ (800+) | ja | 13, 4 | niets |
| Split 3D Print ([SH](https://superhivemarket.com/products/split-3dprint)) | $22, plus gratis versie | 500+ (400+) | nee | GR 26, 4,9 | niets |
| SnapSplit, gratis ([ext](https://extensions.blender.org/add-ons/snapsplit/)) | $0 (SH $20) | 2.680 downloads | ja | 0 | "Cap seams": snede in een holle vorm dichtmaken |
| EasySlice Print / Easy-Print, gratis (extensions) | $0 | 8.454 / 8.700 downloads | ja | 21 / 3 | niets |
| **Click Cuts** ([GR](https://duinhouwer8.gumroad.com/l/click-cuts)) | $19 | 0 | geen video tussen de 8 beelden | 0 | tot nu 0 pennen; tak `clickcuts-dunne-wanden` lost dat op |
Alle cijfers GEZIEN met curl op de link, behalve Superhive-tellers van Split 3D Print (beeldental GOK).

**Zij wel, wij niet:** (1) video tussen de beelden; (2) zichtbare verkopen en reviews (CatPin 2.206 en 89); (3) vrije of gebogen snede met automatisch onderdelen vinden.
**Wij wel, zij niet:** (1) gegraveerde deelnummers op de snijvlakken; (2) fit test die de speling per printer onthoudt; (3) per deel groen/oranje/rood met reden en één klik "Split to fit"; en nu (4) pennen in blokjes aan de binnenkant van dunne wanden: geen enkele concurrent heeft lip, rand of bosses.
**Let op:** CatPin en Cleave zakten naar ±$19,50, gelijk aan ons. Prijs is geen voordeel meer; bewijs en video wel.

## Klaar (8 dec)
- Pin Cut (gratis, was Click Cuts Lite) nieuw eerste beeld voor herindiening op Extensions: blinde test GESLAAGD (Gemini 1,5), Daan ja. Plakklaar in `commercie/plaatsrij/2026-12-09-clickcuts.md`.
- Click Cuts 1.1.20 op tak `clickcuts-dunne-wanden` (niet uitgebracht): helm 220 mm met 3 en 2 mm wand van 0 naar 8 pennen (2 per snijvlak), waterdicht, buitenkant gaaf. Keuring: zie plaatsrij.

## Klaar (9 dec, run 2, zonder Blender)
- Versiebotsing: er lag al een niet uitgebrachte 1.1.20 (Rods, #1166, Daan ja #1170). Dunne wanden zijn nu 1.1.21, samengevoegd op Rods: tak `claude/click-cuts-1.1.21` (f63f2ead), e2e in Actions groen (4.2.23 en 5.3.0, met extension validate en Lite e2e).
- 1.1.21 uitbrengklaar in de plaatsrij: zip uit git met LF (36 bestanden, inhoud-hash 525e8afb...), teksten Gumroad, itch en BOOTH (helmen en cosplay: nieuwe tweede alinea, nieuwe vraag over dunne modellen; eerste zin blijft). Japanse paneelteksten voor de blokjes (f370914c, test_logica groen). Keuring: zie plaatsrij.
- Pin Cut: korte stappen voor Thijs in de plaatsrij (alleen hij heeft Blender ID).

## Klaar (9 dec, run 3, vindbaarheid, zonder Blender)
- Meting op 4 winkels en 5 termen (`commercie/plaatsrij/2026-12-09-clickcuts-vindbaar.md`). itch: plek 1 voor "split stl" en "stl splitter", 2 voor "blender split mesh", 3 voor "split model for 3d printing" (BedSplit Lite, gratis, staat 1). Gumroad Discover: nergens, want het account voldoet nog niet aan de eis van $100 saldo plus een risk-controle (DERDEN). Superhive: nog in review (403). Pin Cut: Awaiting Review. "cosplay helmet split": niemand staat daar.
- Gekeurd door Daan: itch-tagline plus tag helmet, en gratis Pin Cut op itch (omslag blinde test GESLAAGD). Superhive-mail ligt klaar, alleen als antwoord.

## Klaar (9 dec, run 4)
- Helmbeeld voorbereid zonder Blender: `ontwerp/cuts-helm/` (Sci-Fi Helmet, CC0, holle schaal 3 mm, Split to fit A1 mini, exploded view, close-up blokje, draai van 24 frames, tekst). Scripts gecompileerd, tekst.py getest, maar nog niet in Blender gedraaid. Wacht op Blender (Click Joints gaat voor).

## Loopt
- Superhive-review (wacht op Superhive).
- Uitbrengen 1.1.21 en Pin Cut herindienen: bij de hoofdchat en Thijs (plaatsrij GEKEURD).

## Grenzen (hoofdchat 8 dec ±00:00)
HP heeft bijna geen vrij geheugen: GEEN Blender in dit team tot de hoofdchat het vrijgeeft, geen headless Chromium, hooguit 2 werkers tegelijk. Eerst onderzoek, teksten en code zonder Blender.

## Volgende 3 stappen
0. Zonder Blender (nu): eerste zin en winkeltekst voor helmen en cosplay klaarzetten voor na 1.1.20; JA-vertalingen van de nieuwe teksten in vertaal.py (K2, alleen code). Blender-tests daarvan en de nieuwe Pin Cut-render met zip 1.1.0 (Daan kan-punt A6/C3) pas na vrijgave.
1. Na uitbrengen 1.1.20: winkelbeeld en korte clip "helm 3 mm, pennen in blokjes" voor Gumroad (eerste video tussen de beelden), plus eerste zin die helmen en cosplay noemt; keuring Daan of Lotte en blinde test.
2. Pin Cut live: plek op extensions.blender.org bij "split" en "3d print" meten, en tellen hoeveel kliks het websiteveld naar dortus.com/click-cuts/ geeft (utm).
3. Kan-punten van de keuring 1.1.20: Japanse vertaling van de nieuwe teksten (BOOTH), grens voor smalle holtes, splitsen.py opsplitsen.
