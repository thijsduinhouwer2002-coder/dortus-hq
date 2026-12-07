# Pro, volgende versie (na 1.2.12)

**Gaat uit als 1.2.14: winkeltekst in `plak-1.2.14.md` (#874, 4 dec).** Wat al op main staat en mee gaat in de eerstvolgende Pro-versie. 1.2.12 blijft de vaste zip uit 06d47ad (plak-1.2.12.md); dit verandert daar niets aan.

## Changelog (Engels, voor Version History en Gumroad)
- Figure from rig reads every Mixamo prefix, like mixamorig7: or mixamorig_, so those rigs no longer say "no joints found". (#526)
- Figure from rig now reads MMD bone names (Japanese from MMD Tools, and English), plus plain names like Knee.L and Elbow.R, and CloudRig rigs. On MMD rigs in English, Leg.L is now a hip joint instead of a knee. (#542; tekst volgens Daan Moet 1 en C2 in #550)
- Figure from rig now reads rigs from MPFB (MakeHuman), including the default rig: shoulders, elbows, hips, knees and neck, and knees and elbows stop at the bend limits from MPFB's rig helpers. OpenPose rigs from MPFB now get their joints in the right place. (#625)
- Clothes, hair and other parts on the same rig are now cut along with the body, also on MPFB characters with clothes on (the result is one mesh, one colour); the panel shows "+ 2 parts on this rig, joined into one" before you click. Life-size characters no longer run Blender out of memory, also in Blender 4.2 LTS. (#675, Daan #755; tweede zin weg volgens Daan kan 2 in #745)
- Make watertight on a model with a small hole (common in STL files from model sites) no longer turns it into a shrunken lump: holes are closed first, and if the copy still comes out much smaller than your model, it says so and keeps your model as it was. (Regisseur 2 dec, #784)
- Figure from rig on avatars imported with Blender's glTF importer, where every bone points straight up (such as VRoid): elbows now follow the forearm and bend to the front of the figure (read from the feet). Tested on one VRoid sample avatar at 300 mm: elbows, knees and shoulders; neck and hips you place by hand. (#859; keuring b40a0d9 kan 1: smaller gemaakt, Bram 4 dec)
- After Figure from rig, every part is named after what it is, like "Dog head", "Dog left upper arm" and "Dog body", in the panel and in the exported file names, instead of "Dog_A_A_A_A". (#858; #879: kogels bij nek en schouders gaven verkeerde namen, gerepareerd 4 dec, VRoid-mesh "Body" geeft "Body torso")
- (#549 komt hier niet: dezelfde fix zit al in 1.2.12 als #455, met de regel "Figure from rig now works the same with Axis set to View direction". Bij het samenvoegen van tak `claude/blender-419` met main de twee versies van `as_bron` en `e2e/toetsen_rig_kijk.py` tot één maken.)

## 1.2.15 (op main sinds 4 dec 23:50, #881, nog niet uitgebracht; changelog-regel, Engels)
- Figure from rig now gives VRoid avatars working hips: a thin gap is cut between the thighs, then each hip gets a hinge that swings the leg forward (0 to 60 degrees, for standing and stepping). A leg cannot move back or to the side. Tested on one VRoid sample avatar at 300 mm: all 9 joints in Blender 5.2 and 5.3, both hips bend 0 to 60 degrees. In Blender 4.2 LTS one or more joints (the neck, a shoulder or the hips) can be skipped, with the reason in the list. (Daan #930 M1: 4.2 gaf 6 tot 8 van 9; Daan Moet 1 #895, 360 mm eruit; tweede heup 60 sinds run 3)
- Joints can now sit closer together when one side of a hinge cuts less deep, so short thighs get both a hip and a knee.
- Figure from rig names the thigh correctly when the rig's bones all point up (plain glTF import).

## 1.2.16 (code 8facd57, #953 en #960, Daan ja #959; winkeltekst in `plak-1.2.16.md`; changelog-regel, Engels)
- VRoid avatars: each leg is now always its own part. Where the thighs touch high up, the gap between them is cut further up, and a hip cut that would still leave both thighs in one part is undone. If no hip joint fits, that leg gets a flat seam instead, marked "glue this joint" in the Skipped message. (#953 stap 1; Shino gaf in 1.2.15 beide dijen in één deel, nu elk een eigen deel, GEZIEN)
- Shoulders: when a shoulder ball would sit too close to the elbow, Figure from rig now tries a smaller ball (up to 3 mm smaller), so more avatars get both shoulders. (#953 stap 2; avatar F van 6 naar 8 van 9, GEZIEN)
- Tested on four VRoid avatars at 300 mm in Blender 5.2: every leg is its own part, and one avatar went from 6 to 8 joints. (maak_kit.sh, proeven/953-kit/, GEZIEN; 4.2 LTS en 5.3 alleen AvatarSample_D in de e2e)

## 1.2.17 (code 413aedc, #1089; winkeltekst in `plak-1.2.17.md`; changelog-regels, Engels)
- VRoid skirts made of loose, paper-thin panels no longer turn into flaps and strings under the body: panels that hang free are left out of the printed figure. Shoes and hair stay. (#979, Daan ja #982; AvatarSample_D, GEZIEN `proeven/979-rok/`)
- A dress with an open hem now gets some thickness before it is made solid, so the hem comes out smooth and closed instead of jagged. Tested on two VRoid sample avatars in dresses at 300 mm in Blender 5.2. A closed dress can take a little room from the hip: on one avatar the left hip now bends 0 to 47 degrees instead of 0 to 54. (#1071, Lotte ja #1085 met de heupopmerking; E en F, GEZIEN `proeven/1071-zoom/`)
- Digitigrade legs (furry avatars): a knee that is bent in the rig (lower leg pointing back) now gets a hinge, 0 to 60 degrees, instead of being skipped. Tested on a digitigrade test figure we built ourselves, not yet on a real furry avatar. (#1073, Daan ja #1096; testfiguur van 7 naar 9 van 9, GEZIEN)

## Voor de volgende tekstronde (FAQ)
- Blender-fout `acquire(): cookie doesn't exist! (when it should)` bij Install from Disk: één FAQ-vraag met de stappen (kan-punt uit #526; Mixamo Rig heeft hem in zijn README, DERDEN: README.md in hun zip 1.2.3 van https://extensions.blender.org/add-ons/mixamo-rig/, gelezen in `organisatie/lat/broncode/mixamo-rig.md`).
