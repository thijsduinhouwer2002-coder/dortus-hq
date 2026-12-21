# Patch from-blender kop (rol 2 Kooproute, 21 dec)

Afspraak met Codex (spar 21 dec 13:3x). Alleen patch, dortus-site niet gewijzigd, niet gecommit.

Bestand: `click-joints/index.html` in dortus-site, sectie `#from-blender` (r91 tot 103). Patch: `organisatie/codex/team/rollen-2112/from-blender.patch`.

## Oud
```html
<h2 id="from-blender-title">You have the free Click Joints. Pro does the whole figure in one click.</h2>
<p>Coming from the free version: just enable Pro. ...</p>
```

## Nieuw
```html
<h2 id="from-blender-title">Pro adds the joints to your rigged figure in one click.</h2>
<p>Results vary by model: some joints may be skipped, so check every joint before you print.</p>
<p>Coming from the free version: just enable Pro. ...</p>
```
Knoppen, prijs, video, utm en data-umami-attributen ongewijzigd (alleen de kop vervangen en één regel toegevoegd).

## Bron voor "one click" en "skipped"
`curl https://dortus.com/click-joints/docs/` #from-rig (Figure from rig): "Reads the rig and places a joint on each main bone ..." en "Joints it cannot place are listed in the message after Skipped: with the reason." Eén klik op de knop Figure from rig, met rig nodig ("only when the selected mesh has a rig"). Dat dekt "rigged figure" en "some joints may be skipped".

## Controles (GEZIEN)
- Verse curl van https://dortus.com/click-joints/ is byte voor byte gelijk aan dortus-site/click-joints/index.html (cmp). Die file heeft in dortus-site geen ongecommitte wijziging.
- `git -c core.autocrlf=false apply --check from-blender.patch` op de schone kopie: ok.
- `apply -R --check` na toepassen: ok (op schone kopie faalt -R, zoals hoort).
- Met `superhive-banner.patch`: eerst from-blender dan banner, en eerst banner dan from-blender: beide `--check` ok, toepassen ok, en beide weer teruggedraaid geeft exact de bron (cmp).
- Diff na toepassen: alleen r92 vervangen en één nieuwe regel r93.
