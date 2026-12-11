STATUS: AANGEHOUDEN 11 dec 16:17 door hoofdchat: niet geplaatst, technische vergelijking botst met de lijn van Thijs (11 dec "een duidelijk verhaal en geen technisch gelul"; hij noemde onze TikToks in deze stijl "onze kak"). YouTube krijgt eerst de droomvideo (8 of hoger). Was: GEKEURD (aparte keurder-agent a154dc0, keuring en nakeuring in `commercie/plaatsrij/keuring-2026-12-10-social-film.md`; de voorwaarde, een Kokoro-stem met geluid_check GOED, is op 10 dec vervuld, volgens de nakeuring zonder nieuwe keuring). YouTube Shorts plaatst de hoofdchat in YouTube Studio. TikTok plant Roep via Metricool, pas na #704 en Daan 8+. Instagram en X: nee.

# Socialpakket: staande film gratis tegen Pro

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Film
- **Gebruik:** `gratis-vs-pro-staand-geluid.mp4` (1080x1920, 12 s). Openbare url: `https://dortus.com/click-joints/media/gratis-vs-pro-staand-geluid.mp4` (curl 200, 10 dec). Ook in `commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/`.
- Beeld: de gekeurde staande film (conversie-4, nakeuring ja), na de keuring van dit pakket anders begonnen: hij opent nu op 4,0 s van het origineel (robot met alle gewrichten en graden, links de groene ring), loopt tot het eind en sluit met de eerste 4 s (figuur zonder gewrichten tot Pro ze zet), zodat de lus rond is. Beeld zelf niet veranderd. Daaronder alleen de stem (zie hieronder), geen muziek van een ander.
- Stem (10 dec): Kokoro v1.0 (Apache 2.0, via kokoro-onnx 0.6.1, modelbestanden met de vaste sha uit `stem-proef.yml`), stem am_michael, snelheid 1,2, de gekeurde tekst hieronder woord voor woord, 11,4 s vanaf 0,15 s, loudnorm -16. `python3 organisatie/controle/geluid_check.py` zegt GOED (gemiddeld -14,9 dB, piek -1,5 dB). Het is een AI-stem: "Altered content" op Yes in YouTube Studio en `isAigc` true op TikTok; geen vermelding in titel of tekst (REGELS).
- Tekst voor de stem (Engels, 12 s, rustig):
```
Want your character as a poseable figure? The free add-on: one joint at a time. Click Joints Pro reads your rig and places the joints and hinges for you. Click Joints Pro, on Gumroad.
```
- Geen eigen omslag (TikTok mag het niet; voor YouTube alleen na blinde test). Het eerste beeld is nu zelf het sterke beeld.

## Let op: kanalen
`marketing/REGELS.md`, "Wat de tak mag": **alleen TikTok @dortusstudio en YouTube @Dortusapps**, verder niets in deze fase. Instagram en X staan hieronder klaar, maar Roep plant ze **niet** in tot de hoofdchat dat besluit en de koppeling in Metricool er is.
Ook uit REGELS: geen Gumroad-link in een post, alleen de meetadressen (`dortus.com/tt` voor TikTok, `https://dortus.com/yt/` voor YouTube); schrijven als "we", nooit als Thijs. De utm uit de opdracht zit daarom achter het meetadres (`/yt/?utm_source=social-gif&utm_content=<kanaal>`). Op TikTok is een link niet klikbaar; daar staat alleen `dortus.com/tt` (te typen, zonder utm).

## Tijdstip (Metricool, beste uren voor ons account, week 11 t/m 17 dec, Amsterdamse tijd)
- **YouTube Shorts:** de hoofdchat plaatst in YouTube Studio op de vaste Short-tijden (REGELS). Metricool zegt voor ons kanaal 16:00 het beste uur (vr 10.698, wo 12.033, do 11.979); kies het vaste tijdstip het dichtst daarbij.
- **TikTok: za 12 dec 10:00** (hoogste uur op za, 852; hooguit 1 TikTok per dag, REGELS). Is de dag al bezet, dan het eerste vrije 10:00 of 18:00.
- Instagram en X: geen tijd tot er een besluit is.

## YouTube Shorts (@Dortusapps)
Titel (kort, een vraag werkt het best: `organisatie/meten/wat-werkt.md`):
```
Blender: one joint at a time, or the whole figure?
```
Beschrijving:
```
Your character as a poseable figure on your desk.
Left: our free Blender add-on Click Joints cuts one joint where you click.
Right: Click Joints Pro reads your rig and places the joints and hinges for you. A joint that doesn't fit is skipped, and the panel tells you why.
Recorded in Blender. Click Joints Pro, on Gumroad:

https://dortus.com/yt/?utm_source=social-gif&utm_content=youtube

#blender #3dprinting #actionfigure #b3d
```

## TikTok (@dortusstudio)
Vóór inplannen: nalopen door de Regisseur (#704, haak in de eerste 2 s) en Daan "lijkt door een mens gemaakt" 8 of hoger (REGELS). Geen eigen omslag, `firstCommentText` leeg.
```
Your character as a poseable figure on your desk. Left: our free Blender add-on cuts one joint where you click. Right: Click Joints Pro reads your rig and places the joints and hinges for you. Click Joints Pro, on Gumroad: dortus.com/tt
#blender #3dprinting #actionfigure #b3d #poseable #figure
```

## Instagram Reels (pas na besluit hoofdchat, zie boven)
```
Your character as a poseable figure on your desk.
Left: our free Blender add-on cuts one joint where you click. Right: Click Joints Pro reads your rig and places the joints and hinges for you. Recorded in Blender.
Link in bio: dortus.com/yt/?utm_source=social-gif&utm_content=instagram
#blender #3dprinting #actionfigure #b3d #poseable
```

## X (pas na besluit hoofdchat, zie boven)
```
Your character as a poseable figure on your desk. Left: our free Blender add-on, one joint where you click. Right: Click Joints Pro reads your rig and places the joints and hinges for you.
https://dortus.com/yt/?utm_source=social-gif&utm_content=x
#blender #3dprinting
```

## Gecontroleerd
- Alles wat er staat, laat de film zien: links een gewricht met de groene ring (gratis, `bend-loop.mp4`), rechts Figure from rig met graden per gewricht (Pro, `pro-rig-loop.mp4`). Over links staat alleen "one joint where you click": dat de gratis versie ook de buighoek meet, laat de linkerhelft niet zien (les uit de keuring verkeer-film). "A joint that doesn't fit is skipped" staat in de docs (dortus.com/click-joints/docs/) (GEZIEN).
- Niets over printen door ons of klikken, geen v1.3-functies, geen AI in titels, geen prijs of code, geen naam van Thijs.

## Meten
YouTube: bezoek op `/yt` met `utm_source=social-gif`, `utm_content=youtube` (Amami), weergaven in de RSS (scorebord). TikTok: bezoek op `/tt` (Amami). Verkoop: Gumroad-API.
