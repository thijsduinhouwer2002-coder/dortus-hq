# Photo Relief (gratis Blender-add-on: foto naar printbaar reliëf, lithofaan of stempel)

Afkijker, ma 30 nov 2026 ±15:50 NL, issue #20. Waarom deze: het weekdoel van Click Joints is 473 naar 600 downloads op Extensions. Photo Relief is een gratis printadd-on van 5 KB die in twee maanden 3.885 keer is gedownload, ruim twee keer zo snel per dag als wij. Vraag: waarom groeit hij zo, en wat kunnen wij daarvan overnemen. Code gekloond met `git clone --depth 1` van GitHub (alleen gelezen, niets uitgevoerd).

## Feiten (curl, GEZIEN 30 nov ±15:35 NL)
- https://extensions.blender.org/add-ons/photo-relief/ : versie 1.0.1, gepubliceerd 24 sept 2026, **3.885 downloads, 1 review (5,0)**, 5,0 KB, Blender 4.2 en nieuwer, één tag: **Import-Export**. Eén beeld in de galerij.
- Licentie **GPL-3.0-or-later** (`blender_manifest.toml`). Code: https://github.com/bahaehmimdi/blender-photo-relief , 266 regels Python (`__init__.py` 169, `relief.py` 97).
- Ter vergelijking, zelfde moment: **Click Joints 496 downloads, 0 reviews**, gepubliceerd 8 nov, tags Mesh, Modeling, Sculpt. **Sculpt Join** (gepubliceerd 10 nov, 1 review 5,0): 1.033 downloads.
- Per dag (gerekend uit de cijfers hierboven): Photo Relief ±58, Sculpt Join ±52, Click Joints ±23.

## Wat ze slim doen (bestand en regels)
1. **De bouw zelf zonder Blender, dus testbaar.** `relief.py` is puur numpy ("no bpy, so it can be tested outside Blender", r. 2 en 3): helderheid, verkleinen, gladmaken, hoogte per pixel, en een gesloten raster met bodem en zijwanden (`solid_grid`, r. 69 tot 97).
2. **Snel: de mesh in één keer met `foreach_set`.** `__init__.py` r. 74 tot 82: punten, lussen en vlakken als numpy-rijen erin, daarna één keer normalen goed zetten met bmesh (r. 83 tot 88) en `me.validate()`. De enige review prijst juist dat: "ci mette 5 secondi a creare un rilievo" (Stefano-cavazzin).
3. **Altijd echte millimeters.** De mesh wordt gebouwd met 1 eenheid = 1 mm en het object krijgt schaal `0.001 / unit_scale` (r. 113 tot 115), dus de maat klopt in elke scène.
4. **Eén keuze zet de rest goed.** Kies je Stamp, dan gaat Mirror vanzelf aan, zodat de afdruk goed leesbaar is (`_on_mode`, r. 22 tot 24). Het paneel toont alleen de velden van de gekozen modus (r. 139 tot 147).
5. **Netjes opruimen.** Het beeld wordt geladen, uitgelezen en direct weer uit het bestand gehaald (`_read_luminance`, r. 48 tot 59).

## Waarom hij zo groeit (zo ver als ik het kan zien)
- **Standaardvolgorde op Extensions is op beoordeling.** Elke tagpagina staat op `sort_by=-rating_sortkey` (GEZIEN: "is-active" in de keuzelijst). Alles met een review staat boven alles zonder. In Sculpt GEZIEN: Sculpt Join (1 review) op plek 17, daarna alleen nog add-ons zonder review, Click Joints op **21 van 22**. In Mesh staat Click Joints op **167 van 174** (pagina 11 van 11, 16 per pagina), in Modeling op **133 van 139** (pagina 9). Photo Relief staat met zijn ene review op 87 van 160 in Import-Export.
- **Eén review tilt ons een flink stuk.** De eerste add-on zonder review staat in Mesh op plek 126 (pagina 8) en in Modeling op plek 103 (pagina 7) (GEZIEN door per add-on de pagina te lezen, binair gezocht; dat de lijst netjes met en zonder review gescheiden is, zag ik volledig alleen in Sculpt, voor Mesh en Modeling is het een GOK op basis van hetzelfde patroon). Met één review zou Click Joints dus ongeveer 41 plekken (Mesh), 30 plekken (Modeling) en 3 plekken (Sculpt) stijgen (GOK, ervan uitgaande dat een 5,0 net boven de groep zonder review landt, zoals Sculpt Join).
- **Hij heeft een zoekwoord helemaal voor zich alleen.** Zoeken op "lithophane" geeft op Extensions alleen Photo Relief (GEZIEN). Lithofanen zijn buiten Blender een bekend printcadeau (GOK). Click Joints heeft dat al voor "joint", "figure", "toy", "action figure" en "ball joint" (overal plek 1, GEZIEN), maar zakt bij de brede woorden: "3d print" plek 14, "print" plek 26, "stl" plek 24 (GEZIEN, zoekpagina met type add-on).
- **Hij belooft een cadeau, geen techniek.** De beschrijving begint met "in one click" en "no internet, no account, no cost", en noemt per modus waar je het voor gebruikt (plaquettes, naambordjes, cadeaus, leer stempelen). Click Joints noemt al actiefiguur, speelgoed, pop en beeldje; dat doen we goed.
- **De maker antwoordt op de review**, in de taal van de schrijver (Italiaans).

## Wat gebruikers zeggen
- 1 review, 5,0, lof voor de snelheid (zie boven). Op GitHub kon ik de meldingen niet lezen: die repo valt buiten de toegang van deze taak (de API gaf 403), de kloon zelf lukte wel.

## Wat dit betekent voor ons
- **Grootste gat (Click Joints, weekdoel downloads): 0 reviews na 496 downloads, en daardoor onderaan in alle drie de tags.** We vragen al om een beoordeling (`click_joints/meld.py` r. 53 tot 115), maar pas na een Good fit én een export (issue 100). Wie vastloopt op "Too thin here" (#593) of nog niet exporteert, ziet de vraag nooit. Gezet als issue bij Bram (zie reactie in #20).
- **Klein, voor later:** de vorm van `relief.py` (rekenen zonder bpy) past bij onze e2e: meer van onze maat- en passingsrekensom buiten Blender testen maakt de tests sneller. Niet nu: één ding tegelijk.
- **Niet overnemen:** één tag. Photo Relief haalde Mesh weg in 1.0.1 ("removed Mesh tag", What's New); waarom staat er niet bij. Voor ons telt eerst een review, want zonder review staan we in elke tag onderaan.
