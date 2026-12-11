STATUS: GEPLAATST 11 dec door de maker (site 7c5ce7d, curl GEZIEN: title, h1 en links live). GEKEURD (aparte keurder-agent, keuring-2026-12-11-dortus-google.md, geen moet-punten). Kan-punten 1 tot 3 verwerkt bij het plaatsen: /avatar/ stap 1 kreeg de FBX-regel met link naar /click-joints/docs/#from-rig; op /click-joints/ werd geen nieuwe zin toegevoegd maar staat "VRoid" als link naar /avatar/ en "VRChat avatars" in de bestaande alinea "Already have the free Click Joints?"; in de docs staat de nieuwe alinea na de beschrijvende alinea.

# dortus.com vindbaar in Google: /avatar, /click-joints en /click-joints/docs (vr 11 dec 2026, vindbaarheids-agent)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Live zetten doet de maker zelf na keuring (site-repo `thijsduinhouwer2002-coder/dortus`), daarna controle met curl.

## 1. Meting: niet te doen met curl (GEZIEN, vr 11 dec ±11:00 NL)
| Zoekwoord | DuckDuckGo html | Bing |
|---|---|---|
| vroid 3d print | 202, botcontrole | 0 uitslagen voor curl |
| vroid figure | 202 | uitslagen zonder verband met het woord (bots krijgen andere uitslagen) |
| vrchat avatar 3d print | 202 | idem |
| mixamo 3d print | 202 | 0 uitslagen voor curl |
| poseable figure blender | 202 | uitslagen zonder verband |
| ball joint blender addon | 202 | 0 uitslagen voor curl |
Mojeek gaf ook 403. Ik heb geen botcontrole omzeild. **Onze plek in Google is dus onbekend.** De echte bron is Google Search Console en Bing Webmaster Tools: die staan op naam van Thijs (`meters/zoekplek.py` noemt Bing Webmaster Tools al). Stap voor Thijs: open Search Console voor dortus.com, Prestaties, filter op de zes woorden hierboven, en zet vertoningen en gemiddelde positie als één regel onder deze kaart. Laatste meting met DuckDuckGo die wel lukte: 8 dec (`commercie/vindbaar/2026-12-08-site-en-booth.md`).

## 2. Wat er nu op de pagina's staat (GEZIEN, bron in de site-repo op a962124, gelijk aan live)
| Pagina | title | meta description | h1 | woorden die ontbreken |
|---|---|---|---|---|
| /avatar/ | `VRoid avatar to poseable 3D print figure · Click Joints Pro` | `Turn your VRoid or VRChat avatar (.vrm) into a printable, poseable figure: hinges at elbows, knees and hips, ball joints at shoulders. In Blender.` | `Your avatar, as a poseable figure on your desk` | "VRChat" niet in de title; "3D print" niet in de eerste alinea; "VRoid" niet in de h1 |
| /click-joints/ | `Click Joints: poseable 3D print figures in Blender · Dortus` | `Free Blender add-on for poseable, articulated 3D print figures: cut ball and pin joints with clearance in mm and see how far each joint bends.` | `See how far it bends, before you print.` | "ball joint" en "add-on" niet in de title; VRChat 0 keer op de pagina; geen link naar /avatar/ |
| /click-joints/docs/ | `Click Joints documentation: every setting and button explained · Dortus` | `Never opened Blender? Your first 3D printable figure in 4 steps, then ...` (262 tekens, Google knipt na ±160) | `Click Joints documentation: every setting and button` | "poseable" 0 keer; VRChat 0 keer; geen link naar /avatar/; geen schaalstap voor een Mixamo- of VRChat-FBX |

## 3. Wijzigingen (exact)

### /avatar/ (avatar/index.html)
| Veld | Nieuw |
|---|---|
| `<title>` (65) | `VRoid or VRChat avatar to poseable 3D print figure · Click Joints` |
| `<meta name="description">` (153) | `Your VRoid or VRChat avatar as a figure on your desk, in any pose. Click Joints Pro turns your .vrm into a poseable 3D print with hinges and ball joints.` |
| `<h1>` | `Your VRoid avatar, as a poseable figure on your desk` |
| eerste alinea | `a printable, poseable figure:` wordt `a poseable figure to 3D print:` (rest blijft) |

### /click-joints/ (click-joints/index.html)
| Veld | Nieuw |
|---|---|
| `<title>` (69) | `Click Joints: ball joint Blender add-on for poseable 3D print figures` |
| `<meta name="description">` (±150) | `Your character as a poseable figure on your desk. Free Blender add-on for 3D print ball joints; Pro builds the figure from a VRoid, VRChat or Mixamo rig.` |
| `<h1>` | `Your own poseable figure. See how far it bends before you print.` |
| eerste alinea, nieuwe zin aan het eind | `A rigged character from VRoid, VRChat or Mixamo? <a href="/avatar/">Click Joints Pro builds the whole figure from the rig</a>.` |

### /click-joints/docs/ (click-joints/docs/index.html)
| Veld | Nieuw |
|---|---|
| `<title>` (65) | `Click Joints docs: your first poseable 3D print figure in Blender` |
| `<meta name="description">` (157) | `Never opened Blender? Your first poseable 3D print figure in 4 steps, then every Click Joints setting explained, with tips for VRoid, VRChat and Mixamo rigs.` |
| `<h1>` | `Click Joints docs: your first poseable figure, and every setting` |
| sectie Figure from rig (`id="from-rig"`), nieuwe alinea direct na de eerste | `<p>Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. It also reads CATS and Unity humanoid bone names. A VRoid avatar? <a href="/avatar/">From VRoid to a poseable figure</a>.</p>` |

og:title en og:description blijven: die lezen mensen bij het delen, en ze zijn al de droom.

## 4. Waarom, per zoekwoord
| Zoekwoord | Pagina | Wat de wijziging doet | Zeker? |
|---|---|---|---|
| vroid 3d print, vroid figure | /avatar/ | VRoid in title, h1 en description; "3D print" in de eerste alinea | Effect op Google GOK (onze plek is onbekend) |
| vrchat avatar 3d print | /avatar/ | VRChat in title en description (stond alleen in description en tekst) | GOK |
| mixamo 3d print | /click-joints/docs/ | Mixamo plus "3D print" in title, description en een eigen alinea met de schaalstap | GOK |
| poseable figure blender | /click-joints/ en /docs/ | "poseable" en "Blender" in title en description van beide; nu 0 keer "poseable" in de docs | GOK |
| ball joint blender addon | /click-joints/ | "ball joint Blender add-on" letterlijk in de title | GOK |
Interne links: /click-joints/ en /docs/ linken nu niet naar /avatar/ (GEZIEN); /avatar/ linkt wel naar beide. Twee links erbij geven Google en lezers de weg naar de avatarpagina.

Eerlijk: elke zin staat al in gekeurde teksten (VRoid, VRChat en Mixamo met de schaalstap, keuring 10 dec `keuring-2026-12-10-vindbaar-winkels.md`; "builds the whole figure from the rig" is Figure from rig). Geen v1.3, geen cijfers, geen "geprint door ons", geen AI in titels. CATS- en Unity-humanoid-namen leest Figure from rig sinds #1152.

## 5. Live zetten (maker, na keuring)
1. Wijzigingen in de site-repo, één commit op main, push.
2. Curl op https://dortus.com/avatar/, /click-joints/ en /click-joints/docs/: nieuwe title, description en h1 moeten erin staan, en beide links naar /avatar/.
3. Regel in `commercie/geplaatst.md`. Over 7 dagen: Search Console (Thijs) op de zes woorden.
