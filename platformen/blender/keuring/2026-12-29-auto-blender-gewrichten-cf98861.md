# Keuring blender-gewrichten (Click Joints Pro, fix na 1.2.33), 29-12-2026 01:57 NL, automatische keurder
Wat ik keurde: commit cf98861e8 (d2f2486..cf98861), bestanden `betaald/rig.py` en `e2e/toetsen_meer_figuren.py`, alleen als tekst gelezen
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commitbeschrijving: na een fout geen eerdere delen van de koper weghalen, en het model weer kiezen. De Pro-akkoorden in `ontwerp.md` lopen tot 1.2.8, deze fix valt er dus niet onder.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `alles_terug` zoekt nieuwe objecten nu op `as_pointer()` in plaats van op naam. Een door `noem_delen` hernoemd deel telt dus niet meer als nieuw. | Feit (uit de diff) | Hoog | Groene run van `toetsen_meer_figuren.py` in 4.2, 5.2 en 5.3 |
| 2 | Het model wordt weer gekozen: selectie per object wordt hersteld en `active` wordt teruggezet. Er is een nieuwe check bij. | Feit | Hoog | Dezelfde run, check "het model is weer gekozen" |
| 3 | `herstel(context)` staat nu in `try/finally`, dus `alles_terug` draait ook als `herstel` zelf faalt. | Feit | Hoog | Alleen te zien in de code |
| 4 | Als de knop vóór de fout het actieve object zelf verwijdert, kan `objects.active = actief` een ReferenceError geven. Die verbergt dan de echte fout. | Vermoeden | Laag | Een toets waarin het actieve object tijdens de knop verdwijnt |
| 5 | Een pointer van een object dat tijdens de knop is verwijderd kan door een nieuw object hergebruikt worden. Zo'n object zou dan niet worden opgeruimd. | Vermoeden | Laag | Een toets die objecten tijdens de knop verwijdert en weer aanmaakt |
| 6 | De nieuwe toets gebruikt `stuk`, `figuur`, `kies`, `P` en `er` uit de rest van het bestand, en vangt alleen `RuntimeError`. Gooit `stuk` iets anders, dan stopt de toets zelf. | Vermoeden | Midden | Het groene of rode log van de e2e-run |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets bijgekomen en er is niets versoepeld. De bestaande check op rig en model blijft staan. | Feit | Hoog | Tests niet aangepast om te slagen: in orde |
| 2 | `rig.py` is al ruim over de 1200 regels (de hunk begint bij regel 1050 en loopt tot 1278). Deze wijziging maakt hem nog langer. | Feit | Hoog | Bestanden onder ±400 regels: al eerder overschreden, hier niet verbeterd |
| 3 | Er is geen wijziging in `architectuur.md` of de Pro-changelog. Het is een interne foutafhandeling, maar de gebruiker merkt wel dat zijn delen blijven staan. | Vermoeden | Laag | architectuur.md bijgewerkt: eventueel een regel over `onthoud_alles` |
| 4 | Geen persoonsgegevens, sleutels of cijfers zonder bron in de wijziging. | Feit | Hoog | In orde |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen. De winst is dat een koper bij een fout zijn eigen delen houdt en het model weer gekozen ziet. Dat is fijn, maar ik kan het niet beoordelen. | Een regel in de Pro-changelog in gebruikerstaal, bijvoorbeeld "After an error your own parts stay put" | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, winkeltekst of nieuw uiterlijk. Ik geef geen cijfers, want ik heb niets gezien om mee te vergelijken. De blinde test geldt hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
Moet:
- Geen.

Kan:
- Vang in `alles_terug` een ReferenceError op voor `actief`, of controleer of het object nog bestaat (A4).
- Splits `rig.py`, dat ver boven de ±400 regels zit (B2).
- Zet een regel in `architectuur.md` en de Pro-changelog (B3, C1).
- Controleer in het log van de e2e-run dat de nieuwe check "de N eerdere delen van de koper bestaan nog" echt draait en slaagt in alle drie de Blender-versies (A6). Dit oordeel berust op het lezen van de diff.

---
Automatische keurder, model `claude-sonnet-5-5`, 21076 tokens in, 3518 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
