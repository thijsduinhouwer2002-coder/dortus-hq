# TikTok hook-variant c2: pro-knie (vrije dag, na keuring en blinde test)

- status: rood
- kanaal: tiktok (@dortusstudio, via Metricool, plaatst de Maker van Roep)
- soort: video
- product: click-joints-pro
- bestand: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/commercie/filmpjes/regisseur-44/tiktok-knie-hook-c2.mp4
- bron-Short: lcUBuWMaJ_A "How far can a 3D printed knee bend?" (1.316 weergaven, GEZIEN RSS 1 dec, `marketing/hooks-onderzoek.md`)
- lengte: 13,6 s, staand 1080x1920, 30/1, 407 beelden, 0 tijdstempels buiten 1/30 s (ffprobe, GEZIEN 1 dec ±04:33 NL)
- geluid_check: GOED (gemiddeld -13,5 dB, piek -2,5 dB), 1 dec ±04:33 NL op dit bestand (muziek van v8c, Mixkit, al gekeurd)
- tijd: 2026-12-02T18:00:00+01:00
- doel: https://dortus.com/tt/?utm_source=tiktok&utm_medium=video&utm_campaign=pro-knie-hook-c2
- isAigc: false
- eerste reactie: leeg
- gemaakt_door: Regisseur (issue #704)

## Tekst
```
How far can your printed knee bend? Figure from rig gives every joint a hinge or ball, and red shows where parts would hit. Click Joints Pro: dortus.com/tt #blender #3dprinting #b3d #actionfigure
```

## Na plaatsen
(alleen de Maker: regel onderaan `commercie/geplaatst.md`)

## Keuring
- keurder: Roep-Keurder, 1 dec 2026 ±19:50 NL
- 1 bron klopt: ja (bron-Short en cijfers uit hooks-onderzoek, niet nagerekend, GOK)
- 2 geen AI-zin, geen AI-melding: ja
- 3 geen medische claim: ja
- 4 geen Hats-spelerstekst: ja
- 5 echt beeld zelf bekeken, -geluid.mp4 en geluid_check GOED: NEE. Beelden (0 s, 1 s, midden, eind) bekeken: echte Blender-opnames en render van het product, Haak 'How far can your printed knee bend?' met knie in Blender vanaf beeld 0. geluid_check GOED (-13,5 dB), maar de bestandsnaam eindigt niet op -geluid.mp4
- 6 geen persoonsgegevens: ja
- 7 past bij het kanaal: ja (staand 1080x1920, dortus.com/tt, geen link, geen eerste reactie)
- 8 niet gelijk aan een post van de laatste 14 dagen: ja
- 9 geen AI-beeld, AI-stem of AI-persoon: ja, beeld echt; de stem Max (ElevenLabs) mag volgens REGELS 23 nov
- 10 schrijft als Dortus, niet als Thijs: ja
- techniek-check TikTok: rood op twee regels: (a) maar 4 hashtags, REGELS vraagt 5 tot 7; (b) isAigc staat op false terwijl de film de AI-stem Max heeft, REGELS (23 nov) vraagt dan isAigc true. Goed: geen klikbare link, geen eerste reactie, media-URL geeft 200 (curl -sIL), dortus.com/tt over te typen
- uitkomst: rood
- reden: bestandsnaam niet op -geluid.mp4, 4 hashtags en isAigc false bij AI-stem; maak een -v2 met hernoemd bestand (geluid_check opnieuw), 5e hashtag en isAigc true, beeld en tekst mogen gelijk blijven.
