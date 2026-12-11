STATUS: GEKEURD (keuring-sjabloon-pro-demo.md, nakeuring akkoord 11 dec 09:40).

# Sjabloon: antwoord op een "Pro demo"-mail (demostraat, 11 dec 2026)

Gebruik: na `producten/blender-gewrichten/levering/pro_demo.sh` (werkwijze onderaan). Vul `{...}` in uit `joints.txt` en `uitslag.json` van de run. Elk getal komt uit die bestanden (GEZIEN). Een ingevuld antwoord is tekst onder de naam van Thijs: het wordt elke keer gekeurd (regel 4), het sjabloon maakt dat snel, niet overbodig.

Bijlagen: `01-front.png`, `02-exploded.png`, `03-joints.png` uit de uitmap. Geen STL's meesturen (dat is Pro zelf).

---

Subject: Re: Pro demo

Hi {voornaam, alleen als die in de mail staat; anders "Hi,"},

Thanks for sending {naam van het personage of "your character"}. I ran Click Joints Pro on it in Blender: scaled to {hoogte} cm, Make watertight, then Figure from rig. Three pictures are attached: the figure, the parts pulled apart, and a side view with the elbows and knees bent.

**What Pro placed by itself ({aantal geplaatst}):** {korte lijst in gewone woorden, bijvoorbeeld "both elbows and knees as hinges that bend 0 to 135°, the neck and shoulders as ball joints"}.

**What it didn't ({aantal overgeslagen}):** {per overgeslagen gewricht in gewone woorden, met de reden uit joints.txt, bijvoorbeeld "the hips: they sit too close to the other joints at this size"}. {Als het met de hand kan en je dat getest hebt: "With the Hip button and the 3D cursor you can place it by hand." Anders weglaten.}

{Alleen als joints.txt een los stuk noemt, of je iets ziet op de beelden: één eerlijke zin wat er mis is, bijvoorbeeld "One thing to fix before printing: the left lower leg came out as a loose piece inside the body part."}

If you want to try it yourself: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=pro-demo&utm_medium=mail ($19, or $49 for Studio if you want to sell the figures you make).

One question, if you don't mind: where did you see the Pro demo offer? It helps me know what works.

Your model is only used for this demo; I'm deleting it now.

Thijs, Dortus

---

## Regels bij het invullen
- Alleen wat in `joints.txt` en op de beelden staat. Nooit "prints", "clicks", "snaps" of "ready to print": er is niets geprint.
- Overgeslagen gewrichten altijd noemen, ook als het er veel zijn. Liever een eerlijke demo dan een verkoop die terugkomt.
- Een los stuk (`joints.txt`, "Check before you send") altijd noemen; het script vindt het, Pro meldt het niet.
- Geen korting, geen functies van v1.3 of van een Pro-versie die nog niet uit is.
- Prijs: nakijken met curl op de Gumroad-pagina vóór versturen.
- Antwoord binnen 24 uur na binnenkomst. Lukt de run niet (MISLUKT in de log): binnen 24 uur een kort bericht dat het langer duurt, met de reden.

## Werkwijze (demostraat)
1. **Binnenkomst** (hoofdchat): mail met "Pro demo" of "デモ" in het onderwerp. Model (bijlage of downloadlink) naar `dortus-uitgaven/klanten/<voornaam>/<datum>/` (buiten de repo). Eén regel in `commercie/geplaatst.md`: datum, "Pro demo binnen", winkel als ze die noemen; geen naam of adres.
2. **Run** (agent, Blender 5.2):
   `BLENDER=<blender 5.2> PRO_ZIP=<dortus-uitgaven/click-joints-pro-<versie>/click_joints_pro-<versie>.zip> bash producten/blender-gewrichten/levering/pro_demo.sh <model> <dortus-uitgaven/klanten/<voornaam>/<datum>/resultaat> [hoogte_mm]`
   Standaard 300 mm. Getest: FBX (Mixamo) en VRM (VRoid). .blend en GLB uit Meshy of Tripo met rig zijn nog niet gedraaid: bij zo'n model eerst de run, en twijfel in het antwoord eerlijk noemen. Een .vrm wordt als tijdelijke kopie ingelezen en die kopie wist het script zelf. Japanse mails (BOOTH): antwoord in eenvoudig Engels, eerst kort in het Japans dat het antwoord in het Engels is; een Japans sjabloon volgt later. Zonder rig stopt het script ("no armature"): dan in het antwoord eerlijk dat Figure from rig een rig nodig heeft, en dat de body-part-knoppen met de hand werken (alleen noemen als je dat op dit model geprobeerd hebt).
   Duur: Mixamo-figuur (13k vlakken) 134 s: 7 gewrichten, heupen overgeslagen; VRoid AvatarSample_D 179 tot 201 s (twee runs): 9 van 9 (GEZIEN 11 dec, Blender 5.2.5, Pro 1.2.21, testbeelden in de scratchpad van de conversie-agent). Een model met veel vlakken duurt langer (Mixamo-koper 10 dec: 12 minuten).
3. **Kijken**: de drie beelden zelf bekijken (skill `kijken`) op losse stukken, rare snedes en de buigrichting van knieën en ellebogen. `joints.txt` lezen.
4. **Antwoord**: dit sjabloon invullen in `dortus-uitgaven/klanten/<voornaam>/<datum>/antwoord.md`, aparte keurder (skill `keuren`), hoofdchat verstuurt vanaf thijs@dortus.com in de draad.
5. **Wissen** (hoofdchat, direct na versturen): na het versturen het model en `figuur.blend` uit de klantmap verwijderen (beelden, joints.txt en het antwoord mogen blijven voor de meting). Regel in `geplaatst.md`: "Pro demo beantwoord, model gewist".
6. **Meten**: verkopen met `utm_source=pro-demo` in `meters/bronnen.md`; aantal demo's in `geplaatst.md`.
