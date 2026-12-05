# Plakkaart: Click Cuts spreekt kopers met een model uit Meshy of Tripo aan (#913)

**Waarom (geld):** Cleave (300+ verkopen) noemt modellen uit zulke programma's als doelgroep; Meshy splitst alleen eigen modellen (DERDEN, `concurrentie.md` regel 80 en 116). Thijs ja 5 dec 10:45 (CLAUDE.md regel 5): alleen als soort model van de klant, niet in titels.
**Test (GEZIEN za 5 dec 17:30 tot 17:40, zip 1.1.17 uit 02b1378, GELIJK 5d049d26, schone Blender 4.2.23 en 5.3.0, Bambu X1/P1, `test/gebruikerstest.py`):** drie modellen uit zulke programma's, zie de tabel onderaan. Alle stukken groen, alle STL-delen waterdicht (trimesh), 3MF op bedden. Seam-join werkt op de Meshy-GLB's ("Seams joined, the model keeps its detail"). Op de Meshy-reus gaven 3 van de sneden de melding "Glue this joint" (vlak te smal of geen veilige plek): dat staat eerlijk in de FAQ. Niet geprint, niet in een slicer gedraaid in deze run.
**Live zip op Gumroad is al 1.1.17:** `total_size` 112291 op de pagina, gelijk aan de gebouwde 1.1.17-zip (GEZIEN, curl 17:33). De zinnen kloppen dus nu al.

## 1. Gumroad, Description. Vervangt de regel "Made for busts, cosplay props, terrain and statues that are too big for one print."

> Made for busts, cosplay props, terrain and statues that are too big for one print. Also for scans and for models made in AI tools like Meshy or Tripo.

Bron: eerste zin ongewijzigd (live). Tweede zin: formuleerregel Thijs 5 dec 10:45 bijna letterlijk ("also for scans and for models made in AI tools like Meshy or Tripo"); scans getest in #923 (buste, Lucy), Meshy en Tripo getest hieronder.

Zelfde vervanging op itch.io (`winkel/plak-itchio.md` regel 44 heeft dezelfde zin) en straks Superhive (`winkel/lancering.md` regel 43).

## 2. Gumroad, Questions. Nieuwe vraag direct na "Does it fix broken meshes?"

> **Does it work on a model from Meshy or Tripo?**
> Yes, on the GLB or OBJ file you download from them. Such models often come in split at their texture seams: Split to fit joins those seams first, so the model keeps its detail, then cuts it into parts that fit your bed, with pins and, where there is room, part numbers. Where a cut face has no room for a pin, it tells you to glue that joint. Tested on two Meshy models and one Tripo model in Blender 4.2 and 5.3.

Bron per zin:
- GLB en OBJ: de Meshy-modellen zijn GLB, het Tripo-model is OBJ (tabel). FBX staat er niet in: niet getest.
- Naden samen, detail blijft: CHANGELOG 1.1.17 ("Split to fit now joins those seams first ... every face of your model stays"); in de test bleven alle 39.110 en 36.952 vlakken, melding "Seams joined, the model keeps its detail" (GEZIEN, log 5.3.0 en 4.2.23).
- Pennen en nummers, passend op je bed: alle stukken groen in beide versies (tabel). "where there is room": op de reus was op 2 sneden geen plek voor het nummer op een deel van het vlak (Kan 1 Daan, #946).
- Lijmen: meldingen "Glue this joint" op de reus (tabel); zelfde woorden als de bestaande FAQ "Thin or hollow models?".
- "Tested on two Meshy models and one Tripo model in Blender 4.2 and 5.3": tabel, GEZIEN. Zegt niets over printen.
- Wat er bewust niet staat: dat het elk model van Meshy of Tripo aankan, en "AI" in de vraag zelf (titelregel).

## 3. Superhive FAQ-tab
Dezelfde vraag en hetzelfde antwoord staan in `winkel/faq.md` (tab-tekst), na "Does it fix broken meshes?". Plakken als Click Cuts op Superhive wordt bijgewerkt.

## Controle na het plakken (curl, geen browser)
```
P=$(curl -sL https://duinhouwer8.gumroad.com/l/click-cuts)
echo "$P" | grep -c 'models made in AI tools like Meshy or Tripo'   # 1 of meer
echo "$P" | grep -c 'Does it work on a model from Meshy or Tripo'   # 1 of meer
echo "$P" | grep -ci 'AI-generated\|made with AI'                   # 0
```

## Testuitslag (GEZIEN, alleen eigen test: modellen nooit in beeld, video of post)

| Model | Bron en licentie | Vlakken | Maat | 4.2.23 | 5.3.0 | Wat opviel |
|---|---|---|---|---|---|---|
| Ridder met zwaard (Meshy, GLB) | HF dataset `tfnn/MESHY.AI_800_GLB_3D-Assets_Categorised_and_Labelled`, bestand `people/knight_big_sword.glb`; door de verzamelaar als MIT gelabeld, gemaakt door gebruikers op de Meshy-Discord (licentie GOK) | 39.110, 6.444 open randen door naden, na samenvoegen 0 | 97 x 201 x 300 mm | 2 stukken groen, 5 pennen (1 D), Seams joined; Draw cut 2 naar 3; 10 magneten 6x2; 3MF "all on one bed"; 2 STL waterdicht | idem | niets |
| Reus met zwaard (Meshy, GLB) | zelfde dataset, `monsters/ogre_sword.glb` | 36.952, 6.252 open randen, na samenvoegen 0 | 394 x 394 x 450 mm | 8 stukken groen, 42 pennen (8 D); 3 sneden "Glue this joint" (vlak 4,4 mm, of geen veilige plek), op 2 sneden geen plek voor het nummer op een deel van het vlak (5.3: 1); 3MF "8 parts on 6 beds"; 8 STL waterdicht | idem | Draw cut van het testscript geweigerd: "The free cut goes through a pin hole ... Move it at least 1.2 mm away": nette melding, geen fout |
| Auto zonder merk (Tripo, OBJ) | HF dataset `Avmromanov/tripoexamples` (apache-2.0), map `17_brandless`, bestandsnaam `tripo_convert_...obj` | 135.102, al waterdicht | 188 x 400 x 126 mm | 2 stukken groen, 4 pennen; Draw cut 2 naar 3; 8 magneten; 3MF "2 parts on 2 beds"; 2 STL waterdicht | idem | niets |

Beelden en logs staan alleen in de run (scratchpad), niet in de repo: licentie van de modellen.
