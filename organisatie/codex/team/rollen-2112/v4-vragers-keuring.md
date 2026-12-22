# Keuring V4-antwoorden 1, 2 en 3 (YouTube, kanaal Dortusapps), di 22 dec 2026, 20:25 NL
**Uitslag: 1 NEE, 2 NEE, 3 NEE zoals ze er stonden (te lang, 3 ook technisch fout). Met de teksten hieronder: JA. Niets geplaatst.**

Draden GEZIEN met curl om 20:22: alle drie de vragen staan er nog. Bij 1 antwoordde alleen de maker ("awesome feature", geen oplossing), bij 2 en 3 niemand. Niemand was ons voor.

1. NEE, te lang en de zin over Pro maakt het reclame. Definitief:
`Until AIMIA adds it, you can do that step in Blender. Take the STL before you split it, make it watertight, then cut a ball and socket at the shoulders, hips and neck. Try 0.2 mm clearance and print one joint first. I make this Blender add-on for that: Click Joints. Ball joints are free, one at a time.`
2. NEE, te lang en het lijkt te veel op 1. Definitief:
`Not a video, but the basic recipe: ball and socket at the shoulders and hips, hinges at the elbows and knees, and a small gap so the parts can move. I make this add-on for Blender, Click Joints, that cuts them into a model. Ball joints are free, hinges are in the paid version.`
3. NEE. Een kleine doos om de schouder hapt een stuk uit het model; de doos moet over de hele arm, met Intersect en Difference. Definitief:
`A plane cuts everything in its path, so use a box. In Blender, put a cube over just the arm: Boolean Intersect on one copy gives you the arm, Difference on another gives you the body. Want that arm to move? I make this add-on, Click Joints: the free version can cut a ball joint where you pick.`

**Techniek (docs, README, code):** kogel en pen per stuk in gratis: klopt. Scharnier in Pro buigt een kant op en stopt: klopt. 0,20 mm is de standaardwaarde: klopt. "Cuts only that limb" klopt sinds 0.1.1 voor losse ledematen, maar gratis moet je langs de arm kijken; van voren kan de snede door het hele figuur gaan (`architectuur.md` r76), en hij weigert als iets te dichtbij zit. Daarom is die belofte eruit.
**Eerlijk:** in alle drie staat dat wij de add-on maken; geen print, sterkte of passing beloofd, geen link.
**YouTube-regel:** verboden is "high-volume, repetitive, or deceptive comments" om verkeer te trekken. Drie losse antwoorden op echte vragen vallen daar volgens mij buiten (onze lezing). Zet 1 en 3 op dezelfde dag en 2 een dag later, want 1 en 2 lijken op elkaar. Nooit dezelfde tekst opnieuw.
