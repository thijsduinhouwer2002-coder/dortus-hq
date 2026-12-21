# Keuring PRO-2112-G, 21 dec 2026 12:58 NL, keurder (aparte Claude)
Wat ik keurde: organisatie/codex/team/verkoop-2112/demo.md (interne variant van commercie/pro-demo/antwoord-sjabloon.md), opdracht organisatie/codex/aan-claude.md rij PRO-2112-G.
Akkoord: ja (AKKOORD, met twee mag-punten)

## Per punt

| # | Punt | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Beide links 200 en juiste Gumroad-optie, prijzen live | JA | curl 21 dec 11:57 UTC: beide links 200. `data-page` uitgelezen: native_type digital, price_cents 1900 usd. Optie `1mHrvgaPRTHFGYM4QWZSCA==` = Personal, verschil 0, quantity_left None (dus $19, selecteerbaar). Optie `Lzd8uGgbNKd3Wcu8rV1RBQ==` = "Studio (commercial licence, up to 5 people)", verschil 3000 (dus $49), quantity_left None. Selectie getoetst met dezelfde regel als `keuze()` in toets_licentiekeuze.py (id gelijk en quantity_left niet 0): Personal en Studio komen eruit. Supporter (quantity_left 0) terecht niet gebruikt. Optie-id's gelijk aan keuze.html regel 40 en 48. |
| 2 | utm_source=pro-demo, utm_medium=mail, eigen utm_content; meetbaar in bronnen.py | JA, met kanttekening | Beide links: utm_source=pro-demo, utm_medium=mail, utm_content demo-personal en demo-studio, uniek naast keuze-personal en keuze-studio. `pro-demo` staat in meters/bronnen.py regel 45 met land "gumroad", dus verkopen tellen per bron. `utm_content` wordt nergens gelezen: grep op "content" in bronnen.py geeft niets, en organisatie/controle/scorebord_bronnen.py bewaart alleen utm_source, utm_medium en utm_campaign (regel 300 tot 310). Personal en Studio zijn toch uit elkaar te houden via het bedrag (19 tegen 49) binnen bron pro-demo. Demo.md noemt dit zelf als open punt; geen blokkade. |
| 3 | Keuze eerlijk, helpt de lezer, licentietekst klopt | JA | Gumroad Personal: "For one person and your own figures (not for sale)". Studio: "Commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people. Same download as Personal." dortus.com/click-joints/ (curl): "Pro Personal $19 once, For one person and your own figures" en "Studio $49 once, For a team or business of up to 5 people ... Sell the figures, prints and STLs you make". De variant kiest op gebruik (zelf houden tegen verkopen), prijzen staan naast elkaar, Personal eerst en goedkoopst: niet sturend. "gifts" valt binnen niet verkopen; "your own avatar" past bij eigen figuren. |
| 4 | Past in het sjabloon, Engels natuurlijk, geen gedachtestreepjes, geen verboden zinnen | JA | Geldterugzin letterlijk gelijk aan het gekeurde sjabloon en klopt met dortus.com ("14-day money back guarantee on Gumroad"). Toon gelijk (kort, "one payment"). Geen em- of en-streep in het bestand (tekens gecontroleerd). "it clicks", "we printed" en "v1.3" komen alleen voor in de Nederlandse uitleg als wat er NIET in staat, niet in de mail. check.py: "Controle openbare repo: OK". |
| 5 | Fictieve test duidelijk fictief, geen persoonsgegevens | JA | Kopje "FICTIEF: verzonnen aanvraag", naam "Mira" en "Pocket Ranger" als verzonnen gemarkeerd, gewrichtsbereiken als "(verzonnen bereik)". Geen adres, mail of telefoon in het bestand. |

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | Twee regels, elk met gebruik, naam, prijs en link. Lange kale links in platte tekst zijn het zwakke punt. |
| Eerlijkheid | 9 | Elke bewering klopt met Gumroad en dortus.com; geen nieuwe belofte. |
| Verkoopkracht | 8 | Lezer hoeft niet meer op de Gumroad-pagina te zoeken naar Studio, en landt met de juiste optie gekozen. Mist het geruststellende "later upgraden kan". |

## Moet
Geen.

## Mag
- Eén korte zin achter Personal: "Want to sell later? Upgrade to Studio for the $30 difference." Dat staat letterlijk zo op Gumroad en dortus.com en haalt twijfel weg bij wie nog niet weet of hij gaat verkopen.
- Bij invoer in maak.py: de links in een HTML-mail achter de woorden zetten, of in platte tekst laten maar dan zonder extra tekst op dezelfde regel. En als per optie gemeten moet worden: utm_content meenemen in scorebord_bronnen.py, of het bedrag gebruiken (19 tegen 49) binnen bron pro-demo.
- Prijs is zonder btw; dortus.com zegt dat erbij. Niet nodig in een persoonlijke mail, wel bewust laten.
