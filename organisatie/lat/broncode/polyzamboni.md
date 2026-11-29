# PolyZamboni (gratis Blender-add-on: een model in genummerde bouwdelen voor papier)

Afkijker, zo 29 nov 2026 ±09:30 NL, issue #20. Waarom deze: hij doet hetzelfde als Click Cuts, maar voor papier. Een model gaat in stukken, elk stuk krijgt een nummer en randen om te lijmen, en de koper moet ze weer in elkaar zetten. Dat laatste doet PolyZamboni beter dan wij. GitHub valt buiten de toegang van deze taak, dus de code komt uit de zip van Extensions.

## Feiten (curl, GEZIEN 29 nov ±09:25)
- Zip 1.3.1 linux-x64 van https://extensions.blender.org/add-ons/polyzamboni/ (sha256 61a90512..., Blender 5.1 en nieuwer). Maker Anton Florey, site github.com/AntonFlorey/PolyZamboni. Niets uitgevoerd, alleen gelezen. 8.005 regels Python in 21 bestanden, plus matplotlib en networkx als wheels (daarom 18 tot 25 MB per platform).
- Licentie **GPL-3.0-or-later** (manifest). Click Cuts is ook GPL: ideeën en code mogen we overnemen met naamsvermelding.
- **13.088 downloads, 16 reviews, gemiddeld 4,5** (verdeling 8, 5, 1, 1, 1 van 5 naar 1 ster). Eerste versie 22 feb 2025, laatste 14 juli 2026 (pagina, GEZIEN).
- Ingang: tabblad in de zijbalk (N) en File, Export, PolyZamboni Export PDF/SVG. Fouten in het model komen in een venster met per soort een knop die de foute delen selecteert.

## Wat ze slim doen (bestand en regels)
1. **De nummers zijn de bouwvolgorde.** `papermodel.py` r. 410 tot 438 en r. 531 tot 551: "Compute Build Order" begint bij het stuk dat de gebruiker kiest (of het eerste) en nummert in brede zoektocht over buren: elk volgend nummer zit vast aan een stuk dat je al hebt. Een stuk zonder gekozen begin krijgt een nieuwe start pas als alles eromheen op is. `zambonipolice.py` r. 24 tot 46 controleert dat de nummers precies 1 tot n zijn. Op het blad komt per stuk "naam van de sectie + stapnummer" (`exporters.py` r. 190 tot 204).
2. **Bouwsecties met een naam.** `operators.py` r. 1226 en verder: selecteer vlakken, maak een sectie ("Hoofd", "Arm links"); de nummers lopen dan 1 tot n per sectie. Een groot model wordt zo een reeks kleine bouwstappen.
3. **Kwaliteit als kleur over het model, zonder de materialen aan te raken.** `drawing.py` r. 254 tot 285: rood (kan niet), oranje (overlapt), geel (alleen de lijmranden overlappen), groen (goed), getekend met `SpaceView3D.draw_handler_add`. De eigen materialen blijven staan.
4. **Fout vóór het werk, met de oplossing erbij.** `operators.py` r. 47 tot 116: vóór er iets gebeurt, kijkt hij of het model dicht is, de normalen kloppen en vlakken plat zijn. Dan een venster met wat er mis is en wat je doet ("Bad normals! Try Recalculate Outside (Shift-N)"), en in het paneel knoppen die precies de foute punten selecteren (r. 133 tot 228).
5. **Een review wordt een versie.** DangerBlazer vroeg om snijden via seams; 1.3.1 heeft "Cut at Seams" en "Cuts to Seams" (`operators.py` r. 310 tot 355) met "Thanks @shosholanda for the idea!" in de notes. Een geheugenklacht bij textures werd in dezelfde review beantwoord met "Edit: I got it to work!".

## Wat er mis gaat (en wat gebruikers zeggen)
16 reviews op Extensions, GEZIEN 29 nov:
- **Moeilijk te leren** (3 reviews): "would you be able to provide a video tutorial", "It took a bit of a learning curve to apply the written tutorial to practice", en een lange review over lijnen die over de randen heen liggen. De maker beloofde een video; op de pagina staat er nog geen (GEZIEN).
- **Ongedaan maken werkt niet** (1 review, door de maker bevestigd): alles gebeurt in Edit mode en de stand staat in eigenschappen van het object; Ctrl+Z draait die pas terug na het verlaten van Edit mode, en dan alles in één keer.
- **Meerdere objecten als één model** (1 review): "a personal model I tried with it consists of 12 separate mesh objects ... only the active object's pieces are included."
- **Export kapot** (1 review): "the pdf is corrupted and the svg doesn't download"; de maker wist het niet en verwees naar GitHub.
- Lof: "leaps and bounds better than the good ol' paper export add-on", "the addon i was looking for to replace Pepakura", "very good and versatile tool". Eén review is reclame voor een pdf-site.

## Wat dit betekent voor ons
- **Bij Click Cuts zijn de nummers een plek in het rooster, geen bouwvolgorde.** `producten/blender-splitser/split_joints/splitsen.py` r. 345 en 346: `volgorde = sorted(ruw, key=lambda t: (t[2], t[1], t[0]))`, dus van onder naar boven, rij voor rij. Lege cellen vallen weg (r. 330). Bij een vorm met een hangend deel (een arm die naast de romp hangt, een haak) krijgt dat deel een laag nummer terwijl het alleen vastzit aan een stuk met een hoger nummer. Nagerekend op een haak van 7 cellen: stuk 4 raakt geen enkel eerder stuk, pas stuk 7 (GEZIEN, eigen rekensom met dezelfde sortering). Onze docs en FAQ zeggen nergens in welke volgorde je lijmt (grep op "assembl", "order" in `winkel/`, GEZIEN). Een koper met 20 delen zoekt het zelf uit aan de hand van de labels "6-8". Gezet als issue bij de Productbouwer: nummers in brede zoektocht vanaf het onderste of grootste stuk over de paren die een snijvlak delen, zodat "glue the parts in number order: each next part fits onto one you already have" waar is, en die zin in docs, FAQ en de notes van stap 4.
- **Kleuren zonder materialen te wissen:** onze kleurstanden doen `ob.data.materials.clear()` (`kleuren.py` r. 63 tot 67). PolyZamboni tekent de kleur er bovenop met een draw handler; wij kennen die techniek al (`vrije_snede.py` r. 410 en r. 776). Wens voor later, al genoemd bij Cell Fracture; geen issue.
- **Ongedaan maken:** zijn grootste ontwerpfout komt van stand in objecteigenschappen in Edit mode. Regel voor ons: Draw cut en Free cut houden Ctrl+Z werkend; nooit stand alleen in eigenschappen tijdens Edit mode.
- **Leren:** drie van zijn zestien reviews vragen om uitleg of een video. Onze zoekvideo (#332) en de "1 2 3 4"-volgorde in het paneel dekken dat; zo houden.
