# Pro demo: van mail tot antwoord (voor de hoofdchat)

Een mail met onderwerp "Pro demo" (blok boven de prijs op dortus.com, Gumroad, Superhive, itch) moet binnen een uur
beantwoord kunnen worden. Eén commando maakt de beelden, de notitie en het antwoordconcept.

**Klantmodellen komen nooit in deze openbare repo.** `maak.py` zet alles in
`C:\Users\thijs\Projects\dortus-uitgaven\pro-demo\<datum-tijd>-<naam>\` (buiten de repo, met een `.gitignore` met `*`
in `pro-demo\`). Een werkmap binnen de repo weigert het script.

## Stappen

1. **Model ophalen.** Bijlage uit de mail opslaan (Gmail, download_gmail_attachment) in je scratchpad of Downloads,
   niet in de repo. Een downloadlink mag ook direct (Dropbox gaat vanzelf; Google Drive of WeTransfer: eerst in de
   browser downloaden). Een .zip mag: het script kiest het model eruit.
2. **Draaien** (vanuit de repo, Git Bash):
   `python3 commercie/pro-demo/maak.py "<bestand of link>" --naam <voornaam>`
   Draait er al een Blender, dan wacht het script (één Blender tegelijk, 16 GB). Duur: VRoid-voorbeeld ±5 min,
   een fijn model van 500.000 vlakken kan 12 min of meer duren.
3. **Zelf kijken** naar de drie beelden in de werkmap (`01-your-model.png`, `02-joints-front.png`,
   `03-joints-side.png`) en `notitie.txt` (geplaatst, overgeslagen en waarom, schaal, eindbericht van Pro). Let op
   losse stukken, een weggevallen lid, raar gesneden haar of kleding. Wil je beter kijken: `demo.blend` openen.
4. **Antwoord afmaken:** `antwoord-concept.txt` (Engels, uit `antwoord-sjabloon.md`). Alleen de regel
   "[Own note ...]" invullen met wat je zelf ziet, of weghalen. Het sjabloon is gekeurd; de rest blijft staan.
5. **Versturen** vanaf thijs@dortus.com als antwoord in dezelfde draad, met de drie png's als bijlage (regel 4:
   de hoofdchat beslist en verstuurt).
6. **Loggen:** één regel in `commercie/geplaatst.md` (zonder naam of adres): "Pro demo beantwoord, N gewrichten".
7. **Wissen** na het versturen (belofte "your model stays yours"):
   `python3 commercie/pro-demo/maak.py --wis "<werkmap>"` (het script drukt deze regel zelf af). Dat wist de
   werkmap én de opgeslagen bijlage als die in Downloads of een tijdelijke map (scratchpad) staat. Staat hij ergens
   anders, dan zegt het script "LET OP: wis de bijlage zelf" met het pad: doe dat dan meteen. Kijk ook of de mail
   zelf de bijlage nog heeft; die blijft in Gmail (alleen Thijs ziet hem).
   Wil de klant een andere maat ("want another size?"), draai dan opnieuw met `--hoogte <mm>` voor je wist.

## Opties

- `--hoogte 300`: hoogte van de figuur in mm (standaard 300, zoals de gids).
- `--zip <pad>`: andere Pro-zip (standaard de nieuwste `click_joints_pro-x.y.z.zip` in `dortus-uitgaven`).
- `--blender <pad>` of `CJ_BLENDER`: andere Blender (standaard 5.3.0 in `C:\Users\thijs\tools\blender`).
- `--wacht 0`: niet wachten op een andere Blender.

## Wat het script doet

`maak.py` kopieert of downloadt het model naar `<werkmap>\in\`, start Blender met eigen lege gebruikersmappen (de
add-ons van Thijs doen niet mee) en `demo_blender.py`. Dat volgt de gids: importeren (.vrm: met de VRM-add-on als
die er is; zo niet, als glTF met Bone Dir Temperance, en dat staat dan in de notitie), alles schalen tot 300 mm,
het lijf kiezen (mesh op de rig met de meeste punten), Check mesh, Make watertight, Figure from rig. Daarna de
drie Workbench-renders met label "Render": voor Pro in eigen kleuren, na Pro de delen grijs en alle
passingvlakken van Click Joints oranje (vooraanzicht en zij). `demo.blend` bewaart de echte Pro-uitkomst.

## Getest (15 dec 2026, Blender 5.3.0, Pro 1.2.29)

GEZIEN, op de laptop, modellen in de scratchpad (niet in de repo):
- VRoid AvatarSample_D (.vrm, CC0, opengameart): geen VRM-add-on, dus glTF-route (staat in de notitie).
  1616 mm binnen, naar 300 mm. 8 gewrichten (ellebogen, knieën, schouders, heupen als scharnier), nek
  overgeslagen: "only a tiny ball fits here (the bone sits near the skin), place it by hand". Lijf: Body. Figure from rig 265 s,
  alles 278 s.
- MakeHuman-mens met Mixamo-rig (`mixamorig:`-namen, de figuur uit `e2e/toetsen_mens_t.py`, als FBX geëxporteerd):
  1816 mm binnen, naar 300 mm. 8 gewrichten, linkerheup "glued seam". Alles 135 s.
- Meshy-model zonder rig (FBX): geen gewrichten, het antwoord citeert "No rig found ..." van Pro.
- Werkmap in de repo: geweigerd. `--wis` buiten `dortus-uitgaven\pro-demo\`: geweigerd.

Keuring: `keuring-2026-12-15.md` in deze map.
