# X38: schoner gezicht en haar, vr 25 dec 2026
**Uitslag: duidelijk schoner, niet glad.** Ruwe randen in het hoofd (knik boven 35 graden) van 14,4% naar 2,2%. Er blijven blokjes in het haar en in één kleur zijn de ogen bijna vlak. Beeld: `contactblad.jpg` (1 is nu, 8 is de keuze).
Alles GEZIEN in Blender 5.3.0, AvatarSample_G, 300 mm. Eén model getest, niets geprint. Klikken in een scherm niet getest.
**Oorzaak:** een haarlok is in het midden 0,55 mm dik. Solidify van 1,5 mm naar binnen steekt er dus dwars doorheen. "Preserve Volume" (staat standaard aan) trekt het oppervlak daarna naar die binnenlagen toe.

## Keuze: 4 aanpassingen, rond 17 extra klikken of toetsen, GOK 35 seconden film
1. Gezicht: Tab, Alt A, L op neus en beide ogen, Ctrl I, X > Vertices, Tab. Wimpers, wenkbrauwen en ooglijnen weg.
2. Haar en achterhaar: Solidify Simple, 1 mm, Offset 1 (was 1,5 mm, Offset -1). De jurk blijft 1,5 mm.
3. Remesh 0,5 mm met Preserve > Volume uit.
4. Na de kruimels: Modifier > Deform > Smooth, Repeat 10. De STL-export neemt hem vanzelf mee.

| Gemeten | Ruw | Vlakken, STL | Remesh | Kruimels |
|---|---|---|---|---|
| 1 nu | 14,4% | 633.000, 63 MB | 11 tot 28 s | 30 |
| 2 alleen gezicht schoon | 14,0% | 634.000, 63 MB | 11 s | 24 |
| 3 gezicht, Volume uit, Smooth, haar als nu | 3,3% | 625.000, 63 MB | 13 s | 23 |
| 4 voxel 0,3, haar Displace 0,4 | niet gemeten | 1.786.000, 179 MB | 35 s | 89 |
| 8 keuze | 2,2% | 612.000, 61 MB | niet apart gemeten | 10 |
Keuze verder: 301,1 mm, 0 open randen, 1 groot stuk na kruimels weg, rok open, vingers los. Vingers iets dunner (midden 2,0 naar 1,84 mm, gemeten bij 7).
**Afgevallen:** voxel 0,3 (nog blokjes, vol geheugen op de HP bij een tweede run), Offset 0, Displace, meer Smooth (haar wordt log), Boolean (na 3 minuten gestopt). Corrective Smooth en Smooth Shading niet getest.
**Pas op, gidsfout:** alle oogdelen weg (ook het oogwit) laat het hele gezicht wegvallen (beeld 5). De gids zegt nu "delete the inside of the eyes".

## Film: `x38-film.patch` (oud en nieuw per regel, past op main, `git apply --check` goed)
standen.py volledig gedraaid, alle eisen goed. maak_stappen.py en maak_film.py draaien, ankerwoorden kloppen. Nieuwe scène "Clean up the face"; R4 eruit, want een vlak grijs gezicht verkoopt niet (R2 loopt door).
**Opnieuw:** `standen,A6,A7,A8,A9,R1,R2,R3-goed` plus stem en montage. A1 tot A5 en R3-zonder blijven (zelfde 2.204 stukken, met Volume aan).
**Eerst doen:** goedkope proef van R1. Zonder de oogschijfjes verloren de ogen in R1 hun blauw; daarom blijven ze nu, maar R1 met deze stand is niet gezien (slot bezet).

## Gidsen (concept, eerst keuren)
- EN oud "Delete eyelashes and the inside of the eyes and mouth if they are separate pieces: they are too small to print and can leave holes." Nieuw "Clean up the face: select the face mesh, press Tab, then Alt A. Point at the nose and press L, then do the same on both eyes. Press Ctrl I, then X and <em>Vertices</em>, and Tab again. This removes the eyelashes and eyebrows. Keep the white of the eyes: when we deleted every eye part, the whole face fell out."
- EN haar, achter "<em>Simple</em> gave none.": "Set <em>Thickness</em> to 1 mm and <em>Offset</em> to 1, so the hair grows outward." Bij "we used 1.5 mm": "for the dress and 1 mm for the hair". Remesh, achter "to 0.5 mm": ", turn off <em>Volume</em> under Preserve". Na de kruimels: "Back in Object Mode, add a <em>Smooth</em> modifier (Add Modifier, Deform) and set <em>Repeat</em> to 10." Meting: "299.9 mm" wordt "301.1 mm", "about 20 crumbs" wordt "about 10".
- JA oud 「まつげや口の中など、細かすぎるパーツや、」 nieuw 「まつげや眉など、細かすぎるパーツや、」 plus 「白目は残してください。目のパーツをすべて消すと、顔全体が消えました。」 Haar oud 「「幅」は同じ 1.5 mm です。」 nieuw 「「幅」は 1 mm、「オフセット」（Offset）は 1 にします。」 Remesh, achter 「0.5 mm にして、」: 「「保護」の「ボリューム」（Volume）をオフにし、」 Na de kruimels: 「オブジェクトモードに戻り、モディファイアーを追加 &gt; 変形 &gt; スムーズ（Smooth）で「リピート」（Repeat）を 10 にします。」
