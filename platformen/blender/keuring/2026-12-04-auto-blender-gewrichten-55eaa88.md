# Keuring gratis printset AvatarSample_D, 04-12-2026, automatische keurder
Wat ik keurde: commit 55eaa882b (6e146d3..55eaa88): `gratis-kit/kit_vroid.py`, `winkel/plak-gratis-avatarkit.md`. De zip en de twee PNG's heb ik niet gezien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De plakkaart noemt 8 delen (hoofd, romp, 2 bovenarmen, 2 onderarmen, 2 kuiten) en 7 gewrichten (2 ellebogen, 2 knieën, 2 schouders, nek). Dat klopt rekenkundig met elkaar. | Feit | Hoog | n.v.t. |
| 2 | "8 dichte delen, 0 open", "hoek 0 tot 135°" en "kogel ±20°" staan alleen als bewering in de plakkaart. Het logbestand zat niet bij de wijziging. | Vermoeden | Midden | De `[cj-vroid]`-regels uit het log (DELEN, FIGUUR) plus een dichtheidscheck op de STL's in de zip |
| 3 | De zip (5.785.305 bytes, 8 STL's plus LEESMIJ.txt in EN en JP) kon ik niet openen. Inhoud, maten in mm en de sha256 zijn dus niet gecontroleerd. | Vermoeden | Laag | Zip uitpakken, STL's in Blender openen en de maten in mm vergelijken met LEESMIJ |
| 4 | De plakkaart zegt "Pro 1.2.14". Het script staat standaard op `click_joints_pro-1.2.12.zip` en de kop zegt "1.2.12". Mogelijk is dit via `CJ_ZIP` aangepast, maar dat staat nergens. | Feit (de tegenstrijdigheid) | Hoog | Een regel in de plakkaart of het script met de echte aanroep en omgevingswaarden |
| 5 | De tekst belooft geen print en zegt eerlijk dat de heupen geen gewricht zijn. "Ready-to-print" en "kan 3D geprint worden" liggen wel dicht tegen een belofte aan, terwijl de plakkaart zelf zegt: geen beloftes over hoe het print. | Feit | Midden | Een formulering die alleen zegt wat gezien is, bijvoorbeeld "watertight meshes in mm" |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het script is 126 regels. | Feit | Hoog | Bestanden onder ±400 regels: ok |
| 2 | De CC0-claim heeft DERDEN met twee bronlinks. Een pagina die we niet kunnen lezen heb ik niet nagelopen. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK: ok |
| 3 | "Japanse en westerse VRoid-fans zoeken op BOOTH en Printables" en "8 GB geheugen liep vol" staan zonder label. De zip-grootte en de 3,8 MB-grens ook. | Feit | Hoog | GEZIEN/DERDEN/GOK ontbreekt (klein) |
| 4 | Er zijn geen persoonsgegevens, sleutels of wachtwoorden gezien. Het script heeft vaste paden `/home/claude/...` die op andere machines niet werken. | Feit | Hoog | Geen persoonsgegevens: ok |
| 5 | De exacte instellingen van de goede run staan niet vast ("voxel 0,7 tot 0,8", haar-decimate onbekend). Een ander kan de set niet exact namaken. | Feit | Midden | Reproduceerbaarheid (klein) |
| 6 | Er is geen test aangepast en geen Hats-tekst of Steam-beeld. De architectuur van de add-on is niet geraakt. | Feit | Hoog | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De bouwer zegt zelf dat de pony er "gesmolten" uitziet. Het eerste wat een downloader ziet is dan een slechter model dan het origineel. Dat ondermijnt de belofte "Pro doet dit met jouw avatar". | Haar apart laten (los hoofdstuk) of zonder haar leveren, en daarna opnieuw proberen met meer detail | Midden |
| 2 | Alle beelden zijn rechte poses. Het gewricht is juist het verkoopargument. | Een beeld met gebogen elleboog en knie, zoals de plakkaart zelf al vraagt | Klein |
| 3 | De zip is 5,8 MB en past niet in de Chrome-upload (3,8 MB). Dat is nu niet plaatsbaar. | Twee zips (armen en benen apart) of lichtere STL's | Klein |
| 4 | Zonder uitleg van de pose en de printrichting begint een beginner met de STL's niet makkelijk. | Een korte regel in LEESMIJ met printrichting en een eerste testprint | Klein |

## Deel C: is het goed genoeg?
Blinde test (`organisatie/blindtest/`) voor het eerste beeld: geen uitslag GESLAAGD gezien.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Beelden niet gezien. De plakkaart noemt de beelden zelf "werkbankrender, nog niet goed genoeg als eerste beeld". Er is geen vergelijking met een concurrent gedaan. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Zelfde reden. |
| Zou Thijs er trots op zijn? | Niet te geven | Zelfde reden. De bouwer erkent de gesmolten pony. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Er is geen blinde-testuitslag GESLAAGD voor het eerste beeld. Zonder die uitslag is akkoord altijd nee.
2. De cijfers van Deel C kunnen niet gegeven worden en de bouwer erkent zelf dat de pony en het eerste beeld onder de lat zitten (waarschijnlijk onder 8). Pas bij een betere pony en een gebogen pose is opnieuw keuren zinvol.

**Kan**
- Zip uitpakken en controleren: 8 dichte STL's, maten in mm, sha256 (nu niet gezien).
- Versie 1.2.12 in het script en 1.2.14 in de plakkaart gelijktrekken en de echte aanroep vastleggen.
- "Ready-to-print" versoberen (zie A5).
- Zip onder 3,8 MB brengen of in twee delen splitsen vóór plaatsen.
- Labels GEZIEN/DERDEN/GOK bij de overige cijfers en beweringen.
- Daan keurt het uiterlijk op de beelden. Dat blijft nodig, want ik zie alleen tekst.

---
Automatische keurder, model `claude-sonnet-5-5`, 24297 tokens in, 6169 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
