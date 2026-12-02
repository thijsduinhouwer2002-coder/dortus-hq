# Keuring tegenspraak Gumroad en Superhive (#680), 02-12-2026, automatische keurder
Wat ik keurde: commit e464a9885 (KAART.md, winkel/controle-na-sale.sh, winkel/plak-rest-680.md)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart haalt de tegenspraak op Gumroad weg: de oude stap "turn the free one off first" wordt vervangen door "just enable Pro. It turns the free Click Joints off for you". Dat past bij wat de kaart over `zet_gratis_uit` (issue 114) zegt. | Feit over de tekst, vermoeden over de code | midden | De code van `betaald/__init__.py` ontbreekt in de wijziging. Bevestigen kan met de e2e-run van 1.2.9. |
| 2 | De zin "removes nothing" is nieuw. Uitzetten is geen verwijderen, dus dat is aannemelijk. | Vermoeden | midden | Een controle in de test dat de gratis add-on na uitzetten nog is geïnstalleerd. |
| 3 | De kaart voegt één regel toe aan het Superhive update log voor 1.2.9 tot 1.2.12. De zinnen zouden uit `plak-1.2.9.md` en `plak-1.2.12.md` komen, maar die bestanden zag ik niet. | Vermoeden | laag | Die twee bestanden naast de nieuwe regel leggen. |
| 4 | De nieuwe controle op Superhive zoekt de exacte tekst "1.2.9 to 1.2.12 (30 Nov 2026)". Die staat zo in de plakregel. | Feit | hoog | Een draai van het script na het plakken. De kaart zegt dat het dan GOED moet geven. |
| 5 | Het script is zichtbaar alleen voor deze twee regels aangepast. Of `$TMP/g` echt de Gumroad Pro-pagina is, zie ik niet. Als de pagina leeg is opgehaald, geeft de nieuwe Gumroad-controle ten onrechte GOED. | Vermoeden | midden | De regels boven het stuk dat ik zag. De regel "Gumroad Pro cover: niet opgehaald" vangt een mislukte ophaalactie misschien al af. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen tests aangepast en er is geen add-on-code veranderd. Alleen een kaart, een controlescript en een regel in KAART.md. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` hoefde niet bij te werken, want er is geen code veranderd. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | De cijfers in de kaart hebben een bron en een tijdstip: curl wo 2 dec 22:15 en 22:10, 572 downloads. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Er staan geen persoonsgegevens of sleutels in. Alleen openbare winkellinks. | Feit | hoog | Geen persoonsgegevens |
| 5 | Of het script onder de ±400 regels blijft, kan ik niet zien. | Vermoeden | laag | Regeltelling van `controle-na-sale.sh` |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe Gumroad-zin is korter en duidelijker dan de oude. Een koper hoeft niets meer te doen. | Niets. | klein |
| 2 | De update-logregel op Superhive stopt vier versies en vijf zinnen in één regel. Dat leest zwaar. "Cleaner panel" zegt weinig. | Twee of drie regels met elk één wijziging, of "Cleaner panel" concreet maken. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik zie alleen de gewijzigde tekstregels, niet de pagina's. Ik kan niet naast een concurrent leggen. Dit wordt niet als onvoldoende gerekend. Daan keurt dit in #781. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. Het is een correctie, geen nieuwe pagina. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. Het weghalen van een tegenspraak helpt wel het vertrouwen van kopers. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer of `$TMP/g` echt de Gumroad Pro-pagina is, en of een lege download niet als GOED telt.
- Leg de nieuwe update-logregel naast `plak-1.2.9.md` en `plak-1.2.12.md`, zodat elke zin letterlijk uit een gekeurd log komt.
- Splits de update-logregel op Superhive in korte regels en maak "Cleaner panel" concreet.
- De controle op "1.2.9 to 1.2.12 (30 Nov 2026)" faalt als Superhive de tekst anders opmaakt (bijvoorbeeld met HTML-tekens). Kijk daar na het plakken naar.

---
Automatische keurder, model `claude-sonnet-5-5`, 21390 tokens in, 3574 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
