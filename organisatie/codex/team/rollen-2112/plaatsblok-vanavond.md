# Plaatsblok vanavond (ma 21 dec 2026), zodra Thijs Claude in Chrome verbindt

Gemaakt door rol 5 (Meter) om 14:10 NL (date -u 13:09 plus 1 uur). Niets geplaatst, niets gecommit. Plaatsen doet de hoofdchat (Short: Roep). Volgorde: geldwaarde, wat het dichtst bij een betaalde verkoop zit eerst. Na elk stuk één regel onderaan `commercie/geplaatst.md` met de tijd uit `date`.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Overzicht

| # | Stuk | Kanaal | Wanneer | Keuring |
|---|---|---|---|---|
| 1 | Kerstregel dortus.com/click-joints | dortus-site | pas na di 22 dec 00:30 NL, korting zichtbaar | AKKOORD (nakeuring) |
| 2 | Kerstregel dortus.com/yt | dortus-site | samen met 1 | AKKOORD |
| 3 | Short Neck met Pro-slot | YouTube Shorts via Metricool (Roep) | xmas-versie 22 tot 27 dec bij zichtbare korting, anders de gewone | AKKOORD (nakeuring Daan) |
| 4 | Pro-alinea itch gratis | itch.io, bewerkpagina | vanavond | AKKOORD (nakeuring) |
| 5 | Antwoord "Too thin" op itch | itch.io, reactie | vanavond | AKKOORD (nakeuring) |
| 6 | 3 vervolgmails codehouders | Gmail thijs@dortus.com | alleen als thijs@dortus.com werkt; vroegst 18:00, 18:20 NL vandaag of di 22 dec | AKKOORD |
| 7 | Bambu-forum 264124/6 | forum.bambulab.com | alleen na een ja van Thijs | AKKOORD (H nakeuring, J akkoord) |

---

## 1. Kerstregel op dortus.com/click-joints/

- **Plek:** https://dortus.com/click-joints/, bestand `click-joints/index.html` in dortus-site. Twee Superhive-knoppen ("Get it on Superhive, $19" wordt "Get it on Superhive, 30% off") plus één nieuwe regel "Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26." onder de note in de hero.
- **Definitieve tekst:** `organisatie/codex/team/rollen-2112/superhive-banner.patch` (uitleg in `superhive-banner.md`, versie 2).
- **Keuring:** `organisatie/codex/team/rollen-2112/superhive-banner-keuring.md`: eerste keuring NIET AKKOORD (1 moet), nakeuring v2 21 dec 12:47 NL **AKKOORD**.
- **Voorwaarde:** alleen na di 22 dec 00:30 NL, en alleen als de korting in Chrome op https://superhivemarket.com/products/click-joints-pro zichtbaar is (curl geeft daar 403, dus Chrome). Geen zichtbare korting: niet plaatsen. Blijkt Studio $49 te blijven: in de regel "Click Joints Pro is 30% off" vervangen door "Pro Personal is 30% off" (mag-punt 2 van de keuring).
- **Toepassen:** in dortus-site `git -c core.autocrlf=false apply organisatie/codex/team/rollen-2112/superhive-banner.patch` (pad vanuit dortus-hq), dan live zetten zoals gewoonlijk.
- **Controle na plaatsen:** `curl -sL https://dortus.com/click-joints/` geeft `grep -c 'superhive-xmas-30'` = 1, `grep -c 'Get it on Superhive, 30% off'` = 2, `grep -c 'Get it on Superhive, \$19'` = 0.
- **Terugdraaien:** zo 27 dec 07:00 NL met een wekker (eerder als de actie stopt): `git -c core.autocrlf=false apply -R ...superhive-banner.patch`. Controle: `superhive-xmas-30` 0, `Get it on Superhive, \$19` 2, `30% off` 0.

## 2. Kerstregel op dortus.com/yt/

- **Plek:** https://dortus.com/yt/, bestand `yt/index.html`, één regel onder de vat-note in de hero. Zelfde tekst als 1, met `utm_content=yt-note`.
- **Definitieve tekst:** `organisatie/codex/team/rollen-2112/yt-xmas.patch` (uitleg `yt-xmas.md`).
- **Keuring:** `organisatie/codex/team/rollen-2112/yt-xmas-keuring.md`: **AKKOORD**.
- **Voorwaarde:** samen met 1, dus alleen bij zichtbare korting na 22 dec 00:30 NL. Let op: `yt/index.html` in dortus-site heeft een ongecommitte wijziging van iemand anders (`utm_campaign=sample_joint`); de patch raakt die regels niet, maar wie live zet, moet weten of die wijziging mee mag.
- **Controle na plaatsen:** `curl -sL https://dortus.com/yt/ | grep -c 'superhive-xmas-30'` = 1.
- **Terugdraaien:** zo 27 dec 07:00 NL, `apply -R ...yt-xmas.patch`; controle `superhive-xmas-30` 0 en `Christmas sale` 0.

## 3. Short Neck met Pro-slot (Roep)

- **Kanaal:** YouTube Shorts @Dortusapps via Metricool. Roep plaatst, niemand anders. Label "Altered or synthetic content" aan.
- **Bestanden:** zonder korting `commercie/filmpjes/codex-vroid-af/vroid-neck-pro.mp4`; met korting `commercie/filmpjes/codex-vroid-af/vroid-neck-pro-xmas.mp4`. Titel en beschrijving: `organisatie/codex/team/rollen-2112/short-neck.md`. Kaart: `commercie/plaatsrij/2026-12-21-short-neck-pro.md`.
- **Keuring:** `organisatie/codex/team/rollen-2112/short-neck-keuring.md`: nakeuring Daan, vroid-neck-pro.mp4 **AKKOORD**; vroid-neck-pro-xmas.mp4 **AKKOORD met voorwaarde**; klikroute **AKKOORD**.
- **Voorwaarde:** de xmas-versie alleen tussen di 22 dec 00:00 en zo 27 dec 06:59 NL, en pas als de korting op dat moment zichtbaar is op de Superhive-pagina in Chrome. Niet zo inplannen dat hij na de actie verschijnt. Anders de versie zonder korting, met de beschrijving zonder 30%-regel. Geen link in de beschrijving (Shorts maken die niet klikbaar). Geen Pro-zip uit main uploaden zolang de VRoid-reis de nek overslaat.
- **Controle na plaatsen:** in Metricool status Published (GEZIEN), daarna `curl -s "https://www.youtube.com/feeds/videos.xml?channel_id=UCTspMNCOwnBkGT2LZ7tB2dg" | grep -c "<titel uit short-neck.md>"` = 1 (de RSS gaf vanochtend 503; dan de Shorts-URL uit Metricool met curl, 200); label synthetische inhoud aan in YouTube Studio (screenshot).

## 4. Pro-alinea op itch, gratis Click Joints

- **Plek:** https://thijs-dortus.itch.io/click-joints (bewerken via itch dashboard, veld beschrijving). Onder de kop "Want a whole figure that moves?", na de gif en de demo-alinea, direct voor de regel "Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro". **Vervangt** de oude alinea "Want your whole character as a poseable figure? ...".
- **Definitieve tekst:** `organisatie/codex/team/verkoop-2112/itch.md`, kopje "Nieuwe alinea" en het HTML-blok. Letterlijk:

```html
<p>Picture your own character standing on your desk, posed the way you like. Click Joints Pro gets you there with one button, Figure from rig: it reads the rig and places every main joint at once, ball joints at the shoulders and neck, a ball joint or a hinge at the hips, and hinges at the elbows and knees that stop where your rig stops (or at 135° when the rig has no limit). The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro. It reads VRoid avatars (.vrm), Mixamo and VRChat FBX, Rigify, MMD, CATS and Unity humanoid bone names. No Blender experience needed. Pro does not force a joint that does not fit: when it cannot place one, it skips it and tells you which joint and why, so you can place that one by hand. See exactly how it works: <a href="https://dortus.com/click-joints/docs/?utm_source=itch&amp;utm_medium=store-page&amp;utm_campaign=free-to-pro#from-rig">Figure from rig in the guide</a></p>
```

- **Keuring:** `organisatie/codex/team/verkoop-2112/PRO-2112-B-keuring.md`: NIET AKKOORD (1 moet), nakeuring 21 dec **AKKOORD**.
- **Voorwaarde:** geen. Beide bestaande Gumroad-knoppen (`itch-free-gif`, `itch-free`) blijven ongewijzigd; geen derde koopknop.
- **Controle na plaatsen:** `curl -sL https://thijs-dortus.itch.io/click-joints` geeft `grep -c 'free-to-pro'` = 1, `grep -c 'Picture your own character standing on your desk'` = 1, `grep -c 'Want your whole character as a poseable figure'` = 0, `grep -c 'utm_source=itch-free'` gelijk aan vóór het plaatsen.

## 5. Antwoord "Too thin" op itch

- **Plek:** https://thijs-dortus.itch.io/click-joints, onderdeel Comments, als Reply onder de reactie van rond 8 dec ("no matter where I put the cursor I keep getting the same error. "Too thin here for a ball joint..."), account thijs_dortus.
- **Definitieve tekst:** `organisatie/codex/team/verkoop-2112/forum.md`, blok onder "Vraag 1". Letterlijk:

```
Sorry this sat here without an answer. I make Click Joints, so here is what that message means and what fixes it.

"Too thin" means the wall around the ball would be thinner than 0.8 mm, or the ball would stick out of the mesh, so nothing is cut. A red wire sphere marks the spot.

When you get it on every spot, the cause is almost always the size of the model, not the spot:

1. Update to the latest free version (0.1.14). Download the zip from this page, then in Blender go to Edit > Preferences > Get Extensions, click the arrow at the top right and choose Install from Disk. If you installed it from Blender Extensions instead, you can update it there.
2. If you clicked "Convert to mm" in an older version, first set Scene properties > Units > Unit Scale back to 1.0.
3. Scale the figure to about 30 cm: select the armature, press S and scale until the mesh is about 0.3 m tall. Check it with N > Item > Dimensions Z on the mesh. Smaller figures have arms that are too thin for a ball.
4. Then look at the size line in step 1 of the panel. If it still shows a "Convert to mm" button, click it.
5. If you typed a Diameter in step 2, make it smaller or click Auto to turn Auto back on.
6. Try a thick spot first, like the shoulder or the hip, before wrists and ankles.

If it still says Too thin after that, reply here with a screenshot of the panel and I'll take a look.
```

- **Keuring:** `organisatie/codex/team/verkoop-2112/PRO-2112-E-keuring.md`: NIET AKKOORD (1 moet), nakeuring **AKKOORD** (behulpzaam 9, eerlijk 9, toon 9).
- **Voorwaarde:** eerst kijken of er inmiddels al een antwoord onder staat (ook van ons); dan niet plaatsen. Versie 0.1.14 moet nog de nieuwste gratis versie zijn (`curl -s https://extensions.blender.org/add-ons/click-joints/ | grep -o '0\.1\.[0-9]*' | head -1`).
- **Controle na plaatsen:** `curl -sL https://thijs-dortus.itch.io/click-joints | grep -c 'Sorry this sat here without an answer'` = 1, plus screenshot van de reactie onder de vraag.

## 6. Drie vervolgmails aan codehouders

- **Kanaal:** Gmail thijs@dortus.com, elk in de eigen draad (Re: van de bestaande onderwerpregel). Labels en draden: `organisatie/codex/team/verkoop-2112/mail.md` (namen staan bij Thijs, niet in de repo).
- **Definitieve tekst:** `organisatie/codex/team/verkoop-2112/mail.md`, de drie codeblokken onder "### 1. maker R9-2", "### 2. maker R17-22" en "### 3. maker R6-3".
- **Keuring:** `organisatie/codex/team/verkoop-2112/PRO-2112-D-keuring.md`: **AKKOORD** (geen moet-punten). Let op: de STATUS-regel bovenaan mail.md zegt nog "nog niet gekeurd"; de keuring is leidend.
- **Voorwaarde:** alleen als thijs@dortus.com in Chrome werkt. Per mail eerst: draad in Verzonden, Gepland en Inbox (ook archief en spam) nakijken; kwam er iets van hen, eerst daarop antwoorden en geen herinnering; staat er al iets gepland, niets sturen. Code opnieuw met curl: `valid true` = tekst zoals hij is; `sold_out` = mail vervalt. Telt mee in de 20 per NL-dag, minstens 20 minuten ertussen, één herinnering per draad.
- **Tijden (NL):** mail 2 ma 21 dec 18:00 en mail 3 ma 21 dec 18:20 als de controle vandaag lukt, anders di 22 dec 18:00 en 18:20; mail 1 vroegst di 22 dec 19:40.
- **Controle na plaatsen:** in Gmail "Bericht gestuurd" of de mail in Verzonden (screenshot of GEZIEN), of "Verzending gepland voor ..." bij plannen. Eén regel per mail in geplaatst.md.

## 7. Bambu-forum, draad 264124, antwoord op bericht 6

- **Plek:** https://forum.bambulab.com/t/264124, Reply op bericht 6 (https://forum.bambulab.com/t/264124/6).
- **Definitieve tekst:** `organisatie/codex/team/verkoop-2112/forum-kopers.md`, blok "DEFINITIEF voor t/264124/6". Letterlijk:

```
On the ball joint point: I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased, but this might help while MakerLab doesn't have it.

The free version is in Blender itself (Edit > Preferences > Get Extensions, search "Click Joints"). The steps for an image-to-3D figure:
1. Import the STL or OBJ and scale it to the height you want to print (about 30 cm works well; press N and read Dimensions Z). If the Click Joints panel shows Convert to mm, click it.
2. Click Check mesh. These models are often not watertight; Make watertight closes that on a copy, so your original stays as it is (just hidden). If it can't, it says so, for example "...bad edges. Try a larger voxel size." Then change Voxel (mm) the way the message says and click it again.
3. Shift + right click on the shoulder (or hip, neck) to put the 3D cursor there, then Place joint. It cuts the limb into two parts with a ball and socket at the clearance you set, and tells you if the wall there is too thin.
4. Export: every part becomes its own STL or 3MF, in mm, ready for Bambu Studio.

How tight it holds depends on your printer and filament. There's a free fit test strip STL on the Click Joints site with joints from 0.10 to 0.30 mm: print it and use the clearance that turns without wobble. Happy to look at a screenshot if a limb comes out too thin.
```

- **Keuring:** `organisatie/codex/team/verkoop-2112/PRO-2112-H-keuring.md` (Lotte): NIET AKKOORD (2 moet), nakeuring **AKKOORD**; stap 2 uit `PRO-2112-J-keuring.md`: **AKKOORD**.
- **Voorwaarde:** **alleen na een ja van Thijs.** Codex besliste eerder op 21 dec "functiewens aan Bambu, geen koopvraag: niet plaatsen" (zelfde bestand, kopje "Besluit na Codex"); het DEFINITIEF-blok kwam daarna. Bij een ja: eerst `curl -s https://forum.bambulab.com/t/264124.json` en kijken of er nog 7 berichten zijn, de draad open is en er geen bericht van ons staat. Let op: het forum maakt elke naam met .com automatisch tot link; de tekst heeft er geen.
- **Controle na plaatsen:** `curl -s https://forum.bambulab.com/t/264124.json` geeft `posts_count` 8 en het nieuwe bericht van ons account (of, als het bij de moderatie wacht, een screenshot van de melding).

---

## Ook nagekeken in commercie/plaatsrij/ (GEKEURD, niet in dit blok)

| Kaart | Stand | Waarom niet vanavond |
|---|---|---|
| `2026-12-16-kit-d-uploads.md` (GEKEURD, zips kit D) | tekst geplaatst 16 dec 21:33 ("zips volgen", geplaatst.md r877); een regel dat de zips op Gumroad free-vroid-figure en BOOTH 9318023 staan, vond ik niet | onbekend of het al gebeurd is: de hoofdchat kijkt in Chrome de bestandenlijst na. Geen geld direct (gratis kit), wel de kit die kopers printen. Bestanden staan bij Thijs (`dortus-lokaal/upload-kit-d-2026-12-16/`). |
| `vroid-makertest-togari.md`, `-hakua.md`, `-egomixer.md` (CONCEPT, GEKEURD 18 dec) | niet verstuurd | "Niet versturen voor de voorwaarden in `organisatie/codex/team/vroid-makertest/protocol.md`" (één maker tegelijk, stopregel); mail.md zet C6 en C7 op STOP |
| `2026-12-17-shorts-codex-vroid.md` (GEKEURD) | Explode geplaatst 17 dec (geplaatst.md, TikTok 14:00 en YouTube 15:05) | Neck vervangen door Short Neck met Pro-slot (punt 3) |
| `2026-12-17-reviewvraag.md` (GEKEURD) | verstuurd 17 dec 11:56 (geplaatst.md r879) | al gedaan |
| `2026-12-17-outreach-*` (deels GEKEURD) | rest op pauze sinds 18 dec 13:05 (OUTREACH-DAG, Codex) | Pro-werving voor onbewezen toepassingen staat stil |
| `2026-12-16-thumbnails-gumroad.md` | NIET GEKEURD | niet plaatsen |
| `2026-12-16-beelddag-pro.md` | KLAAR VOOR KEURING | niet gekeurd |

## Voor de hoofdchat na afloop
- Per geplaatst stuk één regel onderaan `commercie/geplaatst.md` (tijd uit `date`, curl-uitkomst, pad van de keuring).
- Punt 1 en 2: een wekker voor zo 27 dec 07:00 NL om terug te draaien.
- Testklikken op de nieuwe links alleen met `utm_content=hoofdchat-test` (bord: die tellen niet mee).
