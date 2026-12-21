# Keuring click-joints-v5-n3.patch, 21 dec 2026 21:38 NL, aparte keurder (Claude)
Wat ik keurde: organisatie/codex/team/rollen-2112/site/click-joints-v5-n3.patch (dortus-site, op origin/main 2222d22), toegepast in de worktree v6wt
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Optie-id klopt. curl op https://duinhouwer8.gumroad.com/l/click-joints-pro, data-page JSON, props.product.options: `Lzd8uGgbNKd3Wcu8rV1RBQ==` heet "Studio (commercial licence, up to 5 people)", price_difference_cents 3000 (19 + 30 = 49). Personal is `1mHrvgaPRTHFGYM4QWZSCA==` (0), Supporter `bQN5KRcn2IehQGfNCA1fJA==` (500). GEZIEN. | Feit | hoog | - |
| A2 | JSON-LD blijft geldig: in alle 6 bestanden (en, es, pt, de, fr, id) laadt het ld+json-blok met json.loads. Elk heeft 3 Offers: gratis 0 zonder url, Pro 19 met de kale url (ongewijzigd), Studio 49 met `?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D`. Dat is precies hoe de homepage (curl https://dortus.com/) het heeft. | Feit | hoog | - |
| A3 | origin/main is gelijk aan live: /click-joints/ en /es/ /pt/ /de/ /fr/ /id/ met curl, byte voor byte gelijk (cmp) aan `git show origin/main:...`. | Feit | hoog | - |
| A4 | De patch past: schone kopie op origin/main, `git -c core.autocrlf=false apply --check` geeft geen fout. De patch is gelijk aan `git diff` in v6wt. 6 bestanden, 7 regels erbij, 7 eraf. | Feit | hoog | - |
| A5 | "a Pro button, not in the free version" klopt met de code: de knoppen "Fit test: ball / hinge" staan alleen in `click_joints/betaald/testkaart.py` r228-231; de gratis map heeft geen testkaart, alleen een opmerking in paneel.py r134. betaald/ gaat alleen mee in de betaalde build (docstring betaald/__init__.py, e2e/maak_zip.sh). | Feit | hoog | - |
| A6 | Een gratis lezer krijgt nu eerst een stap die hij kan doen ("print one joint from your model and check how it fits"), en de knop is duidelijk als Pro gemarkeerd. De verwarring uit A16 (n3-claimscan-keuring) is weg. | Feit (tekst gelezen) | hoog | Met de gratis zip de quickstart volgen |
| A7 | Botst niet met de claimlijst: B3 en C3 vragen "test one joint from your own model before printing the whole figure" en geen gratis strip aanbevelen. De nieuwe zin beveelt geen gratis strip meer aan en zegt hetzelfde in iets andere woorden. Geen verboden woorden (clicks, snap, we printed). check.py: OK. | Feit | hoog | - |
| A8 | Geen botsing met #fit-test op dezelfde pagina ("The free fit test strip is being updated... test one joint from your own model before printing the whole figure"): beide zeggen nu één gewricht van je eigen model testen. | Feit | hoog | - |
| A9 | docs/#fittest klopt nog: live (curl https://dortus.com/click-joints/docs/) staat `id="fittest"` met kop "Fit test strip PRO", de knoppen "Fit test: ball / Fit test: hinge", vijf staafjes 0.10 tot 0.30 mm, en daaronder de melding over de gratis strip. Precies wat de quickstart nu belooft. | Feit | hoog | - |
| A10 | In de Pro-zin ontbreekt nu het printen zelf: "click Fit test: ball, then Export STL, set Clearance to the joint that turns without wobble". Vroeger stond "Print the Fit test strip" vooraan; nu volgt "set Clearance" direct op "Export STL". Te volgen, maar een stap minder duidelijk. | Feit | midden | - |
| A11 | Buiten deze patch: es/pt/de/fr/id regel 87 zeggen nog "Imprime primero la tira de prueba de holgura" (en de vertalingen daarvan) in de stappen. Dat is dezelfde aanbeveling van een strip die voor gratis op pauze staat (B3). De patch maakt het niet erger, maar het Engels en de vertalingen lopen nu uiteen. | Feit | hoog | - |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens, geen nieuwe cijfers, geen AI-woorden, geen gedachtestreepjes in de nieuwe zin. | Feit | hoog | Harde regels 2, 5 |
| B2 | Geen belofte boven wat getest is: er staat niet dat het klikt of past, alleen "check how it fits". | Feit | hoog | Harde regel 5 |
| B3 | Kleine wijziging aan Studio-link (utm/link-klasse) plus één quickstartzin; geen prijs of nieuw product, dus geen Daan of Lotte nodig. | Feit | hoog | CLAUDE.md, Keuren |

## Deel C: is het goed genoeg? (kort)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 8 | Eerlijke, volgbare stap voor gratis en Pro; Studio-link in de zoekdata gaat nu naar de goede optie zoals de homepage. |
| Zou ik het kopen of lezen op basis hiervan? | 8 | Gratis lezer zoekt niet meer naar een knop die er niet is. |
| Zou Thijs er trots op zijn? | 8 | Klein, juist, consequent met #fit-test en docs. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- Kan 1 (A10, Engels, deze stap): de Pro-zin vollediger en zonder dubbele Pro-melding. Voorstel letterlijk: "With Pro, you can also click <em>Fit test: ball</em> (not in the free version), <em>Export STL</em>, print the five small test joints, and set <em>Clearance</em> to the one that turns without wobble. Then hide the Fit test collection (the eye next to it in the Outliner)."
- Kan 2 (A11, vervolgpatch): regel 87 in es/pt/de/fr/id gelijk trekken met B3, de strip niet meer als eerste stap aanraden. Bijvoorbeeld es: "Antes de imprimir la figura entera, prueba una articulación de tu propio modelo: cada impresora es distinta." Dezelfde strekking in pt, de, fr, id; de rij "Tira de prueba de holgura" in de Pro-kolom mag blijven (dat is de Pro-knop).
