# Keuring CGDive: antwoord en artikel Click Bind, 23 dec 2026, aparte keurder
Gekeurd: `v1-cgdive-clickbind-2312.md`. Geen Blender gedraaid, niets verstuurd. Zijn eigen mail niet gelezen (niet te vinden in de gekoppelde Gmail); uitgegaan van bord.md en de opdracht.

## Deel 1, antwoord: concept AFGEKEURD, onderstaande tekst GOEDGEKEURD
<!-- antwoord-definitief-begin -->
Hi,

Thank you for looking at Click Bind, and for the invitation. I'd love to do that article.

My idea: "Bone Heat Weighting failed: what to try first". A short piece with free Blender fixes, a quick start for Click Bind, its limits, and a pointer to the alternatives in your directory.

One thing you should know first: Click Bind was built with Claude, an AI assistant, and the article is being drafted with it too. The add-on itself contains no AI. Is that OK for your site?

If so, which format works best for you: a Google Doc, Markdown or something else? I can include images.

Best,
Thijs
<!-- antwoord-definitief-eind -->
- Affiliatevraag weg: goed. Hij staat uit en het percentage is aan Thijs. Vraagt hij erom (zijn FAQ stelt het op prijs), dan eerst Thijs.
- AI-zin: eerlijk en juist, en goed geplaatst: na het aanbod, voor hij werk doet. Toegevoegd: "The add-on itself contains no AI". Dat klopt (geen AI-model of netwerkaanroep in `click_bind/*.py`, GEZIEN) en is nodig, want zijn site zegt "AI tool submissions will be ignored" (GEZIEN).
- Weg: "I know you can't answer everyone" (klinkt als een verwijt) en "Under 700 words" (het concept telt er al ongeveer 700 en wordt langer).

## Deel 2, artikel: AFGEKEURD, eerst deze punten
Goed: maker en Claude staan bovenaan, gratis stappen eerst, "Skip it", grenzen, prijs $14.99, 25.152 punten en de Mixamo-uitslag kloppen met de live pagina's. Menunamen van stap 1 tot 4 en de installatie kloppen in handleiding of broncode van 4.5 en 5.x. Uitleg over zichtlijn, normalen en wereldmaat klopt met `meshlaplacian.cc` en `armature_skinning.cc` (4.5 en main).

**Moet 1, niet onpartijdig genoeg.** Zijn gids heeft 10 tools onder Automatic Skinning. Over Voxel Heat Diffuse Skinning schrijft hij: "If there is one Weight Painting addon I recommend, it would have to be" die (GEZIEN). Het artikel noemt geen enkel alternatief. Zet na "Where Click Bind fits":
> **Alternatives.** Click Bind isn't the only add-on for this error. CGDive has reviewed Voxel Heat Diffuse Skinning and Adaptive Auto Skinning, both paid. Robust Weight Transfer is free and copies weights from a mesh that already has good ones, so it can replace the last part of step 5. We have not compared Click Bind with any of them.

**Moet 2, stap 5 werkt zo waarschijnlijk niet.** (a) Voxel Size staat standaard op 0,1 m (broncode), veel te grof voor vingers. (b) Binnenstukken zoals ogen laten heat ook na een voxel-remesh mislukken; onze eigen code haalt ze daarom weg (`huid.py`, `_eilanden`). (c) Transfer Weights vult alleen het actieve object, dus per mesh herhalen. Vervang stap 5 door:
> 5. **Use a voxel copy as a weight donor.**
>    - In Object Mode, duplicate the character's meshes (not the armature) and join the copies with Ctrl+J.
>    - In Object Data properties > Remesh, choose Voxel and lower Voxel Size. The default of 0.1 m is too coarse for fingers; try about 0.01 m on a human-sized character. Click Voxel Remesh.
>    - In Edit Mode, delete closed pieces left inside the body, such as eyeballs. They can trigger the same error.
>    - Select the copy, then the armature, and press Ctrl+P > With Automatic Weights.
>    - Select the original meshes, then the armature, and press Ctrl+P > With Empty Groups.
>    - For each original mesh: select the copy, then the original, enter Weight Paint Mode and run Weights > Transfer Weights. In the Adjust Last Operation panel, set Source Layers Selection to All Layers, Destination Layers Matching to By Name and Vertex Mapping to Nearest Face Interpolated.
>    - Hide or delete the copy.

**Moet 3, kniewaarschuwing ontbreekt.** LEESMIJ 16 dec en `v023/standaard-import/E.json` en `F.json`: 0 lege punten, wel elk 2 kniewaarschuwingen (rek 19 tot 20%). Vervang de eerste zin van "What we measured" door:
> We imported a VRoid sample avatar into Blender 5.3 with the glTF importer, with Bone Dir set to Temperance, and removed its weights.

En zet in "Limits" na de zin over de schoen:
> The import setting matters too. With the importer's default Bone Dir, two of our three VRoid samples still got a weight on every vertex, but Click Bind warned about stretching around the knees.

**Moet 4, het rapport somt geen punten op.** De code geeft een aantal, en hooguit vier botnamen. Vervang snelle start stap 5 door:
> 5. **Read and pose.** The report counts vertices without weight, names bones that got nothing (up to four) and warns if a raised arm or bent knee stretches the mesh far. Test an arm and a knee yourself. Ctrl+Z undoes the bind.

**Moet 5, meetlink.** Gebruik `https://duinhouwer8.gumroad.com/l/clickbind?utm_source=cgdive-article`.

**Kan.** Stap 4 na "By Loose Parts": "Do this after step 1, or the mesh may fall apart into many small pieces." Snelle start stap 4: "It leaves out helper bones such as IK targets and lists some of them in the report."

Rest van de snelle start klopt met `__init__.py` en `controle.py`: tab Click Bind, Separate parts op Auto, knop "Bind to rig", vervangen gewichten, de drie weigeringen, 4.2 of nieuwer.

## Beelden: bruikbaar, bijschrift 3 aanpassen
Alle vier bekeken, plus de twee kale renders. Bijschrift 3 moet "the shoe and knee deform" zijn, zoals het beeld zelf zegt. Voor een onpartijdig artikel liever `renders/bind-voor.png` en `bind-na.png` dan beeld 1: zelfde vergelijking, zonder logo en kop. Hoofdbeeld niet meesturen, dat is reclame.

## Eerst echt in Blender draaien (4.5 en 5.3), voor het artikel weggaat
1. **Stap 5 helemaal**, op de VRoid zonder gewichten: lukt heat op de voxelkopie, is 0,01 m genoeg voor de vingers, en komen alle groepen over? Mislukt dit, dan stap 5 schrappen.
2. **Stap 1, 2 en 4** op dezelfde figuur: verandert de foutmelding? Is "bind the main body alone" haalbaar?
3. **Snelle start** een keer met de zip van 0.2.3, van installeren tot Ctrl+Z.

Het antwoord hoeft hier niet op te wachten.
