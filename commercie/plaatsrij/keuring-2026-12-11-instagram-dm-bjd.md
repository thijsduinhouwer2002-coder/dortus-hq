# Keuring Instagram-DM aan een BJD-maker, vr 11 dec 2026, aparte keurder (Claude)
Wat ik keurde: commercie/plaatsrij/2026-12-11-instagram-dm-bjd.md (ongecommit, stand 11 dec)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Reply-first: opent met het eigen werk (Naomi) en een echte vraag over hoe de maker de gewrichten ontwerpt, voor het product genoemd wordt | feit | hoog | tekst gelezen |
| 2 | Haak klopt: curl op de productpagina (200) toont "Naomi \| BJD Files", £5, "These Files have been completely made from scratch!!", "1.5/2mm elastic for her body and her arms, 2x5mm magnets, one S hook", contact alleen Instagram en Discord. Profiel (200) toont Lyla, Noah en Naomi | feit | hoog | curl 11 dec |
| 3 | "strung with elastic and magnets" is net niet precies: de pagina noemt elastiek voor lijf en armen en magneten los ernaast; magneten rijg je niet | feit | midden | zie Kan 1 |
| 4 | Lengte 473 tekens (geteld met Python), onder 600 | feit | hoog | telling |
| 5 | Geen link, geen url, geen AI-woord | feit | hoog | tekst en regex |
| 6 | Pro-belofte "reads a character's rig and places the joints and hinges for you" klopt met Superhive ("Figure from rig reads the bones you made, puts a hinge at every elbow and knee and a ball joint at shoulders, hips and neck"). Geen "all" of "every" in de DM, geen v1.3-functie, geen bewering dat wij printten of dat het klikt | feit | hoog | curl Superhive 11 dec |
| 7 | Geen voornaamwoord voor de maker in de DM (alleen "you/your"). "her" op de winkelpagina slaat op de pop | feit | hoog | tekst |
| 8 | Niet eerder benaderd: grep op seagull, Naomi, Lyla in commercie/ en dortus-uitgaven/outreach/ geeft alleen de ronde 6-notities over deze reserve, geen eerder bericht | feit | hoog | grep 11 dec |
| 9 | Geen 18+: geen adult- of nsfw-vlag of tekst op product of profiel; drie gewone BJD-producten | feit | midden | curl; beelden niet bekeken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Handle staat niet in deze kaart; check.py: "Controle openbare repo: OK" | feit | hoog | regel 2 |
| 2 | Let op, niet van deze kaart: de handle staat al wel in de openbare repo, in commercie/plaatsrij/2026-12-12-outreach-ronde6.md regel 14 (gepusht in c5b53a914). Het is een openbare winkelnaam, geen privégegeven, maar het botst met de eis "handle niet in de repo" | feit | hoog | eis hoofdchat; opruimen doet alleen de hoofdchat |
| 3 | Cijfers en bronnen gemarkeerd met GEZIEN; "Niets verstuurd", hoofdchat plaatst | feit | hoog | regel 4 en 5 |
| 4 | Gratis Pro-licentie aanbieden is geen uitgave van geld; "No obligation at all" is eerlijk | vermoeden | midden | regel 1 |
| 5 | Nazorg op de kaart is eerlijk (gerigde tweebenige personages, vanaf ongeveer 20 cm, eerst zeggen dan code) | feit | hoog | regel 5 |

## Deel C: zou een ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een maker die met elastiek rijgt, kan denken: geprinte balgewrichten zijn niet mijn soort pop. De vraag vangt dat netjes op, want het antwoord zegt of het past | niets nodig; bij antwoord eerlijk zeggen dat Click Joints een andere soort gewricht maakt dan rijgen | klein |
| 2 | Toon is vriendelijk, kort en persoonlijk, niet als reclame | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste outreach? | 8 | concreet over het eigen werk, echte vraag, één aanbod, geen druk |
| Zou ik antwoorden? | 8 | de vraag is makkelijk en gaat over hun vak |
| Zou Thijs er trots op zijn? | 8 | eerlijk en kort onder zijn naam |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. "strung with elastic and magnets" vervangen door bijvoorbeeld "strung with elastic, with magnets too", zodat het precies klopt met de pagina.
2. Hoofdchat: de handle in commercie/plaatsrij/2026-12-12-outreach-ronde6.md regel 14 vervangen door "staat bij Thijs", als de eis "handle niet in de repo" streng geldt.
