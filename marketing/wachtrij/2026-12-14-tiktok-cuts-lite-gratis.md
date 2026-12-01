# TikTok ma 14 dec: cuts-lite-gratis

- status: klaar om te plaatsen ZODRA Click Cuts Lite live staat (1 dec 00:25 NL nog 404, GEZIEN; TikTok, Maker van Roep)
- kanaal: tiktok (@dortusstudio, via Metricool, plaatst de Maker van Roep)
- soort: video
- product: click-cuts (gratis Lite)
- bestand: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/marketing/wachtrij/2026-12-04-yt-short-cuts-lite-get-extensions.mp4
- nieuwe versie (Regisseur 1 dec, #704): eerste seconde stond stil, nu een rustige inzoom op de echte opname vanaf beeld 1; eerste beeld gelijk, tekst en lengte gelijk. Bestand: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/commercie/filmpjes/regisseur-44/naloop/2026-12-14-tiktok-cuts-lite-gratis-beweegt.mp4 . WACHT OP KEURING Daan (zie `commercie/filmpjes/regisseur-44/naloop/LEESMIJ.md`). Tot die ja plaatst de Maker het oude bestand hierboven; na de ja dit bestand.
- bron-Short: `marketing/wachtrij/2026-12-04-yt-short-cuts-lite-get-extensions.md`
- lengte: 25,9 s, staand 1080x1920, 30/1, 777 beelden, 0 tijdstempels buiten 1/30 s (ffprobe, GEZIEN 30 nov)
- geluid_check: GOED (gemiddeld -13,4 dB, piek -2,1 dB), 30 nov 2026 ±22:30 NL op dit bestand
- tijd: 2026-12-14T18:00:00+01:00
- doel: https://dortus.com/click-cuts/?utm_source=tiktok&utm_medium=video&utm_campaign=cuts-lite-gratis-dec14 (in de tekst staat het over te typen adres zonder https; TikTok heeft geen klikbare link)
- isAigc: false
- eerste reactie: leeg
- gemaakt_door: Regisseur (issue #696)
- voorwaarde: Pas plaatsen als Click Cuts Lite live staat: `curl -s -o /dev/null -w '%{http_code}' https://extensions.blender.org/add-ons/click-cuts-lite/` geeft 200 (30 nov 22:30: 404, GEZIEN). Anders deze dag niets op TikTok.

## Tekst (146 tekens, 5 hashtags)
```
Too big for your printer? Free Click Cuts Lite cuts it with pins. Get Extensions, search Click Cuts Lite. #blender #3dprinting #b3d #3dprint #free
```

## Keuring
- Daan ja 8 #620, eerste beeld GESLAAGD (Gemini 2,0). Eindbeeld 'Get Extensions > Click Cuts Lite', geen link
- Beeld: geen YouTube-eindkaart, geen 'link in description' of 'link in related video', geen prijs of korting in beeld (zelf bekeken: beeld om de 2 s plus het laatste beeld, GEZIEN 30 nov).
- Tekst: geen 'print tested', geen AI, geen https of 'link in bio' (controle in `commercie/filmpjes/regisseur-26/tiktok/maak_md.py`).

## Na plaatsen
(alleen de Maker: regel onderaan `commercie/geplaatst.md`)
