# Keuring E23 · Bone Heat-check deelbaar maken · do 24 dec 2026, 04:25 NL · keurder D71
**Akkoord: nee, nog niet. Cijfer 7.** Patch 7, deelbeeld 8, nieuwsbeeld 6, teksten 7,5. Na punt 1 en 2 mag de pagina live (8, na een blik in een echte browser); de teksten na punt 3. Alles GEZIEN, tenzij er GOK staat. Geen Chrome gebruikt: opmaak op telefoon en breed scherm heeft niemand bekeken.
## 1. Patch
- **Past** op de nieuwste live site (6217e07, na git fetch; index.html is byte voor byte gelijk aan dortus.com). Beeld en .glb staan nog niet live (404): meekopieren, anders werkt de knop niet.
- **Knop werkt** in mijn eigen nagespeelde pagina: 20 verborgen delen, 0 na samenvoegen, vinkje uit, meting `bone-heat-check-proef`. Bij 404 of geen net een nette melding. `test-keuring.js` 24 van 26; 9 en 12 zijn oud.
- **Fout, nagespeeld:** kiest iemand een eigen bestand terwijl het voorbeeld nog laadt, dan verdringt de ridder de uitslag van dat eigen bestand. **Moet:** in `pagina.js` de inhoud van de klik op `proef` vervangen door:
```js
    const nr = ++beurt;
    $("uit").hidden = true;
    zeg("Loading the sample ...");
    try {
      const r = await fetch("sample-knight.glb");
      if (!r.ok) throw 0;
      const b = await r.blob();
      if (nr === beurt) pak(new File([b], "sample-knight.glb"), true);
    } catch (e) { if (nr === beurt) zeg("The sample could not be loaded. Try again, or drop your own file.", true); }
```
- **Klopt:** beveiligingsregel staat het ophalen toe (eigen site); 175.840 bytes is 176 KB; licentie CC0 en KayKit-link werken; het bestand is gelijk aan `Knight-ruw-ctrlz.glb`, waar Blender 5.3 de fout op gaf en na samenvoegen niet. Eigen bestand blijft op de computer: het enige verzoek haalt het voorbeeld op, de meting stuurt alleen soort en ja/nee.
## 2. Kop: E23 heeft gelijk, en het is groter
Bij **6 van de 13** figuren waar punten zonder gewicht bleven, staat nu "this mesh looks fine": Knight, Mage, Rogue en Skeleton Mage (Blender gaf de fout), Barbarian en Skeleton Warrior (stil mis). E23's "hidden parts now" klopt niet voor wie in Blender al samenvoegde. **Moet, in `advies.js`** (staat er 1 keer):
- `"With the doubled points merged, this mesh looks fine"` wordt `` `${mv(rauw, "hidden part")} in this file, ${g(gelast)} after merging doubled points` ``
- `" Already merged them in Blender? Then the export split the seams again, and your mesh is fine on this point. If it still fails, go to step 2."` wordt `" Did you download this model? Then your Blender scene probably has the doubled points too, and Automatic Weights can fail: start with step 1. Already merged them in Blender? Then the export split the seams again: go to step 2."`

Getoetst in een kopie: Knight "19 hidden parts in this file, 0 after merging doubled points", Mage 23 en 0, Barbarian 5 en 0; CesiumMan blijft "We found no hidden parts in this mesh", Michelle blijft "will probably fail" (5 over na samenvoegen). In `test-keuring.js` moeten `GOED` (`1 hidden part in this file, 0 after merging doubled points`) en de zin in 1a mee.
## 3. Beelden
- **Deelbeeld: ja, 8.** Op 400 en 240 breed blijft de kop leesbaar en valt oranje op. Eerlijk: het zijn onze eigen gemeten punten. Veel beter dan nu: live staat een advertentie voor Click Bind. Kan: grijze punten iets groter. Geen winkelhoofdbeeld, dus zonder blinde test (CLAUDE.md); de skill keuren is strenger, de hoofdchat beslist.
- **Nieuwsbeeld: nee, 6.** Maat klopt en geen tekst, maar klein is het vaag, en BlenderNation snijdt bij: in een vierkante uitsnede vallen van beide figuren stukken weg. Voor 19 jan: een figuur in het midden, punten anderhalf keer zo groot.
## 4. Teksten. Geen "beter dan", overal staat wie wij zijn; bij CGDive kennen ze ons al. Vervang:
- **CGDive:** `see which parts can't see their nearest bone, with the free fixes in order` wordt `see which parts are likely to cause the error, with the free fixes in order` (zonder skelet kan de pagina geen bot zien).
- **Khronos:** Task `validate, view` wordt `view, analyze` (hij keurt geen glTF). `marks the mesh parts that cannot see their nearest bone` wordt `marks the mesh parts that probably cannot see their nearest bone`.
- **GameDev.tv:** `it shows which parts can't see their nearest bone and which free fix to try first` wordt `it shows which parts are likely to cause it and which free fix to try first`. Een regel, een keer; weigert de wiki, dan een antwoord en niet nog een draad.
- **CGinterest:** `エラーの原因を` wordt `エラーの考えられる原因を`. `Blenderだけでできる無料の対処法を` wordt `無料の対処法を` (de laatste stap noemt ook een gratis add-on). Achter `隠れたパーツを検出しました` komt `（残りの4体では検出なし）`.
- **BlenderNation, titel:** `Bone Heat Check: a free browser page to find out why Automatic Weights fails`. `it marks the loose parts that can't see` wordt `it marks the loose parts that probably can't see`. `Blender can't give those parts any weight.` wordt `Blender usually can't give those parts any weight.` De cijfers (17, 13, 4) kloppen.
- **BlenderNation, commercieel "No":** verdedigbaar, want de pagina is gratis en de add-on staat open vermeld. Vragen ze toch 25 euro: eerst Thijs.
## 5. Voor Thijs apart
Geen van de vijf vraagt hoe de tekst gemaakt is, voor zover zonder inloggen te zien. CGinterest schrijft alleen dat hun eigen redactie soms AI gebruikt. De puzzel bij Khronos en een account bij GameDev.tv doet Thijs of de hoofdchat.
