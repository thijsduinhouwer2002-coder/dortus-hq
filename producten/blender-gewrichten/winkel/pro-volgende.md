# Pro, volgende versie (na 1.2.12)

Wat al op main staat en mee gaat in de eerstvolgende Pro-versie. 1.2.12 blijft de vaste zip uit 06d47ad (plak-1.2.12.md); dit verandert daar niets aan.

## Changelog (Engels, voor Version History en Gumroad)
- Figure from rig reads every Mixamo prefix, like mixamorig7: or mixamorig_, so those rigs no longer say "no joints found". (#526)
- Figure from rig now reads MMD models (Japanese bone names from MMD Tools, and the English ones), plus plain names like Knee.L, Elbow.R and the numbered CloudRig bones. On MMD rigs in English, Leg.L is now a hip joint instead of a knee. (#542)
- Figure from rig now always cuts along the bones of your rig. With Axis set to View direction (the default), it cut along the view instead, so in front view you got only 4 hinges and no ball joints in shoulders, hips and neck. Your Axis setting stays as it was. (#549)

## Voor de volgende tekstronde (FAQ)
- Blender-fout `acquire(): cookie doesn't exist! (when it should)` bij Install from Disk: één FAQ-vraag met de stappen (kan-punt uit #526; Mixamo Rig heeft hem in zijn README, DERDEN: README.md in hun zip 1.2.3 van https://extensions.blender.org/add-ons/mixamo-rig/, gelezen in `organisatie/lat/broncode/mixamo-rig.md`).
