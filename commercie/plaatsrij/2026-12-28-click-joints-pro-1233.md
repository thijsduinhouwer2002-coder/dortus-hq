STATUS: LIVE 29 dec op Gumroad, Superhive, itch en BOOTH (ja Thijs getypt 10:08 NL). BlendKit: geüpload 10:52, wacht op hun controle; de tekst daar zegt nog Version 1.2.31, mee te nemen met de bundelversie eind januari. e2e groen op 1a463914 (run 52316351602).

# Plakkaart Click Joints Pro 1.2.33 (VRoid, ma 28 dec 2026)
Prijzen en andere teksten niet aanraken. Alleen Pro. De gratis versie gaat hier niet mee.

| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.33.zip` | `click_joints_pro-1.2.33-blendkit.zip` |
| Inhoud-hash (71 bestanden) | `7a91510c221cb7b0ca3ab96022915c61d7360391a92a94c9d0f2f8bba0434ff6` | `48541a9ab20abef149d3c207e3cfc1136642e4ebb6498806b8ab346585deffee` |

Bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 1a463914b947ce71c3315083b5ab781288dcaf92 1.2.33 click_joints_pro-1.2.33.zip 7a91510c221cb7b0ca3ab96022915c61d7360391a92a94c9d0f2f8bba0434ff6`. Blendkit: zelfde zip met `id = "click_joints_pro"`.

## Tekst
Overal `1.2.32` wordt `1.2.33` in versieregels en bestandsnamen. Eerst GEZIEN hoe de regel er nu staat.
- **Gumroad en itch**, boven de regels van 1.2.32:
```
- VRoid characters: Figure from rig no longer needs a special Bone Dir setting on import, and it now works with files opened with the VRM Add-on. On the VRoid sample avatar we tested, Pro now places 9 of 9 joints either way (it was 4 and 7). Results vary by model.
```
- **Superhive update log**, bovenaan: `1.2.33 (28 Dec 2026): VRoid characters: Figure from rig no longer needs a special Bone Dir setting on import, and it now works with files opened with the VRM Add-on. On the VRoid sample avatar we tested, Pro now places 9 of 9 joints either way (it was 4 and 7). Results vary by model.` Datum aanpassen aan de dag van plaatsen.
- **BOOTH, Blendkit:** versieregel en zip.
- Geen mail aan kopers.

## Waar het op rust
AvatarSample_D (CC0), 300 mm, Blender 5.3.0: Bone Dir standaard 4 naar 9, VRM Add-on 4.10.8 7 naar 9, Temperance 9 en 9. Drie andere VRoid-figuren: 2 gewrichten, voor en na gelijk. Keuringen: `producten/blender-gewrichten/keuring/1.2.33/`.

## Niet beweren
Dat elk VRoid-figuur nu 9 gewrichten krijgt, of iets over printen.

## Na het plaatsen
De waarschuwingen over Bone Dir en de VRM Add-on op dortus.com weghalen (repo dortus, PR 166, vier pagina's).

## Later
Botnamen zoals `L_knee`, `L_elbow` en `L_leg` worden niet herkend (Overlord, melding 28 dec). `verloren_stuk` telt punten per hoekpunt; daardoor schommelt toets A3 van `toetsen_robot_meer.py` tussen 5 en 15% bij een grens van 6%, ook met 1.2.32.
