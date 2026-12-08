# Keuring affiliate-mails H (3 magneetwinkels, Split Pro), di 8 dec 2026 ±19:05 NL, Daan
Wat ik keurde: commercie/outreach/affiliate-knipper-2026-12-08-h.md (commit e525e78), issue #1232
Akkoord: ja, alle drie (H1, H2, H3)

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | H1: hun stap 3 zegt letterlijk "Make sure your circle diameter has a 0.2 offset in each direction to prevent the magnet from not fitting" (curl, 200, GEZIEN). "In each direction" op een diameter lees ik ook als 0,2 per kant, dus 6 mm wordt 6,4 mm. De lezing van de Verspreider klopt; de zin mag blijven. | feit (citaat), lezing vermoeden | midden | Hun beeld a2 met de maat in Fusion (niet bekeken, alleen tekst) |
| A2 | H1: "connections between prints" staat in hun inleiding, A1 Mini staat op de pagina met prijs (GEZIEN). | feit | hoog | |
| A3 | H2: lijst met "Snap-fit parts with magnetic alignment", maten 6 x 2 "general use", 8 x 3 "stronger holding power", en "tight press fit or space for glue" staan er letterlijk (GEZIEN). | feit | hoog | |
| A4 | H3: "Working with large resin or 3D-printed models? You'll need stronger magnets. Think ¾" by 1/16" disc magnets" staat er (GEZIEN). Som: 19 mm plus 2 x 0,2 = gat 19,4 mm, magneet 19,05 mm, dus 0,175 per kant over; diepte 1,5 plus 0,2 = 1,7 mm bij een magneet van 1,59 mm. Klopt (som, niet geprint). | feit (som) | hoog | proefprint |
| A5 | Productbeloftes live (curl, GEZIEN): knipper 200, "Split to fit", STL/3MF/OBJ, magd 2 tot 20 stap 0,5 standaard 6, magh 0,5 tot 10 stap 0,5, clear 0 tot 1 stap 0,05 standaard 0,20; Split Pro-pagina 200 met "two per cut where they fit" en "tells you how many magnets you need"; affiliates 200. Niets in de mails belooft meer dan dat. | feit | hoog | |
| A6 | Niet eerder gemaild: de drie namen staan alleen in commercie/blender-click-joints/echte-print-2026-11-20.md (prijsbron), niet als mail (git grep, GEZIEN). Gmail Verzonden kan ik niet zien. | feit / niet gezien | midden | hoofdchat checkt Verzonden op de drie domeinen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen adressen of persoonsnamen in de repo, alleen "info-adres op <contactpagina>". | feit | hoog | harde regel 2 |
| B2 | Elk stuk met eigen utm_source (mail-elektronicavoorjou, mail-yourmagnets, mail-apexmagnets). | feit | hoog | meten |
| B3 | Geen bewering dat wij printten of dat het past; wel "print two small parts first". | feit | hoog | harde regel 5 |
| B4 | Persoonlijk: elke mail opent met hun eigen stuk, een letterlijk detail en een eigen haak (A1 Mini, hun maten en lijm of persfit, hun ¾"-magneet omgerekend). Het middenblok over de knipper is gelijk, net als bij G (akkoord). Geen sjabloon met alleen een andere naam. | oordeel | midden | outreach-regel |

## Deel C: zou de ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | H1 "the detail most people get wrong" en H2 "what most makers end up buying" zijn complimenten zonder bron (GOK). Niet onwaar, wel een beetje dik. | Mag zo; liever "the detail that saves a reprint" of weglaten | klein |
| C2 | H1 in het Engels: mag. We citeren hun Engelse gids en de /en/-pagina, dus Engels sluit aan. Een Nederlandse versie zou warmer zijn (Thijs is Nederlands), maar is niet nodig. Mijn besluit: Engels. | | |
| C3 | H3: een magneet van 19 mm past alleen op een brede snede; "where they fit" dekt dat eerlijk af. | | |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Op niveau van de beste? | 8 | Zelfde niveau als G (8, akkoord #1228): echte haak per winkel, eerlijke som, geen overdreven belofte. |
| Zou ik reageren als winkel? | 8 | Ze verkopen magneten en de tool zegt hoeveel je nodig hebt; duidelijk belang voor hen. |
| Zou Thijs trots zijn? | 8 | Kort, eerlijk, klopt tot op de tiende millimeter. |

## Moet
Niets.

## Kan
C1 (complimenten iets minder dik).
