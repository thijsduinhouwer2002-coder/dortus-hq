# Nep-rok-check: welke beelden die een klant nu ziet tonen een rok die niet in de delen zit (za 12 dec 2026, recept-video)

Vraag van de hoofdchat: welke live beelden zijn gemaakt met de droomvideo-kern met de rokband. Ik heb niets weggehaald; de hoofdchat beslist per plek.

## Het probleem in drie regels
- Pro laat bij Make watertight de VRoid-rok weg (#979). Gemeten met `kleding.ontbrekend()` (sneeuwbal/kleding.py): `F00_001_01_Bottoms_01_CLOTH` ligt voor 64% verder dan de drempel van de delen, zowel in `werk-droomvideo/figuur.blend` (Pro 1.2.21) als in mijn figuur-1224.blend (Pro 1.2.24). GEZIEN.
- De droomvideo-kern (`dortus-uitgaven/werk-droomvideo/scene.py`, `scene_v3.py`, `scene_hero.py`, regels 114 tot 117 en twee keer `kl.append(ROK)`) kleurt dan vlakken van romp en dijen in de hoogte van de rok donkerblauw (#2B2E40). Er is geen schakelaar: elke render uit die scripts heeft de band. Op beeld lijkt het een rok of korte broek die in de print niet bestaat.
- Een tweede, oudere code doet iets vergelijkbaars: `ontwerp/pro-avatar-geposeerd/bron/geposeerd_render.py` regels 112 tot 145 (ook `ontwerp/avatar-kit-dienst/bron/kit_render.py` 129 tot 174, en via exec `pro-avatar-kit-d/bron/render_kit.py` en `kitdienst`) geeft elk punt binnen 14 mm van de rok de kleur van de rokstof. Geen droomkern, maar hetzelfde effect: rokkleur op heup en dij. Hieronder "verwant".

Bewijs per beeld: ik heb elk bestand zelf bekeken op contactbladen (paden onderaan). "ja" = donkere rokzone op heup en dij van de droomfiguur.

## dortus.com (curl, alle HTTP 200)
| Plek | Bestand | Rokband | Bewijs |
|---|---|---|---|
| /click-joints/ hero | droom.mp4, droom-poster.jpg, og-droom-1200.jpg | ja | dortus-site f13c082 (11 dec, droomvideo als hero), b4b434d; blad live/bladen.jpg |
| /click-joints/creators/ | click-joints-clip-en-1x1.mp4, -en-9x16.mp4, -ja-1x1.mp4, -ja-9x16.mp4 | ja | dortus-site 616b4e5; bladen.jpg |
| /click-joints/creators/ | click-joints-en-16x9.jpg, click-joints-ja-16x9.jpg, click-joints-ja-1x1.jpg, poster-en/ja-1x1/9x16.jpg (4) | ja | 20d1127; live/stills.jpg |
| home | avatar/figuren-2.jpg | ja (rechter figuur) | 448e364, figuren_v2.py uit scene_hero-renders |
| /click-joints/ galerij | media/results/vroid-{exploded,front,joints}.jpg, mixamo-rig-* | nee | 943404a, demostraat, eigen kleuren van de delen |
| /avatar/ en /ja/avatar/ | og-2026-12.jpg, media/results/vroid-* | nee | 4523998; stills.jpg |
| /click-joints/ | bend.jpg, panel.jpg, pro-rig.jpg, pro-rig-loop.mp4 | nee (geen VRoid-figuur) | Blender-scherm |

## Winkelgalerijen (curl, beelden zelf bekeken; nummer = bestand in winkels/)
| Winkel | Rokband ja (droomkern) | Verwant (rokkleur, oude code) | Nee |
|---|---|---|---|
| Gumroad Pro | 04 "Your avatar. In your hand. FREE", 06 "Stuck on a screen?", 07 en 14 "Click Joints Pro", video t8ie1vjjeubjx3d9ob88emafp0pq (1280x720, droomclip) | 03 kitdienst "No Blender? We make the kit.", 19 "Free print kit" | 00, 01, 02, 05, 08 t/m 11, 13, 15, 17, 18, 20, video omjwycn0q6kqc5kkeisczh9520ip (Blender-opname) |
| Gumroad gratis | 02, 03 | 01 kitdienst, 08 Free print kit | 00, 04 t/m 07, 09 |
| Gumroad free-vroid-figure | 02 | 00, 04, 06, 07, 10 Free print kit, 01 kitdienst | 03, 05, 08, 09, 11 |
| Superhive Pro | 00, 05 | 02 "Your avatar, in a real pose." | 01, 03, 04 |
| itch Pro | 00 "9 JOINTS", 01, 03 | | 02 (gif Blender) |
| itch gratis | 02, 03 | | 00, 01, 04 |
| BOOTH Pro 9296907 | 02 関節9か所, 03 あなたのアバターを | 01 可動フィギュアに (geposeerd) | 00 (gif Blender) |
| BOOTH gratis 9296940 | 02 | | 00, 01, 03, 04 (robot) |

## YouTube (thumbnails i.ytimg.com, 4 per video)
| Video | Rokband | Bron |
|---|---|---|
| Short B2oYTvPmOfU (droom v4 EN) | ja | geplaatst.md 11 dec 16:47 |
| Short 3MZVuNhh-FA (droom JA) | ja | 11 dec 17:27 |
| aSZYpGMjmio (liggend EN, @Dortus) | ja | 11 dec 20:58 |
| 1BLOss691Z8 (liggend JA) | ja | 11 dec 20:58 |

## Metricool (brand screencuts.co = @dortusstudio, gelezen met getScheduledPosts; video's gedownload en bekeken)
| Id | Status | Rokband |
|---|---|---|
| 464376919 TikTok "Your avatar, as a figure you can pose" | GEPLAATST 12 dec 10:00 | ja |
| 465030143, 465030155, 465030160, 465030166 (JA), 465030181 (TikTok 13 t/m 17 dec) | concept (draft true) | ja, alle vijf |
| 465031238 YouTube Short JA, 465031247 TikTok JA (12 dec 12:00) | concept (draft true) | ja |
| 465005517, 465006620, 465006627, 465006645, 465006658, 465006667 | concept | niet bekeken: geen droomfiguur volgens tekst (Click Cuts, knie, gratis ball joints) |

## Niet gecontroleerd
- ArtStation, Jinxxy (banned), extensions.blender.org, MakerWorld, Cults3D, Instagram, X: niet gezocht. Onbekend.
- TikTok-posts van vóór 12 dec die al op @dortusstudio staan: alleen via Metricool gezien wat nog gepland of net geplaatst is.

## Wat een eerlijk alternatief is
Render zonder band (`commercie/filmpjes/recept/figuur_kern.py`, band staat uit, `CJ_ROKBAND=1` zet hem aan) toont wat Pro echt maakt: geen rok, blote heup. Of wachten op Pro 1.2.25 ("Thin clothing: Add thickness", kapitein: rok blijft op D, 9 van 9 gewrichten) en dan opnieuw renderen.

Contactbladen (buiten de repo): `dortus-uitgaven/concurrentie/2026-12-12/nep-rok/` live/stills.jpg, live/bladen.jpg, winkels/blad-*.jpg, winkels/bladen-rest.jpg, winkels/v_beide.jpg, metricool-yt.jpg.
