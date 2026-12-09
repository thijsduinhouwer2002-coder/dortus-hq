# Kapitein Split Pro: dossier

Laatst bijgewerkt: 9 dec 2026 00:10 (run 1).

## Meter
Kliks van de gratis knipper (dortus.com/tools/split/) naar Split Pro, en checkout-opens van Split Pro op Gumroad.
- Kliks: Amami-event `koop-gumroad-split-pro` per plek (`pro-vak`, sinds de takken hieronder ook `na-knippen`); Gumroad Analytics > Links per `utm_medium` (`pro-koop`, `na-knippen`).
- Checkout-opens: Gumroad Analytics (Chrome, hoofdchat).
- Trechter ervoor: Amami `split-bestand-geladen`, `split-klaar`, `pro-kaart-getoond`.

## Stand (GEZIEN)
- 0 checkout-opens Split Pro in 30 dagen; dortus.com stuurde 47 views naar Gumroad, 0 verkopen (hoofdchat, 8 dec).
- Knipper 8 dec tot 08:49: 19 weergaven, 1 keer een model geladen (Amami, `organisatie/scorebord.md`).
- Let op: er IS een teller zonder cookies op de knipper (Amami, script in de head, events in app.js). Het scorebord toont alleen niet apart de Split Pro-kliks (het telt per plek alleen `koop-gumroad-pro`).

## Lek (GEZIEN met headless Chromium op live dortus.com, 8 dec 23:20)
1. **Bezoekers laden geen model.** Op 1366 x 800 vult de hero het hele eerste scherm; het toolvak begint op y=740, de knop "Split to fit" op y=1800. 1 van 19 weergaven laadt een model.
2. **Na het knippen geen Split Pro.** Het resultaatvak toont alleen een lege kop "Only in Click Cuts for Blender" (de kaarten eronder werden weggehaald). Het Pro-vak met de koopknop staat in het formulier boven de gratis knop: je ziet het vóór je resultaat hebt, en bent er daarna voorbij.

## Hypothese
Als de tool in het eerste scherm staat en Split Pro pas na het knippen verschijnt met de verbindingen van het eigen model (en een tekening van hun eigen snijvlak met "1-2"), dan stijgen modelladingen per weergave en komen er de eerste kliks op `na-knippen`. Toets: binnen 7 dagen na live minstens 1 klik `na-knippen` en meer dan 1 op 10 weergaven met `split-bestand-geladen` (GOK als drempel).

## Wat loopt
- Plaatsrij `commercie/plaatsrij/2026-12-09-splitpro.md`: 2 takken mergen en daarna de nieuwe Gumroad-beschrijving plakken (hoofdchat).

## Wat klaar is (run 1, 8 dec)
- Tak `splitpro-na-knippen` (dortus, 4d73742 + 6a2c179, gekeurd): Split Pro-kaart na een gratis knipbeurt met de echte verbindingen, tekening van het eigen snijvlak met nummer, koopknop `utm_medium=na-knippen`, lege Click Cuts-kop weg.
- Tak `split-boven-vouw` (dortus, 4296c0c, gekeurd): compacte hero, knop "Split to fit" van y=1800 naar y=751 op 1366 x 800, Pro-vak ingeklapt onder de knop, alle 4 pagina's.
- Gumroad-tekst met de drie extra's en "How it works" in 3 stappen (de live tekst noemt nog "two extras" en stuurt voor nummers naar Click Cuts).
- Keuring: `producten/blender-splitser/webtool/keuring/2026-12-09-splitpro-kapitein.md`.

## Run 2 (9 dec, gekeurd, plaatsrij `commercie/plaatsrij/2026-12-09-splitpro-2.md`)
- Tak `utm-door-gumroad` (8e4554d): inkomende utm_source/medium/campaign gaat sitebreed mee naar elke Gumroad-link, eigen waarden naar utm_content. Voorrang, alle producten.
- Tak `split-knop-390` (bc10547): knop "Split to fit" op 390 x 844 in het eerste scherm.
- Verzoek scorebord (Split Pro-kliks per plek, trechter knipper) in `berichten/meter.md`.

## Run 3 (9 dec, gekeurd, plaatsrij `commercie/plaatsrij/2026-12-09-splitpro-3.md`)
- Tak `splitpro-proberen` (64df682): Split Pro gratis proberen op het eigen model (preview in 3D, downloads pas na kopen), kaart onder de downloadknoppen, tekening horizontaal.
- Tak `split-knop-360` (70a0a10): knop ook op 360 x 740 in het eerste scherm.
- Kan-punten keuring: geheugen van de preview vrijgeven, magneetgaten beter zichtbaar in de preview, preview sluiten bij een nieuw bestand.

## Run 4 (9 dec, gekeurd, plaatsrij `commercie/plaatsrij/2026-12-09-splitpro-4.md`)
- Tak `splitpro-preview-netjes` (4315a63): kan-punten van de preview (nieuw bestand sluit de preview, geheugen vrij, magneetgaten oranje, geen gespiegeld nummer).
- Open kan-punt: knip.js geeft tussenstukken nooit vrij (`.delete()`), bij elke knipbeurt, gratis of Pro (vermoeden, niet gemeten).
- Voorstel volgende stap (verkeer is nu het knelpunt, ±19 weergaven van de knipper per dag): een gratis itch.io-pagina voor de browserknipper, met de koopknop naar Split Pro (utm_source=itch). Daar staan BedSplit Lite en PrintForge bovenaan bij "split stl", en wij hebben er niets voor de webtool. Dat is een nieuwe winkelpagina, dus Daan of Lotte keuren mee, en het omslagbeeld (een echte schermafbeelding van de tool) gaat door de blinde test. Samen met kapitein Vindbaarheid, die itch meet.

## Run 5 (9 dec, gekeurd, plaatsrij `commercie/plaatsrij/2026-12-09-splitpro-itch.md`)
- Gratis itch.io-pagina voor de browserknipper, plakklaar: titel, korte tekst, beschrijving, tags, projectinstellingen, omslag 630x500 (blinde test GESLAAGD, Gemini 1,0, Daan ja), 4 schermafbeeldingen en een voorbeeldzip uit de echte tool.
- Zoekplek op itch (GEZIEN 9 dec): Click Cuts staat 1 op "split stl", "stl splitter" en "split stl online"; er staat geen enkele browserknipper op itch.
- Les: met de headless vlag `--use-gl=swiftshader` raakt de WebGL-context kwijt (een kapot-icoon in de 3D-weergave). Alleen `--enable-unsafe-swiftshader` werkt goed.
- Volgende: een week na plaatsen de plek op itch meten en Amami/Gumroad bekijken voor `itch-split-*`.

## Run 6 (9 dec, verkeer naar de gratis knipper, plaatsrij `commercie/plaatsrij/2026-12-09-splitpro-5.md`)
- itch-pagina STL Splitter live (hoofdchat, 9 dec): https://thijs-dortus.itch.io/stl-splitter. Afwijkingen: korte tekst "with pins" (itch max 120 tekens); geen sidebar-link, dus meten alleen via `itch-split-top` en `itch-split-gumroad` (beide GEZIEN met curl in de live pagina).
- Vier nieuwe printerpagina's voor de gratis knipper (site-tak `split-printerpaginas`): Bambu Lab A1, P1S, Prusa Core One, Creality K1, elk met de eigen printer al ingevuld, gelinkt vanaf /tools/split/ en in de sitemap. Waarom: de drie bestaande printerpagina's dekken alleen A1 mini, Ender 3 en MK4; A1 en P1S zijn de meest verkochte Bambu-printers (GOK) en zoekers typen hun printernaam.
- Test `producten/blender-splitser/webtool/test/printerpaginas.mjs`: juiste printer, zwaard geknipt op het juiste bed, geen fouten, knop boven de vouw op 360x740.
- Keurder: twee moet-punten (K1-pagina noemde een niet-bestaande "K1 V3 SE"; P1S-maat 250 mm hoogte zonder uitleg terwijl Bambu 256 adverteert), beide gerepareerd.
- Kan (later): per printerpagina één eigen alinea (nu ±90 procent dezelfde tekst, GOK), anders indexeert Google er mogelijk een paar niet.

## Volgende 3 stappen
1. Rond 16 dec: zoekplek op itch meten ("split stl", "stl splitter", "split stl online", "split stl free") en Amami/Gumroad op `itch-split-*`; Bing/Google op de nieuwe printerpagina's (site:dortus.com/tools/split/).
2. Per printerpagina een eigen alinea (kan-punt keurder), en daarna pas meer printers (Bambu H2D, Prusa MINI, Ender 3 V3 KE), als de eerste vier bezoekers trekken.
3. Kan-punten code: knip.js tussenstukken vrijgeven (`.delete()`), labeltexturen vrijgeven in setModel.

- Nooit `git commit -a`: alleen `git add` van je eigen bestanden (les 9 dec, herstelcommit ac73a83b nam werk van anderen mee).

bevroren 9 dec, koers Click Joints
