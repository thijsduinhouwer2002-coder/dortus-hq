# Licenties van de figuren in het Shorts-sjabloon

Nagekeken met curl op do 17 dec 2026 (18:35 NL). Alle drie CC0 1.0: vrij te gebruiken, ook commercieel, zonder naamsvermelding. We noemen de bron toch in elke yt.txt en tiktok.txt.

| Short | Figuur | Bron | Licentie (GEZIEN met curl) | Bestand bij ons |
|---|---|---|---|---|
| S1 | VRoid AvatarSample_G (anime-meisje, vroege VRoid-alfa) | https://opengameart.org/content/vroid-studio-cc0-models (bijlage avatarsample_g.zip) | Pagina: "License(s): CC0" | Pro-delen uit de gratis kit, `dortus-lokaal/hoofdbeeld-pro/stl/G` (buiten git) |
| S2 | Knight (Quaternius) | https://quaternius.com/packs/knightcharacter.html | Pagina: "License CC0" | `commercie/filmpjes/monsters/blends/Knight.blend` (omgezet uit de glb, zie `monsters/proef-2026-11-22.md`) |
| S3 | Mike, mech (Quaternius, Animated Mech Pack) | https://quaternius.com/packs/animatedmech.html | Pagina: "License CC0" | `commercie/filmpjes/monsters/blends/Mike.blend` |

Wat Pro ervan maakte (GEZIEN, Pro 1.2.30, Figure from rig, `sjabloon/pro_run.sh`, uitslag in `dortus-lokaal/sjabloon/pro/*.json`):
- VRoid G op 30 cm: 9 delen, 8 gewrichten. Schouders kogel ±20°, ellebogen en knieën scharnier 0 tot 135°, heupen scharnier 0 tot 56°. Nek overgeslagen (te weinig ruimte), het hoofd zit aan de romp (README van de gratis kit G).
- Knight op 240 mm: 6 delen, 5 gewrichten. Ellebogen en knieën scharnier 0 tot 135° (links 0 tot 136°), nek kogel ±30°. Schouders en heupen overgeslagen: "no room on this 41 mm bone for a ball joint next to the knee".
- Mike (mech) op 225 mm: 7 delen, 6 gewrichten. Ellebogen en knieën scharnier 0 tot 135°, heupen kogel ±20°. Nek en schouders overgeslagen ("only a tiny ball fits here", "no clean spot for a neck ball").

Keuze (besluit hoofdchat 17 dec, rond 18:40): personages uit de set van Codex (animatiestudio, trio-1712) waar dat kan. Ridder en VRoid G staan in die set. De mech is een extra CC0-figuur die schoon door Pro komt: elk deel één stuk, zie `stukken` in de json.
