# Keuring N4 kerstposts 24 en 25 dec, ma 21 dec 2026, aparte keurder (Claude-agent)
Wat ik keurde: `organisatie/codex/team/rollen-2112/n4-kerstposts.md` (ongecommit, versie van 21 dec 21:17 NL)
Akkoord: nee

## Deel A: doet het wat beloofd is?
(opdracht hoofdchat: inspelen op einde CatPin-actie 24 dec 12:00 NL, één post per kanaal voor 24 en 25 dec, eigen utm_source, tijdstip per post, droom eerst, claimlijst)

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Tijden kloppen: CatPin `priceValidUntil` 11:00 UTC = 12:00 NL = 05:00 CST (n4-2112.md r10). Post 1 do 24 dec 16:00 NL = 15:00 UTC = 09:00 CST, post 2 17:00 NL = 10:00 CST, post 3 vr 25 dec 16:00 NL = 09:00 CST. NL min 7 uur klopt (UTC+1 tegen UTC-6). Alle posts vallen na het einde van CatPin en ruim voor ons einde (26 dec 23:59 CST, kaart r12) | Feit | hoog | n.v.t. |
| A2 | Elke post heeft een eigen utm_source (`itch-devlog-xmas`, `blenderartists-xmas`, `superhive-post-xmas`) en een tijdstip. Links goed gevormd (één `?`, `&` tussen parameters). itch-pagina en BA Promotions geven 200 met curl; Superhive geeft 403 aan curl (Cloudflare, niet omzeild, G1), het productadres is eerder GEZIEN in de kaart | Feit | hoog | n.v.t. |
| A3 | **Meten klopt niet.** De tekst zegt "kliks per `utm_source` (Umami)", maar alle drie de links landen direct op superhivemarket.com. Umami ziet die kliks niet; `meters/LEESMIJ.md` r37: links die op itch of Superhive landen staan op "niet meetbaar", "daar zien wij bezoek noch verkoop per bron". De utm_sources zijn dus aanwezig maar meten niets, en staan ook niet in `BRONNEN` van `meters/bronnen.py` | Feit | hoog | een Superhive-verkoop per utm_source zien in het makerdashboard (nooit gezien) |
| A4 | **Post 2 kan op Blender Artists niet geplaatst worden.** BA verbiedt AI-geschreven tekst: "majority AI generation is a no-go", "the thread will simply be closed and unlisted" (https://blenderartists.org/t/1598841, al GEZIEN in `v1-forumvraag.md` r15 en `v1-ba-correctie-keuring.md` r15). Deze post is volledig door een Claude geschreven en zou onder het account van Thijs gaan; eerder vandaag is V1 om precies die reden verworpen | Feit (regel), vermoeden (dat Promotions dezelfde regel volgt) | hoog | een staffbericht dat Promotions is uitgezonderd |
| A5 | Inspelen op CatPin gebeurt alleen via timing ("still on until Dec 26", "Two days left"), zonder CatPin te noemen. Dat is een nette, eerlijke keuze en past bij de opdracht ("slim inspelen"), maar de urgentie is mild: alleen post 3 heeft echte aftel-taal | Feit | midden | n.v.t. |
| A6 | Variantregel Gumroad: "vervang in elke post ... de link door dortus.com/click-joints/". Dat geldt dan ook voor post 3, een Superhive-nieuwsbericht dat klanten wegstuurt van Superhive naar onze site en Gumroad. Dat hoort niet op een Superhive-pagina. Ook heet de campagne in die variant `xmas-30`, terwijl Meten zegt "campagne `superhive-xmas-30`, zelfde naam als de Short en de site", en `kerst-beide.md` voor Gumroad `gumroad-xmas-30` gebruikt | Feit | hoog | n.v.t. |
| A7 | X via Metricool kan niet (geen X-account in het merk): eerlijk gemeld met bron. Superhive-nieuws staat als GOK, maar de kaart zegt al dat in /posts een "Christmas Gifts"-bundel van een maker staat (kaart r37), dus makers kunnen er wel iets plaatsen; de GOK had kleiner gekund | Feit | midden | in Chrome kijken of het makerdashboard een knop voor posts heeft |
| A8 | Wachten op de controle van 22 dec 00:30 (`on_sale:true`) voor plaatsen: goed (E5) | Feit | hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke Pro-zin over plaatsen heeft direct de slotzin "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." Geen "tells you why", geen "whole figure" | Feit | hoog | A1, A2, A5 ok |
| B2 | Gratis-zin post 1 is letterlijk de toegestane B1-zin (zonder "above"); post 2 zegt "free version that places ball and pin joints one at a time" en noemt scharnieren met eindstop alleen bij Pro | Feit | hoog | B1, B2 ok |
| B3 | "from STL parts you print at home or at a print service" (post 2) en "from STL parts ready to print" (post 3): toegestane C1-zinnen. "pose the way you like" (post 1): toegestaan onder C5. Geen "clicks", "snap", "holds a pose", "we printed" | Feit | hoog | C1, C3, C5 ok |
| B4 | "VRoid, VRM or Mixamo character" / "VRoid or VRM character": geen kale "VTuber avatar" | Feit | hoog | D1 ok |
| B5 | Geen bedrag ($13.30/$34.30), "Pro Personal is 30% off" met Studio-regel, "on Superhive" als standaard, Gumroad pas na GEZIEN | Feit | hoog | E1 tot E5 ok |
| B6 | Post 3 "Click Joints Pro turns your rigged VRoid or VRM character into a poseable figure" leest als de hele figuur; de slotzin staat er wel twee zinnen later onder. Grensgeval bij A1 | Vermoeden | midden | A1 |
| B7 | Post 2 noemt Mixamo. Getest: Mixamo-testfiguur 7 van 9, op het eigen Mixamo-model van een koper alleen de ellebogen (claimlijst A1). Met de slotzin niet onwaar, maar het noemen als doelgroep belooft meer dan het bewijs | Vermoeden | midden | CLAUDE.md regel 5 "beloof niet meer dan getest is" |
| B8 | Geen AI in titels, geen gedachtestreepjes in de Nederlandse tekst, geen persoonsgegevens ("staat bij Thijs"), cijfers met GEZIEN/DERDEN/GOK | Feit | hoog | regels 2 en 5, regel 8 |
| B9 | Post 2 onder de naam van Thijs op een forum met AI-verbod (zie A4) | Feit | hoog | CLAUDE.md regel 4 en 5 (eerlijk), BA-regel t/1598841 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Post 1 opent goed met de droom ("standing on your desk"), maar zegt nergens dat het een 3D-print wordt. Een devlog-lezer kent de gratis versie, maar de zin is sterker met print erin | "...as a figure you print and pose the way you like" of de C1-zin "from STL parts ready to print" | klein |
| C2 | Geen enkel beeld. Een devlog of forumpost zonder plaatje van een geprinte of gerenderde figuur valt weg in de lijst; CatPin en Cleave leunen op beeld | een bestaande, gekeurde render (geen AI-beeld) of de explode-render erbij | klein |
| C3 | De verplichte slotzin is lang en staat in alle drie de posts midden in de tekst, vlak voor de kortingsregel. Daardoor eindigt de spanning op een waarschuwing en niet op de droom | volgorde: droom, wat Pro doet + slotzin, kort de droom terug ("Your character, on your desk by New Year"), dan korting en link | klein |
| C4 | Post 3 "Two days left" en "Merry Christmas" is de beste: warm, kort, duidelijk eind. Post 1 en 2 zouden "ends Dec 26" in de titel winnen bij dezelfde lengte | "ends Dec 26" in plaats van "until Dec 26" | klein |
| C5 | Lengte past bij een devlog en promo (4 tot 5 zinnen). Cleave (https://v4ss3ur.gumroad.com/l/cleave, curl 21 dec) zegt in één regel wat het doet: "Cut oversized models and rejoin them with connectors". Onze posts zijn even kort maar minder concreet over het resultaat | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Tekst is schoon en eerlijk, maar zonder beeld en met de waarschuwing als voorlaatste zin; Cleave en CatPin (https://alexsokol.gumroad.com/l/catpin, aftelklok, beeld) zijn concreter en visueler |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Post 3 ja, post 1 twijfel (geen print genoemd), post 2 komt niet eens online (A4) |
| Zou Thijs er trots op zijn? | 6 | Niet op een post die op BA wordt gesloten onder zijn naam, en niet op een meting die niets meet |

## Moet (blokkeert akkoord)
1. **Post 2 (Blender Artists) schrappen of vervangen door een ander kanaal.** BA verbiedt AI-geschreven tekst ("majority AI generation is a no-go", https://blenderartists.org/t/1598841; zie `v1-forumvraag.md` r15); deze post gaat onder de naam van Thijs en wordt dan gesloten. Kies een kanaal zonder zo'n regel, of laat post 2 vallen.
2. **Meten eerlijk maken.** Links die op Superhive landen zijn niet meetbaar (`meters/LEESMIJ.md` r37), dus "kliks per utm_source (Umami)" klopt niet. Of laat de link landen op `https://dortus.com/click-joints/?utm_source=<bron>&utm_medium=social&utm_campaign=superhive-xmas-30` (daar ziet Umami bezoek en de Superhive-knop `koop-superhive-pro`), of schrijf eerlijk "niet meetbaar per bron, alleen Superhive-verkopen 22 tot 26 dec totaal" en zet de bronnen als "elders" in `BRONNEN`.
3. **Gumroad-variant voor post 3 rechtzetten.** Een Superhive-nieuwsbericht linkt niet naar dortus.com of Gumroad: in post 3 blijft de Superhive-link staan. En kies één campagnenaam per winkel die met `kerst-beide.md` klopt (`superhive-xmas-30` / `gumroad-xmas-30`), niet `xmas-30`.

## Kan (mag later)
1. Post 1: zeg dat het een print wordt ("from STL parts ready to print", C1-zin).
2. Een gekeurde, niet-AI render of explode-beeld bij de devlog en de Superhive-post.
3. Volgorde: korting en link niet direct na de waarschuwing; eindig met een korte droomzin voor de link.
4. "ends Dec 26" in titels van post 1 (en 2 als die blijft) voor meer urgentie na het einde van CatPin.
5. Mixamo niet noemen zolang het bewijs 7 van 9 en bij een koper alleen de ellebogen is.
6. Post 3 "turns ... into a poseable figure" eventueel vervangen door "Pro reads your character's rig and places the joints in one click" als eerste Pro-zin (minder A1-grens).
7. De GOK over Superhive-posts verkleinen: in Chrome kijken of het makerdashboard posts toestaat (kaart r37 zegt dat er makerposts in /posts staan).

## Nakeuring
Wat ik keurde: `n4-kerstposts.md` versie 2 (21 dec 21:30 NL), alleen de drie moet-punten en de gewijzigde zinnen tegen `claimlijst.md`. Zelfde keurder, ma 21 dec.
Akkoord: ja

| # | Moet-punt | Oordeel | Bewijs |
|---|---|---|---|
| M1 | Post over Blender Artists schrappen | Opgelost: BA valt af met reden en bron (r12); geen vervangend forum | Feit, hoog |
| M2 | Meten eerlijk | Opgelost: post 1 landt nu op `https://dortus.com/click-joints/?utm_source=itch-devlog-xmas&utm_medium=social&utm_campaign=superhive-xmas-30` (curl: 200; de pagina heeft Umami-events en 4 keer `koop-superhive-pro`). Post 2 staat eerlijk als "niet meetbaar per bron" met verwijzing naar `meters/LEESMIJ.md` | Feit, hoog |
| M3 | Gumroad-variant en campagnenaam | Opgelost: alleen post 1 krijgt "on Gumroad and Superhive", de Superhive-post houdt zijn Superhive-link; één campagne `superhive-xmas-30` voor beide links | Feit, hoog |

Gewijzigde zinnen tegen de claimlijst:
- "a figure you print and pose the way you like" (post 1): C5 ok. Licht verwant aan C1 ("you print yourself"), maar zonder "yourself" en direct gevolgd door "from STL parts ready to print"; geen moet. Kan: "a figure you can have printed and pose the way you like" als je het helemaal strak wilt.
- "Your character, from STL parts ready to print." en "Your VRoid or VRM character, as a poseable figure from STL parts ready to print." : C1 en D1 ok.
- Post 2 opent nu met "Click Joints Pro reads your character's rig and places the joints in one click" plus de A2-slotzin: A1, A2, A5 ok. Mixamo is weg (kan 5).
- Geen bedrag, "Pro Personal is 30% off", "on Superhive" als standaard: E1 tot E5 ok. Geen gedachtestreepjes in de Nederlandse tekst, geen persoonsgegevens.

Kan (nieuw, niet blokkerend):
1. Post 1 zegt "30% off on Superhive" en landt op /click-joints/. Staat `superhive-banner.patch` dan niet live, dan ziet de lezer daar "$19"-knoppen en moet hij zelf naar Superhive klikken. Plaats post 1 pas als de bannerpatch live is (controle: `curl -sL https://dortus.com/click-joints/ | grep -c 'Get it on Superhive, 30% off'` geeft 2).
2. `itch-devlog-xmas` nog in `BRONNEN` laten zetten door de eigenaar van de meters.
3. Een gekeurde render erbij (kan 2 uit de eerste keuring staat nog open).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, droom eerst, duidelijk eind ("ends Dec 26", "Two days left"); nog zonder beeld, maar als tekst op het niveau van Cleave (https://v4ss3ur.gumroad.com/l/cleave) en concreter dan in versie 1 |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Beide posts zeggen nu dat het een print wordt en waar de korting is |
| Zou Thijs er trots op zijn? | 8 | Geen post die onder zijn naam gesloten wordt, meting eerlijk |
