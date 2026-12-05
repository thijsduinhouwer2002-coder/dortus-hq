# Keuring blender-gewrichten, leverkit-README (#943), 05-12-2026, automatische keurder
Wat ik keurde: commit 3769b6784 (bereik 4af2260..3769b67): `levering/maak_kit.py`, `proeven/932-kit/voorbeeld_README.txt`, `KAART.md`, `architectuur.md`
Akkoord: nee

Ik zie alleen tekst. De tekst van Daan #942 zelf heb ik niet gekregen. Ik toets dus tegen wat de commit en de KAART daarover zeggen.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Er staat nu een deel "Putting it together" in de README, alleen met de soorten gewrichten die in de kit zitten. Het voorbeeld voor AvatarSample_D toont het, met 3 kogels en 6 scharnieren. | Feit (uit de diff) | hoog | Niets nodig. |
| 2 | Het voorbeeld lijkt de uitvoer van het script, maar geen log laat zien dat het script erop gedraaid is. | Vermoeden | midden | Het script draaien op D en het resultaat vergelijken met `voorbeeld_README.txt`. |
| 3 | `klantreden()` is nergens aangetoond. Het voorbeeld zegt "Nothing was skipped", dus dat pad draaide niet. `re.match` wordt gebruikt, maar `import re` staat niet in de diff. | Vermoeden | midden | Het script draaien op AvatarSample_E of F en de "Skipped"-regels lezen. Daarnaast `grep "^import re"` in `maak_kit.py`. |
| 4 | "too close to another joint" wordt in klantentaal "the upper arm is too thin". Dat is een andere oorzaak, dus de klant krijgt mogelijk een onjuiste uitleg. | Feit (uit de code) | hoog | Kijken of die reden in `figuur.regel` echt voorkomt, en de tekst eerlijk maken. |
| 5 | Het getal van de snippers (717) is vervangen door een zin zonder getal die naar `exploded.jpg` verwijst. | Feit | hoog | Niets nodig. |
| 6 | De bestandenlijst gebruikt `sorted(stl)`. Het voorbeeld toont kale namen. Als `stl` volledige paden bevat, staan die paden in de README. | Vermoeden | midden | Run op D bekijken, of kijken wat `stl` bevat. |
| 7 | De leverregel uit #942 staat in KAART.md maar wordt niet door het script afgedwongen. Een kit van F of Shino gaat dus alleen terug als iemand het opmerkt. | Feit | hoog | Een regel in `maak_kit.sh` die bij nek plus schouder weg of bij samengegroeide delen stopt. Dit is een kan, want de KAART zegt dat een mens kijkt. |
| 8 | "Start at the body", "head goes on last" en de beschrijving van het scharnier (tong, neusjes, veren door de zaagsnede) komen uit de architectuur of zijn eigen aanname. Het scharnierdeel van de architectuur is in mijn tekst afgekapt. | Vermoeden | laag | Een proefmontage met een echte print, of de scharnierbeschrijving naast `architectuur.md` leggen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. Er is ook geen test toegevoegd voor `in_elkaar` of `klantreden`. | Feit | hoog | Tests niet aangepast om te slagen: geschonden is het niet. Aanbevolen is een kleine toets met de uitslag van E. |
| 2 | `architectuur.md` en KAART.md zijn bijgewerkt en beschrijven beide functies en de leverregel. | Feit | hoog | architectuur.md bijgewerkt: voldaan. |
| 3 | `maak_kit.py` is met ±63 regels gegroeid. De totale lengte kan ik niet zien. | Vermoeden | midden | Bestanden onder ±400 regels: `wc -l` laten bevestigen. |
| 4 | Er staan geen persoonsgegevens of sleutels in de diff of het voorbeeld. | Feit | hoog | Geen persoonsgegevens: voldaan. |
| 5 | De nieuwe tekst heeft geen nieuwe meetcijfers. Het getal 0,85 komt uit het eigen ontwerp. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK: voldaan. |
| 6 | De README belooft nergens dat het "klikt" en zegt dat de klant bij te strak de fit test moet printen. De zin "That narrow rim is what keeps the ball in" is wel een functiebewering. Er is nog geen echte print van dit gewricht. | Vermoeden | midden | De handmatige printproef staat nog open. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De klant krijgt alleen een lijst met losse bestandsnamen. Welk deel op welk deel past (bijvoorbeeld Body_left_upper_arm op Body_torso) staat er niet bij. | Per gewricht één regel: "Body_torso + Body_left_upper_arm: ball joint". | klein |
| 2 | Of `exploded.jpg` de delen nummert of benoemt, kan ik niet zien. Zonder labels moet de klant raden welk deel welk is. | Nummers of namen op het plaatje, gelijk aan de bestandsnamen. | midden |
| 3 | "Takes firm, even pressure" en "Don't force it: a part can break" staan dicht bij elkaar en spreken elkaar half tegen. | Eén duidelijke maat voor wat nog normaal is, en wanneer je moet stoppen. | klein |
| 4 | De montage is alleen tekst, zonder plaatje per gewrichtssoort. Een klein plaatje of foto van een tong in de sleuf en een kogel voor de opening zou veel verduidelijken. | Twee kleine plaatjes in de zip. | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Ik zie alleen tekst en geen `exploded.jpg`. Er is geen concurrentvoorbeeld naast gelegd. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Idem. Een mens moet een echte kit met README en `exploded.jpg` bekijken. |
| Zou Thijs er trots op zijn? | niet te geven | Idem. |

Deze cijfers tellen niet mee in mijn oordeel. Het nee komt alleen uit de moet hieronder.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Laat zien dat `klantreden` werkt op een echte overslag (E of F). Plak de "Skipped"-regels uit de README of voeg een toets toe, en controleer dat `import re` bovenaan `maak_kit.py` staat. Dit is Daan #942 moet 2 en tot nu toe nergens gezien. Een ontbrekende import zou elke kit met een overgeslagen gewricht laten mislukken.

**Kan**
1. Maak de reden bij "too close to another joint" eerlijk, want de arm is dan niet "too thin".
2. Voeg een kleine toets toe voor `in_elkaar` en `klantreden`.
3. Laat de leverregel van #942 door het script afdwingen of waarschuwen.
4. Controleer de lengte van `maak_kit.py` (±400 regels) en wat `sorted(stl)` precies toont.
5. Voeg een koppeltabel en labels op `exploded.jpg` toe, en maak de zin over druk en forceren consistent (Deel C 1 tot 3).
6. Laat Daan of Iris de README en `exploded.jpg` van een echte kit beoordelen. De print van een gewricht en de montagevolgorde zijn nog niet bewezen.

---
Automatische keurder, model `claude-sonnet-5-5`, 25798 tokens in, 8793 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
