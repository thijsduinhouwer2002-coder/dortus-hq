# Keuring Dummy 13-plakkaarten en generatortekst met Pro-link (#1177 voor #1176), 8 dec 2026, Daan
Wat ik keurde: commit 9b42c4b: `plak-printables.md`, `plak-makerworld.md`, `plak-thingiverse.md`, `producten/makerworld-gewrichten/LEESMIJ.md` (Description) en de kop van `click-joints-generator.scad`
Akkoord: nee (één moet, klein)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle Pro-zinnen staan letterlijk zo op de live Gumroad-pagina: $19, "stops where your rig stops", "a ball joint at the shoulders, hips and neck", Fit test strip, "14-day money back guarantee", gratis "ball and pin joints, one at a time". | Feit (curl 8 dec, GEZIEN) | hoog | |
| 2 | Links geven 200 (curl, GEZIEN). `option=1mHrvgaPRTHFGYM4QWZSCA==` is de Personal-licentie van $19 (GEZIEN in de paginadata). | Feit | hoog | |
| 3 | De oude generatorzin (gratis maakt eindstop-scharnieren) is terecht weg: de winkel zegt "Hinges with end stops ... are in Pro only". | Feit | hoog | |
| 4 | Licentie MakerWorld: bron is de Printables-versie CC BY 4.0, niet de MakerWorld-kopie CC BY-NC, naamsvermelding en wijzigingen staan erin. Goed. | Feit (tekst gelezen) | hoog | |
| 5 | Gratis link naar dortus.com/click-joints: het blok "You came here from Blender" staat op `hidden`, dus een bezoeker van Printables ziet dat niet (GOK: het script toont het alleen bij utm_source=blender; script niet gelezen). | Vermoeden | midden | pagina openen met utm_source=printables |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | **"a ball joint at the shoulders, hips and neck" belooft meer dan getest is.** In onze eigen proeven (`producten/blender-gewrichten/proeven/`, GEZIEN, grep op de uitslagen) is de heup 35 keer een Hinge en 4 keer een Ball; de nek is vaak overgeslagen (AvatarSample_F 30 cm vandaag: heupen Hinge 0 tot 57, nek weg). Een VRoid-koper krijgt dus geen kogel in heup en nek. Dat de winkel het ook zegt, maakt het niet waar; op een nieuwe plek moet het niet nog eens. | Feit | hoog | CLAUDE.md harde regel 5: beloof nooit meer dan getest is |
| 2 | In `LEESMIJ.md` staat een Nederlandse notitie "(Link en Pro-zinnen di 8 dec bijgewerkt ...)" tussen de Engelse tags en de licentie, binnen "Voorstel titel en beschrijving". Kans dat de hoofdchat hem meekopieert. | Feit | midden | |
| 3 | Of Printables en MakerWorld een link naar een betaald product toestaan: eerlijk als GOK gemeld, staat als controle vóór plaatsen. Goed zo. | Feit | hoog | |
| 4 | Geen persoonsgegevens; de naam van de Dummy 13-maker staat er omdat CC BY dat eist. | Feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het blok staat onderaan, na de printinfo, en duwt niet. Wie Dummy 13 print, wil gewrichten: logische brug naar Pro. | | |
| 2 | Kop van de .scad: "Want these joints cut into your own figure in Blender? See Click Joints". De gratis add-on snijdt geen eindstop-scharnieren zoals de generator ze maakt. Klein, de meeste mensen lezen die kop niet. | "Want joints like these in your own figure?" zoals in de tekst | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 8 | Rustig, duidelijk, prijs en garantie erbij, staat onderaan na de printinfo. Hoe de beste Dummy 13-remixen op Printables naar betaald werk linken, heb ik niet nagekeken (geen voorbeeld in de lat). |
| Zou ik het kopen hierop? | 7 | Ja, maar een VRoid-maker die Pro koopt voor kogels in heup en nek, krijgt scharnieren en een overgeslagen nek: dat wordt een refund of een slechte review, precies wat we nu niet kunnen hebben (0 reviews). |
| Zou Thijs trots zijn? | 7 | Pas als de belofte klopt. |

## Moet / Kan
Moet:
1. In alle vier de teksten (Printables, MakerWorld, Thingiverse, generator-Description) de zin over kogels vervangen door wat getest is, bijvoorbeeld: "a hinge at every elbow and knee that stops where your rig stops, a ball joint at the shoulders, and a list of any joint it skipped and why". (Of andere woorden, zolang heup en nek niet als kogel beloofd worden.)

Kan:
1. De Nederlandse notitie in `LEESMIJ.md` buiten het Engelse tekstblok zetten.
2. De kop van de .scad gelijk trekken met de tekst.
3. Voor de hoofdchat: dezelfde zin staat op de live Gumroad-pagina van Pro. Daar geldt dezelfde regel; ik keurde die pagina nu niet.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
