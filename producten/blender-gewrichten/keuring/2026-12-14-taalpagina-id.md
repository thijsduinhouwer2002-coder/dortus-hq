# Keuring: Click Joints-pagina Bahasa Indonesia (dortus-site/click-joints/id/index.html)

Keurder: aparte keurder (leest Bahasa Indonesia), 14 dec 2026. Bekeken: broncode, schermafbeelding headless Edge 1280 breed (lokale server 127.0.0.1:8765), vergeleken met de Engelse pagina en de gids ai-3d-model-poseable.

**Akkoord: ja**, na de 2 Moet-punten hieronder (kleine tekstwijzigingen, geen nakeuring nodig).

## Deel A: taal en toon

| Punt | Oordeel |
|---|---|
| Natuurlijk, santai, kamu | Ja. "Tidak perlu jago Blender", "Aku belum bisa Blender. Tetap bisa?", "jangan di-extract" klinken als een Indonesische maker, niet vertaald. |
| Leenwoorden | Goed: action figure, figure, ball joint, print 3D / di-print 3D, rig, export, checkout. |
| Zoekwoorden | "action figure custom" en "print 3D" in title en description. "bjd" ontbreekt (Kan). |
| Grammatica, spelling | Geen fouten gevonden. "juga pesanan" bij Studio is stijf (Kan). |
| Prijsnotatie US$19 / US$49 | Goed en gangbaar in Indonesië. |
| Beeld | Hero, video (demo-pro.mp4, speelt), 3 stappen met beeld, 2 resultaten, 3 plannen, FAQ: alles staat, niets overlapt of breekt. |

## Deel B: eerlijkheid

| Punt | Oordeel |
|---|---|
| Wij printten / "klikt" | Nergens. FAQ zegt eerlijk: render, geen print. Geen "klik" als pasvorm-claim (alleen "satu klik" = muisklik). |
| Cijfers | 9 dari 9 en 7 dari 9 gelijk aan bron; 14 hari, 30 cm, 5 orang, Blender 4.2, 1.2.25 gelijk. |
| Functies buiten de bron | Stap 2 zegt "ball joint di bahu, leher dan pinggul"; bron zegt "joints at the shoulders, neck and hips", en de resultaatkaart op dezelfde pagina zegt engsel bij pinggul. Tegenstrijdig (Moet 1). FAQ "beri rig ... misalnya lewat Mixamo" staat niet in de bron; de gids zegt rig in de tool zelf (Kan). |
| Eigen munt | Geen claim; FAQ zegt dolar AS. Goed. |
| Gedachtestreepjes | Geen (en dash en em dash geteld: 0). |
| Persoonsgegevens | Alleen thijs@dortus.com. check.py: OK. |
| utm | Alle kooplinks en gratis-links utm_source=dortus-id. Goed. |
| hreflang | ID-pagina noemt en, de, es, fr, id, pt-BR, x-default. Maar de Engelse pagina heeft geen enkele hreflang-alternate, dus de set is niet wederzijdig (Moet 2). de/es/fr/pt verwijzen wel naar id. |

## Deel C: zou een Indonesische maker kopen?

| Lezer | Cijfer | Waarom |
|---|---|---|
| VRoid/VTuber-maker | 8 | Droom meteen in eigen taal, echte video met VRoid-avatar, US$19 eenmalig en geld terug. Twijfel: dollars en Gumroad. |
| 3D-printmaker (figure/BJD) | 8 | Fit test strip, mm, STL per deel, Studio-licentie om te verkopen. Mist "bjd" als woord. |

## Moet

1. Stap 2, tegenstrijdig met bron en resultaatkaart.
   Oud: `engsel dengan batas di siku dan lutut, ball joint di bahu, leher dan pinggul.`
   Nieuw: `engsel dengan batas di siku dan lutut, sendi di bahu, leher dan pinggul.`
2. hreflang niet wederzijdig: de Engelse pagina `click-joints/index.html` heeft geen `<link rel="alternate" hreflang=...>`. Zet daar dezelfde 7 regels als in id/index.html (en, de, es, fr, id, pt-BR, x-default), anders negeert Google de taalset.

## Kan

- FAQ Meshy/Tripo. Oud: `perlu diberi rig dulu (misalnya lewat Mixamo).` Nieuw: `perlu diberi rig dulu, di tool tempat kamu membuatnya.`
- Studio. Oud: `Jual figure, hasil print dan STL buatanmu, juga pesanan` Nieuw: `Jual figure, hasil print dan STL buatanmu, termasuk pesanan custom`
- "bjd" in de description, bijvoorbeeld: `... untuk print 3D: ball joint (gaya BJD) dan engsel di Blender.`
- Ankers #pasos, #precio, #resultados zijn Spaans; onzichtbaar, mag blijven.
