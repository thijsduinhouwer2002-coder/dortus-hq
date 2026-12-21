# DETAIL-2212 · knie en schouder naast elkaar

**AFGEKEURD, niet plaatsen.** [Stilstaand beeld](Detail.png), 1280 x 720, [keuring](keuring.md) 6, 6, 6. De bewegende lus is er nog niet: het rekenen is om 23:51 gestopt omdat de pc te weinig geheugen had.

Bronstudie, GEZIEN 21 dec 2026 met curl. De productpagina van Pose to Print gaf een Cloudflare-blokkade; daarvan alleen het openbare hoofdbeeld bekeken.
1. Eén verbinding vult het vak ([Cleave, connector](https://public-files.gumroad.com/0jaru4bsydpr2gs226nyrvlbtm7y)): zo zie je op een telefoon wat er beweegt.
2. Elk deel een eigen kleur ([Cleave](https://public-files.gumroad.com/5mt4div40h04s3rty7itx30cs3ds)): je ziet meteen wat los is. Bij ons is het gewricht zelf goudgeel.
3. Eén kort bijschrift linksonder op donker, zoals in Cleaves lussen, met paars en witte kop zoals [Pose to Print](https://assets.superhivemarket.com/store/product/268298/image/xlarge-e3d5552d6a10daf29fc66e2c0c1dca1a.jpeg) en POSE-2112.

Wat je ziet: echte STL-delen van een Pro-uitvoer van [VRoid D, CC0](https://opengameart.org/content/vroid-studio-cc0-models), 30 cm (lokaal `dortus-lokaal/pro-schouder/voor-D`, 18 dec). Geen Blender-render: eigen kleine renderer in Python (`bron/`), dus alleen "Render" in beeld. Kleuren en afstand zijn voor de uitleg. Het hoofd is weggelaten.

GEZIEN in die STL-bestanden:
- Kogel 10,50 mm, kom 10,90 mm, middelpunten binnen 0,001 mm. Speling 0,20 mm per kant.
- Knie: 0, 30, 60, 90, 110, 120, 125, 130 en 135 graden, steekproef tot 1200 punten per deel binnen 22 mm van het gewricht. Geen punt van het ene deel in het andere. Tegenproef op 150 en min 20 graden: wel overlap.
- Schouder: 20 graden in acht richtingen, steekproef van 700 punten per deel. Geen overlap. Tegenproef op 35 en 45 graden: wel overlap.
- Dit is een steekproef rond het gewricht in losse standen, geen bewijs voor de hele beweging, de hele figuur of een echte print. De [hoekmeting van 17 dec](../../hoekmeting-2026-12-17/LEESMIJ.md) op een andere uitvoer van D vond buiten het kniegewricht op 134 graden een eerste raakvlak, en keurde de getallen daar niet goed als bereik van de figuur.

Ruwe uitslagen: [metingen.txt](bron/metingen.txt), scripts `botsing.py`, `cone.py`, `tegenproef.py`. Onbekend: welke versie van Pro deze delen maakte. Zoek dat uit voor plaatsing.

## Nog te rekenen (na 01:00 NL en alleen bij genoeg vrij geheugen)
1. **Knie, los.** Linkerdij en linkeronderbeen, camera schuin van achteren (azimut ongeveer min 40, hoogte 8 tot 15 graden). Onderbeen 12 tot 15 mm recht omlaag, zodat tong en gleuf los in beeld staan. Schaal 16 tot 18 px per mm (nu 8,6). Scharnier minstens zo groot in beeld als de kogel.
2. **Knie, beweging.** Zelfde camera: onderbeen in de gleuf, buigen en terug, weer los.
3. **Schouder, los.** Romp en linkerbovenarm, schaal 13 tot 14 px per mm (nu 8,3), kogel links van het midden. Hals, zijnaad en elleboog buiten beeld door de uitsnede. Model niet oppoetsen.
4. **Schouder, beweging.** Arm op de kogel, rondje van hooguit 20 graden, weer los.
5. **Tekst zonder graden:** "Hinge knee / Bends, then stops" en "Ball shoulder / Tilts and turns", met "Render".
6. **Maten:** lus 1280 x 720, 4 s, eerste beeld ook als PNG op 1920 x 1080, en 2400 x 1200 voor Superhive.

`maak.py` heeft nog de afgekeurde camera, beweging en graden. Pas punt 1 tot 5 eerst toe. Het draait nu als één proces en hervat vanzelf; die versie is nog niet uitgevoerd. De twee woff2-lettertypes uit dortus-site/assets/fonts moeten in de map staan. Op Gumroad speelt een GIF vanzelf, een video niet (`team/rollen-2112/pose-2112-daan.md`).
