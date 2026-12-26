"""Bouwt gumroad.md en itch.md, zodat de gedeelde tekst in beide winkels gelijk blijft. python -X utf8 maak.py"""
def tekst(w):
    u = lambda bron, pad="": f"https://dortus.com/touch/{pad}?utm_source={bron}&amp;utm_medium=winkel&amp;utm_campaign=touch"
    if w == "gumroad":
        gratis = '<p><strong>Free: type 0 as the price.</strong> No Dortus account, no trial, nothing locked.</p>\n'
        pro = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-touch-pro&amp;utm_medium=winkel&amp;utm_campaign=touch"
        fr = "https://duinhouwer8.gumroad.com/l/click-joints-free?utm_source=gumroad-touch-free&amp;utm_medium=winkel&amp;utm_campaign=touch"
        pics = "cover"
    else:
        gratis = '<p><strong>Free, and nothing is locked.</strong></p>\n'
        pro = "https://thijs-dortus.itch.io/click-joints-pro?utm_source=itch-touch-pro&amp;utm_medium=winkel&amp;utm_campaign=touch"
        fr = "https://thijs-dortus.itch.io/click-joints?utm_source=itch-touch-free&amp;utm_medium=winkel&amp;utm_campaign=touch"
        pics = "cover image"
    return f"""<h2>Two characters. Hands that really meet.</h2>
<p>A high five that lands. A handshake that closes. Two friends, hand in hand.</p>
<p>Click Together is a free Blender add-on that poses two rigged characters together. It moves both of them until the hands meet, so you don't have to close the gap one finger bone at a time. Pick two characters, pick a pose, press one button.</p>
{gratis}<h3>Six poses, and how well they work</h3>
<ul>
<li><strong>Work well:</strong> high five, handshake, holding hands and caught punch. A pose takes 10 seconds to about a minute, depending on your computer.</li>
<li><strong>Hit and miss:</strong> the hug. In an earlier test it worked for two of four pairs. It is also slow: about five minutes on our PC.</li>
<li><strong>Often goes wrong:</strong> the arm on the shoulder. On the VRoid characters we tried, the bodies still overlapped.</li>
</ul>
<p>When two bodies still overlap, the panel tells you. Change the Variation number and press the button again.</p>
<h3>How to use it</h3>
<ol>
<li><strong>Install.</strong> Keep the zip zipped. In Blender, open Edit &gt; Preferences &gt; Get Extensions, click the small arrow at the top right, choose Install from Disk and pick the zip.</li>
<li><strong>Import two characters.</strong> They land on the same spot, so move one to the side. Make them roughly the same size.</li>
<li><strong>Select both.</strong> In the 3D view, press N, open the Click Together tab and press Use Selected. In a caught punch, the first one throws the punch; Swap turns that around.</li>
<li><strong>Pick a pose</strong> and press Make Them Touch. Ctrl+Z takes you back.</li>
</ol>
<p><strong>VRoid character?</strong> Blender does not open a .vrm file by itself. Copy the file, change .vrm to .glb, and import it with File &gt; Import &gt; glTF 2.0.</p>
<h3>Will it work on yours?</h3>
<ul>
<li><strong>Yes:</strong> characters with a plain skeleton. We tested VRoid, Mixamo and Unreal-style characters, among others.</li>
<li><strong>Often messy:</strong> long loose hair, wide sleeves, thick clothes and very big heads.</li>
<li><strong>Not yet:</strong> control rigs, such as a generated Rigify rig or a rig with IK, and pairs where one is more than twice as tall as the other.</li>
</ul>
<p>This is an early version, for still poses. It replaces the pose your characters have now, and sets keyframes if they are animated, so save your file first. Faces and hair stay as they are.</p>
<p>Blender 4.2 or newer. Stuck on a message? <a href="{u(w + '-touch-help', 'help/')}">The help page</a> explains the common ones. Want more poses, or support for control rigs? That would be a paid full version, and we only build it if enough people want it. <a href="{u(w + '-touch')}">Tell us with one click</a>.</p>
<h3>About the pictures</h3>
<p>All pictures are 3D renders with our own light and background. In "Before" the characters are as imported, with one moved to the side. Every pose after that comes from the add-on, with no bones fixed by hand. In the {pics} we added the smiles and turned the heads and eyes a little. The "Floating" picture is recreated: we slid one character 7.5 cm to the side. Characters are not included. The two you see are VRoid Project sample characters, listed as CC0 on OpenGameArt.</p>
<h3>Want your character on your desk?</h3>
<p>Click Together poses your characters on screen. To 3D print one with joints that move, there is <a href="{pro}">Click Joints Pro</a>, our paid add-on: it reads a supported rig and places the joints in one click. Results vary by model. Rather try it for free first? <a href="{fr}">Click Joints Free</a> adds one joint at a time.</p>
<p><em>Version 0.1.4. Free and open source, GPL-3.0-or-later. Made by Dortus. Questions: support@dortus.com. Blender, VRoid, Mixamo and Unreal are trademarks of their owners. Dortus is not affiliated with them.</em></p>"""

BEELD = """| 1 | `1-before-and-after.jpg` | 3D render: two anime characters standing with their arms out, then the same two giving each other a high five. |
| 2 | `2-floating-and-touching.jpg` | 3D render, close-up: two hands with a gap between them (recreated), then the same hands holding each other. |
| 3 | `3-handshake-and-caught-punch.jpg` | 3D render: two anime characters shaking hands, and one catching the other's punch. |
| 4 | `4-six-poses.jpg` | 3D render of all six poses. The hug is marked hit and miss, the arm on the shoulder goes wrong. |"""
BESTAND = "`click-together-0.1.4.zip` van https://dortus.com/touch/click-together-0.1.4.zip (33.593 bytes, sha256 begint met `34d29058`, GEZIEN 25 dec)"

gum = f"""# X61 · Gumroad: Click Together gratis, per veld klaar om te plakken · vr 25 dec 2026
**Stand:** concept, niet geplaatst, gekeurd door X65 (`keuring-x65.md`); omslag wacht op de blinde test. Het invulformulier zelf is niet gezien. Vraagt Gumroad hoe iets gemaakt is: niets invullen, vraag letterlijk overnemen, naar Thijs.

| Veld | Invullen |
|---|---|
| Soort | Digital product |
| Name | `Click Together (free Blender add-on): two-character poses where the hands really meet` |
| URL | `click-together` (vrij: 404, GEZIEN) |
| Price | 0, "pay what you want" aan. Zelfde als gratis Click Joints (GEZIEN: vanaf 0). Daar staat 10 euro als voorstel; hier **Suggested amount leeg**: dit is een vroege versie, en een bedrag naast "free" schrikt af |
| Summary | `Free Blender add-on: pick two characters and a pose, press one button, and their hands really meet. High five, handshake, holding hands, caught punch.` |
| Cover 1 | `beelden/gumroad-omslag-1280x720.jpg` |
| Cover 2 tot 5 | `beelden/1-` tot en met `4-`, in die volgorde |
| Thumbnail | `beelden/gumroad-miniatuur-600x600.jpg` |
| Category (tab Share) | 3D > 3D Assets > Blender (daar staan onze andere add-ons, `geplaatst.md`) |
| Tags (tab Share) | `blender`, `blender addon`, `free addon`, `pose`, `character pose`, `rigging`, `vroid`, `mixamo`, `anime`, `high five` |
| Content: bestand | {BESTAND} |

Eerst Share opslaan, pagina herladen, dan pas Product openen (les uit d102).

## Description
Plak als opgemaakte tekst: blok opslaan als .html, openen, alles kopiëren. Daarna elke link aanklikken.
```html
{tekst('gumroad')}
```

## Content, boven de zip
```html
<p><strong>Keep the zip zipped.</strong> In Blender: Edit &gt; Preferences &gt; Get Extensions &gt; the small arrow at the top right &gt; Install from Disk. Then press N in the 3D view and open the Click Together tab.</p>
<p>Start with a high five or a handshake: those work best. Save your file first.</p>
<p>Something went wrong? <a href="https://dortus.com/touch/help/?utm_source=gumroad-touch-help&amp;utm_medium=winkel&amp;utm_campaign=touch">The help page</a> explains the messages.</p>
```

## Beschrijving van de beelden (alt-tekst, als er een vak voor is)
| Nr | Bestand | Tekst |
|---|---|---|
| 0 | omslag | 3D render: two anime characters giving each other a high five. Text: Hands that really meet. Free Blender add-on. |
{BEELD}
"""

itch = f"""# X61 · itch.io: Click Together gratis, per veld klaar om te plakken · vr 25 dec 2026
## EERST NAAR THIJS, vóór publiceren
itch vraagt bij een nieuw project of er generatieve AI is gebruikt. **Dit veld is hier bewust niet ingevuld.** De vraag, letterlijk (uit V34, van de [uitleg van itch](https://itch.io/t/4309690/generative-ai-disclosure-tagging), 2024; het formulier van nu is niet gezien):
> **AI generation disclosure.** Please disclose if this project contains content produced by generative AI tools such as LLMs, ChatGPT, Midjourney, Stable Diffusion, etc., even if you hand-edited it.
> Yes: This project contains the output of Generative AI / No: This project does not contain the output of Generative AI. Bij Yes ook: Graphics, Sounds, Text & Dialog, Code.

**Vraag aan Thijs:** wat vullen we hier in? Feiten: onze gratis Click Joints toont nu "AI Disclosure: AI Assisted, Code, Text" (GEZIEN 25 dec). De regels van itch vragen "Accurately tag your use of generative AI" (GEZIEN). "No" mag dus alleen als het waar is. Dezelfde vraag ligt er al voor Click Bind (`v34-bind-winkels-2412.md`): een antwoord kan voor beide gelden. Zonder antwoord: alleen als Draft bewaren.

**Stand:** concept, niet geplaatst, gekeurd door X65 (`keuring-x65.md`); omslag wacht op de blinde test.

| Veld | Invullen |
|---|---|
| Title | `Click Together: Two-Character Poses for Blender (Free Add-on)` |
| Project URL | `click-together` (vrij: 404, GEZIEN) |
| Short description or tagline | `Two characters, hands that really meet: high five, handshake, holding hands. One button.` |
| Classification | Tools |
| Kind of project | Downloadable |
| Release status | In development (de tekst zegt ook "early version") |
| Pricing | **No payments**, dus 0 en direct downloaden: zo staat gratis Click Joints er ook (GEZIEN). Geen "$0 or donate": dat zet een betaalscherm voor een vroege proefversie |
| Uploads | {BESTAND}. Geen vakjes voor besturingssysteem, net als bij gratis Click Joints |
| Genre | leeg |
| Tags (hooguit 10) | `blender`, `blender-addon`, `addon`, `3d`, `characters`, `anime`, `pose`, `vroid`, `vrm`, `mixamo` |
| AI generation disclosure | **NIET INVULLEN, zie boven** |
| Custom noun | `Blender add-on` |
| License (als het vak er is) | GNU General Public License v3.0 or later |
| Links | leeg, de links staan in de tekst |
| Community | Comments |
| Cover image | `beelden/itch-omslag-630x500.jpg` |
| Screenshots | `beelden/1-` tot en met `4-`, in die volgorde |
| Visibility | eerst Draft, voorbeeld bekijken, dan Public |

**Tags, geteld op itch.io/tools (GEZIEN 25 dec, aantal gereedschappen):** 3d 3.077, blender 1.078, addon 732, characters 368, anime 313, blender-addon 217, vrm 61, mixamo 26, vroid 22, pose 10. Grote tags voor bereik, kleine omdat we daar bovenaan kunnen staan. Afgekeken: Game Rig Tools gebruikt 3d, addon, blender, plugin; VRoid for Bakin 3d, addon, anime, blender, vrm, vroid. Niet gebruikt: `animation` (1.902), want de add-on maakt alleen stilstaande poses, en `add-on` (50), want `addon` is veel groter. itch: "Prefer using a suggested tag"; stelt het formulier een andere schrijfwijze voor, neem die.

## Description
In de editor op de knop voor HTML (`<>`) klikken en dit plakken. Daarna elke link aanklikken.
```html
{tekst('itch')}
```

## Download & install instructions
```html
<p><strong>Keep the zip zipped.</strong> In Blender: Edit &gt; Preferences &gt; Get Extensions &gt; the small arrow at the top right &gt; Install from Disk. Then press N in the 3D view and open the Click Together tab.</p>
<p>Start with a high five or a handshake: those work best. Save your file first.</p>
<p>Something went wrong? <a href="https://dortus.com/touch/help/?utm_source=itch-touch-help&amp;utm_medium=winkel&amp;utm_campaign=touch">The help page</a> explains the messages, or leave a comment here.</p>
```

## Beschrijving van de beelden (alt-tekst, als er een vak voor is)
| Nr | Bestand | Tekst |
|---|---|---|
| 0 | omslag | 3D render: two anime characters giving each other a high five. Text: Hands that really meet. Free Blender add-on. |
{BEELD}
"""
for n, t in (("gumroad.md", gum), ("itch.md", itch)): open(n, "w", encoding="utf8", newline="\n").write(t)
