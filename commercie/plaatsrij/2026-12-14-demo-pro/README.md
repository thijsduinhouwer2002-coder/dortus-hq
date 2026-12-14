STATUS: GEKEURD (aparte keurder: eerst nee 7/7/7 met 2 montage-moetpunten, verwerkt; nakeuring ja 8/8/8). Thijs akkoord richting 14 dec. YouTube lang LIVE 14 dec 12:15: video-ID **Yte--ysR1ZI** (https://youtu.be/Yte--ysR1ZI, Metricool 467478709). TikTok gepland 14 dec 18:00 (Metricool 467480614), YouTube Short gepland 15 dec 18:00 (Metricool 467480654), beide via Roep. dortus.com live (hoofdchat). Winkels (Gumroad, Superhive, itch, BOOTH) en docs: nog te doen door de hoofdchat met deze ID.

# Demo-video Click Joints Pro (ma 14 dec 2026)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Opdracht hoofdchat 14 dec, naar voorbeeld van Simple Deform Helper (https://extensions.blender.org/add-ons/simple-deform-helper/): bovenaan de winkelpagina een korte demo, daaronder de Quick Start (`../2026-12-14-quick-start.md`). Thijs vond de richting goed (14 dec).

## Bestanden in deze map
| Bestand | Wat | Voor |
|---|---|---|
| `demo-pro-16x9.mp4` | 1920x1080, 30,2 s, H.264, geen geluid, 2,0 MB | dortus.com, docs, YouTube (liggend) |
| `demo-pro-16x9.mov` | zelfde film, alleen in MOV gezet (`ffmpeg -c copy`), 2,0 MB | Gumroad-cover (Gumroad neemt PNG, JPEG, MOV, GIF; geen MP4) |
| `demo-pro-9x16.mp4` | 1080x1920, 29,5 s, geen geluid, 1,6 MB | TikTok, YouTube Shorts (Roep) |
| `demo-pro-still.jpg` | 1600x900, frame "One click: Figure from rig" | poster op de site, BOOTH-galerij, YouTube-thumbnail |
| `stap1-install.png` | 600x400, Get Extensions, menu met Install from Disk, muispijl getekend | Quick Start stap 1 |
| `stap3-avatar.png` | 600x402, VRoid-avatar net na import, "Rig found: Armature", Figure from rig | Quick Start stap 3 |
| `naast-sdh.jpg`, `contactblad-*.jpg` | vergelijking met Simple Deform Helper, contactbladen | alleen voor de keuring |

## Wat de film laat zien (GEZIEN, frames met ffmpeg en Read, 14 dec)
Echte schermopname in Blender 5.3.0 met Click Joints Pro 1.2.25 (zip-hash vast, `producten/blender-gewrichten/winkel/pro-zip-vast.sh`), op de VRoid-voorbeeldavatar AvatarSample_D (CC0), workflow `.github/workflows/demo-pro.yml`, montage `commercie/filmpjes/demo-pro/monteer_demo.py`. Vijf delen met een grote titel: "VRoid avatar in", "One click: Figure from rig", "Exploded view", "Knee stops at the hinge" (Left knee 0 tot 135 graden, Bend gesleept tot ±135), "Export STL, one file per part" (bestandsvenster met de STL's).

**Eerlijk:** Figure from rig is ingekort (in de opname 3,6 s, lokaal 201 s); de kleine regel "processing time cut" staat ±2,6 s onder de titel, precies over de knip. De rok is de echte rok van het model met "Add thickness" (knop in het paneel), geen nep-rok. Niets uit v1.3. Geen AI: geen AI-beeld, geen stem, geen muziek. Geen bewering over printen.

**Na de keuring ingekort (alleen montage, geen nieuwe opname):** de eerste versie (37,0 s) zette Exploded view eerst uit en dan weer aan, en stond daarna ±8 s bijna stil; het staande einde was ±0,7 s een leeg 3D-venster. Geknipt met ffmpeg uit de film van 37 s: 0 tot 6,8 s, 8,9 tot 11,6 s en 16,3 s tot het einde (staand tot 36,3 s). Exploded view toont nu één klik die de delen uit elkaar zet.

## Quick Start-beelden (stap 1 tot 3)
- **Stap 1:** `stap1-install.png`, uit run 49268798965 (release `demo-pro-stappen`), uitgesneden met `commercie/filmpjes/demo-pro/stapbeelden.py`, muispijl op de plek uit muis.txt (Xvfb neemt de muis niet op).
- **Stap 2: geen beeld.** In run 49268798965 ging het N-paneel niet open na de Preferences (film.json: `tab: false`, vangnet "fit test ball"); het beeld toont een leeg 3D-venster. Niet opnieuw opgenomen (opdracht: niet eindeloos opnieuw). Oplossen kan alleen met een nieuwe opname (in `verloop_stappen()` het N-paneel openen in de 3D-weergave ná `gebied.type = "VIEW_3D"`, en `paneel_klaar()` pas daarna). Lege plek blijft leeg, zoals in de Quick Start-kaart.
- **Stap 3:** `stap3-avatar.png`, uit de demo zelf (frame 2,6 s van `demo-pro-16x9.mp4`), want stap 3 in de run had geen paneel en geen "Rig found". De muis is daar de echte muis uit de opname.

---

## Per plek: wat erheen gaat en de stappen voor de hoofdchat

### 0. YouTube eerst (Roep of de hoofdchat; nodig voor Gumroad-beschrijving, Superhive en itch)
1. Upload `demo-pro-16x9.mp4` op @Dortus. Titel: `Click Joints Pro: your VRoid avatar to a printable figure in Blender (30 s demo)`.
2. Beschrijving:
```
Real screen recording in Blender. Processing time cut.
Your VRoid avatar in, one click on Figure from rig, a hinge with an end stop at every knee and elbow, and one STL per part.
No Blender experience needed.

Click Joints Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=yt-demo-pro&utm_medium=video&utm_campaign=pro
Free version and docs: https://dortus.com/click-joints/?utm_source=yt-demo-pro
Sample avatar: VRoid AvatarSample_D (CC0).
```
3. Thumbnail `demo-pro-still.jpg`. Niet voor kinderen. Insluiten aan. AI-gebruik: **Nee** (geen AI in beeld, stem of muziek; dit is een schermopname). Openbaar.
4. Daarna `curl -s "https://www.youtube.com/oembed?url=https://youtu.be/<ID>&format=json"` geeft de titel. Zet de ID onderaan `commercie/geplaatst.md`; hieronder heet hij `<ID>`.

### 1. Gumroad Pro (https://duinhouwer8.gumroad.com/l/click-joints-pro)
Gumroad (DERDEN, https://gumroad.com/help/article/60-adding-a-cover-image, curl 14 dec): cover mag PNG, JPEG, MOV of GIF of een YouTube/Vimeo-link; MP4 staat er niet bij. Gumroad raadt aan: beeld als eerste cover, video in de beschrijving ("Insert > Insert video", YouTube- of Vimeo-link).
1. **Cover:** upload `demo-pro-16x9.mov` (2,0 MB, onder de ±3,8 MB die Chrome-upload haalt) als **cover 2**, direct na het huidige eerste beeld. Het eerste beeld blijft.
2. **Beschrijving:** zet boven de kop "Quick Start" (zie Quick Start-kaart, plek 1) met Insert > Insert video de link `https://youtu.be/<ID>`, en eronder één regel: `Real screen recording in Blender. Processing time cut.`
3. Quick Start stap 1 en 3: met de beeldknop `stap1-install.png` en `stap3-avatar.png` bij die stappen.
4. Controle: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -c "<ID>"` geeft 1 of meer.
utm_source op de YouTube-link zelf niet nodig (YouTube telt); de Gumroad-link in de YouTube-beschrijving heeft `yt-demo-pro`.

### 2. Superhive Pro (https://superhivemarket.com/products/click-joints-pro)
Superhive neemt video alleen als YouTube-embed in de Overview en in het videoveld (GEZIEN in geplaatst.md 11 dec 20:58; galerij alleen beelden 2:1). Het videoveld en de bestaande Overview-embed zijn nu de droomvideo `aSZYpGMjmio`: **die blijven** (droom eerst).
1. Overview (tab About): voeg ná de droomvideo-embed en vóór de kop Quick Start de YouTube-embed `https://www.youtube.com/watch?v=<ID>` toe (videoknop van de editor), met de regel `Real screen recording in Blender. Processing time cut.`
2. Quick Start stap 1 en 3: beelden `stap1-install.png`, `stap3-avatar.png` bij die stappen (beeldknop).
3. Controle: `curl -sL https://superhivemarket.com/products/click-joints-pro | grep -c "<ID>"` geeft 1 of meer.

### 3. itch Pro (https://thijs-dortus.itch.io/click-joints-pro)
itch: video alleen als YouTube/Vimeo-link (trailer boven de screenshots); trailer is nu de droomvideo `aSZYpGMjmio`, **blijft**.
1. Beschrijving: boven de Quick Start de embed `https://www.youtube.com/watch?v=<ID>` (editorknop "Embed"/video) plus de regel `Real screen recording in Blender. Processing time cut.`
2. Screenshots: `demo-pro-still.jpg` toevoegen als screenshot (na de bestaande droombeelden).
3. Quick Start stap 1 en 3: beelden erbij in de beschrijving.
4. Controle: `curl -sL https://thijs-dortus.itch.io/click-joints-pro | grep -c "<ID>"`.

### 4. BOOTH Pro (https://dortus.booth.pm/items/9296907)
Geen nieuwe video: het Embedded Widget is de Japanse droomvideo `1BLOss691Z8` en blijft.
1. Galerij: `demo-pro-still.jpg` toevoegen achteraan (na de droombeelden). Verder niets.

### 5. dortus.com/click-joints/ (repo `C:\Users\thijs\Projects\dortus-site`, bestand `click-joints/index.html`)
1. Kopieer `demo-pro-16x9.mp4` naar `dortus-site/click-joints/media/demo-pro.mp4` en `demo-pro-still.jpg` naar `dortus-site/click-joints/media/demo-pro.jpg`; `stap1-install.png` en `stap3-avatar.png` naar `dortus-site/click-joints/media/quickstart/`.
2. **Plek, als de Quick Start al live staat** (`id="quick-start"` in `<section id="pro">`, Quick Start-kaart plek 5): direct vóór `<h3 id="quick-start-title"`. **Staat de Quick Start nog niet live** (14 dec 11:56 NL: `curl -s https://dortus.com/click-joints/ | grep -c 'id="quick-start"'` gaf 0): in `<section id="pro">` direct na de `</div>` die de kop afsluit (na de alinea "Pick your rigged figure, press one button, ...") en vóór "Featured in Digital Production".
```html
          <figure id="demo-pro" style="margin: 0.4rem 0 1.6rem">
            <video src="media/demo-pro.mp4" poster="media/demo-pro.jpg" width="1920" height="1080" muted loop playsinline controls preload="none" style="display:block; width:100%; height:auto; border-radius: 10px" aria-label="Screen recording in Blender with Click Joints Pro on the VRoid sample avatar: the avatar is imported, one click on Figure from rig cuts it into parts with joints, an exploded view, the left knee bends up to its 135 degree stop, and Export STL writes one file per part."></video>
            <figcaption class="small" style="margin-top: 0.6rem">Real screen recording in Blender, Click Joints Pro 1.2.25 on the VRoid sample avatar. Processing time cut.</figcaption>
          </figure>
```
3. In de Quick Start (als die live staat): vervang in stap 1 en stap 3 `<span aria-hidden="true"></span>` door
   - stap 1: `<img src="media/quickstart/stap1-install.png" alt="Blender Preferences, Get Extensions: the settings menu with Install from Disk." width="600" height="400" loading="lazy" />`
   - stap 3: `<img src="media/quickstart/stap3-avatar.png" alt="The VRoid sample avatar just after import, with Rig found: Armature and the Figure from rig button in the Click Joints panel." width="600" height="402" loading="lazy" />`
4. Controle na push: `curl -s https://dortus.com/click-joints/ | grep -c 'id="demo-pro"'` geeft 1; `curl -sI https://dortus.com/click-joints/media/demo-pro.mp4` geeft 200 en `video/mp4`.

### 6. dortus.com/click-joints/docs/ (bestand `dortus-site/click-joints/docs/index.html`)
**Plek:** in de sectie Figure from rig, direct na `<p>See also the guide <a href="/click-joints/gids/articulated-figure-3d-print-blender/">Articulated figure from your rig</a>.</p>` (onder `<h2 id="figure" ...>Figure from rig and Figure joints`).
```html
          <figure style="margin: 1.2rem 0 1.6rem">
            <video src="/click-joints/media/demo-pro.mp4" poster="/click-joints/media/demo-pro.jpg" width="1920" height="1080" muted loop playsinline controls preload="none" style="display:block; width:100%; height:auto; border-radius: 10px" aria-label="Screen recording in Blender with Click Joints Pro on the VRoid sample avatar: Figure from rig, exploded view, the left knee bending to its stop, and Export STL."></video>
            <figcaption class="small" style="margin-top: 0.6rem">Real screen recording in Blender, Click Joints Pro 1.2.25 on the VRoid sample avatar. Processing time cut: on this avatar Figure from rig took about 3 minutes on our test PC.</figcaption>
          </figure>
```
Docs-Quick Start (Quick Start-kaart plek 6) stap 1 en 3: dezelfde `<img>` als hierboven met `/click-joints/media/quickstart/...`, onder de eerste `<p>` van die stap.
Controle: `curl -s https://dortus.com/click-joints/docs/ | grep -c 'media/demo-pro.mp4'` geeft 1.

### 7. Roep: TikTok (@dortusstudio, in Metricool als @screencuts.co) en YouTube Shorts
Bestand `demo-pro-9x16.mp4`. Geen geluid in het bestand: Roep kiest in TikTok/YouTube een rustig nummer uit de eigen bibliotheek van het platform (geen AI-muziek). **AI-markering: Nee** (echte schermopname, geen AI-beeld, -stem of -muziek).
Bijschrift TikTok:
```
Your VRoid avatar, cut into parts with joints for a posable figure. One click in Blender.
Real screen recording in Blender. Processing time cut.
No Blender experience needed. Click Joints Pro: dortus.com/tt
#vroid #vtuber #3dprinting #blender #bjd
```
Bijschrift en titel YouTube Shorts:
```
Your VRoid avatar to a printable figure, one click #shorts
Real screen recording in Blender. Processing time cut.
No Blender experience needed.
Click Joints Pro: https://dortus.com/yt/?utm_source=shorts-demo-pro
```
utm_source per plek: TikTok `tiktok-demo-pro` (link niet klikbaar; meten via bezoek op `/tt` de dag erna en TikTok-cijfers in Metricool; voor een vastgepinde reactie of bio: `https://dortus.com/tt?utm_source=tiktok-demo-pro`), Shorts `shorts-demo-pro`, YouTube lang `yt-demo-pro`. Tijd: 18:00 NL, niet op een dag waar al een droomclip staat (13 tot 17 dec bezet om 18:00): 18 dec, of eerder op een ander uur.

## Meten
Per plek de eigen utm_source hierboven; verkoop per link in Gumroad; YouTube-weergaven via de RSS van het scorebord.

## Keuring
`keuring-2026-12-14-demo-pro.md` in deze map: eerst nee (7/7/7; Exploded view achterstevoren en te lang, leeg staand einde), na het knippen nakeuring ja (8/8/8).
**Genoteerd voor een volgende opname (blokkeert plaatsen niet, niet opnieuw opgenomen):** de klik op Figure from rig is niet te zien; het venster met de STL's is een Import STL-venster onder de titel "Export"; de figuur is na het snijden grijs en klein (SDH blijft gekleurd); Bend één keer voorbij de stop slepen zodat het rood te zien is; stap 2 (Fit test) heeft nog geen beeld.
**Kan:** eindkaart met dortus.com (vooral staand); rustig nummer bij de lange YouTube-video (uit de YouTube-bibliotheek).
