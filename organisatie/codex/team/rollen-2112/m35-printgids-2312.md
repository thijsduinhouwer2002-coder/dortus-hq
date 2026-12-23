# M35: hulppagina "Make Manifold deletes your object" (23 dec)

STATUS: concept. Niet gekeurd, niet geplaatst, niet in Blender nagespeeld, niet in een browser bekeken.
**Keuze:** "blender make manifold deletes object". Adres: `/click-joints/gids/make-manifold-deletes-object/`

## Waarom deze (GEZIEN 23 dec: Google-suggesties en-us, weergaven via StackExchange en YouTube; zoekaantallen onbekend)
| Kandidaat | Vraag | Bestaande antwoorden | Wij |
|---|---|---|---|
| **Make Manifold wist het model** | letterlijke suggestie, 2e bij "make manifold blender"; plus "not working" | [1.569 weergaven, 1 antwoord, niet geaccepteerd](https://blender.stackexchange.com/questions/336152/); noemt de volgorde in de knop niet | niets: woord "non-manifold" stond nergens op de site |
| Non-manifold edges algemeen | veel suggesties; vragen 21.125, 17.376 en 15.768; video 171.091 | veel video's, zware concurrentie | zelfde pagina pakt dit mee |
| STL op verkeerde schaal | vraag 146.909 | 6 antwoorden, geaccepteerd: al opgelost | staat in vrm-to-stl |
| Figuur in delen | video's 576.990 en 491.548 | sterk, veel | Click Cuts-gidsen (vriezer) |
| VRoid of VRM printen | suggesties ja; video's 2.914 en 865 | matig | al 5 gidsen |
| Haar of rok te dun | geen enkele suggestie | - | hoort als stap in deze pagina |

De tip van de anderen is "voeg eerst samen"; de reden staat in de code van 3D Print Toolbox 1.5.0: losse vlakken wissen komt VOOR Merge by Distance.

## Eigen telling (GEZIEN, `m35-telling.py`, zonder Blender)
Open randen ruw en na samenvoegen: D 15.091 en 587, E 10.108 en 2.816, F 10.404 en 628. Haar: D 1 van 31 stukken open, E 14 van 48.

## Proef voor de hoofdchat (5.3 en 4.2), VOOR plaatsing
Toolbox-zip staat op `C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/m35/tb/tb.zip` (van extensions.blender.org, sha256 begint met 3e3121a8).
`C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P <map>/m35-manifold-test.py -- <tb.zip> <D.glb> <E.glb> <F.glb>`
De modellen staan in `C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen`. Met `bewaar=<map>` erachter komt er een .blend om te bekijken.

| Uitslag | Doen |
|---|---|
| A KLOPT NIET (kubus) | niet plaatsen: de uitleg "Why it deletes your faces" is dan fout |
| B2 houdt haar en kleding (bijna 100%) | bij "What we counted" de uitslag van B1 en B2 erbij zetten |
| B2 verliest veel | "The quick fix" punt 4 zegt dat al; zet het cijfer erbij |
| C1 DICHT, HAIR en CLOTH bijna 100% | de zin "We did not test the button, or steps 3 to 6..." vervangen door de uitslag met Blender-versie |
| C1 NIET DICHT | die zin laten staan en stap 5 nakijken |
| C2 verliest meer CLOTH dan C1 | cijfer bij stap 4: dat bewijst waarom dikte nodig is |

Het script is alleen op schrijffouten gecontroleerd (py_compile); een eerste run kan nog een fout geven.

## Plaatsen
- `m35-printgids-2312/m35-printgids.patch` past op site-HEAD d25dcd6. In de sitemap van de werkmap stond om 07:55 al ander, niet gecommit werk (Koreaans): dan `git apply --exclude=sitemap.xml` en de sitemapregel met de hand. Bevat de pagina, gidsenlijst, vrm-to-stl (link), llms.txt en sitemap.
- Kerstregel stopt vanzelf via `sale-2212.js`. Meten: `utm_source=dortus-gids-make-manifold`, Umami `gids-make-manifold`.
- Nagekeken op een lokale kopie: tags sluiten, JSON-LD en sitemap geldig, eigen links en ankers goed, buitenlinks 200.
