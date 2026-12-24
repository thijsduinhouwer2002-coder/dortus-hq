# V37 · gastartikelen Blendkit en Superhive af · do 24 dec 2026
**Uitslag:** beide artikelen zijn klaar om op te sturen, met zes beelden, HTML en zip. De mails c1 en c2 moeten eerst op drie zinnen anders (onderaan). Niets geplaatst, verstuurd of gecommit.

Alles staat in `dortus-uitgaven/gastartikel-2412/`: `blendkit.md`, `superhive.md`, mappen `klaar-blendkit/` en `klaar-superhive/` (index.html, article.md, beelden), twee zips van bijna 1 MB, oude teksten en beelden in `oud/`.

## 1. Wissels uit V35
Script: 13 van 13 (Blendkit) en 14 van 14 (Superhive) goed. Oude zin weg, nieuwe precies een keer. Twee oude zinnen (B11, S2) zijn het begin van hun nieuwe zin en staan alleen nog daarin. Daarna wijzigde ik in B8, B9, B10, B11, S6 en S12 nog kleine woorden (lijst bij 3).

## 2. Beelden (alle zes zelf bekeken)
- Oud beeld 3 (bend check) en 4 (rig found) weg. Uitsneden precies zoals V35 schreef; slogan, logo en balk zijn weg.
- **Echt schermbeeld van de gratis knie gevonden** en toegevoegd als `3-two-knees.png`: beide knieen gesneden, "Good fit", "Bends ±30°", wand 1,78 mm. Bron: `click-joints-0.1.15-toets/2412-054339/5.3-gratis/n-knie-2-exploded-aan.png`, Blender 5.3.
- **Let op:** het beeld komt uit 0.1.15, en die is nog niet uit (wacht op ja Thijs). De uitsnede laat de nieuwe regel "First steps" weg. De zichtbare knoppen die ik opzocht (Opening, Collar gap, Exploded view, Show bend range) staan ook in de code van 0.1.14. De uitsnede hoeft dus niet op de uitgave te wachten.
- In dit beeld staat Exploded view aan; wie de stappen volgt heeft hem uit. Het bijschrift zegt dat.

## 3. Gelezen als beginner, naast docs en gratis pagina (niet nagespeeld in Blender)
De negen stappen kloppen met de gratis pagina. Hier zou ik vastlopen; hersteld:
| Plek | Wat er misging | Nu |
|---|---|---|
| Beide, kijkstap | Er zijn meer menu's "View" in beeld | "In the menu above the 3D view" |
| Beide, eigen model | Importeren in het oefenbestand: Export neemt de oefenbenen mee | "Start a new file, hide the cube again" |
| Beide, voor het snijden | Alleen een kopie bewaren: is het bestand zelf nooit bewaard, dan gaan de STL's naar een tijdelijke map | "Save your file and keep a copy" |
| Beide, Fit test | Teststukjes gaan mee met de export | "Hide those before you export the figure." |
| Blendkit, eigen model | VRoid-bestand is niet te kiezen; welk deel aanklikken staat er niet | verwijzing naar stap 1 van deel 2; "Click the body" |
| Blendkit, deel 2 | Nergens hoe je Pro installeert | "Got Pro as a zip? ... Install from Disk" |
| Blendkit, deel 2 stap 3 | Benen openen staat pas na de stappen, dan is het te laat | "Do the legs touch? Read the part about clothes below first." |

Niet hersteld, wel gezien:
- "Convert to mm" komt in beeld bij een figuur van 1,6 m. Wie erop klikt, krijgt 160 mm. Geen van beide artikelen noemt de knop; de docs wel.
- Hoe je op Blendkit een betaalde add-on binnenhaalt, zag ik niet op hun pagina. Daarom "Got Pro as a zip?".
- Superhive nummert het oefendeel niet (vette kopjes). Leesbaar genoeg, de gratis pagina heeft de negen nummers.
- Lengte zonder bijschriften: 1.157 en 1.116 woorden. "About 1,100 words" klopt nog. Knipvoorstel staat in V35.

## 4. HTML en zip
Tekst van de HTML is gelijk aan de .md (script), alle beelden aanwezig met alt-tekst en bijschrift, vier links per stuk, zips heel. Niet in een browser bekeken (geen Chrome). Links naar dortus.com en Pro op Blendkit: 200. Superhive-link niet geopend. De gratis versie op Blendkit staat in ons eigen logboek (0.1.14, 15 dec), pagina niet gezien.

## 5. Mails als redacteur (120 en 117 woorden)
| Mail | Nu | Na de wissel | Waarom |
|---|---|---|---|
| c1 | **NEE, 7** | JA, 8 | Kort en een duidelijk aanbod, maar "five images" klopt niet meer |
| c2 | **NEE, 7** | JA, 8 | Zelfde fout, de lengte ontbreekt en "cut knees" leest raar |

Beide, "I've written a ..." is niet letterlijk waar als Thijs het niet zelf schreef. "We've made" is wel eerlijk.
- c1: `I've written a tutorial for your news page:` wordt `We've made a tutorial for your news page:`
- c1: `It's finished, with five images, captions and alt texts.` wordt `It's finished, with six images, captions and alt texts.`
- c2: `and I've written a guide for your blog:` wordt `and we've made a guide for your blog:`
- c2: `It's finished, with five images, captions and alt texts.` wordt `It's finished: about 1,100 words, with six images, captions and alt texts.`
- c2: `readers cut two moving knees on a sample character with our free add-on.` wordt `readers give a sample character two moving knees with our free add-on.`
- Beide: `Blender stills, labeled as such` wordt `Blender screenshots, labeled as such`
