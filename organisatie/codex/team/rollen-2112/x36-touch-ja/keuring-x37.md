# Keuring X37 · /ja/touch/ en BOOTH-tekst Click Together · vr 25 dec 2026
**Pagina: JA, 8. BOOTH-tekst: JA, 8. BOOTH-beelden: NEE, alle drie.** Verbeterd in dezelfde bestanden. Zelf verbeterd, dus niet nog eens door een ander gelezen.

**VRM-add-on, wat is echt getest?** Geen testlog van een import met de VRM-add-on gevonden. Wel (GEZIEN, commit 48e27557912, `producten/click-together/e2e/test_bones.py`): .vrm-bestanden via glTF, plus een nagemaakte versie van de gegevens van de VRM-add-on. De code van 0.1.4 leest die botnamen (`bones.py`, `_vrm_names`). /touch/ (24 dec 19:45) zegt niet geprobeerd, /touch/help/ (21:31) zegt wel getest. Niet te bewijzen wie gelijk heeft. Pagina, BOOTH en patch zeggen nu alleen: hij kan die botten lezen, lukt het niet, neem .glb.
- Open: de maakthread (tak `pt/oo8zqi`) moet de zin op /touch/help/ bewijzen of weghalen: "We tested VRoid characters imported with the VRM add-on too." Niet in de patch.

**Verbeterd op de pagina**
1. Stap 3 miste hoe je een .vrm inlaadt en dat beide figuren op dezelfde plek landen. Nog steeds vijf stappen.
2. Tijd was 10 tot 20 s, maar het beeld op de pagina toont "They touch (22 s)". Nu 10 tot 30 s, zoals in onze eigen winkeltekst (`winkel/description.md`). Ook in de patch voor /touch/.
3. Eerlijker: knuffel 2 van 4 goed, arm op schouder mis bij beide VRoid-paren, alleen stilstaande houdingen (bron: live video, `touch-lang/video.md`). Knuffel uit titel en omschrijving, voorbehoud onder het beeld.
4. Beeld met alle houdingen weg: de maker van het tweede paar is onbekend. Namen van de andere twee makers staan nu onder het hoofdbeeld.
5. Japans: titel liep niet ("2人の手をつなぐ"), 戦うポーズ werd 戦闘ポーズ. Menunamen gelijk aan de taalbestanden van Blender 4.2 en 5.3. `inLanguage` naar en, want de add-on is Engels.

**Techniek (GEZIEN):** patch past op 1917670, canonical en hreflang kloppen heen en terug, zip 200 en byte voor byte gelijk aan de site. 0.1.4 is de nieuwste openbare; 0.1.5 is alleen voor Blender Extensions. 360 breed zonder zijwaarts schuiven, ook met alle vragen open. Knoppen en Japanse dank werken. Teller niet live getest.

**Rechten**
- Man: gezicht en haar lijken op een model van siroihakumai (GOK). [Twee modellen](https://booth.pm/ja/items/5658696) uit die winkel zijn vrij te gebruiken zonder naam (GEZIEN), maar dit kostuum vond ik daar niet.
- Paars haar (AnimeFreak): geen bron of licentie gevonden in dortus-hq, BOOTH of op het web. VRoid Hub niet bekeken (inloggen). Kattenoren en zwart pak: maker onbekend.
- Wel goed: AvatarSample_D en G uit de oude alfa (CC0 volgens OpenGameArt, DERDEN). Zo'n beeld bestaat nog niet en moet gerenderd worden, met hand in hand als hoofdbeeld. Dat beeld mist ook op de pagina.
- Let op: dezelfde figuren staan al live op /touch/ en in de video. De maakthread moet de licentiebron noemen; is die er niet, dan de beelden ook daar en op /ja/touch/ vervangen.
