# Keuring utm-door.js en Split-knop op 390, 9 dec 2026, aparte keurder (voor kapitein Split Pro)
Wat ik keurde: site-repo dortus, tak `utm-door-gumroad` (999fc92) en tak `split-knop-390` (bc10547), samen gemerged op origin/main (ff6aaca) in een lokale clone.

- **Tak 1 `utm-door-gumroad`: Akkoord: nee** (één moet-punt, klein; nakeuring alleen op dat punt)
- **Tak 2 `split-knop-390`: Akkoord: ja**
- Samen mergen: schoon, geen conflict (automatische merge in tools/split/*.html).

## Moet (blokkeert akkoord)
1. **utm-door.js: de plek van de knop gaat verloren zodra er een inkomende bron is.** Op 63 Gumroad-links staat de plek in `utm_campaign` (hero, card, onder, tools-split, gids-vrchat, ...). Het script zet alleen `utm_source-utm_medium` in `utm_content` en wist of overschrijft daarna `utm_campaign`. GEZIEN in de test: home met `?utm_source=reddit` geeft voor de hero-knop en de kaart-knop van Pro precies dezelfde link (`utm_source=reddit&utm_content=dortus-home`). In Gumroad is hero tegen kaart dan niet meer te scheiden voor alle bezoekers met een bron, terwijl het commentaar in het script belooft "so we still see which button it was". Oplossing (aan de bouwer): neem ook de eigen `utm_campaign` mee in `utm_content` (bijv. `dortus-home-hero`), en test dat home hero en kaart verschillen.

## Kan (mag later)
- Middelklik op een interne link opent een nieuwe tab zonder bron (GEZIEN: sessionStorage leeg in de nieuwe tab, links houden de eigen waarden). Telt de verkoop dan als "dortus", niet fout maar te laag voor de bron. Middelklik op de Gumroad-link zelf werkt wel (GEZIEN).
- Een bezoeker die in dezelfde tab later via een andere site zonder utm terugkomt, houdt de oude bron (GEZIEN: reddit blijft). Aanvaardbaar voor één sessie; zet het in de meetuitleg.
- Wie een interne link zoals `/tools/split/?utm_source=tool-weight` kopieert en elders deelt, maakt "tool-weight" tot bron (GEZIEN: geen referrer, dus opgeslagen). Klein.
- Of Gumroad losse utm-waarden op de productlink echt per bron telt (en niet alleen links uit het eigen UTM-scherm), is niet in deze keuring te zien. Vermoeden, laag; bevestigen met de eerste verkoop of een testklik in het Gumroad-dashboard.
- Testscript van de bouwer leest `paginas.txt`, het meegeleverde bestand heet `utm-door-paginas.txt`. Naam gelijk trekken.
- 10 pagina's laden het script maar hebben geen Gumroad-link (bison-flex, rollwright, click-joints/docs en gids-pagina's). Onschuldig, wel overbodig.
- `architectuur.md` noemt utm-door.js nog niet.
- Knop 390: de regel `.st-presets { margin-bottom: 0.6rem }` in de media-query doet niets, `#tool .st-presets` erna wint (sterkere selector).
- Knop 390: onder Size/Clearance staat ongeveer 50 px lege ruimte boven de knop (te zien op de schermafbeelding); weghalen geeft marge.
- Knop 390: in echte Safari op een iPhone is het zichtbare deel lager dan 844 (adresbalk), en op 360x740 staat de knop nog onder de vouw (GEZIEN: onderkant 872 en 845 tot 868). De opdracht noemde 390x844, daar klopt het.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Test van de bouwer zelf gedraaid op de samengevoegde clone: ALLES OK (probuy, Pro-kaart na knippen bij klik, interne link houdt bron, zonder utm ongewijzigd, blender-kopknop, 37 pagina's, geen paginafouten) | feit | hoog | log van utm-door.mjs |
| 2 | Bron blijft de hele sessie, ook op volgende pagina's, en interne links met eigen utm overschrijven hem niet | feit | hoog | test 2 van bouwer |
| 3 | Plek (utm_campaign) gaat verloren bij inkomende bron, zie moet 1 | feit | hoog | extra test A, home hero en kaart identiek |
| 4 | `?utm_source=x` zonder medium: medium van de link wordt gewist en zit in utm_content. Dat meet eerlijk: anders krijg je bron reddit met medium "home" van onszelf | feit | hoog | extra test A |
| 5 | `option=` (met %3D%3D) en `wanted=true` blijven heel | feit | hoog | extra test C: href byte voor byte gelijk op die delen |
| 6 | Link die al utm_content heeft (yt-pagina, blender-landing): utm_content blijft staan, bron wordt de inkomende | feit | hoog | extra test D en E |
| 7 | Komst met `?utm_source=gumroad-receipt&utm_medium=email`: bron wordt gumroad-receipt. Eerlijk, het is een koper die via de bon terugkomt | feit | hoog | extra test E |
| 8 | Middelklik interne link: nieuwe tab zonder bron, zie kan | feit | hoog | extra test F |
| 9 | Oude Amami-meting per plek: data-umami-event en -plek staan nog op elke link na de aanpassing; script luistert passief en stopt niets | feit (attributen), vermoeden (Amami zelf geblokkeerd in test) | hoog/midden | een echte klik in Amami terugzien |
| 10 | CSP: script laadt als eigen bestand op alle 47 pagina's (script-src 'self' op 44, geen CSP op 3); geen consolefouten, ook op pagina's met upgrade-insecure-requests | feit | hoog | test 5 plus extra test op de 10 ongeteste pagina's |
| 11 | Privacy: alleen sessionStorage, niets naar buiten behalve de utm in de Gumroad-link die de bezoeker zelf klikt | feit | hoog | code, 48 regels |
| 12 | Knop 390x844: onderkant "Split to fit" 798 (split) en 821 (3 printerpagina's), was 876 tot 899 | feit | hoog | meet390.mjs voor en na |
| 13 | Desktop 1366x800 ongewijzigd: schermafbeelding voor en na pixel voor pixel gelijk op alle 4 pagina's | feit | hoog | PIL-verschil leeg |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests aangepast; script 48 regels; CSS één regel per pagina | feit | hoog | bestanden klein, tests niet aanpassen |
| 2 | Geen persoonsgegevens in de diffs | feit | hoog | harde regel 2 |
| 3 | architectuur.md niet bijgewerkt | feit | hoog | kan |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op de telefoon ziet de bezoeker nu titel, uitleg, upload en knop in één scherm; de eyebrow mist niet, de lede zegt al gratis en lokaal | lege ruimte boven de knop weg | klein |
| 2 | utm-door is onzichtbaar voor de klant | n.v.t. | |

## Deel C: is het goed genoeg? (knop 390; utm-door is niet zichtbaar)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Rustig, knop in beeld, niets verschoven op desktop. Gat boven de knop is het enige minpunt |
| Zou ik het zelf gebruiken op basis hiervan? | 8 | Je ziet meteen wat je moet doen |
| Zou Thijs er trots op zijn? | 8 | Kleine, nette winst zonder bijwerkingen |

Schermafbeeldingen (390 en 1366, voor en na): C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur2\shot_*.png

## Nakeuring (alleen moet 1), 9 dec 2026
Wat ik keurde: tak `utm-door-gumroad` op 8e4554d (eigen source-medium-campaign naar utm_content), opnieuw samen met `split-knop-390` op origin/main gemerged: schoon, geen conflict.
- Testscript van de bouwer (bijgewerkt, leest nu utm-door-paginas.txt) zelf gedraaid: ALLES OK, ook nieuwe test 6 "home: 4 Gumroad-links, allemaal verschillend". GEZIEN.
- Eigen controle home met `?utm_source=reddit` vanaf een andere site: hero Pro `utm_content=dortus-home-hero`, kaart Pro `dortus-home-card`, Click Cuts `dortus-home-card`, kit `dortus-home-card-avatar`. Hero en kaart zijn weer te scheiden. GEZIEN.
- Niets anders veranderd: option= en wanted=true heel, bestaande utm_content blijft (yt, blender-landing), geen consolefouten.
- Opmerking (kan): Pro-kaart en Click Cuts-kaart op home hebben allebei `dortus-home-card`; het product in de link scheidt ze, dus geen probleem.

- **Tak 1 `utm-door-gumroad` (8e4554d): Akkoord: ja**
- **Tak 2 `split-knop-390` (bc10547): Akkoord: ja** (ongewijzigd)
