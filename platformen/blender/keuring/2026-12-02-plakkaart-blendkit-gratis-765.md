# Keuring plakkaart Blendkit gratis Click Joints (#765), 2 dec 2026, Daan
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-blendkit.md` (8bd5f25), hoofdbeeld r1 1200 en 256 px, zip `click_joints-0.1.4.zip`
Akkoord: ja (8)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen |
|---|---|---|---|---|
| 1 | sha256 zip 5b62ea57... klopt met de kaart, versie 0.1.4, geen max-versie | feit | hoog | sha256sum, manifest gelezen |
| 2 | Elke regel van blok 5 bestaat in 0.1.4: Ball/Pin, Bend met rood voorbij de grens, passing groen/geel/rood (passing.py), Auto, Clearance, Exploded view, Make watertight op een kopie (gesloten.py), STL en 3MF | feit | hoog | code in de zip |
| 3 | Geen hinge, eindstop of rig in blok 1 tot 9; Pro alleen in blok 10 en 11, als "(paid)" | feit | hoog | kaart gelezen |
| 4 | Gumroad-link: option 1mHrvgaPRTHFGYM4QWZSCA== is Personal | feit | hoog | curl 2 dec |
| 5 | dortus.com/click-joints/ 200 en `id="fit-test"` bestaat | feit | hoog | curl 2 dec |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "print tested", "printed", "AI"; cijfers met GEZIEN/DERDEN | feit | hoog | 5 |
| 2 | Alleen zakelijk adres thijs@dortus.com | feit | hoog | 2 |

## Deel C: goed genoeg?
Blinde test GESLAAGD (Gemini 1,0, twee keer plek 1, `organisatie/blindtest/uitslag/click-joints-blendkit-vierkant-2026-12-02-0219.md`). Naast BedSplit Lite en 3D Print Prep Wizard gelegd (beide met Read bekeken): ons beeld is het enige met een echt figuur en het resultaat in beeld; op 256 px blijven "Ball joints in one click" en FREE leesbaar, de twee pillen net.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 8 | Sterker dan BedSplit Lite, de beste gratis buur |
| Zelf downloaden? | 8 | Belofte en beeld in één oogopslag |
| Thijs trots? | 8 | Eerlijk, geen te grote belofte |

## Moet
Geen.
## Kan
1. Uitvergroting toont de knie uit een andere hoek dan het lijntje aanwijst; volgende ronde dezelfde knie, zelfde hoek.
2. 256 px: "Clearance 0.20 mm" is daar klein; mag weg in een 256-versie.
3. Gemini-tip: een buiging in beeld (been gekanteld) maakt "bends" zichtbaar.
