STATUS: GEPLAATST 16 dec (Gumroad, Superhive 15 dec; BOOTH, itch, BlendKit 16 dec; Jinxxy en ArtStation niet nodig). Was: GEKEURD (keurder-nek-1230, 15 dec, akkoord ja; producten/blender-gewrichten/keuring/2026-12-15-nek-vroid-1230.md). CI e2e op bacb2b21 groen in 4.2.23, 5.2.3 en 5.3.0 (run 49632296952). Klaar om te plakken.

# Plakkaart Click Joints Pro 1.2.30 (nek op VRoid-avatars, di 15 dec 2026)

**De e2e van commit bacb2b21 is groen (zie Tests).** Prijzen en andere teksten niet aanraken. Alleen Pro; de gratis versie blijft 0.1.14.

**Waarom (geld):** VRoid-kopers zijn onze hoofddoelgroep. In 1.2.29 kreeg de VRoid-voorbeeldavatar alleen een nek als het lijf precies 300,0 mm was; wie de hele figuur (met haar) op 30 cm zette, zoals de gids toelaat, kreeg "only a tiny ball fits here, place it by hand". Een figuur die zijn hoofd niet kan draaien is het eerste wat een koper ziet.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.30.zip` | `click_joints_pro-1.2.30-blendkit.zip` |
| Inhoud-hash | **`f6dd712e6b033e55a27c74165f5e32551d3efa7c6c5e5546e6c360a1375e2d37`** (67 bestanden) | **`17d6033f01ea76e90d7f13171f1f1b89af37a464b6e30c68de728e65e2257a0d`** (67 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.30"` | zelfde, `id = "click_joints_pro"` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.30\`.
- Gebouwd uit main bacb2b21 (git archive, zoals e2e/maak_zip.sh betaald). Dezelfde bouwmethode gaf uit a3cdbe82 precies de hashes van 1.2.29 (0a78ccd1 en 0333e2d6), dus de methode klopt. Verschil met 1.2.29: alleen `betaald/nek_ruim.py` (nieuw) en 6 regels in `betaald/rig.py`.
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw bacb2b21 1.2.30 click_joints_pro-1.2.30.zip f6dd712e6b033e55a27c74165f5e32551d3efa7c6c5e5546e6c360a1375e2d37`.
- De e2e op bacb2b21 bouwt de Pro-zip 1.2.30 ook als artefact (3 dagen, PRO_VERSIE 1.2.30).

## 2. Wat er per winkel moet gebeuren
- Overal `1.2.29` wordt `1.2.30` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken. Gratis blijft 0.1.14: daar niets doen.
- **Gumroad (Pro):** de kop `What's new in 1.2.29` wordt `What's new in 1.2.30`. Zet bovenaan in dat blok (de regels van 1.2.29 blijven eronder):
```
- Figure from rig now finds a spot for the neck ball on VRoid avatars at more sizes. On the VRoid sample avatar (AvatarSample_D, with hair) the neck was only placed when the body was exactly 30 cm; with the whole figure at 30 cm it was skipped ("only a tiny ball fits here"). Now it looks for the roomiest spot in the neck: on that avatar the neck gets an 8.5 mm ball with Good fit, and the neck is placed at all three sizes we test.
```
- **Superhive update log:** begin met `1.2.30 (<datum>): Figure from rig finds a spot for the neck ball on VRoid avatars at more sizes (on the VRoid sample avatar the neck was skipped unless the body was exactly 30 cm).`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.30`; de regels van 1.2.29 blijven staan.
- **itch.io:** `Version 1.2.30. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.30 erbij, 1.2.29 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.30` en de zip. Geen nieuwe Japanse tekst.
- **Blendkit:** zip `click_joints_pro-1.2.30-blendkit.zip`. Zelfde tekst als Gumroad.
- **Jinxxy en ArtStation:** alleen als daar een versieregel of zip van 1.2.29 staat: zelfde vervanging als itch.io.
- **Kopers van Pro:** de update staat in hun downloads (Gumroad, Superhive); geen mail zonder de hoofdchat.
- **Plaatjes:** geen winkelbeeld vervangen. Kan later: de demo-straat op de hele figuur 300 mm opnieuw draaien, dan toont hij een nek (keuring C1).
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "1\.2\.30" | wc -l` (evenveel als er eerst `1.2.29` stond).

## Tests
- Lokaal (GEZIEN 15 dec, Blender 5.3.0, AvatarSample_D CC0, glTF-route met Temperance, logs in de scratchpad van de bouwer): oude code (1.2.29) op hele figuur 300 mm (Body 296,6 mm): nek overgeslagen, kogel 3,00 mm in 20,02 mm, KLAAR 2 FOUT. Nieuwe code `e2e/toetsen_reis_vroid.py` op drie maten: KLAAR 0 FOUT, 9 van 9, geen tussenmeldingen. Nek: Body 300 mm 7,0 mm (gelijk aan 1.2.29), hele figuur 300 mm 8,5 mm Good fit ±25, Body 280 mm 7,5 mm. Render van de hele figuur 300 mm met nek zelf bekeken.
- CI e2e op bacb2b21, run 49632296952 (GEZIEN via de Actions-API): de drie e2e-jobs groen op 4.2.23, 5.2.3 en 5.3.0; stap 14 met de reistoets op drie maten groen. Run als geheel rood alleen door de losse job beeldbericht (berichten/bram.md te lang, zoals bij 1.2.29), geen toets.
- Let op (voor de eigenaar van de e2e): de 5.3.0-job duurde 72 min van de 80 (stap 14 50 min, was 29); de twee extra VRoid-maten kosten ±20 min op de runner. Ruimte is nog 8 min.

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| neck only placed when the body was exactly 30 cm; whole figure 30 cm skipped | onderzoek/2026-12-15-nek-vroid.md (proeven T, B, A), lokaal opnieuw gezien |
| looks for the roomiest spot in the neck | betaald/nek_ruim.py `ruimste_midden` |
| 8.5 mm ball with Good fit | cj-maat-regel Neck, hele figuur 300 mm |
| all three sizes we test | toetsen_reis_vroid.py: Body 300, hele figuur 300, Body 280 mm |

**Niet beweren:** dat elke VRoid-avatar nu een nek krijgt (getest op AvatarSample_D, drie maten); dat het klikt of houdt; "print tested", "we printed"; AI. Klanten niet mailen zonder de hoofdchat.
