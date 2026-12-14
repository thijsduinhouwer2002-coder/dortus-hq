# Clips-week 15 tot 21 dec 2026 (Roep, ma 14 dec)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

STATUS: GEKEURD (aparte keurder: eerst ja voor clip 2, 5, 6 en nee voor 1, 3, 4, 7 met 4 moet-punten, verwerkt; nakeuring alle 7 ja, 8/8/8; `2026-12-14-clips-week/keuring-2026-12-14-clips-week.md`). Alle 14 posts GEPLAND in Metricool (draft false), zie onderaan. Blinde test niet gedaan: TikTok en Shorts kiezen hier geen los hoofdbeeld (eerste beeld van de clip).

Elke dag om 18:00 NL één korte staande clip (10 tot 15 s, 1080x1920, geen geluid) op TikTok @dortusstudio (Metricool "screencuts.co") en als YouTube Short. TikTok 15 tot 21 dec; YouTube een dag later (16 tot 22 dec), want 15 dec 18:00 staat al de demo-Short 467480654. De oude droomclips 15 tot 17 dec (465006645, 465006658, 465006667, 465030160, 465030166, 465030181) staan op draft true en blijven zo.

## Afgekeken (curl op YouTube-zoekresultaten en Shorts-pagina's, 14 dec; DERDEN, weergaven uit de pagina)
| Short | Weergaven | Lengte | Patroon |
|---|---|---|---|
| Astra: Craig Federighi als 3D-figuur in Blender (youtube.com/shorts/DRkoNLDzLhc) | 3.640.879 | 20 s | voor en na boven elkaar, korte kop per helft, resultaat meteen in beeld |
| Noob vs Pro: wall break in Blender (BU-5pWctkTk) | 60.869.455 | 48 s | één groot woord in beeld, Blender-scherm vanaf het eerste beeld |
| 3D Printed T13 Action Figure (83chURmnMLU) | 1.512.207 | 16 s | het eindproduct in de eerste seconde, beweging van de gewrichten, geen uitleg |
| Articulated Nautilus (ireQPH12u-8) | 288.382 | 19 s | één ding dat beweegt, kort, loopt rond |
| They can 3D print a figure of you (Mty1M1sBROQ) | 10.120.286 | 30 s | grote ondertitel, pijl, één verrassing |

**Patroon dat we kopiëren (niet de inhoud):** resultaat of beweging vanaf het eerste beeld; bovenin 1 of 2 korte regels in groot vet (2 tot 4 woorden per regel), wisselt mee met het moment; één moment per clip; 10 tot 20 s; geen eindkaart, het einde loopt terug naar het begin; voor en na boven elkaar werkt (clip 6).

## Bestanden (map `2026-12-14-clips-week/`, gemaakt met `commercie/filmpjes/clips-week/maak_clips.py`)
Bronnen, allemaal echte schermopnames uit Blender: release `demo-pro-1` (Click Joints Pro 1.2.25, VRoid AvatarSample_D CC0; het vierkant zonder titels uit de staande film), `commercie/verspreiden/reddit-vrchat-avatar-zonder-stem.mp4` (gekeurd: Lotte #918, Daan #928; band tussen de ingebrande teksten), en voor clip 6 ongewijzigd `beelden/2026-12-10-gratis-vs-pro/gratis-vs-pro-staand.mp4` (gekeurd conversie-4, nog niet op socials). Geen AI-beeld, geen stem, geen muziek. Cijfers GEZIEN in `film.json` van demo-pro-1: knie_stop 135,04 graden, 10 STL's in export_nieuw.

| # | Bestand | Duur | Tekst in beeld | TikTok | Short |
|---|---|---|---|---|---|
| 1 | clip-1-avatar-one-click.mp4 | 10,3 s | "Your VRoid avatar / in Blender", dan "One click: / a figure with joints" + "processing time cut" | di 15 dec 18:00 | wo 16 dec 18:00 |
| 2 | clip-2-knee-stop.mp4 | 10,4 s | "The knee stops / at 135°" | wo 16 dec | do 17 dec |
| 3 | clip-3-red-past-limit.mp4 | 10,1 s | "Push the knee / past its stop", "Too far? / it turns red", "Check it in Blender, / before you print" | do 17 dec | vr 18 dec |
| 4 | clip-4-stl-per-part.mp4 | 10,0 s | "Export STL: / one file per part", "10 parts, / 10 STL files" | vr 18 dec | za 19 dec |
| 5 | clip-5-joints-from-skeleton.mp4 | 10,2 s | "9 parts / from her skeleton", "8 joints, / one click" | za 19 dec | zo 20 dec |
| 6 | clip-6-free-vs-pro.mp4 | 12,1 s | "Free: one joint at a time" boven, "Pro: the whole figure" onder | zo 20 dec | ma 21 dec |
| 7 | clip-7-avatar-to-stl.mp4 | 14,8 s | "VRoid avatar in", "One click: / figure with joints" + "processing time cut", "Knee stops / at 135°", "One STL / per part" | ma 21 dec | di 22 dec |

Media-url's (dortus-site, `click-joints/media/clips/`): `https://dortus.com/click-joints/media/clips/clip-N-....mp4`; clip 6 is `https://dortus.com/click-joints/media/gratis-vs-pro-staand.mp4` (staat al live).

## Bijschriften
TikTok (link niet klikbaar; meten via bezoek op /tt en TikTok-cijfers; utm voor bio of vastgepinde reactie `https://dortus.com/tt?utm_source=tt-clip-MMDD`). Elk eindigt met `No Blender experience needed. Click Joints Pro: dortus.com/tt` en `#vroid #vtuber #3dprinting #blender #bjd`.
1. Your VRoid avatar, cut into parts with joints. One click in Blender. Real screen recording, processing time cut.
2. Every knee gets a hinge with an end stop at 135°. Real screen recording in Blender.
3. Bend past the limit and the part turns red. Real screen recording in Blender.
4. Export STL: one file per part. 10 parts, 10 files. Real screen recording in Blender.
5. Click Joints Pro reads the skeleton: on this avatar 9 parts, 8 joints (shoulders, elbows, hips, knees). Real screen recording in Blender.
6. Free version: one joint at a time. Pro: the whole figure in one click. Recorded in Blender.
7. VRoid avatar in, one STL per part out. Real screen recording in Blender, processing time cut.

Shorts: titel `<korte zin> #shorts`, tekst = zelfde zin + `Click Joints Pro: https://dortus.com/yt/?utm_source=shorts-clip-MMDD` (MMDD = dag van de Short). Niet voor kinderen, AI-gebruik nee, openbaar.

AI-markering overal **nee**: echte schermopnames, geen AI-beeld, -stem of -muziek.

## Gepland in Metricool (brandId 8156503, Europe/Amsterdam, 18:00, draft false, AI nee, media via dortus-site 77e4d3d `click-joints/media/clips/`)
| # | TikTok dag | TikTok-id | utm (bio/reactie) | Short dag | Short-id | utm in tekst |
|---|---|---|---|---|---|---|
| 1 | di 15 dec | 467832918 | tt-clip-1215 | wo 16 dec | 467834289 | shorts-clip-1216 |
| 2 | wo 16 dec | 467833494 | tt-clip-1216 | do 17 dec | 467834317 | shorts-clip-1217 |
| 3 | do 17 dec | 467833523 | tt-clip-1217 | vr 18 dec | 467834346 | shorts-clip-1218 |
| 4 | vr 18 dec | 467833555 | tt-clip-1218 | za 19 dec | 467834373 | shorts-clip-1219 |
| 5 | za 19 dec | 467833584 | tt-clip-1219 | zo 20 dec | 467834397 | shorts-clip-1220 |
| 6 | zo 20 dec | 467833624 | tt-clip-1220 | ma 21 dec | 467834425 | shorts-clip-1221 |
| 7 | ma 21 dec | 467833653 | tt-clip-1221 | di 22 dec | 467834448 | shorts-clip-1222 |

TikTok-bijschrift eindigt met `dortus.com/tt` (niet klikbaar); de utm per dag is voor een vastgepinde reactie: `https://dortus.com/tt?utm_source=tt-clip-MMDD`. Geen geluid in de bestanden: TikTok autoAddMusic uit.

## Kan (uit de keuring, voor een volgende ronde)
clip-4 begint met ±4 s stilstand; clip-6 kan op 4,0 s beginnen (resultaat eerst); laatste beeld clip-2 springt; figuur klein in beeld, een nieuwe opname dichter op de figuur.
