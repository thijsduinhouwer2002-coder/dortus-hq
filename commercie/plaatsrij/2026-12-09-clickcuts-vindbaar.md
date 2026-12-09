# Vindbaarheid Click Cuts: meting en 3 kansen (kapitein Click Cuts, wo 9 dec 2026 ±01:15 NL)

Status: **GEKEURD door Daan** (meting, kans 1 en kans 2; kans 3 na moet-punt M1 aangepast: alleen als antwoord). Keuring: `commercie/plaatsrij/keuring-2026-12-09-clickcuts-vindbaar-daan.md`.

Gemeten met curl, zonder inloggen, wo 9 dec ±00:50 tot 01:10 NL, met `meters/zoekplek.py` (zoekfuncties per winkel). itch.io daarna met de hand nagekeken voor de twee termen waar het script 0 gaf: het script las die pagina niet goed (GEZIEN: de itch-zoekpagina geeft wel 54 resultaten). Alles GEZIEN, tenzij er iets anders staat.

## Meting: onze plek, en de top 3 per term
| Term | Gumroad Discover | Superhive | itch.io | Blender Extensions |
|---|---|---|---|---|
| split stl | niet in top 90. Top: CatPin, Cleave, Split 3D Print | niet live. Top: CatPin, CutLink Studio, Printcipal | **1** (Click Cuts). Daarna: Dark Chess Queen (figuur), PrintForge Split & Pin | Pin Cut nog niet live. Top: nfc-card-keychain-generator, easymold, snapsplit |
| stl splitter | niet in top. 2 resultaten, geen splitter | niet live. Top: north-slice, bed-prep-export-kit, 3dquads-print-ready | **1** (Click Cuts) | geen splitter in de top (AOV-splitters) |
| split model for 3d printing | niet in top 90. Top: CatPin, Cleave, Split 3D Print | niet live. Top: cleave, catpin, split-3dprint | **3**. Top: BedSplit Lite (gratis), BedSplit ($22), Click Cuts | niet live. Top: easy-print, snapsplit, easy-slice-print |
| blender split mesh | niet in top 90. Top: Hair Tool, Graphics Plugin, Cleave | niet live. Top: dovetail-key, meshcutter, split-it | **2**. Top: PrintForge Split & Pin, Click Cuts, BedSplit Lite | geen splitter in de top |
| cosplay helmet split | 1 resultaat (Kabuto Helmet, een model) | alleen helmmodellen | alleen cosplayspellen en -modellen | 0 resultaten |

Zoeklinks: `https://gumroad.com/products/search?query=<term>`, `https://superhivemarket.com/search?search%5Bq%5D=<term>`, `https://itch.io/search?q=<term>`, `https://extensions.blender.org/search/?q=<term>`.

**Wat dit zegt:**
1. **Gumroad Discover: we staan er nergens, zelfs niet op onze eigen naam** ("click cuts": 367 resultaten, CatPin bovenaan, wij niet). De oorzaak is de toelating, niet onze tekst. Gumroad zet een account pas in Discover bij "a balance of at least $100 USD from enough genuine sales", plus een controle door hun risk team, "on average 3 weeks after you pass the $100 threshold", en per product "at least one successful sale", "a category" en "Ratings are enabled" (DERDEN, https://gumroad.com/help/article/79-gumroad-discover, curl 9 dec). **Een betere Gumroad-titel of andere tags brengen dus nu geen Discover-bezoekers.** Verkeer naar Gumroad moet van buiten komen: itch, Superhive, Extensions, de site, YouTube.
2. **Superhive: Click Cuts is nog niet live.** `https://superhivemarket.com/products/click-cuts` geeft HTTP 403. Click Joints Pro geeft 200. In review sinds 27 nov, herinnering verstuurd op 8 dec 22:44 (`commercie/geplaatst.md`).
3. **Extensions: Pin Cut staat op "Awaiting Review"** (https://extensions.blender.org/approval-queue/click-cuts-lite/, curl 9 dec). Ook voor "split model for 3d printing" en "split stl" komen alleen de gratis splitters boven.
4. **itch.io is onze beste plek.** Wij staan 1 voor "split stl" en "stl splitter". Een nieuwe concurrent, BedSplit van Mendbox, gebruikt bijna dezelfde tags als wij (8 gelijk) en heeft een gratis Lite die 1 staat voor "split model for 3d printing". Op itch hebben wij geen gratis instap.
5. **"cosplay helmet split": niemand bedient die zoekterm**, in geen enkele winkel. Daar valt een plek te pakken met de helm-functie uit 1.1.21.

## Kans 1: itch.io Click Cuts, korte beschrijving noemt helmen en het splitsen van STL
**GEPLAATST 9 dec (hoofdchat): alleen de tag (miniatures werd helmet). De nieuwe korte beschrijving weigerde itch: maximaal 120 tekens, de nieuwe was 151. Oude tekst blijft. Wie een kortere versie wil: binnen 120 tekens en opnieuw keuren.** Ook gedaan: regel "Want to try first? Pin Cut is free" op de Click Cuts-pagina (boven Help and license).
Pagina: https://thijs-dortus.itch.io/click-cuts. Veld: **Short description or tagline** (dit is ook de og:description).
- Oud (GEZIEN): `Too big for your 3D printer? Split an STL or mesh in Blender into parts that fit your bed, with pins and part numbers`
- ~~Nieuw (151 tekens, door itch geweigerd: max 120)~~
- **GEPLAATST 9 dec ±01:35 (hoofdchat), curl GEZIEN. Nieuw, versie 2 (113 tekens, was GEKEURD door Daan, `commercie/plaatsrij/keuring-2026-12-09-itch-tagline-daan.md`):** `Too big for your 3D printer? Split an STL or mesh in Blender into parts that fit, with pins, even in thin helmets`
- Tag helmet: GEPLAATST door de hoofdchat (9 dec). Op de pagina staat de kanttekening al: "we tested 2 and 3 mm".
Tags (10, nu: 3d-printing blender blender-addon cosplay mesh miniatures props split stl tool):
- Oud: `miniatures`
- Nieuw: `helmet`
- Waarom: miniaturen passen meestal al op het bed, dus voor een splitter is dat een zwakke tag. Helmen zijn het grootste te grote model in cosplay en hebben sinds 1.1.21 pennen in blokjes. De andere 9 tags blijven, want daarmee staan we 1 en 2. GOK: het effect is klein. Het kost niets en we meten het met `meters/zoekplek.py`.

## Kans 2: gratis Pin Cut ook op itch.io, als instap naar Click Cuts
Apart bestand met alles plakklaar: `commercie/plaatsrij/2026-12-09-pincut-itch.md`, met een eigen keuring. De omslag haalde de blinde test: GESLAAGD, Gemini gemiddeld plek 1,5, tegen BedSplit Lite, BedSplit en PrintForge. Waarom: BedSplit Lite (gratis) staat op itch 1 voor "split model for 3d printing", en vanuit die Lite gaat het verkeer naar hun betaalde BedSplit. Op itch mag een gratis add-on één regel naar de betaalde versie hebben; op Extensions mag dat niet.

## Kans 3: Superhive, vriendelijke vraag aan support (alleen als antwoord)
**Niet als nieuwe stap versturen.** De herinnering ging op 8 dec 22:44, met de afspraak "Volgende stap alleen als zij antwoorden" (`commercie/geplaatst.md`). Daarom gebruik je deze tekst alleen als Superhive antwoordt of iets vraagt, en dan in het gesprek van 3 dec. Wil de hoofdchat toch een tweede bericht sturen, dan is dat een bewust besluit; laat dan de vraag of de review af kan weg en stuur alleen het aanbod van de nieuwe versie. Staat Click Cuts live (`curl -s -o /dev/null -w '%{http_code}' https://superhivemarket.com/products/click-cuts` geeft 200), dan niet versturen.
```
Hi Adam,

Thanks again for your help so far. Click Cuts (submitted on 27 November) still shows as in review on our side. Is there anything you need from us, such as a different description, more screenshots or a test file, to finish the review?

Since the submission we have released version 1.1.21. The current version adds pins for thin walls such as cosplay helmets and a new joint type for rods. If it helps, we can upload that version for the review instead.

Kind regards,
Thijs
Dortus
```
Let op voor de hoofdchat: noem geen datum van een eigen sale of actie, en geen haast. Stuur de zip alleen als zij erom vragen.

## Meting na plaatsen (wo 9 dec ±01:50 NL, curl itch-zoekpagina, GEZIEN)
Gelijk aan de eerste meting: "split stl" 1, "stl splitter" 1, "split model for 3d printing" 3 (BedSplit Lite en BedSplit erboven), "blender split mesh" 2, "cosplay helmet split" niet in beeld. Pin Cut (https://thijs-dortus.itch.io/pin-cut, sinds 9 dec publiek) staat nog niet in de zoekresultaten, ook niet op "pin cut": itch neemt nieuwe pagina's meestal pas na een tijd op (GOK). Morgen opnieuw meten.

## Volgende meting
Na het plaatsen van kans 1 en 2: `python3 meters/zoekplek.py --winkel itch.io`, en kijk dan ook naar "split model for 3d printing" en "cosplay helmet split" (de itch-pagina met de hand nakijken, het script mist die soms).
