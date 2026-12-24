# Keuring D103: hulppagina gratis Click Joints (E59) · do 24 dec 2026
**Uitslag: `e59-landing.patch` NEE, 7. `d103-landing.patch` JA, 8.** De vervangteksten hieronder schreef ik zelf: de hoofdchat leest ze bij het plaatsen nog een keer als beginner.
Gekeurd op code van 0.1.14 (winkelzip), 0.1.15-c en 0.1.16-gratis. Niet in Blender gedraaid, niet in een browser gezien: bekijk hem op 390 en 1200 breed.

## 1. Klopt elk antwoord? (GEZIEN in de code)
| Antwoord | 0.1.14 en 0.1.15-c | 0.1.16 | Oordeel |
|---|---|---|---|
| Too thin | "Too thin here for a ball joint. Try a thicker spot." | "Nothing was cut: too thin here ..."; cursor naast het model krijgt een eigen melding | **Moet:** E59 noemde alleen de maat. Place joint kijkt naar de 3D-cursor en het gekozen deel; een gewone klik verzet de cursor niet. Dat stond er niet |
| Not watertight | Knop komt pas na Check mesh | Knop staat er meteen | Klopt; kopje werkt nu ook als de knop er al is |
| Limb is joined, too close | Beide zinnen staan letterlijk zo in de melding | zelfde | Klopt |
| Voorbeeld niet te zien | 117 mm, op de cursor, dus in de startkubus | Komt vanzelf in beeld | Klopt |
| Place joint grijs | Grijs zonder gekozen mesh | Alleen nog grijs zonder zichtbaar model | Klopt |
| STL kwijt | Nooit bewaard: tijdelijke map | Ook knop Open export folder | Klopt |

**Knoppen:** "I'm stuck" en "My first joint worked" landen goed. "I just installed it" sprong voorbij de tekening met 1, 2 en 3, terwijl de stappen daarnaar verwijzen. **Moet:** nu `#start`, op de tekening.
## 2. Eerste blik
Kop van 81 (E59) naar 66 woorden; live nu 72. De uitleg over negen stappen is weg. "Stuck?" groeit van 105 naar 395 woorden: veel, maar je zoekt op de vette vraag. Kan later: antwoorden inklapbaar.
## 3. Pro
Bovenaan komt niets over Pro bij; de oude regel "Does your character already have a rig?" blijft staan omdat hij bij de proef hoort. Daarna verplaatsen naar onder de hulp. De nieuwe Pro-zin is een waarschuwing en klopt met D70. Geen gratis proef erbij; de twee oude beloften staan er nog tot `d82-demo-weg.patch` (wacht op Thijs). "All with clothes" blijft ook tot na de proef.
## 4. De proef
**Ja, de wijziging vervuilt hem, beide kanten op:** de knoppen sturen langs Pro heen, "nine rounds" stuurt er juist naartoe. Op 23 dec 0 bezoeken en 0 kliks (GEZIEN); 24 dec is nog niet gemeten. Start, grens en Pro-knop laten staan en de teller niet op nul zetten. De uitslag geldt dan voor de vernieuwde pagina en zegt niets over het effect van de knoppen. Regel voor `commercie/geplaatst.md`:
> - 24 dec UU:MM NL dortus.com live: /click-joints/free/ heeft bovenaan drie knoppen en zes nieuwe antwoorden (site SHA, gekeurd D103). Valt midden in de proef van 60 bezoeken of 20 jan; start, grens en Pro-knop gelijk. Stand tot dan: N bezoeken, K kliks op hulp-pro-rig.

Gaat het veld Website op Extensions naar `/free/`, dan komt er ander bezoek: schrijf dat er op dezelfde manier bij.
## 5. Links, sitemap, Engels
Alle ankers bestaan, ook `#install` en docs `#first-figure`. Sitemapdatum ontbrak, zit nu in de patch (24 dec; later plaatsen is datum aanpassen). Past voor en na d45 en d82-demo-weg met dezelfde uitkomst; de twee zinnen van D47 staan er nog. Engels is gewoon en kort.
## Exacte vervangtekst (rest van E59 inhoudelijk gelijk)
- Onder de knoppen: "Not installed yet? Get it here. No model yet? The steps use a sample character that comes with the add-on."
- "**“Too thin here for a ball joint”, wherever you try?** The joint goes where the 3D cursor is, and a normal click does not move it. Click the part you want to cut, hold **Shift** and right click on the spot, then click *Place joint*. Still too thin on your own model? Then it is usually too small: make it about 30 cm tall (link docs) and try a thick spot first, like a shoulder. The red wire ball only marks the spot, so don't click it."
- "**“Not watertight”, but no *Make watertight* button?** Click *Check mesh* in the *Click Joints* tab, under *1 Place*. Then the button appears. It makes a watertight copy and hides your original. On a detailed model Blender can look frozen for minutes, so let it run."
- Pro-zin: "Pro does not solve this: with a long coat, or trousers whose legs touch, it usually skips the knees and hips."
- "**How many rounds is a whole figure?** Nine: the neck, two shoulders, two elbows, two hips and two knees. You can stop after any of them and export what you have."
## Plaatsen
Site: `git apply d103-landing.patch` (in plaats van E59, niet erbovenop). Repo: `git apply organisatie/codex/team/rollen-2112/d103-meters.patch`: `hulp-begin`, `hulp-vast` en `hulp-verder` in `meters/bronnen.py`, plus een vaste zin over de wijziging bij de uitslag van de proef. De 8 toetsen van de proef slagen, niet aangepast.
