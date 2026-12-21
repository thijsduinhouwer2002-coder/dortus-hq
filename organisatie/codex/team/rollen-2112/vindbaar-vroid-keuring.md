# Keuring vindbaar-vroid.patch, ma 21 dec 2026 14:13 NL, Lotte (keurder)
Wat ik keurde: `organisatie/codex/team/rollen-2112/vindbaar-vroid.patch` (uitleg `vindbaar-vroid.md`), https://dortus.com/avatar/vroid-figure/
Akkoord: nee

## Deel A: klopt het?
| # | Punt | JA/NEE | Bewijs | Zekerheid |
|---|---|---|---|---|
| 1 | "hinges and ball joints" klopt met docs | JA | docs #from-rig: ball joints schouders en nek, hinges ellebogen en knieën, heup kogel of scharnier. Algemeen genoeg, geen aantal beloofd | hoog |
| 2 | "STL parts" klopt | JA | pagina r63/r163 en docs r406: "Export STL or Export 3MF writes every visible joint part as its own file" | hoog |
| 3 | "Free sample figure to try" bestaat | JA | https://dortus.com/avatar/free-kit/ (curl 14:12): "Free VRoid sample figure STL, poseable, CC0", al gelinkt op de pagina (r149) | hoog |
| 4 | Eerste zin "as STL parts you print yourself" klopt met de rest van de pagina | NEE | dezelfde alinea zegt daarna "Print it at home or at a print service"; r160 "Print it at home, or let a print service do it"; r163 en FAQ r224 "You don't need your own 3D printer". "you print yourself" stoot juist de koper zonder printer af, terwijl de pagina die bewust aanspreekt | hoog |
| 5 | Geen tegenstrijdigheid met prijs of korting | JA | $19 uit de description, geen kortingstekst op de pagina (grep op 30%, discount, off: niets); prijs staat bij de knop (r120, r123) | hoog |
| 6 | Droom eerst | JA | description opent met "Your VRoid or VTuber avatar on your desk, in any pose." | hoog |
| 7 | Lengte | JA | title 62 tekens (tegen de grens van ongeveer 60; bij afkappen valt alleen "Dortus" weg), description 150 (onder 155 tot 160) | hoog |
| 8 | Zoektermen | JA | "VRoid", "3D print", "figure", "STL" in title; "VTuber" en "STL" in description | hoog |

## Deel B: regels en techniek
| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check op verse curl-kopie | JA | curl 14:12 in lege map, `git -c core.autocrlf=false apply --check` ok |
| 2 | Geen AI, geen persoonsgegevens, geen nieuwe belofte over aantallen | JA | |
| 3 | Eerlijk over wie print | NEE | zie A4 |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | title zegt in één regel wat je krijgt; description droom, wat, gratis instap |
| Eerlijkheid | 7 | alles klopt behalve "you print yourself" naast "you don't need your own 3D printer" |
| Verkoopkracht | 8 | "on your desk, in any pose" verkoopt; STL in de title vangt zoekers met koopintentie |

## Moet (blokkeert akkoord)
1. Eerste zin: "as STL parts you print yourself" vervangen, bijvoorbeeld "Now pick them up: a 3D printed figure of your avatar, from STL parts you print at home or at a print service." en dan de latere zin "Print it at home or at a print service." uit dezelfde alinea halen, of korter "as STL parts ready to print." en de rest laten staan.

## Mag
1. "in any pose": gewrichten hebben eindstops. "in the pose you pick" is net zo sterk en klopt altijd.
2. "VTuber avatar": een Live2D-VTuber is 2D en kan niet. "VRoid or VRM VTuber avatar" past nog binnen 160 tekens.
3. "Free sample figure to try" kan gelezen worden als gratis proef van je eigen avatar; "Free sample figure STL to print first." is preciezer (en de gratis versie bestaat ook nog).
4. FAQ r88 en JSON-LD "places all the main joints in one click" (staat in claims-scan.md, deel B) in dezelfde push mee.

## Eindoordeel: NIET AKKOORD
Alleen moet 1; na die wijziging nakeuren op dat punt plus opnieuw apply --check.

## Nakeuring, ma 21 dec 2026 14:19 NL, Lotte
Gekeurd: vindbaar-vroid.patch herzien (vier hunks: title en description, FAQ in JSON-LD, lede, FAQ zichtbaar), tegen een verse curl van https://dortus.com/avatar/vroid-figure/ (14:18).

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Moet 1 opgelost | JA | lede: "a 3D printed figure of your avatar, as STL parts ready to print." Geen "print yourself" meer (0 keer); de alinea zegt daarna "Print it at home or at a print service", dat sluit nu aan |
| 2 | Mag 1 "in any pose" | JA | nu "in the pose you pick" |
| 3 | Mag 2 Live2D uitsluiten | JA | "VRoid or VRM VTuber avatar" |
| 4 | Mag 3 gratis figuur preciezer | JA | "Free sample figure STL to print first." Klopt met /avatar/free-kit/ |
| 5 | Mag 4 FAQ "all the main joints" | JA | 0 keer na de patch. Nieuw: "tries the main joints in one click ... Results vary by model: check every joint before you print." Eerlijk, sluit aan op docs #resultaten |
| 6 | JSON-LD geldig en gelijk aan zichtbare FAQ | JA | het ene ld+json-blok parst met json.loads (FAQPage); antwoordtekst letterlijk gelijk aan de zichtbare details-tekst |
| 7 | Lengtes | JA | title 62 tekens (ongewijzigd), description 156 (onder 160) |
| 8 | Prijs of korting | JA | geen prijs in de description, $19 in de FAQ klopt met de knoppen |
| 9 | apply --check en -R --check op verse kopie | JA | beide ok |

Cijfers: duidelijkheid 8, eerlijkheid 9, verkoopkracht 8.

Mag (niet blokkerend):
1. "tries the main joints" klinkt zwakker dan nodig. "places the main joints in one click ... Results vary by model" is net zo eerlijk, want de zin erna zegt al dat het per model verschilt.
2. Lede: "a 3D printed figure ... as STL parts ready to print" zegt twee keer printen; "a figure of your avatar, as STL parts ready to print" leest strakker.

## Eindoordeel nakeuring: AKKOORD
