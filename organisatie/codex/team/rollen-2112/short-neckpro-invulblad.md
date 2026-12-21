# Invulblad Short Neck Pro, YouTube @Dortusapps, di 22 dec 2026 16:00 NL

Gemaakt ma 21 dec door V4 Distributie. Alles GEZIEN op 21 dec tussen 22:09 en 22:17 NL, tenzij er iets anders staat. Neem de tekst **alleen van dit blad** over: in short-neck.md (r48, waar plaatsblok-definitief.md stap 3 naar wijst) staat nog de oude stripzin.

## 1. Welke variant?
Kijk om 00:30 in Chrome op https://superhivemarket.com/products/click-joints-pro en noteer de tijd met `date`.

| Wat je op Superhive ziet | Variant | Kortingsregel |
|---|---|---|
| Personal $13.30 én Studio 30% lager ($34.30) | **MET** | `Click Joints Pro is 30% off on Superhive until Dec 26: ...` |
| Alleen Personal $13.30, Studio nog $49 | **MET** | `Pro Personal is 30% off on Superhive until Dec 26: ...` |
| Geen korting, twijfel, of Chrome doet het niet | **ZONDER** | geen |

Kijk om **15:45 opnieuw** en laat dezelfde tabel weer gelden, in beide richtingen: korting nu wel zichtbaar is MET, korting weg is ZONDER, Studio veranderd is de andere kortingsregel, twijfel of geen Chrome is ZONDER. Past de geplande post niet meer, wijzig hem dan met `updateScheduledPost` (vraagt `id`, `uuid` en de volledige `info`; het id verandert daarna): video én beschrijving samen. Een korting die alleen op Gumroad zichtbaar is telt niet: beeld en tekst noemen Superhive.

## 2. Eerst doen: video's openbaar zetten (kan nu al, hoeft niet op de prijs te wachten)
Op dortus.com staan ze nog niet (curl 404). De Shorts Explode en C7 van 17 dec gingen ook via deze map; C7 geeft daar 200 en `video/mp4`. De lokale map dortus-site loopt achter op GitHub en bevat ongecommit werk van anderen. Daarom via een losse worktree; geen pull, stash of reset in de gedeelde map.
```bash
cd C:/Users/thijs/Projects/dortus-site && git fetch origin
W=C:/Users/thijs/AppData/Local/Temp/neckpro-media; B=C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/codex-vroid-af; M=click-joints/media/clips
git worktree add --detach "$W" origin/main && cp "$B/vroid-neck-pro.mp4" "$B/vroid-neck-pro-xmas.mp4" "$W/$M/"
git -C "$W" add $M/vroid-neck-pro.mp4 $M/vroid-neck-pro-xmas.mp4 && git -C "$W" commit -m "Short Neck Pro media voor Metricool" && git -C "$W" push origin HEAD:main && git worktree remove "$W"
for f in vroid-neck-pro vroid-neck-pro-xmas; do curl -sI https://dortus.com/$M/$f.mp4 | grep -iE "^HTTP|content-type|content-length"; done
```
Geeft curl nog 404, wacht dan tot ongeveer 10 minuten (cache van GitHub Pages) en push niet opnieuw. Weigert de push omdat iemand anders net pushte: `git -C "$W" fetch origin && git -C "$W" rebase origin/main` en nog één keer pushen, daarna `git worktree remove "$W"` vanuit dortus-site. Nieuwe Bash-aanroep? Zet eerst de regel met W, B en M er weer voor.
Goed: twee keer 200, `video/mp4`, en 2385007 en 2382552 bytes. Reserve: `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/commercie/filmpjes/codex-vroid-af/<bestand>` geeft nu al 200 met de juiste grootte, maar als `application/octet-stream`. Of Metricool dat aanneemt is niet getest.

## 3. De video's
| | MET korting | ZONDER korting |
|---|---|---|
| Bestand | `C:\Users\thijs\Projects\dortus-hq\commercie\filmpjes\codex-vroid-af\vroid-neck-pro-xmas.mp4` | `C:\Users\thijs\Projects\dortus-hq\commercie\filmpjes\codex-vroid-af\vroid-neck-pro.mp4` |
| `media` (na stap 2) | `https://dortus.com/click-joints/media/clips/vroid-neck-pro-xmas.mp4` | `https://dortus.com/click-joints/media/clips/vroid-neck-pro.mp4` |
| Duur, beeld, geluid | 15,17 s, 1080x1920, 30 fps h264, stem ja (aac stereo) | zelfde, geluidsspoor identiek (md5) |
| Slot vanaf 12,1 s | YOUR CHARACTER NEXT? / Click Joints Pro, Blender / **30% off on Superhive** | zelfde zonder de laatste regel |

De oude stripzin zit niet in beeld (2 beelden per seconde, hele film), niet in de stem (tijdlijn en whisper-uitschrift) en er is geen ondertitelspoor.

## 4. Metricool, voor beide varianten gelijk
`blogId` 8156503, `date` `2026-12-22T16:00:00+01:00` (= 15:00 UTC). `info`, vul alleen `media` en `text` in (regeleinden in `text` als `\n`):
```json
{"autoPublish":true,"draft":false,"shortener":false,"firstCommentText":"","providers":[{"network":"youtube"}],
"publicationDate":{"dateTime":"2026-12-22T16:00:00","timezone":"Europe/Amsterdam"},
"media":["<media uit stap 3>"],"text":"<beschrijving uit stap 5>",
"youtubeData":{"title":"What holds her head on? A ball joint in Blender","type":"short","privacy":"public","tags":["blender","vroid","3d printing","ball joint","articulated figure"],"madeForKids":false,"isAiGeneratedContent":true}}
```
- **Altered/synthetic: ja** (`isAiGeneratedContent` true), want de stem is van ElevenLabs.
- **Thumbnail: geen veld meesturen**, net als bij Explode en C7. Metricool weigert de post als een eigen omslag niet mag. Eerste beeld is los hoofd boven romp met kogel, woord HEAD?.
- **Botsing: geen.** Op 22 dec staat alleen clip 469521911 (18:00) en die is draft. Laten staan.

## 5. Beschrijving
**MET korting** (staat Studio nog op $49, begin de kortingsregel dan met `Pro Personal is`):
```
Your character, on your desk, in your hand.

A ball on the neck, a socket under the head. Lift the head in Blender and you see how this figure goes together: ten separate parts, ready to export as STL.

The add-on reads the rig of your model and places the joints for you: ball joints at the neck and shoulders, hinges at the elbows and knees. Results vary by model: some joints may be skipped, so check every joint before you print. Before printing the whole figure, print one joint from your model and check how it fits.

Click Joints Pro is 30% off on Superhive until Dec 26: superhivemarket.com/products/click-joints-pro
More about Click Joints Pro: https://dortus.com/yt/?utm_source=yt-neck-d&utm_medium=short&utm_campaign=vroid-neck

Model: early VRoid Studio alpha sample via OpenGameArt (CC0). Joints made with Click Joints Pro.

#Blender #3DPrinting #VRoid #ActionFigure #STL
```
**ZONDER korting:**
```
Your character, on your desk, in your hand.

A ball on the neck, a socket under the head. Lift the head in Blender and you see how this figure goes together: ten separate parts, ready to export as STL.

The add-on reads the rig of your model and places the joints for you: ball joints at the neck and shoulders, hinges at the elbows and knees. Results vary by model: some joints may be skipped, so check every joint before you print. Before printing the whole figure, print one joint from your model and check how it fits.

More about Click Joints Pro: https://dortus.com/yt/?utm_source=yt-neck-d&utm_medium=short&utm_campaign=vroid-neck

Model: early VRoid Studio alpha sample via OpenGameArt (CC0). Joints made with Click Joints Pro.

#Blender #3DPrinting #VRoid #ActionFigure #STL
```
**Link yt-neck-d:** curl 200, zelfde pagina als /yt/. De tekst past bij de video (kogel in de nek, scharnier in elleboog en knie, "Results vary by model", "print one joint"). Beide Pro-knoppen geven 200 op Gumroad met Personal ($19) in de link, en het live script `utm-door.js` geeft `yt-neck-d / short / vroid-neck` door (nagebootst in node, niet in een browser geklikt).
**Meetgrens:** links in een Short zijn niet klikbaar. Wie via de kanaalkop komt (dortus.com/yt/ zonder utm) telt niet als yt-neck-d. Nul bij yt-neck-d betekent dus niet nul bezoekers. De keurder vindt het korte `dortus.com/yt` prettiger voor de kijker; de meetlink staat er omdat UUR-2202 erom vroeg.
**Bij MET ook:** `yt-xmas`-regel op dortus.com/yt/ volgens plaatsblok-definitief.md stap 1b, anders ziet wie via de kanaalkop komt alleen $19 op Gumroad. Die stap ook via een worktree op `origin/main`.
**Voorwaarde:** geen nieuwe Pro-zip uit main uploaden tijdens de actie (short-neck.md).

## 6. Controle
1. **Na inplannen:** `getScheduledPosts` 22 dec toont 16:00 Europe/Amsterdam, `draft` false, type short, AI true, kids false, juiste `media`. Regel in `commercie/geplaatst.md` met Metricool-id en uuid: GEPLAND is niet live.
2. **15:45:** prijs opnieuw bekijken (stap 1).
3. **16:05:** Metricool-status PUBLISHED met `publicUrl`. Dan `curl -s "https://www.youtube.com/oembed?format=json&url=<publicUrl>"` toont de titel. Bij ERROR: melding lezen, één keer opnieuw inplannen, en eerst nakijken dat hij niet al op het kanaal staat.
4. **YouTube Studio (Chrome):** label voor gewijzigde inhoud staat aan, niet voor kinderen, juiste slotkaart. Kijk één keer op een telefoon of de knoppen rechts niet over de slotregels vallen (GOK, niet gemeten).
5. Regel in `commercie/geplaatst.md`: tijd uit `date`, publicUrl, variant, `utm yt-neck-d`. Eerste meting do 24 dec 16:00 NL (48 uur): weergaven, bezoek yt-neck-d, bezoek /yt/ zonder utm.
