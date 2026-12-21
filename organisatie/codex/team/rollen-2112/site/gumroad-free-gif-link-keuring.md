# Keuring GIF-link Gumroad Free met option=Personal, ma 21 dec 2026, aparte keurder (Claude)
Wat ik keurde: organisatie/codex/team/rollen-2112/site/gumroad-free-gif-link.md (één href in de beschrijving van https://duinhouwer8.gumroad.com/l/click-joints-free)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Oude link staat 1 keer live in `props.product.description_html`: `...click-joints-pro?utm_source=gumroad-free-gif&amp;utm_medium=conversie`, html-unescaped gelijk aan "Oud" in het voorstel. Anker "Click Joints Pro, $19", alinea "See the difference." | Feit (curl, 21 dec) | hoog | |
| 2 | Tellingen "Controle na plaatsen" kloppen nu: gif zonder option 1, `option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=gumroad-free-gif` 0, `utm_source=gumroad-free"` 1 | Feit (curl) | hoog | Na plaatsen opnieuw tellen: 0, 1, 1 |
| 3 | `1mHrvgaPRTHFGYM4QWZSCA==` is de optie "Personal" van click-joints-pro; price_cents 1900 usd, price_difference_cents 0, quantity_left null, is_pwyw false. Dus $19. Studio is +3000 ($49), Supporter uitverkocht (quantity_left 0) | Feit (curl, data-page) | hoog | |
| 4 | Ingang 1 (anker "Click Joints Pro") heeft al dezelfde option en utm_source=gumroad-free; daar hoeft niets | Feit (curl) | hoog | |
| 5 | Dumps: m2 (link zonder option) Personal en Studio beide aria-checked false, "Choose an option" 2 keer, "I want this!" 0 keer. m1 en m3 (met option) Personal aria-checked true, Studio false, "Choose an option" 0, "I want this!" 2. m3 bevat de nieuwe vorm met utm_medium=conversie. De bewering "ingang 2 komt nu zonder keuze aan" klopt | Feit (dumps gelezen, zelf geen browser) | hoog | |
| 6 | `controle()` uit toets_free_licentie.py draait zonder fout op de live data en geeft dezelfde parameters terug (utm_source, utm_medium, option=Personal); `keuze()` kiest Personal op `option`, dus de nieuwe link landt op Personal | Feit (zelf gedraaid) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Meetvelden utm_source=gumroad-free-gif en utm_medium=conversie en ankertekst blijven gelijk; alleen option komt erbij | Feit | hoog | Meten, eigen utm_source |
| 2 | Geen nieuwe claim: "$19" stond er al en klopt nu ook met wat de koper ziet | Feit | hoog | Regel 5 |
| 3 | Geen persoonsgegevens in het voorstel; testen met utm_source=intern-v5-test vervuilt de echte bron niet | Feit | hoog | Regel 2 |
| 4 | Plaatsen in Gumroad doet de hoofdchat, zoals het voorstel zegt | Feit | hoog | Regel 4, Plaatsen |

## Deel C: is het goed genoeg? (kort, het gaat om een link)
Koper klikt op "Click Joints Pro, $19" en ziet nu meteen $19 Personal gekozen met "I want this!", in plaats van "Choose an option" met $19 en $49 even zwaar. Eén tik minder en de belofte in de ankertekst klopt met de aankomst. Geen beeld of tekst verandert, dus geen blinde test nodig.

## Moet (blokkeert akkoord)
- Geen.

## Kan (mag later)
- In de Gumroad-editor staat de link als gewone `&`, niet `&amp;`; zoek op `utm_source=gumroad-free-gif` om de juiste href te vinden.
- `controle()` zet option achteraan, het voorstel vooraan. Gelijkwaardig voor Gumroad en voor `keuze()`; de tellingen in "Controle na plaatsen" gaan uit van option vooraan, dus plak precies de "Nieuw"-regel uit het voorstel.
- Na plaatsen geeft `controle()` een fout ("Bestaande selectie of meetcode gewijzigd"), omdat hij de oude toestand verwacht. Dat is goed als teken dat het geplaatst is, maar gebruik daarna de curl-tellingen als controle.
- Buiten deze taak (bouwer zag het zelf): de GIF-alinea "one button for all of them (all 9 joints on the VRoid sample avatar)" en alinea 1 "a hinge with an end stop at every elbow and knee" botsen met de claimlijst. Apart oppakken.
