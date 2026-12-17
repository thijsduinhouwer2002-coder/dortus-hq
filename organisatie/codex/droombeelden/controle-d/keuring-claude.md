# Keuring D-SCHARNIER: ellebogen en knieën van Avatar D (Claude, aparte keurder, 17 dec 2026)

Getoetst: de uitkomst van Codex in deze map (README.md, controle.py, test.csv, check.csv, commit d1c14ccff2). Alleen lokaal gemeten, niets gewijzigd aan product, winkel of uitgave, niets geplaatst, geen git.

**Winkelclaim (GEZIEN, curl op https://duinhouwer8.gumroad.com/l/free-vroid-figure, 17 dec):** "Elbows and knees: hinges that bend 0° to 135°". De README in de ZIP zegt per gewricht "Hinge · 0–135°" (GEZIEN, `README-D-origineel.txt`).

## Oordeel per gewricht

| Gewricht | Oordeel | Eerste contact hele delen (GEZIEN) | Eerste contact mechanisme, R = 18 mm (GEZIEN) | Waar het eerste contact zit |
|---|---|---:|---:|---|
| Elleboog links | **claim houdt niet stand** | 129,78° | 135,18° | vlees: binnenkant onderarm tegen bovenarm, 25,2 mm van de as, voorzijde (+Y) |
| Elleboog rechts | **claim houdt niet stand** | 129,82° | 135,09° | vlees: zelfde plek gespiegeld, 25,2 mm van de as |
| Knie links | **claim houdt stand** | 134,98° | 135,16° | kuit tegen achterkant dij, 21,8 tot 29,6 mm van de as, achterzijde (-Y) |
| Knie rechts | **claim houdt stand** | 134,98° | 135,09° | kuit tegen achterkant dij, 25,3 tot 28,5 mm van de as |

**Aanslag tegenover doorsnijding.** De bedoelde aanslag (tong, knokkel en stopvlak rond het draaipunt) is bij alle vier pas raak op ongeveer 135° (135,09 tot 135,36° bij R = 12 en 18 mm, 135,7 tot 136,6° bij R = 8 mm). Die werkt dus zoals de generator wil. Wat eerder raakt is vlees verderop in het lid. Pas op 140° komen er paren binnen 6 mm van de as (252 links, 242 rechts bij de elleboog; 131 en 132 bij de knie): dat is de aanslag zelf, voorbij de stand.

- **Ellebogen: echte doorsnijding vóór de stand.** Vanaf 129,8° gaat de onderarm in de bovenarm, op 25,15 tot 25,54 mm van de as (130°: 36 paren links rond (-39,98; 11,0; 237,47), 54 rechts rond (40,12; 11,03; 237,12)). Op 135° zijn het 169 en 286 paren over 20,3 tot 27,6 mm van de as. Een geprinte arm stopt dus rond 130°, op vlees en niet op de aanslag. Indringing op 135° GOK, bovengrens: booglengte 25,2 mm maal 5,2° is ongeveer 2,3 mm langs de draairichting; de echte diepte loodrecht op de huid is kleiner.
- **Knieën: kuit raakt de dij 0,1 tot 0,2° vóór de aanslag.** Op 25 mm is dat ongeveer 0,05 tot 0,1 mm (GOK, booglengte), kleiner dan de speling van 0,20 mm in de kit. Praktisch valt het samen met de stop: 0 tot 135° klopt afgerond.

## Assen en draairichting (kort)

- Generator (`producten/blender-gewrichten/click_joints/betaald/scharnier_beweeg.py`): frame X = H (scharnieras), Y = buigkant, Z = lidas; naar voren buigen is draaien om lidas × buigkant. De stand van ellebogen en knieën is 135 (`figuur.py`, PRESETS). Het getal in de README is `cj_bereik_graden` uit de beweegproef van de generator.
- De STL bevat geen H of buigkant meer. Ik gebruik de draaipunten van Codex (cirkelfit op ringen) en heb ze onafhankelijk getoetst:
  1. Rust 0°: 0 paren bij alle vier.
  2. Achterwaarts raakt het al na 2,81° (ellebogen) en 1,45 tot 1,47° (knieën): dat is de achterstop, dus de gekozen richting is de buigkant.
  3. Voorkant: de voet loopt van y = -14,8 tot +25,4 mm, de tenen wijzen naar +Y. De knie buigt dus naar -Y (achter) en de elleboog naar +Y (voor), zoals Codex aannam (elleboog links -Z, rechts +Z, knie -X).
  4. As 0,5° gekanteld in beide dwarsrichtingen: eerste contact verschuift hooguit 0,12° (elleboog 129,78 tot 129,84°, knie 134,86 tot 134,98°). De uitkomst hangt dus niet aan een kleine asfout.

## Verschil met de uitkomst van Codex

- Getallen: gelijk. Codex 129° vrij en 130° raak (ellebogen), 134 en 135 (knieën); ik 129,78/129,82° en 134,98° op 0,01°. Ook de 169 en 286 paren voor de ellebogen op 135° en 54 en 42 voor de knieën komen precies terug.
- Nieuw: de plaats. Codex liet open of het aanslagcontact was. Het is bij geen van de vier de aanslag: het eerste contact zit 21 tot 30 mm van de as, in het vlees. De aanslag zelf zit op ongeveer 135°.
- Nieuw: oordeel knie. De README van Codex zet de knieën bij "snijden bij die eindstand". Volgens mij houdt de knieclaim stand: de kuit raakt pas op 134,98°, en dat valt binnen de speling samen met de aanslag.
- Waarom de generator 135 meldde: de beweegproef telt alleen driehoeken binnen een bol rond het draaipunt (`bol = 1,5 × hypot(wx, wy) + rn`, scharnier.py regel 424 en 425). Vlees op 25 mm valt daar buiten. Ook `scharnier_zwaai.uitsnijden` haalt alleen binnen die bol zwaairuimte uit. Dat is een productfout voor de eigenaar: meet het bereik op de hele delen, of snijd de zwaairuimte ook verderop uit.

## Advies

- Ellebogen: "0° to 135°" klopt niet voor deze kit. Eerlijk is "about 0° to 130°" of een bereik zonder getal. Knieën: 0 tot 135° mag blijven staan.
- De generator kan dit ook bij andere figuren te hoog melden (G: Codex vond 129° ellebogen en 109° knieën). Een regressietest op deze openbare kit (oud geeft 135, nieuw geeft 130 of snijdt vrij) hoort bij de fix.
- Beperking: digitaal botsen op ruwe niet-manifold STL. Zegt niets over printen, passing of breuk. Driehoekparen zeggen niets over volume: een geheel ingesloten stuk telt als 0 (zie de proef van Codex in `controleer.py`).

## Reproduceren

Bestanden: GEZIEN `C:/Users/thijs/dortus-lokaal/hoekmeting-2026-12-17/D/original/parts` (dezelfde parts die Codex gebruikte, uit de release-ZIP met SHA-256 7ffa37f6…a49b). Blender 5.3.0, eigen STL-lezer zonder import of samenvoegen.

```sh
B="C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe"
P="C:/Users/thijs/dortus-lokaal/hoekmeting-2026-12-17/D/original/parts"
"$B" -b --factory-startup --python-exit-code 1 -P keuring-meet.py -- "$P"         # 8 min 15 s, uitvoer keuring-uitvoer.txt
"$B" -b --factory-startup --python-exit-code 1 -P keuring-mechanisme.py -- "$P"   # 20 s, uitvoer keuring-uitvoer-mechanisme.txt
```
