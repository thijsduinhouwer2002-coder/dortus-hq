# Keuring dortus.com in Google (sitemap, interne links, links van buiten), vr 11 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-11-dortus-index.md` en de site-diff (nog niet gepusht, op site-commit 7c5ce7d): index.html, click-joints/index.html, click-joints/docs/index.html, sitemap.xml; schermbeelden menu op 920 en 1280 px.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Live sitemap: 200, application/xml, 19 Click Joints- en avatar-URL's, alle met lastmod 2026-12-08, inclusief /click-joints/docs/. Klopt met de kaart. | Feit (curl) | hoog | |
| 2 | robots.txt: `Allow: /` en de Sitemap-regel. Klopt. | Feit (curl) | hoog | |
| 3 | http, www en zonder slash geven 301 naar https://dortus.com/.../ (gecontroleerd voor /click-joints/, /avatar, /click-joints/docs). /click-joints/index.html geeft 200 met canonical naar /click-joints/. Klopt. | Feit (curl) | hoog | |
| 4 | Canonicals wijzen naar zichzelf op /, /click-joints/, /docs/, /avatar/, /ja/avatar/ en vier gidsen (steekproef). hreflang en/ja/x-default klopt in beide richtingen voor /avatar/. | Feit (curl) | hoog | |
| 5 | Alle nieuwe links in de diff geven 200 live: make-model-poseable, mixamo-character, print-in-place, ball-joint, vroid-vrm-to-3d-print, vrchat-avatar-3d-print, /click-joints/, /avatar/. Ankers #first-figure en #from-rig bestaan in docs. | Feit (curl, grep) | hoog | |
| 6 | Plaklinks met utm geven 200 (/click-joints/docs/?utm_source=superhive-docs..., /ja/avatar/?utm_source=booth-pro...). De vier utm_source-namen komen nergens anders in de repo voor: eigen meetlink per plek. | Feit | hoog | |
| 7 | Winkels: BOOTH Pro 9296907 noemt alleen thijs@dortus.com (geen URL); Gumroad Pro en itch Pro alleen mailto of mailadres; Superhive alleen dortus.com via het makersprofiel, rel nofollow. BOOTH gratis 9296940 linkt /click-joints/#fit-test, BOOTH kit 9318023 /avatar/ met utm, extensions.blender.org https://dortus.com/click-joints/, GitHub-README /click-joints/#fit-test. Klopt met de tabel. | Feit (curl) | hoog | |
| 8 | lastmod 2026-12-11 voor /avatar/ terecht: avatar/index.html is vandaag veranderd in site-commit 7c5ce7d (staat niet in deze diff, wel al in de repo). | Feit (git log) | hoog | |
| 9 | Menu op 920 en 1280 px past op één regel, leest goed; Click Joints en VRoid avatars staan vooraan. | Feit (schermbeelden) | hoog | |
| 10 | De diagnose in de kaart ("Google heeft de sitemap niet opnieuw gelezen") verklaart /click-joints/docs/ ("onbekend"), maar niet /click-joints/ en /avatar/: die zijn "Gevonden, niet geïndexeerd", dus Google kent ze al en kiest ze niet te crawlen. Meer links en lastmod helpen daar maar een beetje; dat gaat om voorrang en kwaliteit van de hele site. | Vermoeden | midden | Search Console na 18 dec: worden /click-joints/ en /avatar/ wel geïndexeerd? |
| 11 | Wat de kaart mist: de sitemap telt 124 URL's, waarvan 60 oude Confluence-, Jira-, Mermaid- en mailpagina's (vriezer, staan live met 200). Voor Google is dortus.com daardoor half een Atlassian-site; dat kan juist de reden zijn dat de nieuwe 3D-print-pagina's lage voorrang krijgen. De kaart zegt alleen "een paar oude Confluence-pagina's" staan er niet in. | Feit (telling) + vermoeden (gevolg) | feit hoog, gevolg laag | Besluit van Thijs of hoofdchat; niet aan deze bouwer. |
| 12 | Links vanaf Superhive en Gumroad zijn nofollow (GEZIEN in de html). Ze leveren vooral bezoekers en ontdekking op, nauwelijks rangschikking. "De grootste gat" klopt voor kopers, minder voor Google. | Feit (nofollow) + vermoeden | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | check.py op de kaart: OK. Geen persoonsgegevens; thijs@dortus.com staat al openbaar op de site. | Feit | hoog | 2 |
| 2 | Geen gedachtestreepjes in de kaart (0 gevonden); kaart in het Nederlands; plakregels Engels en Japans zoals de winkels. | Feit | hoog | 8 |
| 3 | Cijfers zijn GEZIEN of GOK gelabeld, op één na: "het zijn juist de pagina's met de meeste bezoekers" staat zonder bron of label. | Feit | hoog | 5 |
| 4 | Productfeiten in de diff: de docs-zin met "scale it to about 30 cm tall" en "CATS and Unity humanoid bone names" bestond al en blijft gelijk. Geen v1.3-functies, geen beloftes over klikken of printen, geen AI in titels. | Feit | hoog | 5 |
| 5 | "every setting explained" in de plakregel dekt wat /click-joints/ zelf al belooft ("what every setting and button does"). | Feit | midden | 5 |
| 6 | Kleine tegenspraak in de kaart: "De drie Pro-pagina's buiten BOOTH linken nergens naar onze site", terwijl BOOTH Pro ook nergens naartoe linkt en Superhive wel (profiel). | Feit | hoog | 5 (eerlijk) |
| 7 | Mixamo-gids (bestaand, niet in de diff) zegt "0.25 m", de docs zeggen "about 30 cm". Geen fout in deze diff, wel twee maten voor dezelfde stap. | Feit | hoog | productfeit |

## Deel C: is het goed genoeg?
Geen hoofdbeeld of nieuwe winkeltekst onder de naam van Thijs, dus geen blinde test nodig. Het menu oogt rustig en volwassen; de voettekstregel met gidsen is een gewone, nette linkrij. De Japanse plakregel "VRoid アバターからフィギュアまでの流れ（日本語）：URL" is begrijpelijk en natuurlijk genoeg; de URL is goed (/ja/avatar/, title in het Japans, 200).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Doet het het goede werk voor vindbaarheid? | 8 | Juiste, veilige stappen; de grootste vermoedelijke oorzaak (half de site is Atlassian-oud) blijft ongenoemd. |
| Zou een bezoeker de nieuwe links vinden en gebruiken? | 8 | Menu vooraan op desktop, gidsen in de voettekst ook op mobiel. |
| Zou Thijs er trots op zijn? | 8 | Klein, netjes, gemeten. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Zet in de kaart bij punt 1 dat 60 van de 124 sitemap-URL's oude Confluence-, Jira- en mailpagina's zijn, als mogelijke oorzaak (GOK) van "Gevonden, niet geïndexeerd". Vraag voor Thijs of de hoofdchat: die uit de sitemap halen of op `noindex` zetten (live laten staan kan, volgens de vriezer). Dat is het besluit met de meeste invloed op Google.
2. Splits de diagnose: /docs/ was onbekend (sitemap of links), /click-joints/ en /avatar/ zijn gevonden maar overgeslagen (voorrang of kwaliteit).
3. Label "de pagina's met de meeste bezoekers" als GOK of geef de bron, en herschrijf de zin "De drie Pro-pagina's buiten BOOTH ..." zodat hij klopt (vier Pro-pagina's zonder link in de tekst; Superhive alleen via het profiel, nofollow).
4. Noem dat Superhive- en Gumroad-links nofollow zijn: winst is bezoekers en ontdekking, niet rangschikking.
5. Na plaatsing met curl controleren dat de URL klikbaar is (een `href` met de utm), want niet elke winkeleditor maakt van platte tekst een link. Voor BOOTH: zet de URL eventueel op een eigen regel, zonder ： ervoor. Iets natuurlijker kan ook: 「VRoidアバターを可動フィギュアにする手順（日本語ページ）」.
6. Docs-link vanaf de winkels kan naar `/click-joints/docs/#first-figure` met utm, dan landt een beginner meteen op de beginnersstap (zoals het menu op de homepage al doet).
7. Maak de schaal gelijk: Mixamo-gids 0.25 m en docs "about 30 cm" (eigenaar van de gids).
