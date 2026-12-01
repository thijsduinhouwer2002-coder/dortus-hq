# Keuring blender-gewrichten controle-kassa Pro-link, 02-12-2026, automatische keurder
Wat ik keurde: commits f39ae55..534371a (534371a5a), bestanden `producten/blender-gewrichten/winkel/controle-kassa.js` en `controle-na-sale.sh`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht (#752 en opmerking 2 van Daan in #762) zie ik niet zelf. Ik toets tegen de commitbericht-belofte: "kijkt met Playwright of de Pro-link nog op Personal landt".

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script opent de Pro-link met `option=` op een telefoonscherm en eist dat "I want this!" zichtbaar is en "Choose an option" niet. Dat past bij de belofte. | Feit (uit de code) | hoog | Een run in het log met de regel GOED of FOUT. |
| 2 | Het script is in deze wijziging nergens gedraaid. Er staat geen uitvoer of run bij. | Feit | hoog | Een logregel `GOED Kassa Pro-link ...` met een prijs. |
| 3 | Als de pagina traag laadt of Gumroad de headless browser blokkeert, vangt `.catch` de time-out stil af. Dan zijn beide tellers 0 en meldt het script FOUT met de tekst "klopt de variant Personal nog?". Dat kan een vals alarm zijn. | Vermoeden | midden | Een run waarbij de pagina niet laadt, of een draai vanaf een CI-runner. |
| 4 | Of de knoptekst "I want this!" op Gumroad exact zo staat, is uit de tekst niet te halen. Het script gaat ervan uit. | Vermoeden | midden | Een GOED-run tegen de echte pagina. |
| 5 | Als alle regels geladen zijn en de variant hernoemd is, valt het script terug op "Choose an option" en geeft het FOUT met exitcode 1. Dat is de bedoelde bewaking. | Feit (uit de code) | hoog | Een proef met een bewust foute optiecode. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests aangepast om te slagen. Er zijn alleen een nieuw controlescript en een aanroep ervan toegevoegd. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Beide bestanden zijn ver onder 400 regels (34 regels nieuw, 6 regels erbij). | Feit | hoog | Bestandsgrootte |
| 3 | `architectuur.md` is niet bijgewerkt. Dit is winkelcontrole en geen productcode, dus ik tel het niet als overtreding. | Feit | midden | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden. De optiecode staat in een openbare winkellink en is geen geheim. | Feit | hoog | Geen persoonsgegevens |
| 5 | Het script meldt een prijs, maar die komt uit de live pagina en wordt niet als cijfer beweerd. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | `controle-na-sale.sh` gebruikt `$HIER`. In de getoonde regels is niet te zien of die variabele elders in het script gezet wordt. | Vermoeden | midden | Werkt het script echt |
| 7 | De check `node -e "require('playwright')"` draait vanuit de huidige map, terwijl `controle-kassa.js` vanuit zijn eigen map zoekt. Beide kunnen verschillen. | Vermoeden | laag | Werkt het script echt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Dit is een intern controlescript. Een koper ziet het niet, dus er is niets te spelen of te zien.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Bij een time-out of blokkade meldt het script nu dat de variant Personal niet klopt. Dat stuurt de beheerder het verkeerde spoor op. | Onderscheid maken tussen "pagina niet geladen" en "variant fout". | klein |
| 2 | Zonder node met Playwright geeft het script alleen WACHT en gaat het door. De bewaking valt dan ongemerkt weg. | WACHT een duidelijk zichtbare waarschuwing maken in de eindmelding. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, video, winkeltekst, spel of site die een klant te zien krijgt. Er zijn geen cijfers gegeven en geen blinde test nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Draai het script één keer en zet de uitvoerregel in het bericht. Zo is gezien dat het werkt (feit in plaats van vermoeden).
2. Controleer dat `$HIER` bovenin `controle-na-sale.sh` gezet is. Zo niet, dan zoekt de aanroep het verkeerde pad.
3. Zet `chromium.launch()` binnen de `try`, zodat een ontbrekende browser een nette FOUT-regel geeft en geen stacktrace.
4. Maak het foutbericht onderscheidend: pagina niet geladen of knoppen niet gevonden, tegenover "Choose an option" gevonden.
5. Controleer de `require('playwright')`-test vanuit dezelfde map als `controle-kassa.js` (of met `node -e` in `$HIER`).
6. Overweeg een korte regel in `architectuur.md` over de winkelcontrole, als zulke scripts daar normaal staan.

---
Automatische keurder, model `claude-sonnet-5-5`, 19537 tokens in, 3374 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
