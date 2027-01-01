STATUS: NIET LIVE. Aparte testversie na 1.2.35, tak `claude/project-thread-cldrv6-1236`. Alleen uitbrengen na een ja van Thijs.

# Click Joints Pro 1.2.36: meer figuren met een skelet
Zip: in de projectmap, `pro-1235/proef-twee/click_joints_pro-1.2.36-TEST-niet-uitbrengen.zip`. Keuring en nakeuring: `producten/blender-gewrichten/keuring/1.2.36/keuring.md` (akkoord als testversie, 1 jan).

## Wat de koper merkt (GEZIEN, Blender 5.3.0, 300 mm, niets geprint)
- Skeletten met botnamen uit Maya of met alleen "arm" en "leg" worden herkend: Cesium Man en Bitmoji van 0 naar 9 gewrichten.
- Heupen die eerst een lijmnaad kregen, krijgen vaker een kogel: Michelle 5 naar 9, HairSample_Male 7 naar 9. Soms kost dat de knie buiging: 90 graden in plaats van 135. De melding zegt dat erbij.
- Een snede die een stuk uit het lijf haalt, wordt geweigerd. Soldier (4 naar 2) en Xbot krijgen daardoor minder gewrichten, maar het lijf blijft heel.

## Moet Thijs weten voor het uitbrengen
- **Eerlijke proef met tien nieuwe figuren: 5 van de 10 op aantal, 4 op het oog, live 1. De grens vooraf was 7.** Beloof dus nooit dat elk mensfiguur met een skelet lukt.
- **VRoid: heupkogel of heupscharnier?** AvatarSample_D kreeg met Temperance een scharnier dat het been 56 tot 60 graden naar voren zwaait, maar twee happen uit de rok nam. Nu een kogel: rok heel, been hooguit 20 graden naar voren. Winkelteksten en beeld noemen nog 0 tot 60 graden. Kies eerst, pas dan tekst en beeld aan.
- Moeilijke figuren duren lang: Big Vegas bijna een half uur, in 1.2.34 5 minuten (GEZIEN, er draaiden metingen naast).
- De grote toets op GitHub moet groen zijn in 4.2.23, 5.2.3 en 5.3.0 (run 53080830890, code van fef2eb92).

## Voor later
- Ligt de laatste heup buiten het model, dan kunnen de knieën voor niets op 90 blijven (nagebootst, zeldzaam).
- `NUMMER_ZEGT` geldt voor het hele skelet, ook als maar een lid nummers gebruikt.
- Alleen de benen opnieuw doen in plaats van de hele ronde, dat scheelt tijd.
