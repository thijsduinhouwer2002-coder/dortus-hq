# Click Bind 0.3.1 (concept, niet uitgebracht)

Kopie van 0.2.5 (live) met de fouten eruit die een kritische koper vond, en de snelle rekenmethode uit concept 0.3.0 als standaard. In de winkels is niets veranderd: dat beslist Thijs.

## De fout die kopers het meest raakt

**Robots, poppen en blokfiguren uit losse stukken op een Mixamo-skelet gaan in 0.2.5 kapot, en Click Bind meldt meestal niets.** De bescherming "Separate parts: Auto" ging niet aan zodra het skelet een schouderbot heeft. GEZIEN: 8 van 8 blokfiguren, 35 tot 70% van de punten bij het verkeerde lichaamsdeel, bij 7 van de 8 een schoon rapport. In 0.3.1 volgt elk hard stuk een bot: 7 van de 8 blokfiguren foutloos. Bij de achtste (een tovenaar in een gewaad) gaat een arm nog half mis, met een waarschuwing.

## Verder gerepareerd (allemaal eerst nagemaakt in 0.2.5)

| Wat de koper deed | 0.2.5 | 0.3.1 |
|---|---|---|
| Een zwaardbot aan een kant | goede gewichten van een been gewist | goed |
| Tentakel, slang, liggend figuur | onderste bot stil overgeslagen | goed |
| 5000 losse stukjes | 110 s vast | 1 s |
| Vloer, tafel of tweede figuur mee geselecteerd | hele binding slecht | overgeslagen en genoemd |
| Een verdwaald punt ver weg | hele binding slecht | goed |
| Armature-modifier stond uit | "Bound", maar niets beweegt | weer aangezet |
| Meer botten op de vloer (Root, Global, Position bij VRoid) | schoen scheurt bij een gebogen knie | goed |
| Rig in Rest Position of in een pose | geen woord | melding |
| Arm omhoog in de posecontrole | testte het schouderbot | test de bovenarm |

## Hoeveel beter is het echt?

"Bruikbaar" is de maat van de winkelpagina (hooguit 1% leeg, 25% fout, 10% extra rek).

| 61 nieuwe figuren, 38 makers | bruikbaar |
|---|---|
| Automatic Weights | 13 |
| Losse delen splitsen | 21 |
| Click Bind 0.2.5 (live) | 40 |
| **Click Bind 0.3.1, blind** | **44** |
| Voxelkopie, gratis, via een script | 45 |
| Click Bind 0.3.1, eindversie | 46, **niet meer blind** |

- Eerlijk: 44 tegen 40 is te weinig om te bewijzen dat de nieuwe methode beter is. 11 figuren gingen vooruit, 7 achteruit.
- Op de 38 figuren met een vrije licentie was het blind 27 tegen 28 voor 0.2.5. De winst zit bij de andere 23, vooral VRoid.
- De gratis voxelkopie deed het even goed. Beloof dus niet dat Click Bind beter is dan de gratis weg. Wat wel klopt: een klik, en meestal ongeveer een halve seconde (was 3,4 s; de traagste 16 s, was 38 s).
- Het examen vond drie fouten in mijn eigen nieuwe code: een robot met een groot hoofd werd overgeslagen, een open shirt volgde een arm, twist-botten werden te lang gerekend. Daarna vond de laatste controle er nog een: een romp volgde soms een schouder. Die zijn gerepareerd, daarom telt de 46 niet als bewijs.
- Drie stijve figuren waarvan de arm in de proefhouding niet beweegt staan apart: 3 van 3 goed, was 0 van 3.
- Op de 90 oude figuren: 64 tegen 40. Daarop is afgesteld, dus ook geen bewijs.
- Wezens gaan achteruit: 2 van 6, was 4 van 6. Zes viervoeters apart: vier beter, paard en wolf slechter. Daarvoor blijft Method: Classic.
- Van de 15 mislukte figuren kregen er maar 5 een waarschuwing. Een schoon rapport is dus geen garantie.

Alle uitslagen per figuur: `proef/examen-61.json`. De modellen staan niet in de repo, want een deel mag niet worden verspreid of is alleen voor niet-commercieel gebruik. Zet het getal van 61 daarom niet zomaar op een winkelpagina.

## Getest

- `proef/koper.py`: elf gevallen op zelfgemaakte figuren, goed in Blender 4.5.18 en 5.3.1. Versie 0.2.5 zakt op minstens acht van die gevallen.
  `blender -b --factory-startup --python-exit-code 1 -P proef/koper.py -- <map met daarin click_bind>`
- 50 lastige gevallen, waaronder een volledige Rigify-rig (7 s) en een huid van 310.000 punten (7 s), in 4.5 en 5.3: geen crash.
- De bestaande proeven (p1 tot p5, f1 tot f8, g1, g2, fouten, paneel, hulplijst): 18 van 18 in beide versies.
- `proef/codex.py` geeft 10 van 13. Twee van de drie toetsen de binnenkant van de oude methode en slagen met Method: Classic. De derde verwacht de oude tekst "Hands: not found": die is bewust korter en geen waarschuwing meer.
- Windows, Blender 4.2.23, 4.5.18 en 5.3.1: installeren en 17 proeven goed, via `.github/workflows/windows-click-bind.yml` (gratis, op de achtergrond).
- Voorbeeldfiguren AvatarSample_D, E en F met gebogen knie: schoen scheurt met 0.2.5 op alle drie, met 0.3.1 niet. Bekeken op render, met Bone Dir op Temperance en op de standaardinstelling (dan ook geen waarschuwing).
- Niet getest: macOS, 4.2 op Linux.

## Bekend, niet opgelost

- Ver gekromde vingers met Fast: de huid van de vingertop blijft iets achter, dus de nagel steekt een klein stukje uit. Classic heeft dat niet.
- Een model en skelet die 100 keer in schaal verschillen: Click Bind bindt slecht, met waarschuwing.
- Elke keer zelf schilderen en opnieuw binden bewaart een extra kopie van de mesh.
- `concept-026` ("Try three ways") is niet meegenomen.

Bouwen: `blender --command extension build --source-dir click_bind --output-dir dist`. Tekstvoorstellen: `TEKSTVOORSTEL.md`.
