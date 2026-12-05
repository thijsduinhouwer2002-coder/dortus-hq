# Keuring blender-gewrichten keuring #942 (leverkit proef A), 05-12-2026 16:58 NL, automatische keurder
Wat ik keurde: commit 48a86f0 (bereik 9ee064e..48a86f0), alleen `producten/blender-gewrichten/keuring/942/keuring.md`
Akkoord: ja

Dit is alleen een keuringsbestand. Er verandert niets aan de add-on, de kit of een winkelpagina. Mijn "ja" gaat over dat bestand en vervangt het "nee" van Daan over de kit niet. De kit blijft niet leverbaar tot de vier moet-punten in dat bestand zijn opgelost.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het bestand volgt het formulier: kop, Akkoord, deel A, B en C, antwoord op de vragen, moet en kan. "Akkoord: nee" klopt met de vier moet-punten. | feit | hoog | |
| 2 | De bevindingen over beelden D, E, F en Shino (aantal delen, overgeslagen gewrichten) kan ik niet nalopen: ik zie geen beelden en geen `uitslag.json`. | vermoeden | midden | De vier `exploded.jpg` en `uitslag.json` van proef A bekijken |
| 3 | De regel "nek en schouder weg: eerst opnieuw op 40 cm proberen" volgt uit de Gumroad-belofte "where your avatar has room". Het bestand zegt zelf dat dit nog uitgeprobeerd moet worden op E. | feit | midden | Eén run op E met 40 cm |
| 4 | Het bestand noemt Gumroad-tekst, `maak_kit.py` en README. Die staan niet in deze wijziging, dus ik kan niet nagaan of de aangehaalde zinnen echt zo in de bron staan. | vermoeden | midden | `voorbeeld_README.txt` en `commercie/kansen/avatar-kit-dienst.md` bij commit a2ab137 |
| 5 | De commitregel noemt ook "S6 ItsGuusy ja (#941)". Daar zit geen bestand bij in deze wijziging. | vermoeden | laag | De keuring van #941 of het bericht daarover |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | feit | hoog | geen persoonsgegevens |
| 2 | Er zijn geen tests of code aangepast; het is één nieuw markdown-bestand van 59 regels. | feit | hoog | tests niet aanpassen, ±400 regels |
| 3 | `architectuur.md` hoeft niet bij te werken, want er is geen codewijziging. | feit | hoog | architectuur.md bijgewerkt |
| 4 | Het bestand zegt dat `maak_kit.py` 226 regels heeft. Dat bestand zit niet in deze wijziging. | vermoeden | midden | `wc -l levering/maak_kit.py` |
| 5 | Onderaan staat een los zinnetje over curl en WebFetch, kopieerd uit de keuringsinstructie. Dat hoort niet in een keuring. | feit | hoog | formulier |
| 6 | Op de Akkoord-regel staat tekst achter "nee". Het formulier vraagt alleen "ja" of "nee". | feit | hoog | formulier |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. De kopersbevindingen van Daan (README, "Skipped"-redenen, namen in het beeld) kan ik niet zelf beoordelen. De moeite-inschattingen ("klein" voor 2, 3 en 4) lijken redelijk.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Daan wil bij elke overgeslagen schouder of nek een aanbod "reply and we make the kit again at 40 cm". Dat is een belofte, en de uitkomst staat nog niet vast. | Eerst op E bewijzen dat 40 cm werkt, dan pas in de tekst zetten | klein |
| 2 | De leverregel is een vast stappenplan en geeft een koper dus een duidelijke verwachting. | Zet hem ook in de mail aan de koper, niet alleen in KAART | klein |

## Deel C: is het goed genoeg?
Niet van toepassing op dit bestand: er is geen beeld, spel of winkeltekst voor een klant. Ik geef geen cijfers. Daans cijfers (drie keer 7, dus onder 8) blijven staan en horen bij de kit, niet bij dit bestand.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- Haal het losse curl/WebFetch-zinnetje onderaan weg en zet het Akkoord-commentaar op een aparte regel.
- Moet 3 in het bestand ("we make" naar "we'll make") is smaak. Zet het bij kan, anders blokkeert een komma de kit.
- Verwijs bij de beelden en `uitslag.json` met een pad of link, zodat een volgende keurder de bevindingen kan nalopen.
- Voeg `wc -l` of een link toe bij de regelcount van `maak_kit.py`.
- Controleer of de keuring van #941 (S6 ItsGuusy) ergens anders staat, want hij zit niet in deze wijziging.

---
Automatische keurder, model `claude-sonnet-5-5`, 21224 tokens in, 3702 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
