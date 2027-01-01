# Keuring Pro 1.2.37 draaiproef met onderste lid als deel A, 01-01-2027, automatische keurder
Wat ik keurde: commit e50b192 (061111a..e50b192): `scharnier_heel.py`, `e2e/toetsen_meer_figuren.py`, `keuring/1.2.37/keuring.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er is geen nieuwe belofte. Dit is een reparatie binnen de opdracht "scharnier met eindstop" en de zelfgevonden fout uit de keuring van 1.2.37 (Meebit).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De lijst `onder` neemt nu deel A en deel B mee en laat het te snijden lid (`doel`) zelf buiten. Bij deel A draait de as om (`as_ = -as_`). Dat past bij de beschrijving dat het onderbeen dan "A" heet en andersom draait. | Feit (in de diff), dat het klopt is vermoeden | midden | Een groene e2e-run met blok 15 op Meebit in 4.2 en 5.x, met weer 6 in plaats van 4. |
| 2 | De nieuwe toets wisselt op dezelfde fixture deel en buigkant en eist dezelfde uitslag als met deel B. Dat dekt de regressie die de bouwer beschrijft. | Vermoeden | midden | Log van de run met de regel "hetzelfde met het onderste lid als deel A". |
| 3 | De toets slaat figuren met "vinden" in `wat` over. Voor die figuren is de A-kant dus niet gedekt. | Feit | hoog | Uitleg van de bouwer waarom, of een toets die ze ook dekt. |
| 4 | De toets gebruikt `hefboom` en `zelf["cj_buigkant"]`. Beide namen staan niet in de diff. Bestaan ze niet in die scope, dan is dat een NameError die de hele toets breekt. | Vermoeden | laag | De e2e-run of de omliggende code in `main()`. |
| 5 | Geen run-id of groen vinkje in de wijziging. | Feit | hoog | Een groene run voor e50b192. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets toegevoegd en geen bestaande toets versoepeld. De eis in blok 6 is niet aangeraakt. | Feit | hoog | Tests niet aangepast om te slagen: in orde. |
| 2 | `toetsen_meer_figuren.py` heeft regels rond 600 of meer, dus ruim boven ±400. Dat was al zo, maar de wijziging maakt het bestand groter. | Feit | midden | Bestanden onder ±400 regels: niet gehaald, maar niet nieuw. |
| 3 | `architectuur.md` is niet bijgewerkt. Het gedrag van `scharnier_heel` (deel A en B, omgekeerde as) staat daar vermoedelijk niet. | Vermoeden | laag | architectuur.md bijgewerkt. |
| 4 | In `keuring.md` staan cijfers ("6 naar 4", "9 naar 8") zonder GEZIEN, DERDEN of GOK en zonder run-id. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| 5 | Geen persoonsgegevens, sleutels of spelerstekst gezien. Geen AI-beeld of -geluid. | Feit | hoog | In orde. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging. Voor de gebruiker is het merkbaar als minder onterechte weigeringen bij figuren met omhoog wijzende botten. | Een voor-en-na-beeld van Meebit met het scharnier dat nu wel wordt geplaatst, als bewijs voor Daan. | klein |
| 2 | Bij een weigering hoort een duidelijke reden in het paneel. Die zit niet in deze wijziging. | Controleren dat de melding bij deze weigering leesbaar is. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, winkeltekst of eerste indruk voor een klant, en dus ook geen blinde test. Daarom geen cijfers. Speelplezier en uiterlijk keuren Daan en Iris apart.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de run-id van een groene e2e (4.2 en 5.x) in `keuring.md`. Die moet erbij staan voordat 1.2.37 uitkomt. Bevestigt ook Deel A punt 1, 2 en 4.
- Label de cijfers in `keuring.md` met GEZIEN, DERDEN of GOK.
- Leg uit waarom de A-toets de "vinden"-figuren overslaat, of dek ze ook.
- Neem het nieuwe gedrag (deel A en B, omgekeerde as) op in `architectuur.md`.
- Splits `toetsen_meer_figuren.py` op, want het is ruim boven ±400 regels.

---
Automatische keurder, model `claude-sonnet-5-5`, 20942 tokens in, 3188 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
