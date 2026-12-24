# Keuring antwoord lit_lee (Studio gratis), 15 dec 2026, aparte keurder
Wat ik keurde: commercie/antwoorden/2026-12-15-litlee-ja.md (tekst onder "---"), ongecommit
Akkoord: ja (mits de hoofdchat CJB[code staat bij Thijs] eerst aanmaakt zoals bij CJE[code staat bij Thijs] en de link na aanmaken met curl controleert)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Variant "Studio (commercial licence, up to 5 people)" staat letterlijk op https://duinhouwer8.gumroad.com/l/click-joints-pro (price_difference_cents 3000) | feit (curl 15 dec) | hoog | |
| 2 | "1.2.29, 15 Dec" staat op de pagina; "came out today" klopt op 15 dec. Gaat de mail pas 16 dec of later weg, dan klopt "today" niet meer | feit | hoog | verzenddatum |
| 3 | custom_button_text_option null, dus de knop is "I want this!" | feit | hoog | |
| 4 | discount_code op de pagina null: CJB[code staat bij Thijs] bestaat nog niet. Linkvorm /l/click-joints-pro/CJB[code staat bij Thijs]?utm_source=... is gelijk aan CJE[code staat bij Thijs]; die gaf bij de vorige keuring valid true, alleen Studio, en bij Personal option_not_eligible. Dus "pick Studio" eerst is terecht | feit | hoog | curl op de link na aanmaken: discount_code valid true, percent 100 |
| 5 | Docs: anker #first-figure bestaat (id="first-figure"). "Install from Disk and pick the zip you got from Gumroad" en "Pro: click Figure from rig" staan erin; "No rig? Put the 3D cursor on a joint and click Shoulder, Elbow, Hip, Knee, Ankle or Neck" staat er letterlijk | feit (curl 15 dec) | hoog | |
| 6 | "select Biggie and click Figure from rig" slaat twee stappen uit de docs over: schalen tot ongeveer 0,3 m en Check mesh / Make watertight. De gids dekt ze, maar "To start" leest als de hele route | feit | hoog | zie kan 1 |
| 7 | De knop Figure from rig verschijnt alleen als de mesh een rig heeft ("only when the selected mesh has a rig"). "If it doesn't recognise Biggie's bones" dekt geen rig helemaal niet; de handroute dekt het wel | feit | midden | zie kan 2 |
| 8 | Werkt best op humanoïde rig met twee armen en twee benen, vanaf ongeveer 25 cm: eerlijk en gelijk aan de outreachmail (docs schalen naar 30 cm, geen tegenspraak) | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat wij printten of dat het klikt of past; "If a print works out" laat het open | feit | hoog | 5 |
| 2 | Niets beloofd over Biggie: "works best on a humanoid rig" plus handroute | feit | hoog | 5 |
| 3 | Geen gedachtestreepjes (grep op lange en korte streep: 0) | feit | hoog | 8 |
| 4 | Geen mailadres of persoonsgegevens in de mailtekst; kop noemt thijs@dortus.com als zakelijk afzenderadres, zoals bij egomixer | feit | hoog | 2 |
| 5 | Geen v1.3, geld, prijs behalve "$0", geen affiliate, geen verkooppraat | feit | hoog | opdracht |
| 6 | Instagram-story zonder voorwaarde: "would be very welcome, thanks for offering" | feit | hoog | opdracht |
| 7 | utm_source=outreach-litlee op beide links | feit | hoog | meten |

## Deel C: zou hij het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Hij schrijft los ("awesome dude"); "Thank you, that made my day!" past. De installatiealinea is wat zakelijk voor iemand die net enthousiast ja zei | één persoonlijke zin over Biggie | klein |
| 2 | Volgorde is goed: link, hoe ophalen, hoe beginnen, eerlijke grens, wens om foto | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Duidelijk, kort genoeg, elke stap klopt met pagina en docs; vergeleken met het goedgekeurde egomixer- en hakua-antwoord even helder |
| Zou ik het zelf gebruiken op basis hiervan? | 8 | Weet precies wat te klikken; eerlijke grens voorkomt teleurstelling bij een beer |
| Zou Thijs er trots op zijn? | 8 | Warm, geen druk, geen overbelofte |

## Moet
Geen.

## Kan
1. Stappen volledig maar kort (deel A 6). Vervang "To start: install the zip in Blender, select Biggie and click Figure from rig. Pro reads the rig and places the ball joints and hinges." door:
   "To start: install the zip in Blender, scale Biggie to about 30 cm (12 in), click Make watertight if the mesh check asks for it, then select Biggie and click Figure from rig. Pro reads the rig and places the ball joints and hinges."
2. Geen rig ook dekken (deel A 7). Vervang "If it doesn't recognise Biggie's bones, you can place each joint by hand:" door:
   "If Biggie has no rig, or Pro doesn't recognise his bones, you can place each joint by hand:"
3. Iets losser, past bij zijn toon (deel C 1). Vervang "Thank you, that made my day!" door:
   "Thank you, that made my day! I'd love to see Biggie standing on a desk."
4. Alleen als de mail niet op 15 dec weggaat: vervang "The newest version, 1.2.29, came out today." door "The newest version is 1.2.29."
