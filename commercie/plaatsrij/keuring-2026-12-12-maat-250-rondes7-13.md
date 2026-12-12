Akkoord: ja

# Keuring maatwijziging 20 naar 25 cm, outreach ronde 7 tot 13, za 12 dec 2026, aparte keurder

Gekeurd: `git diff` op ronde 7, 8, 9, 10, 11, 12, 13 (werkboom, nog niet gecommit).

## Deel A: doet het wat beloofd is?
- Geen 20 cm of 20cm meer in niet-verstuurde mailregels ("> "). Gezocht op 20 cm, 20cm, (8 in) en 200 mm in alle zeven kaarten. Alleen ronde 8 mail 1 tot 5 noemen nog "about 20 cm": dat klopt, die zijn op 12 dec 15:12 verstuurd (geplaatst.md regel 632).
- Ronde 8 mail 1 tot 5 zijn onaangeroerd: diff zonder regeleinden raakt in ronde 8 alleen regel 1 tot 3 (MAAT-regel), de Vorm-regel en de Japanse mails 6 en 7.
- Engels overal "works best from about 25 cm (10 in) tall", Japans "25cm前後以上のサイズ", Nederlands (ronde 13) "vanaf ongeveer 25 cm". Droomvragen ook bijgewerkt (Vorgar "at about 25 cm", Valkeria "maybe at 25 cm", Waarom-regel Valkeria).
- Feitelijke zinnen over anderen terecht blijven staan: ronde 8 "printen al figuren van 20 cm en groter" (regel 110) en ronde 12 "fabrieksfiguren onder 20 cm" (afgevallen-regel 25) zijn ongewijzigd. Ronde 11 twijfelregel noemt nu "de mail noemt 25 cm": klopt.
- MAAT-regel staat op regel 2 van elke kaart (ronde 8 regel 2, na STATUS), met de juiste meting (150 en 200 mm 5 van 9 op VRoid D, Pro 1.2.25). Ronde 8 vermeldt ook dat mail 1 tot 5 niet zijn aangepast.

## Deel B: houdt het zich aan onze regels?
- Geen interne notities in mailtekst: "(meting 12 dec, taken.md R9b)" staat alleen in de Vorm/lat-regels, nooit in een "> "-regel.
- Geen gedachtestreepjes in toegevoegde regels (0 gevonden). `check.py`: OK.
- Eerlijk: 25 cm volgt de meting (250 en 300 mm 9 van 9); "about" en "前後以上" beloven niet meer dan getest.

## Deel C
Elke gewijzigde zin leest natuurlijk in Engels, Japans en Nederlands; alleen het getal is anders, de zinsbouw bleef. "25 cm (10 in)" is netjes afgerond (9,8 in).

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- Ronde 8, 9, 10 en 13 zijn van CRLF naar LF omgezet; daardoor lijkt de diff 400 regels groot terwijl er per kaart maar 5 tot 12 regels inhoudelijk wijzigen. Inhoudelijk onschuldig (ook ronde 8 mail 1 tot 5 zijn tekstueel gelijk), maar wie later `git blame` of een diff leest ziet hele bestanden veranderd. Mag zo gecommit worden; noem het in de commitregel.
