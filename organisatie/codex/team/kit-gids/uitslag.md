# KIT-GIDS-2112: beginnerstoets stap na kit-pro.patch

Gelezen met curl op 21 dec 2026: https://dortus.com/click-joints/docs/ (secties first-figure, from-rig, presets, messages) en https://dortus.com/avatar/. Rol: beginner zonder Blender-ervaring met een eigen VRoid .vrm.

## Oordeel: STOPPEN (tot één zin in first-figure staat)

(a) Vereiste invoer: GEVONDEN. first-figure noemt Blender 4.2 of nieuwer (Pro best 4.5+), .vrm hernoemen naar .glb, File > Import > glTF 2.0, Bone Dir op Temperance, schalen tot 0.3 m (Dimensions Z), Convert to mm, Check mesh en Make watertight. Een beginner kan hiermee beginnen.

(b) Eerste controle bij een overgeslagen gewricht: NIET GEVONDEN. first-figure zegt alleen dat de lijst de reden toont. Waar die lijst staat (panel Figure joints, bericht na "Skipped:") staat pas in #from-rig, waar first-figure niet naar linkt bij die zin. Wat je daarna doet staat nergens bij een overgeslagen gewricht: de handknoppen (Shoulder, Elbow, Hip, Knee, Ankle, Neck) worden in first-figure alleen genoemd onder "No rig?". De sectie #messages behandelt "Too close to another joint (keep N mm apart)" alleen voor plaatsen met de cursor, niet als uitleg bij een overslag door Figure from rig. De kittekst belooft nu "Some may be skipped" en stuurt naar deze gids; de gids laat de beginner daar hangen.

## Twee letterlijke ankers
1. https://dortus.com/click-joints/docs/#first-figure : "Check the list: each joint shows how far it bends, and a joint it skipped shows the reason."
2. https://dortus.com/click-joints/docs/#from-rig : "Joints it cannot place are listed in the message after Skipped: with the reason."

## Eerste ontbrekende stap
Direct na anker 1 in first-figure: wat doe je met een overgeslagen gewricht. Bijvoorbeeld: zet de 3D-cursor op dat gewricht (Shift + rechtsklik) en klik de knop van dat lichaamsdeel in Figure joints (link #presets); de reden en wat je eraan doet staan in #messages. Pas daarna is "Some may be skipped" in de kittekst eerlijk opgevangen.

## Kleinere gaten (niet blokkerend)
- #from-rig noemt Rigify, Mixamo, MMD, CATS en Unity humanoid, niet VRoid-botnamen; VRoid staat alleen in de kop van first-figure en op /avatar/ (één voorbeeldavatar). Of een eigen VRM herkend wordt, ziet de beginner pas aan "Rig found: name", en dat staat alleen in #from-rig, niet in first-figure.
- first-figure zegt "click the body"; dat Figure from rig alleen verschijnt als het geselecteerde mesh een rig heeft, staat alleen in #from-rig.

Alleen gelezen, niets gewijzigd buiten dit bestand, niets geplaatst.
