# Keuring METING-2112-R, 21 dec 2026 23:56 NL, onafhankelijke keurder
Wat ik keurde: `meting-2112-r.patch` (sha1 f3d115cc) en `meting-2112-r-proef.py`, op origin/main a78505b5e9
Akkoord: nee (eerste versie). Herziene patch: ja, zie Nakeuring onderaan

Ontdubbelen en de Nederlandse dag zijn goed. Het valutadeel maakt een goed bedrag fout, omdat Gumroad `price` al in dollarcenten geeft. Dat zat al in de opdracht en in geval 5 van de Codex-proef; de bouwer heeft gedaan wat er gevraagd was.

## Tests die ik zelf draaide
| Test | Voor | Na |
|---|---|---|
| git apply --check op origin/main | n.v.t. | past |
| proef-gumroad-2112.py | 2 van 5 | 5 van 5 |
| meting-2112-r-proef.py | 11 van 26 | 26 van 26 |
| scorebord_herkomst_test.py | 15 van 15 | 15 van 15 |
| scorebord_codes_test.py | 5 van 5 | 5 van 5 |
| toets_verkoopdag.py | 14 goed, 4 afwijkende exportdagen | 14 goed, 0 afwijkend |
| toets_deelretour.py | 16 goed | 16 goed |
| toets_bronretour.py | slaagt | slaagt, zelfde uitvoer |
| toets_orderid.py | slaagt, 50 bestaande toetsen | idem |
| toets_licentiemeting.py | slaagt, 12 gevallen | idem |

Niet getest: een echte lezing met sleutel. toets_bronretour gebruikt een label zonder "(vers)" en raakt het nieuwe nulstellen dus niet.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Valuta verkeerd om.** Gumroad geeft in v2 `price: price_cents`. Dat is bij aankoop omgerekend naar USD (`get_usd_cents`); `currency` is de munt waarin het product geprijsd staat (`displayed_price_currency_type`). DERDEN: [purchase.rb](https://github.com/antiwork/gumroad/blob/main/app/models/purchase.rb), `as_json` en de regels waar `self.price_cents` gezet wordt. Een product van 17 euro met price 1990 is dus 19,90 dollar. Voor de patch: $19.90 (goed). Na de patch: "$0.00 plus 19.90 EUR", en het bedrag valt uit het dollartotaal | feit dat de patch dit doet en dat de openbare broncode zo rekent; vermoeden dat de draaiende dienst gelijk is aan die broncode | hoog, voor de draaiende dienst midden tot hoog | een echte betaalde euro-order: price naast formatted_display_price leggen. Die is er nog niet |
| A2 | Nu nog geen fout cijfer: 15 orders in verkopen.csv, 14 usd en 1 eur, en die eur is gratis (GEZIEN). Het kan wel gebeuren: `click-joints-free` stond op 23 nov in euro met "betaal wat je wilt" (`gumroad-free-versies.md`) | feit | hoog | |
| A3 | Ontdubbelen klopt: op `id` per aankoop, voor het anonimiseren. Gelijke aankopen met eigen id blijven allebei tellen, orders zonder id ook. De laatst gelezen stand telt, dus een retour tijdens het lezen telt goed | feit | hoog | |
| A4 | Dag klopt, ook rond 28 maart en 31 oktober 2027. Onleesbare tijd of tijd zonder zone houdt de oude datum | feit | hoog | |
| A5 | Tweede run geeft een byte-gelijke csv. Na een leesfout, of een fout op pagina 2, blijven de oude cijfers staan | feit | hoog | |
| A6 | **Nieuw: afgekapte lezing zet echte verkopen op nul.** Na 30 pagina's stopt `gumroad_verkopen` zonder melding, het label is toch "(vers)", en `main` zet dan oudere regels op 0. Mijn geval: order van 20 dec staat in de csv, daarna 31 pagina's met die order op de laatste. Voor: blijft 1. Na: weg. Vaste bronnen hadden dit al | feit | hoog; kans nu klein: 15 orders op 1 pagina, grens ongeveer 3000 (100 per pagina, DERDEN) | |
| A7 | Zelfde bij een geslaagde maar lege lijst (`success: true, sales: []`): een niet vaste bron gaat van 2 verkopen naar 0. Voor de patch bleef dat staan | feit | hoog; kans klein | |
| A8 | Tijdelijk dubbel: oude regel op de UTC-dag, verkopen.csv al op de NL-dag, en de API faalt alleen bij bronnen.py. Dan telt de order op beide dagen tot de volgende verse lezing. Nu niet aan de orde: alle Gumroad-verkopen in bronnen.csv zijn 0 | feit | hoog | |
| A9 | Bestond al, niet door de patch: een vaste bron met een verse verkoop gaat terug naar 0 als de volgende API-lezing faalt en verkopen.csv ouder is | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bestaande test aangepast; de patch raakt 3 codebestanden | feit | hoog | tests |
| B2 | Order-ID en mailadres komen niet in bronnen.csv, bronnen.md of verkopen.csv (gezocht in de uitvoer van mijn geval) | feit | hoog | persoonsgegevens |
| B3 | Geschiedenis blijft heel: 1510 regels uit de echte bronnen.csv, 0 verdwenen en 0 met een andere waarde, bij een leesfout en bij een verse lezing | feit | hoog | csv-geschiedenis |
| B4 | Kolommen en opmaak gelijk zolang alles in usd is | feit | hoog | opmaak |
| B5 | meet.py is 540 regels en was al boven de 400 | feit | hoog | bestanden rond 400 regels |

## Moet (blokkeert akkoord)
1. **A1, valuta.** Zet `price` niet onder de munt uit `currency`. Reproduceren: `{"id":"a","created_at":"2026-12-22T05:15:00Z","product_name":"Click Joints Pro proef","price":1990,"currency":"eur","utm_source":"eigen-bron"}`. bronnen.py geeft na de patch `omzet Gumroad EUR 19.9` en USD 0; meet.py geeft `$0.00 plus 19.90 EUR` en totaal 0.0. Goed is 19,90 USD. Twee wegen: het valutadeel uit de patch halen (kleinst), of het eurobedrag uit `formatted_display_price` lezen en `price` als USD laten staan. Geval 5 van de Codex-proef en de eurotoetsen in de extra proef gaan uit van de verkeerde betekenis, dus Codex moet die eis eerst herzien.

## Kan (mag later)
1. A6 en A7: alleen nulstellen als de lijst echt compleet is (geen `next_page_key` over) en niet leeg. Klein, dus handig om meteen mee te nemen.
2. A8 en A9: bij terugval op verkopen.csv geen nieuwere cijfers overschrijven.
3. Een toets voor het nulstellen bij een afgekapte lijst.

## Nakeuring, 22-12-2026 00:00 NL, zelfde keurder
Wat ik keurde: herziene `meting-2112-r.patch` (sha1 07601867) en herziene `meting-2112-r-proef.py`, op een schone uitpak van origin/main a78505b5e9
Akkoord: ja

| Test | Voor | Na |
|---|---|---|
| git apply --check | n.v.t. | past |
| proef-gumroad-2112.py (niet aangepast) | 2 van 5 | 4 van 5; alleen geval 5 (valuta) wijkt af en dat hoort zo, want die verwachting klopt niet |
| meting-2112-r-proef.py (herzien) | 11 van 27 | 27 van 27 |
| scorebord_herkomst_test.py, scorebord_codes_test.py | 15 en 5 goed | 15 en 5 goed |
| toets_verkoopdag.py | 14 goed, 4 afwijkend | 14 goed, 0 afwijkend |
| toets_deelretour, toets_bronretour, toets_orderid, toets_licentiemeting | slagen | slagen |

Niet gedraaid: toets_free_pro.py (vraagt een zip als argument) en een echte lezing met sleutel.

| Punt | Wat ik probeerde | Uitkomst (feit, zekerheid hoog) |
|---|---|---|
| A1 valuta | price 1990 met currency eur, los en naast een order in usd, vers en via verkopen.csv | opgelost: 19,90 USD in bronnen.py en meet.py, samen 38,90 |
| A6 onvolledig | precies 30 en 31 pagina's; met en zonder verkopen.csv; echte scorebord.main() en daarna bronnen.main() | opgelost: 30 geeft alle orders, 31 geeft None met melding. Vaste en niet vaste bronnen houden hun cijfer en verkopen.csv wordt niet overschreven |
| A7 leeg | zelfde routes | opgelost in bronnen.py: er gaat niets meer naar 0, met een goede verkopen.csv en ook zonder. Rest: zie Kan 1 |
| Geschiedenis | echte bronnen.csv na een verse, lege en onvolledige lezing | 1510 regels, 0 verdwenen, 0 andere waarde |

### Moet
Geen.

### Kan
1. Lege lijst in de workflow Scorebord: `gumroad_verkopen` geeft bij `success: true, sales: []` nog steeds een lege lijst terug, dus scorebord.py maakt verkopen.csv leeg (van 2 naar 0 rijen). bronnen.py valt daarna terug op dat lege bestand en zet vaste bronnen op 0 (mijn geval: itch-free van 1 naar 0). Dat ging voor de patch precies zo, dus geen achteruitgang; de kans is klein. Netter is de lege lijst al in `gumroad_verkopen` afkeuren, met een melding. Die melding ontbreekt nu ook in bronnen.py.
2. meet.py stopt na 40 pagina's nog zonder melding (41 pagina's geeft 40 orders als GEZIEN). Bestond al.
3. De tabel in scorebord.md zet een euro-product neer als "19.90 eur", terwijl het bedrag dollars is. Bestond al; nu alleen een gratis order.
4. A8 en A9 hierboven blijven staan.

### Nog open voor Codex
Geval 5 in `proef-gumroad-2112.py` moet (2, 38, 0) verwachten in plaats van (2, 19, 19). Tot dan eindigt die proef met exit 1.
