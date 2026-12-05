# Keuring blender-gewrichten plakkaart Pro 1.2.16, 05-12-2026 22:11 NL, automatische keurder
Wat ik keurde: commit 19274315f (5695f8e..1927431): KAART.md, architectuur.md, winkel/plak-1.2.16.md, winkel/pro-volgende.md
Akkoord: ja

Dit akkoord geldt alleen voor het vastleggen van deze tekstbestanden. Het is geen akkoord om te plakken of uit te brengen. De plakkaart zegt zelf dat de winkeltekst eerst een ja van Daan nodig heeft.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bevat alleen tekst. Er is geen code en geen zip in de diff. De plakkaart bevat de volgorde, de teksten per winkel (Gumroad, Superhive, itch, BOOTH) en een controle met curl. | Feit | Hoog | Diff gelezen |
| 2 | De plakkaart noemt een code-ja van Daan (#959), e2e-run 47561919455 groen in 4.2.23, 5.2.3 en 5.3.0, en een zip-hash. Dat kan ik niet uit de tekst nakijken. | Vermoeden | Midden | De run zelf en `pro-zip-vast.sh inhoud` met de hash e7340872... |
| 3 | De claim "tested on four VRoid avatars ... one went from 6 to 8" komt overeen met `architectuur.md` en `pro-volgende.md`. Daarin staan F 8 (was 6), Shino 7, D 9, E 8, en "Blender 5.2" staat erbij. | Feit (tekst klopt met tekst) | Midden | `proeven/953-kit/` en de uitslag van maak_kit.sh |
| 4 | De plakkaart zegt dat de e2e nu bouwt met `PRO_VERSIE: "1.2.16"`, en `architectuur.md` zegt dat dit sinds #960 zo staat. Het workflowbestand zit niet in de meegestuurde diff. | Vermoeden | Midden | `git show 1927431 -- .github/workflows/blender-gewrichten-e2e.yml` |
| 5 | De plakkaart houdt zich aan de opdracht: Pro 1.2.16 komt na 1.2.15, saleregels en prijzen blijven ongemoeid, en er staat geen "print tested" of AI in. | Feit | Hoog | Tekst gelezen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers en claims dragen GEZIEN of GOK. Het verkoopeffect staat als GOK. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | `architectuur.md` is bijgewerkt (versie in de e2e, 1.2.16 = code 8facd57). De #953-onderdelen staan er al in en zeggen nog "nog niet uitgebracht", wat tot het plakken klopt. | Feit | Midden | architectuur.md bijgewerkt |
| 3 | `KAART.md` zegt bij 1.2.15 tegelijk "live za 5 dec 08:45" en "nog niet uitgebracht". Dat spreekt elkaar tegen. | Feit | Hoog | Kaart klopt met de stand |
| 4 | Geen tests aangepast, en er staan geen persoonsgegevens, sleutels of wachtwoorden in. Winkel-URL's en avatarnamen zijn openbaar. | Feit | Hoog | Tests niet aangepast; geen persoonsgegevens |
| 5 | De plakkaart is 113 regels. `architectuur.md` is waarschijnlijk veel langer dan 400 regels, maar dat kan ik uit de diff niet tellen. | Vermoeden | Laag | `wc -l architectuur.md` |
| 6 | De zip komt nergens in de repo, volgens het besluit van Thijs van 15 nov. | Feit | Hoog | Besluit 15 nov |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | "Each leg is now always its own part" is een sterke belofte. De tests dekken vier avatars in 5.2 en in 4.2 en 5.3 alleen avatar D. Een koper met een vijfde avatar kan het anders ervaren. | "Tested on four avatars" laten staan en "always" vervangen door "should", of "in our tests" ervoor zetten. | Klein |
| 2 | "Glue this joint" is voor een koper vaag: wat moet hij lijmen, en waar staat dat? | Een halve zin erbij: "print both parts and glue them flat". | Klein |
| 3 | Het eerste Gumroad-punt is lang en dicht (drie bijzinnen in één punt). | Splitsen in twee korte punten, zoals het Superhive-blok al doet. | Klein |
| 4 | De datum "6 Dec 2026" staat vast terwijl plakken op een andere dag kan. De plakkaart waarschuwt hier zelf voor. | Een vaste stap "datum van vandaag" vóór 2a. | Klein |

## Deel C: is het goed genoeg?
Ik zie alleen tekst. Er is geen beeld, en ik heb geen concurrentpagina naast de tekst gelegd. Daarom geef ik geen cijfers. Een cijfer zonder vergelijking zou verzonnen zijn. De winkeltekst is dus nog niet goedgekeurd.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Alleen tekst. Daan moet de pagina na het plakken naast de beste concurrent leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Zelfde reden. De tekst is wel concreet en eerlijk over wat er getest is. |
| Zou Thijs er trots op zijn? | Geen cijfer | Hangt af van de keuring door Daan op de tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Plakken pas na een ja van Daan op deze tekst. De plakkaart zegt dit zelf; het blijft staan als voorwaarde.
2. `KAART.md`: haal "nog niet uitgebracht" weg bij Pro 1.2.15, want het staat live.
3. Controleer dat de workflow `PRO_VERSIE` echt op 1.2.16 staat. Zo niet, dan klopt de zin in de plakkaart over het e2e-artefact niet.
4. Verzacht "always" in de winkeltekst en leg "glue this joint" uit (deel C, punt 1 en 2).
5. Controleer de regelaantallen van `architectuur.md`, en splits het bestand als het ruim boven 400 regels zit.

---
Automatische keurder, model `claude-sonnet-5-5`, 30905 tokens in, 5499 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
