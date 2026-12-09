# Plaatsrij: gratis STL Splitter (browser) op itch.io, met de weg naar Split Pro

Status: GEPLAATST 9 dec ±02:00 (hoofdchat), https://thijs-dortus.itch.io/stl-splitter, curl 200 GEZIEN. Afwijkingen: korte tekst "with pin holes" werd "with pins" (itch max 120 tekens, 123 was te lang); sidebar-link itch-split-sidebar niet gezet (het formulier heeft geen websiteveld); AI-vraag ja voor tekst en code. Was: GEKEURD (tekst: aparte keurder, nakeuring ja, `producten/blender-splitser/webtool/keuring/2026-12-09-itch-tekst.md`; beelden: blinde test r2 GESLAAGD, Gemini gemiddeld plek 1,0, plus Daan, nakeuring ja na zijn ene tekstpunt, `producten/blender-splitser/webtool/keuring/2026-12-09-itch-beeld-daan.md`)

Kapitein Split Pro, 9 dec 2026. De hoofdchat maakt de pagina aan op het bestaande itch-account (thijs-dortus). Niets is geplaatst.

## Waarom (GEZIEN, curl itch.io/search, 9 dec ±01:00 NL)
| Zoekterm | Top op itch |
|---|---|
| split stl | 1 Click Cuts (wij, Blender), 2 Dark Chess Queen (figuur), 3 PrintForge Split & Pin, 4 BedSplit Lite (gratis), daarna spellen met "split" in de naam |
| stl splitter | 1 Click Cuts (wij), daarna losse STL-modellen en een STL-viewer |
| split stl online | 1 Click Cuts (wij), 2 Dark Chess Queen, 3 PrintForge, 4 BedSplit Lite |

Op itch staat geen enkele splitter die in de browser werkt; alles is een Blender-add-on. Wie zonder Blender een STL wil knippen, vindt daar nu niets. Onze gratis knipper op dortus.com doet dat wel, en Split Pro zit in dezelfde tool.

## Instellingen van het project
- **Kind of project:** Downloadable, met één echt bestand: `producten/blender-splitser/webtool/itch/example-sword-split.zip` (2,1 MB). Dat is de echte uitvoer van de gratis tool op het voorbeeldzwaard, gemaakt op dortus.com op 9 dec: 5 delen, pennen, één 3MF en de README. Geen OS-vinkje. Geen HTML-project, want dan zou het alleen een doorlinkpagina zijn en de tool kopiëren we niet.
- **Classification:** Tools.
- **Pricing:** No payments (gratis). Er gaat geen geld via itch; Split Pro koop je op Gumroad.
- **Links (sidebar):** Website: `https://dortus.com/tools/split/?utm_source=itch-split-sidebar&utm_medium=itch-page&utm_campaign=split-webtool`
- **AI-vraag van itch** (als die er is): ja, eerlijk. De code is met hulp van AI geschreven; beelden en tekst bevatten geen AI-beelden.

## Titel (plakklaar)
`Free STL Splitter: Split an STL Online to Fit Your 3D Printer Bed`

## Korte tekst (Short description, plakklaar)
`Too big for your 3D printer? Split an STL, 3MF or OBJ in your browser into numbered parts with pin holes. Free, no install.`

## Tags (plakklaar, 10)
`3d-printing, stl, split, splitter, 3mf, free, browser, cosplay, miniatures, props`

## Beschrijving (Engels, plakklaar)

> **[Open the free STL splitter on dortus.com](https://dortus.com/tools/split/?utm_source=itch-split-top&utm_medium=itch-page&utm_campaign=split-webtool)** (runs in your browser, nothing to install)
>
> The download below is an example: the example sword (by Dortus, CC BY 4.0) split by the free tool, so you can see what you get.
>
> Your model is too big for your printer bed. Drop the STL, 3MF or OBJ into the page, pick your printer, and click Split to fit. You get:
>
> - parts that fit your bed, cut straight across, turned 90 degrees where that helps them fit
> - pin holes on both sides of every cut that has room for one, with the clearance you choose (0.20 mm to start), and the pins to print
> - a D-pin with one flat side where only one pin fits, so the part cannot spin
> - parts numbered in build order, in the 3D view, the file names and a README
> - a zip with one STL per part and the pins, or one 3MF with every part for your slicer
>
> Your file never leaves your computer: all the cutting happens in the page. No account, no sign up, no watermark.
>
> **What the free tool does not do:** it cuts straight across the longest side, so you cannot choose your own cut lines, and a cut face too thin for a 3 mm pin gets no pins (the page tells you, and you glue that cut).
>
> **Split Pro ($19 once)** adds three things to the same tool:
> - matching numbers engraved on both cut faces of every joint that has room for them (where piece 2 meets piece 3, both faces say 2-3)
> - holes for disc magnets instead of pins, two per cut where they fit
> - every part laid on its biggest flat face
>
> After a free split you can press "Try Split Pro on this model" and see the engraved numbers on your own parts before you buy. **[Get Split Pro on Gumroad](https://duinhouwer8.gumroad.com/l/split-pro?utm_source=itch-split-gumroad&utm_medium=itch-page&utm_campaign=split-webtool)**
>
> Every printer is different: print a pin and two small parts first and check the fit. Too tight? Split again with a larger clearance.
>
> Want your own cut lines in Blender? That is [Click Cuts](https://thijs-dortus.itch.io/click-cuts).

## Beelden (uit de echte live tool, dortus.com 9 dec, geen AI, geen render van een print)
In de repo onder `producten/blender-splitser/webtool/itch/`:
1. **Omslag 630x500:** `itch-cover-630x500.png`. Versie r2, met een inzet rechtsonder: snijvlak van piece_01 met een pen in een gat en een leeg gat, uit de echte gratis uitvoer, onderschrift "Pin holes and pins included". Blinde test r2 GESLAAGD (`organisatie/blindtest/uitslag/split-webtool-itch-cover-2026-12-09-0119.md`). Daan: ja, nadat het onderschrift "Pin holes on every cut" is veranderd (dat beloofde te veel).
2. Schermafbeeldingen, in deze volgorde:
   - `itch-2-parts.png`: voorbeeldzwaard van 1030 mm in 5 genummerde delen voor een Bambu Lab A1
   - `itch-4-pro-preview.png`: preview van Split Pro, snijvlak 1-2 met het gegraveerde nummer en oranje magneetgaten
   - `itch-3-procard.png`: de Split Pro-kaart na een gratis knipbeurt
   - `itch-1-tool.png`: het eerste scherm van de tool (laatste, of weglaten)
3. Bestand om te uploaden: `example-sword-split.zip`

## Meten
- Amami: bezoeken op /tools/split/ met `utm_source` die begint met `itch-split` (`itch-split-top`, `itch-split-sidebar`). Click Cuts op itch gebruikt `itchio`.
- Gumroad Analytics: Split Pro met `utm_source` die begint met `itch-split` (direct: `itch-split-gumroad`). Sinds `utm-door.js` gaat de bron ook mee als de bezoeker eerst de tool gebruikt en pas daarna op de koopknop klikt.
- itch: views en klikken (itch Analytics, hoofdchat).
- Zoekplek op itch voor "split stl", "stl splitter", "split stl online", "split stl free": meet de kapitein een week na plaatsen opnieuw met curl.
