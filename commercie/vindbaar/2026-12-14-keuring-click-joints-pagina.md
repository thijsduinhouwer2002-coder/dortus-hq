# Keuring ombouw dortus.com/click-joints/, 14 dec 2026, aparte keurder (Claude)
Wat ik keurde: lokale, ongecommitte wijzigingen in dortus-site: click-joints/index.html (nieuw), dortus.css (nieuw), index.html (laadt nu dortus.css), click-joints/landing.js, click-joints/docs/index.html. Vergeleken met HEAD:click-joints/index.html, de lokale server (127.0.0.1:8765) en de screenshots in de scratchpad (desktop, mobiel 390 px, home, naast PSA).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Eén stijl met home: de inline style van home (107 regels) staat regel voor regel ongewijzigd bovenaan dortus.css. De nieuwe regels erachter gebruiken klassen die home niet gebruikt (small, demo, qs, feat, proof, box, install, maker, signup enz. komen 0 keer voor in index.html). home-lokaal-boven.png ziet er hetzelfde uit als home-desktop-boven.png. | feit | hoog | diff van de oude inline style tegen dortus.css |
| A2 | Geen eyebrows, geen inschuif-animaties, geen raster. `style=` komt 0 keer voor in click-joints/index.html. | feit | hoog | grep |
| A3 | Hero: H1 met de droom, één gouden knop "Get Click Joints Pro, $19", "Try it free" (naar #install), en direct daaronder de echte demo-video (autoplay, muted, met reduced-motion-uitzondering in landing.js). | feit | hoog | screenshot nieuw-desktop-boven.png |
| A4 | Quick Start: de 7 stappen en de regel eronder staan woord voor woord gelijk aan de oude pagina (alleen het lege `<span>` bij stap 2 is weg). | feit | hoog | naast elkaar gelezen |
| A5 | Woorden in `<main>` zonder het Blender-blok: oud 3149, nieuw 1111 (eigen telling, GEZIEN). 7 H2 in plaats van 15. Doel was ±800; het verschil zit vooral in de Quick Start die letterlijk moest blijven. | feit | hoog | telling met python op beide bestanden |
| A6 | Alle Gumroad-links met utm uit de oude pagina staan er nog (blender-landing, blender-landing-onder, hero, dortus-quickstart, compare, pro, dortus-already-free). Nieuw: een eigen Studio-knop (option Lzd8..., utm_content=studio, event koop-gumroad-studio); die option-id staat ook al op home en in de docs. | feit | hoog | vergelijking van alle href's |
| A7 | Umami-events die van de pagina verdwenen: `faq-demo`, `results-demo` (staat nu in de docs), `naar-click-cuts` (Click Cuts staat in de vriezer, terecht). Minder vaak: gratis-zip 2 naar 1 (de zip-knop in de hero is weg; hero gaat nu via `naar-gratis` naar #install), gratis-extensions 3 naar 1, koop-superhive-pro 2 naar 1. Nieuw: naar-gratis, koop-gumroad-studio, extra naar-docs. | feit | hoog | telling per event |
| A8 | landing.js zoekt voor Blender-bezoekers nog `.site-header a.btn[href="#install"]` om die in een Pro-knop (plek blender-landing-kop) te veranderen. Die knop bestaat in de nieuwe kop niet meer: dode code, en dat meetpunt valt weg. Het blok #from-blender zelf werkt nog. | feit | hoog | landing.js regel 12 tegen de nieuwe header |
| A9 | Ankers waar elders naar gelinkt wordt staan er allemaal: #fit-test, #pro (nu de hero), #pro-demo, #results, #creators, #support, #compare, #install, plus #privacy en #quick-start. Weggevallen ids (#in-short, #will-it-work, #your-prints, #droom-hero, #features) worden nergens in dortus-site of dortus-hq naar gelinkt (grep). | feit | hoog | grep over beide repo's |
| A10 | De docs bevatten de verplaatste inhoud echt: #results (volledige tekst, 6 renders, lijsten geplaatst en overgeslagen), #compare-table (de hele tabel plus updates en Personal naar Studio), #privacy, #fittest-print; ze staan ook in de inhoudsopgave. | feit | hoog | git diff van docs/index.html |
| A11 | Alle interne links en bestanden geven 200 op de lokale server (docs, prints, creators, press, privacy, terms, support, gidsen, mp4, zip, stl, dortus.css). | feit | hoog | curl per pad |
| A12 | Affiliate (40%, Become an affiliate, Creator kit), prijzen $19 en $49, de gratis zip (0.1.12) en de Kit-inschrijving staan er en werken. | feit | hoog | broncode en screenshots |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen nieuwe persoonsgegevens. "Wie maakt dit" noemt alleen Dortus, geen naam of foto. De mailto-teksten "Hi Thijs" zijn netjes "Hi" geworden. Wel staat het adres thijs@dortus.com zichtbaar in dat blok (stond al op de oude pagina en op home). | feit | hoog | regel 2 |
| B2 | "a small company in the Netherlands. Every release is tested in Blender before it ships." Komt overeen met wat home al zegt ("from the Netherlands", "Every release of Click Joints is tes[ted]"); geen verzonnen verhaal. | feit | hoog | regel 5 |
| B3 | Geen bewering dat wij printten of dat het klikt; "Renders in Blender, not prints" staat bij de resultaten en in de Quick Start; de proefstrook-tekst zegt "turns without wobble", niet "click". Geen v1.3-functies. Geen AI-beelden. | feit | hoog | regel 5 |
| B4 | Cijfers hebben een bron: 9 van 9 en 7 van 9 met link naar de docs, de koper met alleen twee ellebogen staat er eerlijk bij, Digital Production met link. | feit | hoog | regel 5 |
| B5 | Hero-zin "cuts your ... character into parts with ball joints and hinges" geldt voor Pro; gratis doet geen scharnieren. De volgende zin noemt Pro wel, maar naast "Try it free" kan iemand denken dat gratis ook scharnieren maakt. Licht. | vermoeden | midden | regel 5 (niet meer beloven) |
| B6 | Het blok "Know it fits before you print" mengt Pro (Figure from rig, body-part buttons) en gratis zonder te zeggen wat Pro is. De oude zin "Works best on figures with separate arms and legs" staat niet meer op de pagina (wel FAQ over 30 cm). | feit | midden | regel 5 |
| B7 | Bestanden onder 400 regels (index 321, dortus.css 202). De docs gebruiken nog inline styles en /styles.css, maar dat viel buiten de eis. | feit | hoog | huisregel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Eerste beeld onder de knoppen is een grijs Blender-scherm met een T-pose; de droom (figuur op het bureau, vroid-pose.jpg / og-droom) zie je pas als postzegel bij stap 7. PSA laat meteen het resultaat zien. | Video laten beginnen of eindigen met de render op het bureau, of die render klein naast/onder de H1. | midden |
| C2 | De renders bij "What Pro did" en stap 4 en 6 hebben een bijna witte achtergrond; op de donkere pagina springen ze eruit als geplakte vlakken. | Dezelfde renders op donkere of aubergine achtergrond. | midden |
| C3 | bend.jpg en panel.jpg hebben hun eigen kop ingebakken ("Drag the bend. Red means too far.", "Good fit, measured in mm."): de kop staat er dus twee keer. | Beelden zonder tekst, of de HTML-kop korter. | klein |
| C4 | Op mobiel (390 px) is het menu helemaal weg (header nav display:none, zelfde als home). Geen weg naar Pricing of Docs bovenaan. | Eén kleine "Get Pro"- of "Docs"-link in de kop op mobiel. | klein |
| C5 | Wie in de kop op Docs klikt, komt in de oude lavendel huisstijl: daar staat nu juist de verplaatste inhoud. | Docs ook op dortus.css zetten (volgende run). | midden |
| C6 | Inschrijfknop was op nieuw-mobiel-4.png wit op wit; de css heeft nu `.signup button { background: transparent; color: var(--ink) }` en wint op specificiteit van `.btn`. Niet opnieuw op beeld gezien. | Even een nieuwe mobiele screenshot maken voor live. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast PSA (https://www.physicalstarlight.com/, naast-oud-nieuw-psa.png): zelfde patroon (donker, één accent, H1 plus één zin, één hoofdknop). Rustig, één stijl met home, geen sjabloon-gevoel meer. Minder dan PSA door het grijze Blender-scherm als eerste beeld en de witte renders (C1, C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Droom in de kop, echte opname van één klik, eerlijke resultaten met wat mislukte, prijs en garantie meteen zichtbaar. |
| Zou Thijs er trots op zijn? | 8 | Zijn twee klachten (AI-site, andere kleur) zijn opgelost; de pagina is een derde zo lang en oogt als hetzelfde bedrijf als home. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. landing.js: de dode header-swap (A8) weghalen of vervangen door een Pro-knop in de nieuwe kop voor Blender-bezoekers, zodat meetpunt blender-landing-kop terugkomt.
2. Meters: de hero meet nu `naar-gratis` in plaats van `gratis-zip`/`gratis-extensions` met plek hero; meld dat in meters/stand.md zodat de daling van gratis-zip vanaf de hero niet als echte daling wordt gelezen. `faq-demo` is weg (demo-aanvragen lopen nu via pro-demo-mail en twijfel-demo).
3. Hero-zin: "Pro cuts ..." of "ball joints (and hinges in Pro)" om B5 weg te nemen; in "Know it fits" de Pro-onderdelen als Pro aanduiden (B6) en "Works best on figures with separate arms and legs" terug in de FAQ.
4. Beeld: droomrender dichter bij de hero (C1), renders op donkere achtergrond (C2), ingebakken koppen (C3).
5. Docs naar dortus.css (C5); mobiel een link in de kop (C4).
6. Interne links naar drie gidsen (hinge-joint, make-model-poseable, print-in-place-joints) en /avatar/ zijn van de pagina verdwenen; staan wel op /click-joints/gids/. Eventueel één terug in de voet voor vindbaarheid (hinge-gids is Pro-relevant).
7. Overweeg in "Wie maakt dit" een adres zonder voornaam, als Thijs dat wil (B1); nu is het gelijk aan home.
8. Woorden 1111 tegen doel ±800: eventueel de Install-tekst en de plans-note inkorten; de Quick Start blijft.
9. Sleeplink in Install wijst nog naar v0.1.11 terwijl de zip 0.1.12 is (was al zo).
10. Na live zetten: nieuwe mobiele screenshot van de inschrijfknop (C6) en curl-controle.
