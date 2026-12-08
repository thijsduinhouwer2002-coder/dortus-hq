# Split Pro plus: wat splitters bieden en wat makers missen (8 dec 2026)

Kort onderzoek voor de volgende Pro-functie in dortus.com/tools/split/. Bronnen opnieuw met curl bekeken op 8 dec waar "8 dec" staat;
de rest komt uit `producten/blender-splitser/concurrentie.md` (onderzoek 23 nov tot 5 dec, daar staan alle links). Reddit gaf vandaag geen JSON terug (geblokkeerd), dus Reddit-citaten komen uit dat eerdere onderzoek.

## De 5 meest gevraagde dingen

| # | Wat | Wie biedt het | Bron |
|---|---|---|---|
| 1 | **Weten welk deel waar hoort: genummerde snijvlakken** | Split3MF "Fit to printer" heeft de optie "Number both cut faces" (Pro tool, "free to try"); PrintForge nummert delen maar graveert niet ("Version 1.0 does not include ... engraved labels"); geen enkele grote Blender-add-on graveert (CatPin, Cleave, Split 3D Print, Dovetail Key: "nee" in de tabel) | GEZIEN 8 dec: [split3mf.com/fit-to-printer](https://split3mf.com/fit-to-printer); [PrintForge](https://superhivemarket.com/products/print-forge) ("numbered identifiers"); concurrentie.md regel 44 en 81 |
| 2 | **Verbinding die maar op één manier past (zwaluwstaart, D-pen, sleutel)** | Bambu Studio en OrcaSlicer "Dovetail mode", PrusaSlicer idem, Dovetail Key ($18, 800+ verkopen), Cleave (D, zwaluwstaart) | GEZIEN 8 dec: [Bambu-wiki cut tool](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool); DERDEN: [Dovetail Key](https://superhivemarket.com/products/dovetail-key) |
| 3 | **Speling goed krijgen zonder zes uur te printen** | PrintForge "Create Fit Test Coupon", Fit & Tolerance Test Generator ($7); obloid-maker op Reddit: "guess clearances, or just cut and glue and hope it holds" | DERDEN: [Reddit r/BambuLab 1v1efkw](https://reddit.com/r/BambuLab/comments/1v1efkw/), concurrentie.md regel 93 |
| 4 | **Delen plat op het bed, verbinders zonder steun** | Cleave, Split Pro (plat leggen, al gebouwd); Bambu-tip "Some connectors stop a cut piece from lying flat" (51 punten) | DERDEN: [Reddit 1xw9yl6](https://reddit.com/r/BambuLab/comments/1xw9yl6/), [Reddit 1vxlw73](https://reddit.com/r/BambuLab/comments/1vxlw73/) |
| 5 | **Meerdere sneden zonder handwerk (bedmaat geven, de rest gaat vanzelf)** | Split3MF, Bed Fit Splitter, onze gratis knipper; CadSplit-maker: drie sneden met verbinders die niet botsen "took me longer than the print"; Prusa-help: "align or place more precisely the connectors" | DERDEN: [Reddit 1xxmw4h](https://reddit.com/r/BambuLab/comments/1xxmw4h/), [Prusa cut tool](https://help.prusa3d.com/article/cut-tool_1779) |

## Wat onze gratis knipper al doet en wat Split Pro nu heeft
- Gratis (GEZIEN, code `tools/split/knip.js`): bedmaat kiezen, sneden vanzelf, pengaten met speling, D-pen bij één pen, zip met STL's, 3MF en README met bouwvolgorde.
- Split Pro tot nu toe: magneetgaten en plat leggen. Gumroad-statistiek 30 dagen: niemand opende de checkout (GEZIEN, hoofdchat).
- De README en de pagina zeggen zelf al: "Want part numbers engraved on the cut faces ...? Click Cuts for Blender". Dat is precies punt 1.

## Keuze: nummers gegraveerd op beide snijvlakken
- **Waarom deze:** punt 1 is het enige dat in geen enkele gratis slicer zit (Bambu, Orca, Prusa hebben wel zwaluwstaart, punt 2, gratis). Een betaler krijgt dus iets wat hij niet al gratis heeft. Split3MF zet het achter Pro, dus anderen vinden het geld waard (GOK dat onze kopers dat ook vinden).
- **Hoe:** elke verbinding krijgt op beide snijvlakken hetzelfde label, bijvoorbeeld `2-3` (deel 2 hoort aan deel 3), zelfde nummers als de bestanden en de bouwvolgorde in de README. Vlak gegraveerd (0,6 mm diep), leesbaar van buiten het deel, niet gespiegeld, uit de buurt van pen- en magneetgaten.
- **Niet gekozen nu:** zwaluwstaart (gratis in de slicer, en in de browser zwaar om goed te krijgen), passingsproef (goede tweede kandidaat, klein te bouwen; volgende run).
