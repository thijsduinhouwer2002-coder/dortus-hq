# X89 · Startgids deel 2 naspelen in de cloud · za 26 dec 2026
Speelt stap 3 tot en met 12 na in Blender 5.3.0 met venster: Pro 1.2.31 (commit 7ec70b11, inhoud vergeleken met de verkochte zip) en AvatarSample_D uit `x46-touch-set/bron/D.glb`, byte voor byte gelijk aan de bijlage. Daarna terug naar het bewaarde bestand, Clearance 0.25, opnieuw snijden.
**Hoofdchat**
1. Kopieer `x89-gids.yml` naar `.github/workflows/` en zet in `TOEGESTAAN` van `organisatie/controle/opdracht.py`, onder `x81-clip.yml`:
   `    "x89-gids.yml",                    # 26 dec: startgids Pro naspelen, alleen schermbeelden en verslag als artefact en naar de tak schermen (map x89-gids/)`
2. Commit die twee en deze map, push. Tweede push: `opdracht-voorbeeld.json` als `organisatie/opdrachten/2026-12-26-hoofdchat-x89-1.json`.
3. Advies: eerst `"invoer": {"tot": "5"}` (tot en met Rig found, ongeveer 5 minuten, GOK), dan zonder invoer alles (ongeveer 40 minuten, GOK; een keer Figure from rig duurde in de cloud bij X81 622 s).
4. Tak `schermen`, map `x89-gids/`: `verslag.txt` (lees dit eerst), `contactblad.jpg` (groen klopt, rood klopt niet, oranje niet te zeggen), beeld per stap, `metingen.txt`, `RUN.txt`.

**Lezen:** per stap staat er "echte muisklikken en toetsen" of precies wat het script zelf deed. "Niet te zeggen" is een misser van ons script, geen fout in de gids. Een stap die niet klopt maakt de run niet rood; afbreken wel.
**Nooit in het artefact:** zip, .blend, STL's en logboek. Een controle stopt de job bij iets anders dan jpg en de twee tekstbestanden.
**Nagelezen in de broncode:** Rig found bovenaan het paneel; 0.2 en 0.98 zijn de standaard, Exploded view staat standaard aan; map `click_joints` naast het bestand; Bone Dir staat in Blender 5.3 in een vak dat vanzelf open is.
**Let op in de uitslag, uit de broncode en nog niet gezien:**
- Stap 5: Blender tekent na de import de botten voor het lijf. Een klik op een been kan dus de botten kiezen, en dan staat er geen Rig found. Het script noteert wat elke klik koos. Stap 11 heeft hetzelfde risico.
- Stap 6: Opening heeft drie cijfers en staat er dus waarschijnlijk als 0.980.

**Niet getest:** de workflow, `proef.py` en `voorbereid.py` (geen Blender hier). Wel: Python en YAML nagekeken, `verslag.py` gedraaid en `proef.py` droog doorlopen met een nagebootste Blender (alles lukt niet, en alles leesbaar), beide keren tot het eind.
