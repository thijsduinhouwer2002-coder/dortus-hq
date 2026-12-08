# Regisseur 69: Short kitdienst "No Blender?" (#1021)

Staand 1080x1920, 30 bps, stem Max (ElevenLabs, via de hoofdchat). Link: dortus.com/avatar/?utm_source=youtube-kitdienst. Stand ma 7 dec 2026 ±12:15 NL.

## Wat er is
- Opname: `regisseur-67/neem_op.sh` ongewijzigd (echte Blender 5.3.0 met interface onder Xvfb 1080x1920, echte muis met xdotool, Click Joints Pro van main als 1.2.16, AvatarSample_D CC0). Lokale opname ma 7 dec (GEZIEN, `film-opname.json`): Figure from rig 8 gewrichten, 9 delen, knie stop 135,2, rood 150, pose 0 botsingen, 625 beelden.
- `voorlees.md`: 8 zinnen, elke zin over de dienst uit de live pagina yttrsb (curl 7 dec). Staat ook onderaan `berichten/hoofdchat.md`.
- `kaarten.py`: vier staande kaarten uit echte beelden van ons: STL-delen en fit test (uitsneden van het kitdienst-hoofdbeeld, `ontwerp/kitdienst`, render in Blender van de echte kit), het echte uit-elkaar-plaatje uit release `printkit-d-30cm`, en een eindkaart (wat je krijgt, $29, "Files only: we don't print or ship."). Voetregel op de voorbeeldkaarten: "Example: free VRoid sample avatar (CC0), rendered in Blender".
- `maak_plan.py`: zin 1 tot 4 uit de opname (pose, avatar in Blender, klik Figure from rig, Exploded view, lijst met 8 gewrichten, knie tot de stop), zin 5 tot 8 de kaarten met langzame zoom. Hook bovenaan vanaf het eerste beeld.
- `monteer_short.py`: van regisseur-68, nu ook voor een staande bron en met langzame zoom op kaarten.
- `tijden.py`: als regisseur-68.
- Workflow `.github/workflows/regisseur-69.yml`: hele keten in Actions, loopt vanzelf zodra `kit-short-elevenlabs.mp3` in deze map staat (release `regisseur-69`).

## Proef lokaal (geschatte tijden, toon als plaatshouder, niet bewaard)
45,0 s, 1350 beelden op 30/1, 0 tijdstempels buiten 1/30 s (GEZIEN); 12 beelden plus het eerste beeld bekeken. Met Max wordt hij korter (GOK 32 tot 40 s).

## Titel en beschrijving (concept, YouTube)
Titel: `Your VRChat avatar as a figure, but no Blender? #shorts`
```
Made your avatar yourself in VRoid Studio? Send us the .vrm and we turn it into a poseable print kit with our own Blender add-on, Click Joints Pro: STL files for every part in millimetres, ball joints and hinges where your avatar has room for them, and a small fit test strip to print first. Files within 5 days. We don't print or ship anything: you get the files.

Kit service: https://dortus.com/avatar/?utm_source=youtube-kitdienst

Sample avatar: AvatarSample_D, CC0 (opengameart.org).
#vrchat #vroid #3dprinting #blender
```

## Stand di 8 dec 09:30
Film met stem Max: release `regisseur-69` (run 48001544625): 36,5 s, 1095 beelden op 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (GEZIEN). 13 beelden zelf bekeken. Eerste beeld blinde test GESLAAGD (7 dec). Ter keuring bij Daan: #1201.

## Stand di 8 dec 10:40 (na keuring Daan #1201, nee)
Oorzaak: de workflow had geen faster-whisper, dus `stem/splits.py` viel terug op stiltes en knipte bij de dubbele punt in zin 6. Daardoor liepen beeld en ondertitels vanaf zin 5 achter. Nu: faster-whisper base.en in de workflow, en de run stopt als de grenzen niet uit woordtijden komen. Lokaal met whisper (GEZIEN): zin 5 17,90 tot 22,27; zin 6 22,57 tot 26,33; zin 7 26,63 tot 30,49; zin 8 30,79 tot 35,31 s, gelijk aan Daans meting. Eindkaart staat dan 5,7 s. Kan-punt: "Files only: we don't print or ship." op de eindkaart groter en wit.
