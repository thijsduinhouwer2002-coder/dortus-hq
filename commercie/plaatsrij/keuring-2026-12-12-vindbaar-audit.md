# Keuring vindbaar-audit Click Joints, za 12 dec 2026, aparte keurder-agent
Wat ik keurde: commercie/plaatsrij/2026-12-12-vindbaar-audit.md
Akkoord: ja (na nakeuring 11:17 NL; eerst nee om b6 citaat en top 10 nr 1)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Alles hieronder met curl nagemeten op 12 dec, hooguit 1 aanvraag per seconde per site.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | c2 klopt: og:title op /click-joints/ is nog `Click Joints for Blender: see how far it bends, before you print`, og:description begint met "Making an articulated action figure?". De meta description is al de droom, dus "og:description gelijk aan meta" werkt | feit | hoog | curl https://dortus.com/click-joints/ |
| A2 | c3 klopt: JSON-LD op /click-joints/ heeft Offers 0 en 19, geen Studio 49. Home heeft wel `Click Joints Pro, Studio (commercial licence)` 49 met Gumroad-url `?option=...` | feit | hoog | curl / en /click-joints/ |
| A3 | c4 klopt: /ja/avatar/ title is `VRoid・VRMアバターを3Dプリントできる可動フィギュアに｜Click Joints Pro（Blenderアドオン）`, zonder 球体関節. 球体関節 is al tag op alle drie BOOTH-items en botst niet met het BJD-besluit van 11 dec (dat ging over de tag BJD) | feit | hoog | curl /ja/avatar/; keuring-2026-12-11-winkelzoek.md B1 |
| A4 | c5 klopt: geen href naar `/click-joints/gids/` op home of /click-joints/, wel naar losse gidsen | feit | hoog | curl, regex op href |
| A5 | c7 klopt: /ja/ en /ja/click-joints/ geven 404 | feit | hoog | curl -w http_code |
| A6 | Het DP-citaat staat letterlijk in het artikel (regel 19 van de .md), en gaat over de kleurring in de **gratis** versie. Het artikel noemt zichzelf geen review; de schrijver zegt "I'll be trying it over the Holidays", hij heeft het dus niet zelf gebruikt | feit | hoog | curl digitalproduction.com/...figures.md |
| A7 | BOOTH klopt: gratis 25 tags zonder アバター/VRoid/VRChat; kit 11 tags; Pro 36; ♡ kit 4, Pro 2, gratis 2. Voorgestelde tags passen bij het product: gratis zegt zelf 「あなたのアバターを、ポーズが取れるフィギュアに」 en het Pro-verschil (1 gewricht per keer) staat in regel 1; de kit is letterlijk een VRoid-avatar als figuur | feit | hoog | booth.pm/ja/items/9296940.json, 9318023.json, 9296907.json |
| A8 | itch gratis: oude korte tekst klopt met de live pagina; nieuwe tekst is 116 tekens (onder 120) | feit | hoog | curl thijs-dortus.itch.io/click-joints; len() |
| A9 | Superhive Pro: 12 tags precies zoals de kaart zegt | feit | hoog | curl superhivemarket.com/products/click-joints-pro |
| A10 | **Top 10 nr 1 en c1 zijn al gedaan.** De hoofdchat diende de sitemap opnieuw in (11 dec 09:32 en 11:04) en vroeg indexering aan voor /click-joints/, /avatar/, /ja/avatar/, /, docs, en alle genoemde gidsen behalve de hub /click-joints/gids/ (geplaatst.md 11 dec 11:04, 11:30, 11:50, 12:12 en 12 dec 09:20). De kaart zegt ook "Thijs (alleen hij heeft de login)", maar de hoofdchat heeft het gedaan. Het nieuwe deel is alleen: indexering van de hub /click-joints/gids/ en Bing Webmaster Tools importeren | feit | hoog | commercie/geplaatst.md regels 520 tot 607 |
| A11 | Kern 1 "dortus.com bestaat niet in de zoekindex" geldt voor de ene zoekmachine van de WebSearch-tool; de kaart zegt zelf verderop dat DuckDuckGo/Bing dortus.com op 8 dec op plek 5 had. De zin in de kern is te stellig | feit | hoog | tekst kaart, kop Kern vs tabel a |
| A12 | Opdracht (b) vroeg per winkel nieuwe titel, tags en eerste zin. De kaart verandert bewust weinig (titels geven plek 1, eerdere kaarten 10 en 11 dec). Dat is terecht en voorkomt dubbel werk; Gumroad en Blender Extensions krijgen met reden niets | feit | midden | meters/zoekplek.md, kaarten 2026-12-10-vindbaar-* |
| A13 | Geen dubbel werk met 10 en 11 dec op b1 tot b4, c2 tot c6: og:title, Studio-Offer, hub-link, BOOTH-avatartags en het DP-citaat staan in geen eerdere kaart als wijziging. Let op: 2026-12-11-dortus-google.md zei "og:title blijft, is al de droom"; dat gold niet voor /click-joints/ (A1), dus c2 is een terechte correctie | feit | hoog | grep op commercie/plaatsrij/2026-12-1[01]-*.md |
| A14 | Tabel (a) is eerlijk gelabeld als GEZIEN via de WebSearch-tool, met de beperking (één zoekmachine, VS-index, niet per se Google) bovenaan. De conclusies volgen uit de rijen | feit | midden | kop kaart; niet na te meten met curl |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | b6 noemt het artikel "the review" ("Read the review"). Het is een artikel; de schrijver heeft het niet getest. Dat belooft meer dan er staat | feit | hoog | regel 5 (eerlijk, niet meer beloven) |
| B2 | b6 zet een zin over de kleurring van de gratis versie op drie Pro-pagina's als "Featured in". Niet onwaar, maar een koper leest het als lof op Pro. Het artikel heeft een zin die wel over Pro gaat (de inleiding, regel 5) | feit | hoog | opdracht: citaat niet verdraaien op Pro-pagina's |
| B3 | Geen v1.3-functies, geen AI in titels, nergens dat wij printten of dat het klikt, geen Pro-reclame in de add-on op Extensions, geen BJD-tag | feit | hoog | CLAUDE.md, besluit 11 dec |
| B4 | Elke regel in top 10 heeft GEZIEN/DERDEN/GOK, effect op verkoop eerlijk als GOK | feit | hoog | regel 5 |
| B5 | check.py: "Controle openbare repo: OK"; geen persoonsgegevens | feit | hoog | regel 2 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het DP-citaat los van zijn alinea zegt een koper niets: "Handy information" over wat? Het is een grapje over vertices, geen bewijs | Gebruik de Pro-zin uit de inleiding van DP: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." Dat is letterlijk, over Pro, en zegt wat je krijgt | klein |
| C2 | itch korte tekst: "get a 3D print ball joint" leest stroef; het oude bewijs "bend range in degrees" valt weg | `3D-printable ball joint`; "fits" mag blijven (stond al in de gekeurde oude tekst, slaat op de automatische maat) | klein |
| C3 | og:title c2 is goed: droom eerst, kort, merk achteraan | geen | |

## Deel C: is het goed genoeg?
Alleen voor teksten die een klant ziet.
| Tekst | Top niveau? | Zou ik klikken/kopen? | Thijs trots? | Waarom, vergeleken met |
|---|---|---|---|---|
| b6 DP-regel (Superhive, Gumroad, itch Pro) | 5 | 5 | 5 | Citaat zonder context, over de gratis versie, "review" klopt niet. ND en Split 3D Print tonen bewijs als tellers of sterren; één heldere zin van een vakblad over wat Pro doet weegt meer |
| b2 itch korte tekst | 8 | 8 | 8 | Droom vooraan, past onder 120, klopt met de gratis versie; naast Pro-tekst van 10 dec ("Your own VRoid, VRChat or Mixamo character as a poseable action figure") net iets minder beeldend, wel goed |
| c2 og:title | 8 | 8 | 8 | Gelijk aan de gekeurde droomzin op de site |
| c4 JA title | 8 | 8 | 8 | 球体関節 is het woord van de koper (まるふし 641 ♡); 「3Dプリントの可動フィギュアに」 is iets minder vloeiend dan het huidige 「3Dプリントできる」, mag blijven |
| c6 DP op dortus.com | 5 | 5 | 5 | Zelfde citaat als b6 |

## Moet (blokkeert akkoord)
1. **b6 en c6: ander citaat en geen "review".** Neem de Pro-zin uit de inleiding van het artikel, letterlijk: `"The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints."` en vervang "Read the review" door "Read the article" (of "Read more"). Nakeuring alleen op deze regel.
2. **Top 10 nr 1 en c1 bijwerken naar wat nog open is.** Sitemap indienen en indexering van /click-joints/, /avatar/, /ja/avatar/ en de genoemde gidsen deed de hoofdchat al op 11 en 12 dec (geplaatst.md). Over blijft: indexering van de hub /click-joints/gids/ (na c5 live) en Bing Webmaster Tools importeren uit Search Console. "Alleen Thijs heeft de login" weghalen; de hoofdchat heeft toegang. Daarmee zakt nr 1 en schuift nr 2 (na Moet 1) of nr 3 naar boven.

## Kan (mag later)
1. Kern 1: "dortus.com staat niet in de index van de WebSearch-zoekmachine" in plaats van "bestaat niet in de zoekindex" (A11).
2. itch korte tekst: `3D-printable ball joint` in plaats van `3D print ball joint` (C2); blijft onder 120 tekens.
3. b1: noteer de terugval ("vrm" geeft na 2 dagen niets: `articulated` terug), zoals b2 die wel heeft.

Nakeuring za 12 dec 11:17 NL: akkoord ja. Moet 1: b6 gebruikt letterlijk de Pro-zin uit de inleiding van het DP-artikel (curl GEZIEN) en "Read the article". Moet 2: oude nr 1 eruit, c1 en nr 10 noemen alleen wat open is (hub /click-joints/gids/ en Bing), hoofdchat in plaats van "alleen Thijs". Kan 1 tot 3 verwerkt; itch-tekst precies 120 tekens.

## Keuring aanvulling za 12 dec 11:24 NL: akkoord ja
Gekeurd: punt 0, b2 (nieuw), b7, c9, c10 en de nieuwe top 10. Alles met curl nagemeten.
- **b7, eerlijk:** de code FREE2PRO is 25%, alleen op Pro, en verloopt 2026-12-18T07:59Z (17 dec 23:59 PST), GEZIEN in de JSON van de Gumroad-pagina. "In one click" staat letterlijk op de Pro-pagina ("Figure from rig (the whole figure in one click, end stops from your rig)") en op Gumroad gratis ("Pro does your whole rigged figure in one click"). Rig lezen, scharnieren en kogels: zie Digital Production en de Pro-pagina's. Gumroad en itch zijn onze eigen winkels, dus Pro noemen mag (niet op extensions.blender.org). Geen v1.3, en nergens dat wij printten.
- **b2:** 114 tekens. Klopt met het besluit van Thijs zoals de hoofdchat het doorgeeft: de gratis versie wordt alleen anders beschreven, niet slechter gemaakt.
- **c9:** echt alleen een klein linkje. De diff vervangt alleen de dode links `/#guides`: in de kop wordt "Guides" "Click Joints" (/click-joints/) en in de voet wordt "All guides" "Click Joints guides" (/click-joints/gids/). Er is niets weggehaald, omgeleid of aan andere inhoud veranderd. Het anker `id="guides"` bestaat niet op de home, dus de links waren echt dood. De oude pagina's staan op noindex, follow (GEZIEN op privacy.html).
- **c10:** 6 regels erbij, alle 6 gidsen geven 200, en de teksten komen uit hun eigen description.
- **Top 10:** de volgorde is te verdedigen (de code loopt af op 17 dec, dus nr 1 eerst). Elke regel heeft GEZIEN of GOK.
- **Deel C, als koper:** het blok in b7 noemt de droom eerst, met de korting erachter: 8. De korte tekst in b2 is helder en eerlijk over gratis tegenover Pro: 8.

Moet: geen.

Kan:
1. Op 6 pagina's staan nog 12 dode links `/#guides`: de/email-anhaenge-nach-jira-migration.html, de/msg-eml-in-jira-oeffnen.html, de/outlook-email-an-jira-anhaengen.html, de/phishing-meldungen-jira-service-management.html, de/winmail-dat-jira-service-management.html en docs/askspace/index.html. Neem ze mee in dezelfde commit.
2. "93 dode links" klopt niet met de diff: daar gaan ruim 140 links `/#guides` weg in 74 bestanden. Zet het getal goed.
3. Het besluit van Thijs ("één klik" is Pro, gratis is één gewricht tegelijk in je eigen sculpt) staat nog niet in organisatie/besluiten.md. Laat de hoofdchat er één regel van maken, zodat volgende kaarten het kunnen aanwijzen.
4. b7: de eerste regel herhaalt op Gumroad gratis bijna de bestaande zin "Pro does your whole rigged figure in one click". Haal de oude zin weg of laat het blok alleen op itch beginnen met de droom. "Got the free version?" past beter dan "Using the free version?" voor iemand die hem nog niet heeft.
