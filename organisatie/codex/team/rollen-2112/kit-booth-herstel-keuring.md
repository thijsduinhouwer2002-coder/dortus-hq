# Keuring rok en ellebogen van gratis kit D, di 22 dec 2026 02:02 NL, aparte keurder
Wat ik keurde: de sitewijziging in de losse worktree `site-rok` (basis 07ac5c4), de vijf zips van 22 dec en `kit-booth-herstel.md`. Niets geplaatst, niets aangepast.

| Onderdeel | Akkoord | Kort |
|---|---|---|
| A. Sitewijziging | **nee** | De twee pagina's zijn goed en mogen zo live. Een derde pagina zegt nog dat de rok korter is. |
| B. Vijf zips | **ja** | Alleen README.txt verschilt, en de nieuwe README klopt. |
| C. Kaart | **nee** | Gumroad, GitHub en BOOTH: zinnen goed. Printables: de nieuwe zin spreekt de eigen stap erna tegen. De README in drie GitHub-zips is nog fout. |

## Moet (blokkeert akkoord)

**A**
1. `ja/avatar/gids/vroid-figure-after-pixivfactory/index.html`, regel 189, nu ook live (GEZIEN met curl). Daar staat: `無料キットは 1.2.25 より前に作ったもので、スカートは元のアバターより短くなっています。` (de gratis kit is van voor 1.2.25 en de rok is korter). Dat is dezelfde fout. Haal deze zin weg, of vervang hem door bijvoorbeeld `無料キットにもスカートが入っています（胴体パーツと一体です）。` De rest van die regel kan blijven.

**C**
2. Printables: de nieuwe rokzin zegt `The pictures show an earlier version with shorts`, maar de kaart laat `exploded.jpg` in dezelfde beurt vervangen door een beeld met rok. Dan klopt "The pictures" niet meer. Maak van het vervangen van `exploded.jpg` een vaste stap (nu staat er "kan"), want de README zegt `exploded.jpg shows exactly what is in the kit` en het beeld dat er nu staat toont de korte broek. Maak de zin dan: `The first two pictures show an earlier version with shorts; exploded.jpg and the files here have the skirt.`
3. GitHub: maak de drie zips opnieuw met de goede README en zet dat als vaste stap met een eigenaar op de kaart. `AvatarSample_D_free_poseable_figure_30cm.zip` en `AvatarSample_D_fit_test.zip` zeggen nog dat de rokpanelen weg zijn en ellebogen 0 tot 135° gaan; `AvatarSample_D_print_kit_30cm.zip` heeft alleen de ellebogen fout. Tot dat klaar is, spreekt de README in de download de nieuwe tekst op dortus.com, Gumroad en GitHub tegen. De teksten hoeven daar niet op te wachten, de fout is pas weg als de zips vervangen zijn. Controleer net als bij B dat alleen README.txt verschilt.

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | De romp van 15 dec en die van 16 dec zelf uit de 3MF in de zips getekend, voor en achter. Beide hebben een hele plooirok. Vooraan boven elk been ontbreekt een hap zoom, achter is de zoom heel. | feit | hoog |
| 2 | De rok zit echt vast: beide rompen zijn één samenhangend stuk. | feit | hoog |
| 3 | Engelse pagina geeft de GitHub-zip. De romp daarin is byte voor byte de losse romp van 16 dec. Nieuwe zin klopt. | feit | hoog |
| 4 | Japanse pagina geeft eerst BOOTH (nog 15 dec, aan de groottes te zien), dan GitHub (16 dec). De rokzin klopt bij beide. | feit | hoog |
| 5 | "The picture above" en 上の画像 kloppen: op beide pagina's staat één beeld, boven deze alinea, en het toont de korte broek. | feit | hoog |
| 6 | Verder is er niets veranderd: twee bestanden, elk één regel. De live pagina's zijn gelijk aan de basis van de worktree. | feit | hoog |
| 7 | Ellebogen staan op de hele site goed (ongeveer 130°). De gidsen noemen "two small notches" in de zoom, dat past bij de romp. | feit | hoog |
| 8 | Zips: 37 van 38 bestanden per sha256 gelijk, alleen README.txt anders, in alle vijf dezelfde README. Namen, volgorde, groottes en sha256 op de kaart kloppen, geen zip is stuk. | feit | hoog |
| 9 | README: alleen de twee elleboogregels en de rokzin zijn anders. `exploded.jpg` in zip 5 is gelijk aan die van GitHub en toont de rok met de happen. | feit | hoog |
| 10 | "About 130°" past bij de meting: eerste botsing buiten het gewricht bij 130°. Dat is een meting op de computer, geen bewezen veilig bereik. | feit | hoog |
| 11 | Oude zinnen staan letterlijk live: Gumroad, GitHub (beide), Printables (rokzin en alle vier uit de tabel) en BOOTH. | feit | hoog |
| 12 | GitHub: alle 15 bestanden gelijk aan de map van 16 dec. Printables: romp is die van 15 dec (3.795.301 bytes). Kaart klopt. | feit | hoog |
| 13 | Gumroad: beide covers tonen de korte broek, zin klopt. Dat de knop naar GitHub leidt heb ik niet gezien, dat komt uit de plaatsrij. | derden | midden |
| 14 | Thangs en Cults3D gaven met curl 403. Niet gekeurd, daar staat waarschijnlijk dezelfde fout. | vermoeden | midden |

## Deel B: onze regels
Geen persoonsgegevens, geen belofte dat het past of klikt, "we did not print" blijft staan. De vervanging van "the whole figure in one click" op Printables volgt de claimlijst (A1).

## Deel C: zinnen die een klant leest
| Zin | Cijfer | Waarom |
|---|---|---|
| dortus.com Engels | 8 | Kort, gewoon Engels, zegt eerlijk dat het beeld ouder is |
| dortus.com Japans | 8 | Natuurlijk en duidelijk |
| README in de zips | 8 | Duidelijk, verwijst naar het goede beeld |
| BOOTH rokzin, updateregel en regel over de beelden | 8 | Natuurlijk Japans, klopt na het vervangen van de zips |
| Gumroad | 8 | Zelfde zin als op de site, klopt bij beide covers |
| GitHub, twee zinnen | 8 | Klopt bij de delen, beeld daar toont de rok al |
| Printables rokzin | 5 | Klopt niet meer zodra `exploded.jpg` vervangen is (moet 2) |

## Kan (mag later)
- Japanse pagina en BOOTH: `現在のSTL` mag `現在のデータ` worden. Op BOOTH is de romp met de rok een 3MF, geen STL.
- Tot de zips op BOOTH vervangen zijn, noemt de Japanse pagina nek 15° en heupen 60°, terwijl de README in de BOOTH-zip van 15 dec nek 20° en linkerheup 56° zegt. Dat was al zo en lost op met stap 2 van de kaart.
- Cults3D: `los/AvatarSample_D_fit_test.zip` van 16 dec heeft ook de oude README. Pas gebruiken na moet 3.
- Printables: de regel bovenaan blijft "Updated 15 Dec 2026". Zet er de updateregel uit `2026-12-16-kit-d-uploads.md` deel 3 bij, met de juiste dag.
- De kaart verwijst bij dortus.com naar "de stand onderaan", maar die staat er niet.
- Knieën: de meting vond de eerste botsing bij 134°, overal staat 135°. Klein, buiten deze opdracht.
