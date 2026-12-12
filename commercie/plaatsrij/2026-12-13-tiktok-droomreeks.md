# TikTok-reeks droom eerst, @dortusstudio, 13 tot 17 dec 18:00 NL

STATUS: INGEPLAND Metricool 13 tot 17 dec 18:00 NL op TikTok @screencuts.co (het enige TikTok-account in Metricool, waar ook de droomclips van 12 dec staan; @dortusstudio is niet gekoppeld), ids 465012829, 465012842, 465012854, 465012873, 465012886, AI-markering ja (GEKEURD Daan 12 dec: 8/9/8, akkoord ja)

Vervangt de 5 oude TikToks (techniek eerst, paneel van eind november) die Roep op concept zette. Vijf keer dezelfde gekeurde droomfilm (8/8/8, 10,7 s, 1080x1920, eigen muziek, label Render of レンダー in elk beeld), met elke dag een andere hook. Zo testen we meteen welke hook het best werkt: zelfde film, alleen de eerste seconde verschilt.

Nieuw ten opzichte van de gekeurde films:
- eindkaart smaller (Pro-vak 69% breed, rechterrand 84%, eindblok hoger, Render-label op 65% hoogte), zodat niets onder de TikTok-knoppen valt. Zelfde als in de gekeurde Japanse droomclip;
- dag 3 en 5 hebben een nieuwe hooktekst, de rest van de film is gelijk.

Geen stem (alleen de eigen muziek). Geen v1.3. Nergens dat wij printten of dat het klikt. Avatar: AvatarSample_D van VRoid, CC0. Bron: `dortus-uitgaven/werk-droomvideo/` (hooks_tt.py, kit_en_lagen.py, montage.py). Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Per dag (bestanden in marketing/wachtrij/)

### Dag 1, zo 13 dec 18:00: "Stuck on a screen?"
Bestand: `2026-12-13-tiktok-droom-1.mp4` (md5 e1e511b7), poster `-1.jpg`. Hook: het scherm met je avatar barst, "Now a figure.", 9 joints, print it, zwaaien, lopen, pose, "Your avatar. In your hand."
> Your avatar deserves more than a screen. Click Joints Pro turns your VRoid avatar into a figure you 3D print yourself, with up to 9 joints so it can wave, walk and strike a pose. No Blender experience needed. Render, not a print. Get it on BOOTH: dortus.booth.pm (in bio).
> #vroid #vtuber #3dprinting #anime #blender

### Dag 2, ma 14 dec 18:00: "Every night, in the mirror." (VRChat)
Bestand: `2026-12-14-tiktok-droom-2.mp4` (md5 149ae7b6). Zelfde als de gekeurde VRChat-droomvideo, met de smalle eindkaart.
> The avatar you wear every night in VRChat, now standing on your desk. Click Joints Pro turns your humanoid avatar into a figure you 3D print yourself, with up to 9 joints. Tested on VRoid avatars. Render, not a print. Get it on BOOTH: dortus.booth.pm (in bio).
> #vrchat #vroid #3dprinting #avatar #blender

### Dag 3, di 15 dec 18:00: "Hours in VRoid Studio?" (nieuwe hook)
Bestand: `2026-12-15-tiktok-droom-3.mp4` (md5 a40bae9e).
> All those hours in VRoid Studio, and she only lives on a screen. Now she can stand on your desk. Click Joints Pro turns your avatar into a poseable figure you 3D print yourself, with up to 9 joints. No Blender experience needed. Render, not a print. Get it on BOOTH: dortus.booth.pm (in bio).
> #vroid #vroidstudio #3dprinting #anime #figure

### Dag 4, wo 16 dec 18:00: 「まだ画面の中だけ？」 (Japans)
Bestand: `2026-12-16-tiktok-droom-4.mp4` (md5 7ceb427f). De gekeurde Japanse droomvideo met smalle eindkaart (詳しくはプロフから).
> 自分で作ったVRoidアバターを、可動フィギュアに。Click Joints Proなら、アバターから3Dプリント用の可動パーツを作れます（関節は最大9か所）。Blender未経験でもOK。※映像はBlenderのレンダリングです。詳しくはプロフィールから。
> #VRoid #3Dプリント #可動フィギュア #VTuber #Blender

### Dag 5, do 17 dec 18:00: "Love your avatar?" (nieuwe hook)
Bestand: `2026-12-17-tiktok-droom-5.mp4` (md5 c80c7798).
> Love your avatar? Then give it a shelf, not just a screen. Click Joints Pro turns your VRoid avatar (or any Mixamo-rigged character) into a poseable figure you 3D print yourself, with up to 9 joints. Render, not a print. Get it on BOOTH: dortus.booth.pm (in bio).
> #vroid #vtuber #3dprinting #oc #figure

## Instellingen (Roep, Metricool)
TikTok @dortusstudio, 18:00 NL. AI-markering: Ja (muziek uit door Claude geschreven code), zoals bij de Japanse droomclip (besluit hoofdchat 11 dec 20:37). Geen link in het bijschrift: TikTok maakt die niet klikbaar en de bio heeft pas vanaf 1000 volgers een klikbare link.

## Meten
De bio zegt "Get it: dortus.booth.pm" zonder klikbare link, dus een utm in het bijschrift meet niets. De utm_sources staan klaar voor zodra de bio een link kan hebben, of voor een vastgepinde reactie: https://dortus.booth.pm/items/9296907?utm_source=tiktok-droom-1 tot en met tiktok-droom-5. Tot dan meten we per video: weergaven, kijkduur en profielbezoeken in TikTok (Metricool), en BOOTH-verkeer de dag erna (GOK, geen harde koppeling). Hooktest: vergelijk dag 1, 3 en 5 (zelfde film, andere eerste seconde).

## Keuring
Daan 12 dec (eigen keurder): droom 8, eerlijk 9, klaar 8, Akkoord: ja, geen MOET. md5 van alle 5 nagekeken, eindkaarten door de nagebootste TikTok-rand: geen tekst onder de knoppen. Zijn letterlijke betere bijschriften voor dag 2, 3, 4 en 5 zijn overgenomen, en "Link in bio" is overal "Get it on BOOTH: dortus.booth.pm (in bio)" geworden (de bio heeft nog geen klikbare link).
KAN open: de tekst loopt ongeveer 0,5 s voor op de beweging (zat al in de gekeurde film, één verschuiving in montage.py); bij een volgende hooktest beeld 1 al met de barst of een zoom laten beginnen.
