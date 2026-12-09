# Keuring printerpagina's gratis knipper (A1, P1S, Core One, K1), 2026-12-09, aparte keurder voor kapitein Split Pro
Wat ik keurde: site-repo tak `split-printerpaginas`, commit 976de1a (tools/split/bambu-lab-a1/, bambu-lab-p1s/, prusa-core-one/, creality-k1/, regel "Printer already filled in" in tools/split/index.html, sitemap.xml)
Akkoord: nee (twee kleine tekstpunten, daarna ja zonder nieuwe volledige keuring)

## Moet (blokkeert akkoord)
1. **K1-pagina: restant "K1 V3 SE" (6 keer).** Overgenomen uit "Ender 3 V3 SE". Een "K1 V3 SE" bestaat niet. Staat in meta description, og:description, de regel boven het formulier ("Set for the Creality K1 / K1 V3 SE"), "How it splits", de FAQ en de FAQ-JSON-LD. Vervang door "Creality K1" (of "K1 / K1C": Creality verkoopt de K1C met dezelfde 220 x 220 x 250 mm, DERDEN: https://store.creality.com/products/k1-3d-printer).
2. **P1S-pagina: "The Bambu Lab P1S prints up to 256 x 256 x 250 mm" klopt niet als zin over de printer.** Bambu verkoopt de P1S als 256 x 256 x 256 mm (DERDEN: https://us.store.bambulab.com/products/p1s, "256 x 256 x 256 mm³"). 250 komt uit het Bambu Studio-profiel (P1S erft printable_height 250 uit fdm_machine_common.json, DERDEN: github.com/bambulab/BambuStudio resources/profiles/BBL/machine, door mij met curl gecontroleerd). 250 aanhouden is goed (veilig, zo stopt de slicer), maar zeg het eerlijk, minstens op één plek in de zichtbare tekst en in het FAQ-antwoord "How big can one part be", bijvoorbeeld: "Bambu lists the P1S as 256 x 256 x 256 mm; Bambu Studio lets you use 250 mm of that height, so the splitter uses 256 x 256 x 250 mm." Zonder uitleg denkt een P1S-bezitter dat wij het fout hebben.

## Kan (mag later)
- Dubbele inhoud: de vier pagina's zijn op printernaam, maten en de slicer-FAQ na gelijk aan elkaar en aan de drie oude printerpagina's (geschat meer dan 90 procent dezelfde tekst, GOK). Geen moet: de canonical staat per pagina goed, het is een werkend gereedschap per printer, en dit patroon bestaat al op drie pagina's. Wel een risico dat Google een paar ervan niet indexeert. Beter: per pagina één eigen alinea die echt over die printer gaat (P1S: de 250/256-uitleg en dat het ook voor P1P en X1C geldt; Core One: hoog bed van 270 mm, dus lange delen staand; K1: dichte kast, ook K1C; A1: open bed, groot genoeg voor een helm in twee delen).
- P1S: de keuzelijst toont "Bambu Lab X1 / P1 series" terwijl de pagina P1S heet. Klopt wel, maar kan even verwarren. Eventueel in de regel boven het formulier: "(in the list: X1 / P1 series)".
- Blok "Only in Click Cuts for Blender" noemt nummers, magneetgaten en plat leggen, terwijl Split Pro die nu in dezelfde tool geeft. Al zo op de bronpagina's, niet door deze tak gekomen; los meenemen.
- sitemap lastmod 2026-12-08, pagina's zijn van 9 dec. Klein.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Test van de kapitein (printerpaginas.mjs) op eigen clone gedraaid: alle vier OK. Juiste printer gekozen in de lijst, zwaard geknipt met het juiste bed (A1 256x256x256, P1S 256x256x250, Core One 250x220x270, K1 220x220x250), canonical goed, geen paginafouten, utm splittool-a1/-p1s/-core-one/-k1, op 360x740 knop onderkant 685 (boven de vouw), geen zijwaarts scrollen. "ALLES OK". | Feit | hoog | log hieronder |
| A2 | Maten tegen de maker: A1 256x256x256 (bambulab.com, "Build Volume: 256mm*256mm*256mm") goed. Core One 250x220x270 (prusa3d.com productpagina) goed. K1 220x220x250 (store.creality.com) goed. P1S zie moet 2. Profielen Orca/Bambu Studio met curl nagekeken: K1 220x220 en 250, Core One HF 250x220 en 270, P1S 256x256 en 250. | Feit | hoog | curl naar de genoemde pagina's |
| A3 | Restanten van de bronpagina: alleen "K1 V3 SE" (moet 1). Titles, descriptions, canonical, og:url, JSON-LD (WebApplication en FAQPage), umami-pagina (tools-split-a1/-p1s/-core-one/-k1), utm-bron en body data-printer kloppen per pagina. Slicer-FAQ goed: Bambu Studio voor A1 en P1S, PrusaSlicer voor Core One, Creality Print/Cura/PrusaSlicer voor K1. Onderdeelmaten (252/246/216 enz.) kloppen met 2 mm marge. | Feit | hoog | grep op de bestanden |
| A4 | Links op tools/split/index.html en sitemap.xml staan erin en wijzen naar bestaande mappen. | Feit | hoog | diff tegen origin/main |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | P1S-maat als printerfeit gebracht terwijl de maker iets anders zegt. | Feit | hoog | regel 5 eerlijk (moet 2) |
| B2 | Geen persoonsgegevens, geen AI in titels, geen beloftes over geteste prints. Pagina's 261 regels. Test niet aangepast om te slagen (de verwachte 250 bij P1S volgt de tool). | Feit | hoog | regels 2 en 5 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Wie zoekt op "split stl p1s" landt direct op een werkende knipper met zijn printer al ingevuld, knop in het eerste scherm, ook op een kleine telefoon. Goed. | | |
| C2 | De pagina's zeggen niets eigens over de printer; voelt als sjabloon. | één eigen alinea per printer (zie kan) | klein |

## Deel C: is het goed genoeg?
Schermafbeeldingen bekeken met Read: pp_bambu-lab-p1s.png en pp_creality-k1.png (1366 breed, na knippen van het zwaard). Netjes, gelijk aan de bestaande printerpagina's; op de K1 is "K1 V3 SE" zichtbaar in de regel boven het formulier.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Zelfde verzorgde opzet als de bestaande pagina's; tool direct bruikbaar. |
| Zou ik het gebruiken op basis van dit? | 8 | Ja, printer al ingevuld, werkt meteen. |
| Zou Thijs er trots op zijn? | 7 nu, 8 na de twee moet-punten | Een niet-bestaande printernaam en een maat die afwijkt van Bambu zonder uitleg zijn precies de foutjes die vertrouwen kosten. |

## Log test (eigen clone, scratchpad\kap\keur)
```
OK   bambu-lab-a1 | ... | Bambu Lab A1 (256 x 256 x 256 mm) | 5 numbered parts, all fit the bed | bed 256 x 256 x 256 mm. | utm splittool-a1 | fouten 0
     360x740 knop onderkant 685 hscroll false
OK   bambu-lab-p1s | ... | Bambu Lab X1 / P1 series (256 x 256 x 250 mm) | 5 numbered parts | bed 256 x 256 x 250 mm. | utm splittool-p1s | fouten 0
     360x740 knop onderkant 685 hscroll false
OK   prusa-core-one | ... | Prusa Core One (250 x 220 x 270 mm) | 4 numbered parts | bed 250 x 220 x 270 mm. | utm splittool-core-one | fouten 0
     360x740 knop onderkant 685 hscroll false
OK   creality-k1 | ... | Creality K1 (220 x 220 x 250 mm) | 5 numbered parts | bed 220 x 220 x 250 mm. | utm splittool-k1 | fouten 0
     360x740 knop onderkant 685 hscroll false
ALLES OK
```

Nakeuring: alleen moet 1 en 2 (grep op "V3 SE" in creality-k1, en de P1S-zin in tekst en FAQ-JSON-LD).

## Nakeuring 9 dec, commit 00c1ff0 (alleen moet 1 en 2)
Akkoord: ja
- Moet 1 opgelost: "V3 SE" komt 0 keer voor op creality-k1, overal staat nu "K1 / K1C" (ook in description, og en FAQ-JSON-LD). Feit, grep.
- Moet 2 opgelost: de zin "prints up to 256 x 256 x 250" komt 0 keer voor. "Bambu lists the P1S as 256 x 256 x 256 mm; Bambu Studio lets you use 250 mm of that height, so the splitter uses 256 x 256 x 250 mm." staat in "How it splits", in het FAQ-antwoord en in de FAQ-JSON-LD. Regel boven het formulier: "(256 x 256 x 250 mm; in the list: X1 / P1 series)". Feit, grep.
- Sitemap lastmod 2026-12-09.
- Test opnieuw op eigen clone gedraaid: ALLES OK (vier keer OK, knop 685 op 360x740, geen fouten).
- Kan: lede en meta description noemen nog alleen "P1S (256 x 256 x 250 mm)". Als instelling van de tool is dat te verdedigen, de uitleg staat een scherm lager. Mooier: "set to 256 x 256 x 250 mm".
