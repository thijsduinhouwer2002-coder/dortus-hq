# Keuring Split Pro op tools/split, 7 dec 2026, Lotte
Wat ik keurde: repo dortus, tak `webtool-split-pro` (8178fc2); plakkaart `producten/blender-splitser/webtool/split-pro.md`; beelden in `kijken/pro-*.png` (#1106, voor #1100).
Akkoord: **nee** (2 moet-punten, beide klein tot midden werk)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Slot werkt: zonder productId verborgen op de live host, dicht met koopknop $19, foute code geweigerd, testcode open, herladen blijft open, sleutel weg = dicht, teruggestort = weer dicht. | Feit, test `pro-pagina.mjs` zelf gedraaid 7 dec 20:15, alle regels zoals de bouwer meldt (GEZIEN) | hoog | |
| 2 | Gratis knip ongewijzigd: 5 delen, 5 pennen. | Feit, zelfde test (GEZIEN) | hoog | |
| 3 | Pro-zip zwaard: 5 delen, alle STL waterdicht, magneetgat 6,39 mm, wand rond het gat in het lemmet 2,8 mm (12 mm dik), delen 3 tot 5 plat op de lemmetzijde. | Feit, eigen zip via de pagina, trimesh (GEZIEN) | hoog | |
| 4 | **Elke snede krijgt maar 1 ronde magneet**, ook een snijvlak van ±50 x 12 mm waar er 2 passen. Eén rond gat met één schijfmagneet laat het deel om de magneet draaien en zijdelings schuiven. De gratis versie lost precies dit op met een D-pen ("so the part cannot spin"); de betaalde laag haalt dat weg. In de lat staat "Pen draait" als bekende klacht van kopers. | Feit: README "1 magnet pair" per verbinding, code `single = ... && !o.magnets` en `CrossSection.circle`. Gevolg (draaien) is natuurkunde, niet geprint: vermoeden | hoog / midden | proefprint van 2 lemmetdelen door Thijs |
| 5 | README in de Pro-zip eindigt met "Split with the free split tool ... Want ... magnets ...? Click Cuts". De koper betaalde net voor magneten en krijgt magneten aangeprezen als iets wat hij mist. | Feit (GEZIEN in README.txt) | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Winkeltekst eerlijk: geen print- of klikbelofte, geen AI, "print two small parts first and check that a magnet fits", "never uploaded" klopt (alleen de licentiecode gaat naar Gumroad). | Feit | hoog | eerlijk |
| 2 | Geen persoonsgegevens in code of plakkaart; testcode werkt alleen op localhost. | Feit (pro.js gelezen) | hoog | openbaar |
| 3 | Bestanden onder 400 regels behalve knip.js (483). | Feit (wc) | hoog | grootte, kan |
| 4 | Slot in de browser is te omzeilen; staat eerlijk in de plakkaart. Acceptabel voor $19. | Feit | hoog | |

## Deel C: als koper
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Pro-vak is netjes, $19 en "I have a license key" in één oogopslag, ook op 390 breed. | | |
| 2 | Na ontgrendelen staan FAQ (r. 204) en de uitleg op r. 189 nog alsof magneten en plat leggen alleen in Click Cuts zitten. | Bijwerken bij live (staat al in de plakkaart) | klein |
| 3 | "How it splits" legt alleen pennen uit; met Pro aan klopt die alinea niet meer. | Eén zin over magneetgaten erbij | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 7 | Slot en vak zijn goed. Maar Cleave (lat `organisatie/lat/click-cuts.md`) heeft magneet naast pen en D-profiel; onze betaalde magneet draait, onze gratis pen niet. |
| Zou ik het kopen? | 7 | Ja voor plat leggen, maar na de eerste print met een draaiend lemmet vraag ik mijn geld terug. |
| Thijs trots? | 7 | Betaalde laag mag niet slechter vastzitten dan de gratis laag. |

## Moet
1. Magneten mogen niet draaien: zet 2 magneten op een snijvlak waar ze passen (met wand ertussen). Past er maar 1, meld dat in de pagina en de README ("this joint has one magnet and can turn: line it up by hand" of combineer met een pen). Laat de test tonen hoeveel snedes 2 magneten kregen op het zwaard.
2. README van een Pro-zip: geen "free split tool" en geen magneten aanprijzen als iets wat mist; noem alleen wat echt nog in Click Cuts zit (nummers graveren, eigen sneden).

## Kan
- FAQ r. 204, tekst r. 189 en "How it splits" bijwerken voor Pro.
- knip.js onder 400 regels.

Nakeuring: alleen moet 1 en 2, mag Daan of ik.
