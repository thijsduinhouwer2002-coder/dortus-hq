# Keuring download-upsell (bon en Content-pagina gratis Click Joints), 2026-12-11, aparte keurder (agent, niet de maker)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-download-upsell.md` (2 regels Engelse tekst, 3 plekken). Bronnen: `commercie/geplaatst.md` r. 98, 102, 108, 144, 155, 483; `commercie/plaatsrij/2026-12-11-pro-demo.md` en de keuring ervan; curl 11 dec op de Gumroad-pagina's Pro en gratis, itch click-joints, itch-docs creators/pricing, dortus.com/click-joints; `meters/bronnen.py`; `check.py`.
Akkoord: ja

## Deel A: doet het wat beloofd is?
(opdracht hoofdchat: 2 tot 3 regels, droom eerst, Pro-demo-zin, link met utm gumroad-download of itch-download, CJT[code staat bij Thijs] alleen als geldig voor iedereen, veld per winkel nagegaan)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Twee regels, eerste regel begint met het beeld ("Picture your whole character as a figure you can pose"), daarna pas wat Pro doet en de prijs. Droom eerst: ja. | feit | hoog | tekst |
| A2 | Pro-demo-zin: letterlijk gelijk aan de gekeurde zin die live staat op itch en Gumroad gratis (curl 11 dec: "Pro demo" en "pictures of Pro on your own figure, free" op beide pagina's), alleen "Pro" vervangen door "it" omdat Pro net genoemd is. Goed. | feit | hoog | curl, keuring pro-demo (nakeuring ja) |
| A3 | Links: alle drie (`utm_source=gumroad-download&utm_medium=receipt`, `...&utm_medium=content`, `utm_source=itch-download&utm_medium=download-page`) geven HTTP 200 op de Pro-pagina. Bronnen `gumroad-download` en `itch-download` staan in `meters/bronnen.py` r. 43 en 44; `verkopen.csv` heeft een kolom utm_medium, dus bon tegen Content-pagina is te scheiden. | feit | hoog | curl, bronnen.py, kop verkopen.csv |
| A4 | Prijs "$19 once": curl op de Pro-pagina toont "Pro Personal ($19)" en geen terugkerende betaling (geen recurrence/abonnement in de pagina). Klopt. | feit | hoog | curl Pro-pagina |
| A5 | CJT[code staat bij Thijs] weglaten is juist: aangemaakt als 1 gebruik, bedankje voor de Mixamo-koper (`geplaatst.md` r. 483, mail everret-019). In een bon voor iedereen zou de eerste de code opmaken en zou de koper voor wie hij bedoeld is hem kwijt zijn. | feit | hoog | geplaatst.md 10 dec 18:50, scorebord: 1 gebruik |
| A6 | Gumroad, Receipt, Custom message: bestaat en is in gebruik sinds 27 nov ("Changes saved", `geplaatst.md` r. 108). Nagegaan, niet gegokt. | feit | hoog | geplaatst.md 27 nov 18:45 |
| A7 | Gumroad Content-tab: de kaart onderbouwt het tekstveld met r. 144 (30 nov, zip vervangen). Dat bewijst alleen dat er bestanden staan. Sterker bewijs staat in r. 98: bij Click Cuts staat "Content: zip plus de Docs-tekst", dus tekst naast bestanden in de Content-tab werkt op Gumroad. Conclusie van de kaart klopt; de bron kan beter. | feit | hoog | geplaatst.md r. 98 |
| A8 | itch: curl 11 dec toont `direct_download_btn` en `click_joints_direct-0.1.9.zip` op de pagina, dus geen tussenpagina. De itch-docs (creators/pricing, curl) noemen bij "$0 or Donate" alleen het betaalvenster met "No thanks, just take me to the downloads"; een eigen tekstveld voor een download- of bedankpagina vond ik ook niet in de docs (ook niet in creators/faq en getting-started). De kaart gokt niet en laat de hoofdchat op de bewerkpagina kijken. Juist. | feit | hoog | curl itch en docs |
| A9 | De kaart zegt "Op dat moment zien ze nu op Gumroad hooguit één oude Pro-zin in de bon". Wat de downloader vóór de download ziet, staat er niet: de gratis Gumroad-pagina zelf heeft al de Pro-alinea en de Pro-demo-zin (curl). De bewering gaat over na de download en klopt dan; alleen de huidige inhoud van bon en Content-pagina is niet te lezen (achter inloggen), wat de kaart eerlijk zegt. | feit | midden | curl gratis-pagina |
| A10 | Kop "De tekst (Engels, 3 regels)" terwijl het er 2 zijn (en de kaart verderop "de twee regels" zegt). Klein, maar de hoofdchat kan denken dat er een regel mist. | feit | hoog | kaart r. 13 |
| A11 | De kaart noemt `meters/bronnen.md` voor de bronnen; ze staan in `meters/bronnen.py` (en die wijziging is nog niet gecommit volgens git status). | feit | hoog | grep, git status |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | "places the joints and hinges for you" is de vaste goedgekeurde formulering (ook in `2026-12-10-social-film.md`). Geen "print tested", geen "clicks", niet beweerd dat wij printten. | feit | hoog | regel 5 |
| B2 | Geen v1.3-functie (geen pin, dubbele knie, graden, elastiek). Geen AI in de tekst. | feit | hoog | masterplan, regel 5 |
| B3 | thijs@dortus.com is het zakelijke adres, staat al op dortus.com, itch en Gumroad en in de bon van 27 nov. Geen persoonsgegevens. `check.py` op de kaart: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B4 | Pro-tekst alleen in de gratis versie op eigen winkels (Gumroad, itch), niet op extensions.blender.org. Mag. | feit | hoog | CLAUDE.md, regel 6.1 en 6.3 Extensions |
| B5 | "Picture your whole character as a figure you can pose" samen met "places the joints and hinges for you" kan lezen als: alle gewrichten automatisch. In onze proeven krijgen Meshy-figuren 1 tot 2 van 7 gewrichten en kreeg de Mixamo-koper er 2. De tweede regel ("Not sure it works on your character?") vangt de twijfel op en de vaste formulering is eerder zo goedgekeurd, dus geen blokkade. | vermoeden (lezing) | midden | regel 5, beloof niet meer dan getest |
| B6 | Tekst gaat onder de naam van Thijs naar buiten; plaatsen doet de hoofdchat na deze keuring. Geen prijsnieuwigheid ($19 staat al live), dus geen keuring door Daan of Lotte nodig voor de prijs. | feit | hoog | regel 4, CLAUDE.md Keuren |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Iemand die net gratis downloadde krijgt één beeld, één prijs en één antwoord op de grootste twijfel ("werkt het op mijn personage?"). Kort genoeg voor een bon. | niets nodig | klein |
| C2 | De bon en de Content-pagina zijn blijvend: een prijs erin veroudert bij een sale of prijswijziging, en niemand denkt eraan dat hij in de bon staat. | Op de kaart noteren dat "$19" in bon en Content-pagina meegaat bij elke prijs- of salewijziging (of de prijs weglaten). | klein |
| C3 | Na de bon van 27 nov stond er in die periode een sale met CYBER25 (tot 1 dec). Als de oude Pro-zin in de bon nog een CYBER25-link of "25% off" bevat, ziet elke downloader een verlopen aanbod. De kaart vervangt die zin, dus het lost zich op; wel even nakijken bij het plakken. | Hoofdchat kijkt bij het plakken of er nog CYBER25 of een saleregel in de bon staat en haalt die weg. | klein |
| C4 | Op de Content-pagina komt de tekst boven de zip. Wie alleen de zip wil, moet eerst langs de tekst. Twee regels is kort genoeg, maar onder de zip zou de download voorop blijven. | Overweeg: zip eerst, tekst eronder. Mag ook zo blijven; de meting zegt het. | klein |
| C5 | Het advies om itch niet naar "$0 or Donate" te zetten is redelijk: elke gratis downloader krijgt dan een extra betaalvenster (docs: eerst het venster, dan pas "No thanks"), dat kost downloads, en een tekstveld op die pagina is niet zeker. De itch-pagina zelf heeft al de Pro-alinea, twee Pro-links (`itch-free`, `itch-free-gif`) en de Pro-demo-zin (curl). | niets nodig | klein |

## Deel C: is het goed genoeg?
Geen beeld, dus geen blinde test.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, droom eerst, één knop-link, en het risico weggenomen met een gratis demo. Vergeleken met de bedank-upsells bij de beste Gumroad-makers (één regel "liked this? the full version does X", één link) zit dit op dat niveau, met de demo als extra. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ik zou op de link klikken of mijn model mailen; de demo-zin is het sterkste deel. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, kort, zijn eigen stem, geen verzonnen beloftes. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, of bij het plakken)
1. Kop r. 13 "3 regels" veranderen in "2 regels" (A10).
2. `meters/bronnen.md` op de kaart veranderen in `meters/bronnen.py`, en zorgen dat de wijziging in `bronnen.py` (r. 42 tot 44) mee gecommit wordt (A11).
3. Bron voor het Content-tekstveld: verwijzen naar `geplaatst.md` r. 98 (Click Cuts, zip plus Docs-tekst) in plaats van alleen r. 144 (A7).
4. Op de kaart: "$19" in bon en Content-pagina meenemen bij elke prijs- of salewijziging (C2).
5. Bij het plakken in de bon nakijken of er nog een verlopen CYBER25- of saleregel staat (C3).
6. Eventueel de tekst onder de zip in plaats van erboven (C4); of zo laten en meten.
7. Wil je B5 helemaal dichtzetten: "places most of the joints and hinges for you" of de zin uit de film "A joint that doesn't fit is skipped, and the panel tells you why." Niet nodig voor akkoord.
