# VRoid-makertest: conceptmail aan 尖-togari- (ELEXY6), code C3
STATUS: CONCEPT, GEKEURD 18 dec (aparte keurder: nee met 4 moet, verwerkt; nakeuring ja; organisatie/codex/team/vroid-makertest/keuring.md). Niet versturen voor de voorwaarden in `organisatie/codex/team/vroid-makertest/protocol.md` (na PRO-SCHOUDER-1812, nulmeting op dezelfde versie, volgorde voor de hoofdchat). Keuring onderaan.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

- Draad: de bestaande draad over ELEXY6 (Engels, onderwerp `ELEXY6 as a poseable 3D print`), vanaf thijs@dortus.com. Adres staat bij Thijs.
- Wat we weten: ELEXY6 is zijn eigen avatar, gemaakt in Blender, met een VRM erbij (Gumroad-pagina, GEZIEN 4 dec, `commercie/outreach/bundel-avatar-2026-12-04.md` mail B1). Hij haalde Pro op 5 dec (Outreach Pro-code). Of hij print: onbekend. Laatste contact: 7 dec fotovraag zonder antwoord; testersmail C3 gepland 18 dec 01:40 NL.
- Feiten (curl 18 dec 12:35 NL, GEZIEN): https://dortus.com/click-joints/vroid/ 200, anker `#blender` bestaat, legt de import uit (hernoemen naar .glb, Bone Dir Temperance; VRM-add-on "Not tested with Click Joints yet"). Pro meldt overgeslagen gewrichten als "Skipped: ..." (`rig.py` regel 1419).
- Invullen bij versturen: `[VERSIE]` = de Pro-versie met de schouderfix.
- Niet noemen: dat het klikt of past, dat wij printten, v1.3, geld, affiliate.

---
Subject: Re: ELEXY6 as a poseable 3D print

Hi togari,

Thanks for the yes! Here's the first thing I'd love you to try, and it's fine to skip it.

I'd like to see how Click Joints Pro does on a real avatar without me explaining anything, and ELEXY6 is the best fit I know: your own model, made in Blender, with a VRM.

The honest reason: Pro sometimes skips a joint, for example a shoulder. When it does, it should tell you which one and why, in a message after "Figure from rig". I want to find out if that message is actually clear, or easy to miss.

What it would take: update Pro to [VERSIE] from your Gumroad library, then follow this page from "Open it in Blender" to the export, with ELEXY6: https://dortus.com/click-joints/vroid/?utm_source=makertest-c3#blender That page is the only help I'd give. Use "Figure from rig" with the default settings ("More bones" off), then open the exported parts in your slicer. No printing needed.

Afterwards I'd only ask three things: which joints you see in the slicer, whether anything is missing and if you saw a message about it, and where you got stuck. And roughly how long it took, plus a screenshot of the slicer and of the message if that's easy. If you do get stuck, that's a useful answer too, not a failure.

Would you be up for trying it?

Thijs
Dortus

---
## Keuring
Keuring nee (4 moet, verwerkt), nakeuring ja: `organisatie/codex/team/vroid-makertest/keuring.md`.
