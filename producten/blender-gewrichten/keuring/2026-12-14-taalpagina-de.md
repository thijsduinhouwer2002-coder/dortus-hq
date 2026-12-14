# Keuring: Duitse landingspagina Click Joints (dortus-site/click-joints/de/index.html)

Keurder: aparte keurder (Duits op moedertaalniveau), 14 dec 2026. Bekeken: broncode, Engelse bronpagina, schermafbeelding 1280 breed via headless Edge op http://127.0.0.1:8765/click-joints/de/.

**Akkoord: nee** (twee kleine Moet-punten, daarna ja zonder nakeuring van de rest)

## Deel A: taal en vindbaarheid

| Punt | Oordeel |
|---|---|
| Toon, du-vorm | Goed. Leest als een Duitse maker, niet als vertaling ("Blender-Kenntnisse brauchst du nicht", "nichts von Hand nachgebessert"). |
| Grammatica, spelling | Geen fouten gevonden. |
| Zoekwoorden | Titel dekt "eigene Actionfigur", "Kugelgelenk", "3D-Druck", "Blender-Addon". "VTuber" ontbreekt helemaal; "Gelenkfigur" ook. |
| Vakwoorden | "Passungs-Teststreifen" en "Passungsfarbe" zijn stijf; in de Duitse printscene zegt men "Toleranztest" en "Farbanzeige für die Passung". |
| Prijsnotatie "19 $" | Correct volgens Duitse norm (getal, spatie, teken). |
| Cijfer A | 8 |

## Deel B: eerlijkheid en regels

| Punt | Oordeel |
|---|---|
| Geprint of "klikt/rastet ein" | Nergens. FAQ zegt eerlijk: Renders, keine Drucke. "Klick" alleen als muisklik. |
| Functies buiten de Engelse pagina | Geen. Rood bij Bend, scharnieren met aanslag, rig-lijst, offline, 5 personen Studio: alles staat in de bron. |
| Cijfers | 9 von 9 en 7 von 9 gelijk aan de bron; 135 graden, 1.2.25, 30 cm gelijk. |
| Gedachtestreepjes | 0 (gecontroleerd op U+2013 en U+2014). |
| Persoonsgegevens | Alleen thijs@dortus.com. |
| Munt | Geen claim over betalen in euro. Goed. |
| PAngV (prijs ex. btw) | Waarschijnlijk een probleem (zekerheid: middel, geen jurist). Wie in DE aan consumenten een prijs noemt, moet de Gesamtpreis inclusief btw tonen, of minstens vlak bij de prijs duidelijk "zzgl. MwSt." zetten. Nu staat "ohne Steuern" alleen in de kleine regel onder de prijzen; bij de knoppen en in de hero staat kaal "19 $". Dat Gumroad merchant of record is, haalt de plicht op de advertentiepagina vermoedelijk niet weg. |
| hreflang | Deze pagina linkt naar alle 6 versies plus x-default. Maar de Engelse pagina heeft 0 keer hreflang="de": zonder wederkerige link negeert Google de hreflang. |
| Cijfer B | 7 (door PAngV en hreflang; tekst zelf is eerlijk) |

## Deel C: zou een Duitse maker kopen?

| Punt | Oordeel |
|---|---|
| Droom eerst | Ja, kop en lead verkopen de figuur op het bureau, niet de techniek. |
| Bewijs | Echte demo-video bovenaan, eerlijke 7 von 9. Werkt vertrouwenwekkend. |
| Drempel | Prijs zonder btw kan bij afrekenen verrassen (19 $ wordt ca. 22,61 $ bij 19%, GOK op Gumroad-berekening). |
| Beeld | Schoon, leesbaar. Stap 3 staat alleen op een rij (2 kolommen), oogt half leeg. |
| Cijfer C | 8 |

## Moet

1. **PAngV, btw bij de prijs.** In de hero-noot en de plannen-noot.
   - Oud: `19 $ (US-Dollar) einmalig, 14 Tage Geld-zurück-Garantie bei Gumroad.`
   - Nieuw: `19 $ (US-Dollar) einmalig, zzgl. MwSt., 14 Tage Geld-zurück-Garantie bei Gumroad.`
   - Oud: `Preise in US-Dollar ohne Steuern; die Mehrwertsteuer kommt beim Bezahlen dazu, wo sie anfällt.`
   - Nieuw: `Alle Preise in US-Dollar zzgl. MwSt.; Gumroad zeigt dir vor dem Bezahlen den Endpreis inklusive Mehrwertsteuer.`
   - En bij de drie prijzen: `<span>einmalig</span>` wordt `<span>einmalig, zzgl. MwSt.</span>`.
2. **hreflang wederkerig.** In de Engelse pagina dortus-site/click-joints/index.html ontbreken de alternate-links. Toevoegen in de head (zelfde blok als in de/index.html regels 14 tot 20), anders telt de Duitse hreflang niet.

## Kan

- "VTuber" in lead en description: `Dein VRoid-Avatar, dein VTuber- oder VRChat-Modell oder dein Mixamo-Charakter ...`
- `Passungs-Teststreifen` wordt `Toleranz-Teststreifen`; `Beugebereich und Passungsfarbe` wordt `Beugebereich und Farbanzeige für die Passung`.
- `Pro macht die ganze Figur mit einem Klick` wordt `Pro baut die ganze Figur mit einem Klick` (zoals elders op de pagina).
- Ankers `#pasos`, `#precio` zijn Spaans; liever `#schritte`, `#preis`.
- Mailonderwerp `My%20print` naar `Mein%20Druck`.
- Fit-test-knop: `Fit test strip (STL)` wordt `Toleranztest (STL)`.
