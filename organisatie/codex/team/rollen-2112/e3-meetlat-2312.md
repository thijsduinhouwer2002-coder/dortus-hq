# E3 · Meetlat Click Bind: klopt 11/5/4, en hoe meten we Surface Heat · wo 23 dec 2026
**Uitslag:** 11/5/4 klopt volgens de vooraf vastgelegde regel, maar niet tegen alle gratis opties. De filmbeschrijving van 25 dec bevat een fout. De proef met Surface Heat staat klaar, droog getest, NIET in Blender.

## 1. Nagerekend (GEZIEN: ruwe json in `dortus-uitgaven/bindmeting-2312/`, scripts in `m27-bindmeting-2312/`)
- 20 figuren, Blender 5.3, Click Bind 0.2.4, een vaste houding: **11 beter, 5 gelijk, 4 slechter** tegen de beste van Automatic Weights en losse delen splitsen (fix 1). Tegen alleen Automatic Weights: 16, 3, 1.
- Bekende figuren 8, 1, 1; tien nieuwe 3, 4, 3. De winst zit dus vooral waar wij eerder op bijstelden.
- **"Gelijk" is te mild.** Scifi-soldaat: Click Bind rekt een deel 78% van de hoogte uit, gratis 1%. Trol: 58 tegen 19%, allebei onbruikbaar. Telt "gratis bruikbaar, wij niet" als verlies, dan is het **11, 4, 5** (scifi-soldaat schuift).
- **"Refused to bind" is onwaar.** Tps-soldaat was na 15 minuten niet klaar en ons eigen script stopte hem.
- Niet gemeten: voxelkopie met de hand, Surface Heat, SkinReady Lite.
- [Meting van AAS](https://jessyleite.dev/posts/automatic-skinning-benchmark-comparison-1-4-4/) (DERDEN, robots.txt gelezen): Surface Heat bond 202 van 202, hoofdbot 75,0% (Mixamo) en 69,4% (RigNet), 0,34 en 0,09 s. Andere figuren, dus niet naast onze cijfers zetten.

## 2. Wat wij zeggen, en vervangzinnen (concept, apart laten keuren)
11/5/4 staat **niet** op dortus.com (alle 82 pagina's uit de sitemap doorzocht) en niet op Gumroad; wel in de film van 25 dec 15:00 en in het artikel bij de Blender-gids. Nergens staat dat wij beter zijn dan alle gratis opties.
| Waar | Nu | Vervang door |
|---|---|---|
| Filmbeschrijving, **voor 25 dec** | `about even on 5 and worse on 4 (one of those it refused to bind). On the ten we had never tested it on before, that was 3, 4 and 3.` | `about even on 4 and worse on 5 (on one of those it had not finished after 15 minutes, so we stopped it). On the ten we had never tested it on before, that was 3, 3 and 4. We did not test other add-ons.` |
| Film 5:39, samen met de nieuwe muziek | `11 better, 5 about even, 4 worse.` | `11 better, 4 about even, 5 worse.` |
| /click-bind/, bewijs, en Gumroad, "The test" | `Click Bind gave all 25,152 a weight.` | `Click Bind gave all 25,152 a weight. A free fix, separating the loose parts first, did too. In our test pose it left 19 of every 100 points that should move out of place, against 13 with Click Bind 0.2.4.` |
| /click-bind/ en Gumroad (de twee gidsen zeggen iets soortgelijks) | `on our clean test models Click Bind did no better.` | `on six test characters that Automatic Weights bound without gaps, Click Bind was better on one, about even on three and worse on two.` |
| /click-bind/, vraag over gratis | `free and paid.` | `free and paid. We have not measured Click Bind against those add-ons.` |
| Gids alternatieven, 5 | `includes Automatic Weights and Voxel Heat Diffuse Skinning.` | `includes Automatic Weights, Voxel Heat Diffuse Skinning and the free Surface Heat Diffuse Skinning, which bound all 202.` |
- **Sterkste ware verkoopzin:** `On three KayKit characters, separating the loose parts left 73 to 91 of every 100 points that should move out of place. Click Bind left 0 to 2.` (90,6, 73,3, 86,8 tegen 0,0, 0,0, 2,2)
- Artikel bij de gids: getal klopt volgens de regel; "11, 4, 5" meegeven bij de herinnering na 28 dec. Bijvangst: /click-bind/ noemt nog 0.2.3, Gumroad levert 0.2.4.

## 3. Meetplan Surface Heat (`producten/bind-to-rig/proef-surface-heat/`)
**Eerst een ja van Thijs:** "Mag ik de gratis add-on Surface Heat downloaden (3,1 MB, van de maker) en het programma erin alleen voor deze proef draaien?" Er zit een los .exe in uit 2022. Kosten: geen.
- **Officieel:** [GitHub van Mesh Online](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning), die verwijst naar [de zip](https://www.mesh-online.net/shd-blender-addon.zip) (2 april 2022, 3.108.076 bytes, GEZIEN met alleen de kopregels). **Licentie:** MIT in `LICENSE`, GPL 2 of later in de kop van de add-on. Gebruik en meten mag; niets ervan in Click Bind overnemen.
```bash
cd /c/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/proef-surface-heat; Z=C:/Users/thijs/Projects/dortus-uitgaven/shd-blender-addon.zip
PY=/c/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/5.3/python/bin/python.exe
curl -s -o $Z https://www.mesh-online.net/shd-blender-addon.zip   # pas na het ja; daarna scannen:
MSYS_NO_PATHCONV=1 "/c/Program Files/Windows Defender/MpCmdRun.exe" -Scan -ScanType 3 -File "$(cygpath -w $Z)" -DisableRemediation
$PY -B -X utf8 proef.py --uitpakken $Z && $PY -B -X utf8 proef.py --alleen riggedfigure && $PY -B -X utf8 proef.py
```
- Zelfde 20 figuren, houding en grenzen als M27 (de code van M27 draait mee en is op sha256 vastgezet). Surface Heat met standaardknoppen, drie keer, middelste telt. Automatic Weights loopt mee als controle; wijkt die af, dan telt het figuur niet. Click Bind komt uit M27; `--cb <map>` meet hem opnieuw, ook voor de snelle kern van E2.
- Start het programma niet, dan stopt alles: dat telt nooit als winst voor ons. Vooraf 1.200 MB vrij en geen andere Blender. Duur 15 tot 30 minuten (GOK). Droge test: 17 toetsen, 0 fout; de echte zip en Blender zijn ongetest.
- **Besluit:** in de strenge telling kan 11 beter met een extra gratis tegenstander niet stijgen, dus STOPPEN met bouwen aan 0.2.4 blijft staan. De proef beslist alleen wat we mogen zeggen, en of een nieuwe kern (`--cb`) de 12 van 20 haalt.
