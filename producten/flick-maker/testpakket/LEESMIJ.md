# Testpakket (F15, bijgewerkt door F19 na `KEURING.md`, wo 23 dec 2026)
**Teksten en kaart zijn klaar. De zip hier is OUD (13:38, oude kern, oude kaart, en op de greep nog het kruis dat op het IJzeren Kruis lijkt): niet versturen.** Alles is berekend, niets is geprint. Niets is verstuurd, geplaatst of live gezet.

| Bestand | Wat |
|---|---|
| `TEST-CARD.txt` | de kaart, met alle punten uit de keuring |
| `pagina/index.html` | testpagina: zip ophalen en antwoorden mailen via het eigen mailprogramma. Noindex, geen server, slaat niets op. **Nog keuren** |
| `BERICHTEN.md` | bericht per plek, met bovenaan wat mag en wat niet |
| `ANTWOORDEN.md` | te los, zit vast, breekt, dop laat los: welke knop en welk antwoord |
| `maak.js` | maakt en meet het pakket, een greep met eigen naam, of een kling met andere speling |
| `sword-test-print.zip`, `stl/` | oud, worden vervangen door `--zip` |

## De zip maken, in een opdracht
- `node maak.js --proef`: maakt alles in een tijdelijke map en meet het na. Verandert hier niets, mag altijd.
- `node maak.js --zip`: pas als F16 en D13 klaar melden. Draait eerst de tests van kern en greep (ridder), maakt dan de STL's, pakt ze in, leest ze weer uit de zip en meet ze. Alleen bij "ALLES GOED" vervangt hij `stl/`, `sword-test-print.zip` en `pagina/sword-test-print.zip`.
- Reken op een lange wachttijd: de test van de kern alleen was op een drukke HP na ruim tien minuten nog niet klaar (F19 heeft hem afgebroken). Draai dit dus niet pas om 11:50.
- Hij stopt als kern of greep korter dan 15 minuten geleden veranderde, of tijdens het maken verandert.
- Hij meet: dicht, op het bed, aantal delen, maat, speling, lengte open, dop, punt, hoe ver de kern uitsteekt (de tabel A, B, C), totale lengte, en of gewicht en maat nog bij de kaart passen.

## Volgorde (tijd en gewicht zijn GOK: eigen rekensom, er staat geen printprogramma op de HP)
| Stap | Bestand | Maat | Gewicht | Snelle / gewone printer |
|---|---|---|---|---|
| 1 | `1-fit-test-0.4.stl` | 27 x 26 x 40 mm | 11 g | 27 / 55 min |
| 1b, alleen als 1 vastzit | `1-fit-test-0.5.stl` | zelfde | 11 g | 27 / 54 min |
| 2 | een van `2-blade-A`, `B`, `C` (speling 0,3 / 0,4 / 0,5) | dicht 106 mm, open 350 mm | 65 g | 2 / 5 uur |
| 3, alleen als 2 werkt | `3-grip.stl` (ridder, TEST erop) | 99 x 26 x 144 mm | 37 g | 1,5 / 2,5 uur |

Dezelfde greep past op A, B en C. Kling en greep samen: 465 mm.

## Stand van de proef (23 dec, 14:30, kopie van de kern van 14:18)
- `--proef`: alles goed. `proef/keur.py` (eigen lezer, los van de kern; draai met `py -3.14`): klingen A, B en C goed.
- Bij de passtukken meldt `keur.py` twee dingen die zo bedoeld zijn: geen dop, dus de kern kan er onderuit, en een wand van 0,90 mm in het schuine randje onderaan.
- **Opgelost in de kern:** maat 36 tot 44 werkt (maat 40 zelf gedraaid), de stompe kop zit nu in de kern zelf (`maak.js` hoeft niets meer bij te vormen), en `stopHelling` en `klikGroef` zijn gewone knoppen.

## Blind gekeken naar de acht grepen
Ridder, katana, piraat, hart, bot en kristal: meteen goed. Elf: ik zag "bladeren", noem hem Leaf. Raket: herkend, maar met twijfel: het kan ook een vlam zijn. Ridder gekozen: geen dunne punten, geen beugel, en hij staat breed op het bed.

## Maandag 28 december, in deze volgorde
1. F16 en D13 hebben klaar gemeld; `node maak.js --zip` zegt "ALLES GOED". Anders stopt alles hier.
2. Alle zes STL's uit de nieuwe zip openen en snijden in een echt printprogramma (Bambu Studio of OrcaSlicer). Nog nooit gedaan. Gewicht of tijd anders: kaart, pagina en berichten aanpassen, daarna weer stap 1.
3. Aparte keurder: nieuwe zip, kaart en testpagina.
4. In Chrome de voorwaarden van Bambu Lab en Creality lezen, ook over AI. Staat er een verbod, dan die plek overslaan.
5. Map `pagina/` met de zip op dortus.com zetten, niet in de sitemap en nergens linken. Met curl nakijken: pagina en zip geven 200, noindex staat erin, sha256 van de zip klopt.
6. Op telefoon en computer: zip ophalen, mailknop opent met de drie vragen.
7. `[LINK]` invullen met de juiste `utm_source`; hoofdchat beslist over de ruil in mail A en B.
8. 12:00 NL: eerst de lopende draad openen, dan mail A. Mail B volgt di 29 dec 16:30 NL.
9. Daarna Bambu Lab-forum, dan Creality-forum. Mag er geen link in, dan de versie zonder link.
10. Regel in `commercie/geplaatst.md` en de vraag na zeven dagen in de agenda (4 en 5 jan).
11. Elke ronde draden en mail lezen; antwoorden volgens `ANTWOORDEN.md`. Letsel: alles dezelfde dag stil en offline.
12. Niet doen: Snapmaker, Sovol, MakerWorld. Printables pas na het lezen van de voorwaarden.
