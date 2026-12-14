STATUS: GEKEURD. Keuring nee (8/8/8, 1 moet-punt: twee voorbehouden in de Gumroad-FAQ), verwerkt; nakeuring ja (8/8/8). Keuring: keuring-2026-12-14-winkeltekst-pro-kort.md. Niets geplaatst; plaatsen doet de hoofdchat.

# Click Joints Pro: kortere winkeltekst op Gumroad en Superhive volgens het afkijkplan (ma 14 dec 2026)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Opdracht: Thijs zei 14 dec ja op het ombouwen van de Pro-winkelteksten op Gumroad en Superhive volgens `commercie/onderzoek/2026-12-14-afkijken-sites.md` (patronen (b), kopieerplan (d)). Patroon gekopieerd, geen inhoud of merk van een ander. Plaatsen doet de hoofdchat.

Bestanden in `2026-12-14-winkeltekst-pro-kort/`: `gumroad.html` en `superhive.html` zijn dezelfde teksten als hieronder, om in Chrome te openen en te kopiëren (beelden laden van dortus.com).

## Wat er verandert, in één oogopslag
| | Gumroad nu (curl 14 dec ±15:30 NL, GEZIEN) | Gumroad nieuw | Superhive nu (curl 14 dec ±15:30 NL, GEZIEN) | Superhive nieuw |
|---|---|---|---|---|
| Woorden in de beschrijving | 2078 (description_html) | 765 | 1285 (tab About) | 746 |
| Waarvan Quick Start (gekeurd blok, vast) | 0 (staat er nog niet) | 197 | 0 (staat er nog niet) | ±200 |
| Koppen | 12 | 5 | 8 | 8 |
| Beelden in de tekst | 0 | 2 (Quick Start stap 1 en 3) | 0 | 5 (stap 1, stap 3 en 3 bestaande galerijbeelden, elk onder een kop) |
| Video in de tekst | demo Yte--ysR1ZI | demo Yte--ysR1ZI (blijft staan) | droomvideo aSZYpGMjmio (**privé sinds 13 dec 22:36, oembed 403**) en demo Yte--ysR1ZI | alleen demo Yte--ysR1ZI |

Woorden geteld als zichtbare woorden van de HTML (tags eruit). ±600 voor Gumroad haal ik niet helemaal: het gekeurde Quick Start-blok is 197 woorden en blijft letterlijk; de rest is 568 woorden (Hard Ops 673, MACHIN3tools 234, afkijkstuk (a)). Superhive ±700 uit het kopieerplan: 747.

Volgorde (patronen 1, 2, 4, 5, 10 uit het afkijkstuk): droom (kop en één zin wat het is), demo, prijs en Digital Production, Quick Start, wat je krijgt, Free/Pro/Studio, FAQ kort, link naar de docs. Op Superhive staat onder elke H3 een beeld (patroon 4: FLIP, ARP, BoxCutter, Cleave).

## Eerlijk (regel 5), nagelopen
- Geen bewering dat wij printten of dat het klikt. "Print and pose" is een stap voor de koper, uit het gekeurde blok.
- Geen v1.3-functies. Alles komt uit de huidige live tekst (1.2.27) of het gekeurde Quick Start-blok.
- Cijfers: 9 van 9 (VRoid-voorbeeldavatar), 7 (onze Mixamo-testfiguur, alleen op Superhive), "alleen de twee ellebogen" (model van een koper), 15 updates sinds 19 nov, 1.2.27 op 13 dec, 0.10 tot 0.30 mm, 25 cm, ±50 klikken: allemaal letterlijk uit de live tekst van 14 dec (GEZIEN met curl, zie boven). Prijzen ongewijzigd: $19 Personal, $49 Studio, upgrade $30.
- Geen AI in titels. "Meshy or Tripo" staat er alleen als soort model van de klant (mag volgens CLAUDE.md).
- Beelden: alleen bestaande. Stap 1 en 3: `2026-12-14-demo-pro/stap1-install.png` en `stap3-avatar.png` (gekeurd in de demo-kaart; dezelfde bestanden staan live op `https://dortus.com/click-joints/media/quickstart/`, md5 gelijk, curl 200). Superhive: galerijbeelden 2, 4 en 5 die nu al op de pagina staan (renders en één Blender-schermbeeld, met hun eigen label "Rendered in Blender" / "Not a photo of a print").
- Galerijbeeld 3 ("Your avatar, in a real pose") gebruik ik bewust **niet** in de tekst: de geposeerde figuur rechts heeft geen rok (gemaakt vóór 1.2.25), terwijl de tekst zegt dat rokken blijven. Zie "Voor de hoofdchat" hieronder.

## Vindbare woorden (commercie/vindbaar/, organisatie/lat/vindbaar-zoektermen.md)
Titels blijven zoals ze zijn (Gumroad: "Click Joints Pro: Turn Your VRoid, VRChat or Mixamo Character into a Poseable 3D Print Action Figure (Blender Add-on)"; Superhive: "... Articulated, Poseable 3D Print Action Figure (Ball Joints, Hinges)"). In de tekst staan op beide: VRoid, VRChat, Mixamo, poseable figure, 3D print, ball joints, hinges, Blender, rig. "Ball joints" staat nu ook in de tweede alinea van Gumroad (was er niet in de eerste 100 woorden).

## Wat eruit gaat en waarheen
| Blok nu | Gumroad | Superhive | Waarheen |
|---|---|---|---|
| "Guide: from VRM to STL" (5 stappen) | weg | (stond er niet) | Quick Start op de pagina; alles in detail in de docs `#first-figure` |
| Changelog (3 lange versies) | weg | (stond er niet) | één regel "15 free updates since 19 Nov 2026 (latest 1.2.27, 13 Dec)"; volledige lijst in de plakkaarten per versie (`producten/blender-gewrichten/winkel/plak-1.2.*.md`); `producten/blender-gewrichten/CHANGELOG.md` is van de gratis versie; Superhive heeft de tab Version History |
| Lijst "15 free updates ... The last three" | weg | weg | idem |
| "Built for real 3D printers" (6 punten) | weg | weg | docs `#clearance`, `#fittest`, `#hinge-stop`, `#step3`, `#format`, `#figurine`; het belangrijkste (clearance, proefstrip, eindstop) staat in Quick Start stap 2 en "What you get" |
| "What you get" (6 lange punten) | 3 korte punten | 3 koppen met beeld | details in docs `#from-rig`, `#presets`, `#labels`, `#messages` |
| "Why not a ball joint by hand?" | weg | weg | dortus.com/click-joints/ `#compare` |
| "Good to know" | weg | (stond er niet) | kern in FAQ "Does it work with my character?"; rest docs `#messages` |
| Licentie (5 alinea's) | 3 regels in Free/Pro/Studio plus 1 regel GPL | 1 alinea onder Licence | de licentieregels staan ook in de vergelijkingstabel op dortus.com/click-joints/ `#pro`; Superhive heeft daarnaast de licentiekeuze in de koopkolom |
| "After you buy" (install, cookie-fout, support) | install = Quick Start stap 1; support blijft in één regel; cookie-fout weg | (stond in de FAQ-tab, blijft daar) | cookie-fout: Gumroad-kopers krijgen hulp via mail; **voorstel** (niet in deze kaart): zet de cookie-regel in docs `#messages` |
| FAQ (6 vragen) | 4 korte vragen | 2 korte vragen | Superhive: 2 vragen erbij in de FAQ-tab (blok hieronder) |
| "Do I lose anything when I upgrade?" | weg uit de tekst | (stond al in de FAQ-tab) | Gumroad: komt terug zodra Gumroad een FAQ-veld heeft; nu alleen in de docs en de Superhive-FAQ |
| "We make the kit for you ($29)" | weg | (stond er niet) | blijft op dortus.com; de gratis printkit-link (utm) blijft |

Blijven staan: droomzinnen, demo-embed Yte--ysR1ZI met "Real screen recording in Blender. Processing time cut.", prijsregel met 14-day money back (Gumroad) of 12 months of updates en 14 dagen geld terug via bericht (Superhive), het Digital Production-citaat met link, de "Pro demo"-mailregel, alle utm's: `gumroad-pro-docs`, `gumroad-pro-free`, `gumroad-quickstart`, `gumroad-pro` (free-kit), `gumroad-docs`, `superhive-docs`, `superhive-pro-free`, `superhive-quickstart`.

---

## 1. Gumroad, Click Joints Pro (https://duinhouwer8.gumroad.com/l/click-joints-pro)

### Tekst (HTML; ook in `2026-12-14-winkeltekst-pro-kort/gumroad.html`)
```html
<h2>Your character. On your desk. In your hand.</h2>
<p><a href="https://dortus.com/click-joints/docs/?utm_source=gumroad-pro-docs&amp;utm_medium=winkel#first-figure">Beginner guide</a> · <a href="https://duinhouwer8.gumroad.com/l/click-joints-free?utm_source=gumroad-pro-free&amp;utm_medium=winkel">Try it free</a> · FAQ below</p>
<p>The avatar you made in VRoid. The one you wear in VRChat every night. The Mixamo hero you have been animating for months, or the model you made in a tool like Meshy or Tripo. Right now they only live on a screen.</p>
<p>Click Joints Pro turns them into a poseable figure you can 3D print, with ball joints and hinges. Bend the knees. Raise an arm. Turn the head. Finally something you can hold, for yourself or as a gift.</p>
<p>For anyone with a 3D character with two arms and two legs, and a 3D printer. No Blender experience needed: the Quick Start below shows every click.</p>
<!-- BESTAANDE YOUTUBE-EMBED Yte--ysR1ZI BLIJFT HIER STAAN (niet opnieuw invoegen) -->
<p>Real screen recording in Blender. Processing time cut.</p>
<p><strong>Pro: $19, one payment. Studio: $49, when you want to sell what you make.</strong> Gumroad's 14-day money back guarantee applies.</p>
<p>Featured in <a href="https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/">Digital Production</a>: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints."</p>
<!-- VANAF HIER NIEUW (alles hieronder vervangt alles onder de Digital Production-regel) -->
<h3>Quick Start</h3>
<p>No Blender experience needed.</p>
<p><strong>1. Install:</strong> Edit &gt; Preferences &gt; Get Extensions &gt; Install from Disk, and pick the zip (keep it zipped). Press N for the Click Joints tab.</p>
<p><img src="https://dortus.com/click-joints/media/quickstart/stap1-install.png" alt="Install from Disk in Blender's Get Extensions menu"></p>
<p><strong>2. Test your printer:</strong> Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL. Set Clearance to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner).</p>
<p><strong>3. Open:</strong> import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.</p>
<p><img src="https://dortus.com/click-joints/media/quickstart/stap3-avatar.png" alt="VRoid sample avatar in Blender, Rig found, Figure from rig button"></p>
<p><strong>4. Figure from rig:</strong> one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.</p>
<p><strong>5. Look and bend:</strong> drag Bend. Past the stop, the parts turn red. A skipped joint tells you why.</p>
<p><strong>6. Export:</strong> click Export STL. One file per part, in millimetres.</p>
<p><strong>7. Print and pose:</strong> your character, on your desk, in your hand.</p>
<p>VRoid? Rename the .vrm to .glb and use File &gt; Import &gt; glTF 2.0 (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Every click in detail: <a href="https://dortus.com/click-joints/docs/?utm_source=gumroad-quickstart&amp;utm_medium=winkel&amp;utm_campaign=pro#first-figure">Click Joints docs</a>.</p>
<h3>What you get</h3>
<ul>
<li><strong>Figure from rig:</strong> one button. Hinges at the elbows and knees that stop where your rig stops (or at 90, 115 or 135 degrees), so a knee does not bend backwards. Ball joints at the shoulders and neck.</li>
<li><strong>Every range in one view,</strong> and a reason for any joint it skipped.</li>
<li><strong>Fit test strip</strong> (0.10 to 0.30 mm), body-part buttons for models without a rig, and Make figurine with a magnet base.</li>
</ul>
<p>15 free updates since 19 Nov 2026 (latest 1.2.27, 13 Dec). Every Pro 1.x update is yours.</p>
<h3>Free, Pro or Studio?</h3>
<p><strong>Free ($0):</strong> ball and pin joints one at a time, about 50 clicks for a full figure.<br><strong>Pro Personal ($19):</strong> everything in What you get, for your own figures. Please do not sell what you make with it.<br><strong>Studio ($49):</strong> the same download plus a commercial licence: sell the figures, prints and STLs you make, also on commission. Up to 5 people. Have Pro? Email thijs@dortus.com your order number to upgrade for $30.</p>
<p>The code is GPL-3.0-or-later. You still need the right to print and sell the character itself.</p>
<h3>Questions before you buy</h3>
<p><strong>Does it work with my character?</strong><br>Two arms and two legs, best from about 25 cm (10 in), with a rig: VRoid, Mixamo, VRChat (CATS or Unity humanoid names, tested on our own figure, not yet on an avatar bought from BOOTH), Rigify, Auto-Rig Pro, Daz and more. Results differ: on the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows. Blender 4.2 or newer, best in 4.5 and newer; in 4.2 some joints may need to be placed by hand.</p>
<p><strong>Can I see it on my own character first?</strong><br>Yes. Try the free version, or email your rigged model to <a href="mailto:thijs@dortus.com">thijs@dortus.com</a> with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.</p>
<p><strong>What if it does not work for me?</strong><br>Gumroad's 14-day money back guarantee applies. Email us too: often it is the size or the import, and we help.</p>
<p><strong>Never opened Blender?</strong><br>See the result first: <a href="https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=gumroad-pro&amp;utm_medium=free-kit&amp;utm_campaign=free-kit-link">free print kit of a VRoid sample figure</a> (CC0, 10 parts, 9 joints).</p>
<p>Help: <a href="https://github.com/thijsduinhouwer2002-coder/click-joints/issues">report a problem on GitHub</a> or <a href="mailto:thijs@dortus.com">thijs@dortus.com</a>. Every setting explained: <a href="https://dortus.com/click-joints/docs/?utm_source=gumroad-docs&amp;utm_medium=winkel#first-figure">Click Joints docs</a>.</p>
```

### Plaatsen (hoofdchat, Chrome)
1. Gumroad > Products > Click Joints Pro > Edit, tab **Product** (niet de tab Content, niet Emails of Workflows: dan krijgen kopers geen mail).
2. **Boven de demo:** in de tweede alinea na "a poseable figure you can 3D print" typen: `, with ball joints and hinges`. In de derde alinea "No Blender experience needed: load your character, click Figure from rig, export the parts. The guide below shows every click." vervangen door "No Blender experience needed: the Quick Start below shows every click." De YouTube-embed Yte--ysR1ZI en alles tot en met de Digital Production-regel blijft verder zoals het is.
3. Klik achter "...five small test joints."" (einde Digital Production-regel), Ctrl+Shift+End, Delete: alles eronder gaat weg.
4. Open `gumroad.html` in Chrome (file://), selecteer van de kop "Quick Start" tot het einde, kopieer, en plak achter de Digital Production-regel. Kop "Quick Start", "What you get", enz. op Heading (H3), zoals nu "Free, Pro or Studio?".
5. Beelden: geplakte beelden van dortus.com worden niet altijd geüpload. Staan ze er na het plakken niet als Gumroad-beeld, verwijder ze en zet met de beeldknop `2026-12-14-demo-pro/stap1-install.png` onder stap 1 en `stap3-avatar.png` onder stap 3.
6. Save changes. Gumroad mailt kopers niet bij het bewaren van de beschrijving; komt er toch een vraag om klanten te mailen: nee.
7. Controle met curl (de beschrijving zit in `data-page`, `props.product.description_html`):
   - `Guide: from VRM to STL` 0, `Built for real` 0, `Changelog` 0, `Good to know` 0
   - `Quick Start` 1 of meer, `Yte--ysR1ZI` 1 of meer, `Pro demo` 1, `digitalproduction.com` 1
   - utm: `gumroad-pro-docs` 1, `gumroad-pro-free` 1, `gumroad-quickstart` 1, `free-kit-link` 1, `utm_source=gumroad-docs` 1
   - woorden in description_html ±765

## 2. Superhive, Click Joints Pro (https://superhivemarket.com/products/click-joints-pro), tab About (Overview)

### Tekst (HTML voor de codeweergave van Summernote; ook in `2026-12-14-winkeltekst-pro-kort/superhive.html`)
```html
<h2>Your character. On your desk. In your hand.</h2>
<p>Click Joints Pro turns your VRoid, VRChat or Mixamo character into a poseable figure you can 3D print, with ball joints and hinges, in one click in Blender. No Blender experience needed.</p>
<p><a href="https://dortus.com/click-joints/docs/?utm_source=superhive-docs&amp;utm_medium=winkel#first-figure">Beginner guide</a> · <a href="https://superhivemarket.com/products/click-joints-pro/faq">FAQ</a> · <a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=superhive-pro-free">Try it free</a> · <a href="https://superhivemarket.com/products/click-joints-pro/versions">Version history</a></p>
<p><iframe frameborder="0" src="//www.youtube.com/embed/Yte--ysR1ZI" width="640" height="360" class="note-video-clip" loading="lazy"></iframe></p>
<p>Real screen recording in Blender. Processing time cut.</p>
<p>The avatar you made in VRoid. The one you wear in VRChat every night. The Mixamo hero you have been animating for months, or the model you made in a tool like Meshy or Tripo. Right now they only live on a screen. Bend the knees. Raise an arm. Turn the head. Finally something you can hold, for yourself or as a gift.</p>
<p><strong>Personal: $19, one payment. Studio: $49, when you want to sell what you make.</strong> 12 months of updates included.</p>
<p>Featured in Digital Production: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." <a href="https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/">Read the article</a></p>
<h3>Quick Start</h3>
<p>No Blender experience needed.</p>
<p><strong>1. Install:</strong> Edit &gt; Preferences &gt; Get Extensions &gt; Install from Disk, and pick the zip (keep it zipped). Press N for the Click Joints tab.</p>
<p><img src="https://dortus.com/click-joints/media/quickstart/stap1-install.png" alt="Install from Disk in Blender's Get Extensions menu"></p>
<p><strong>2. Test your printer:</strong> Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL. Set Clearance to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner).</p>
<p><strong>3. Open:</strong> import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.</p>
<p><img src="https://dortus.com/click-joints/media/quickstart/stap3-avatar.png" alt="VRoid sample avatar in Blender, Rig found, Figure from rig button"></p>
<p><strong>4. Figure from rig:</strong> one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.</p>
<p><strong>5. Look and bend:</strong> drag Bend. Past the stop, the parts turn red. A skipped joint tells you why.</p>
<p><strong>6. Export:</strong> click Export STL. One file per part, in millimetres.</p>
<p><strong>7. Print and pose:</strong> your character, on your desk, in your hand.</p>
<p>VRoid? Rename the .vrm to .glb and use File &gt; Import &gt; glTF 2.0 (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Every click in detail: the Documentation tab, or https://dortus.com/click-joints/docs/?utm_source=superhive-quickstart&amp;utm_medium=winkel&amp;utm_campaign=pro#first-figure</p>
<h3>One click, the whole figure</h3>
<p><img src="https://assets.superhivemarket.com/store/productimage/1447036/image/xlarge_og-9b05aba3bb3691711b473505747da183.jpeg" alt="One figure, 10 printable parts (render)"></p>
<p>Figure from rig reads your armature. Hinges at the elbows and knees that stop where your rig stops (or at 90, 115 or 135 degrees), so a knee does not bend backwards. Ball joints at the shoulders and neck.</p>
<h3>See how far every joint bends, before you print</h3>
<p><img src="https://assets.superhivemarket.com/store/productimage/1471475/image/xlarge_og-b586df922dec8de35d944e9388c47a2c.png" alt="Every joint and how far it bends, in one view (Blender screenshot)"></p>
<p>A degree arc at each joint and a list with every range. The Fit test strip (0.10 to 0.30 mm) finds the clearance for your printer. Watertight parts, one STL or 3MF each, skirts kept.</p>
<h3>Honest when it cannot</h3>
<p><img src="https://assets.superhivemarket.com/store/productimage/1493039/image/xlarge_og-607f8b182c1a8f0f74992e39a806abe1.jpeg" alt="VRoid sample avatar: 9 of 9 joints placed by Pro (renders)"></p>
<p>Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why. No rig? Use the six body-part buttons.</p>
<h3>Free, Personal or Studio?</h3>
<table class="table table-bordered">
<tbody>
<tr><td></td><td><strong>Free</strong></td><td><strong>Personal $19</strong></td><td><strong>Studio $49</strong></td></tr>
<tr><td>Ball and pin joints one at a time, bend range in degrees, Make watertight, STL and 3MF</td><td>yes</td><td>yes</td><td>yes</td></tr>
<tr><td>Figure from rig, hinges with end stops, Fit test strip, body-part buttons, Make figurine, thin clothing kept</td><td></td><td>yes</td><td>yes</td></tr>
<tr><td>Sell the figures, prints and STLs you make, also on commission</td><td></td><td></td><td>yes</td></tr>
<tr><td>People</td><td>any (GPL)</td><td>1</td><td>up to 5</td></tr>
</tbody>
</table>
<p>Free is on Blender Extensions: about 50 clicks for a full figure. Pro: one button.</p>
<h3>Questions before you buy</h3>
<p><strong>Can I see it on my own character first?</strong> Yes. Try the free version, or email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.</p>
<p><strong>What if it does not work for me?</strong> Message us here on Superhive and we help you get it working. Still not happy? Within 14 days of buying, message us and you get your money back. More questions: the FAQ tab.</p>
<h3>Licence</h3>
<p>The code is GPL-3.0-or-later. Personal: one person, your own figures; please do not sell what you make with it. Studio: up to 5 people, sell what you make, also on commission. You still need the right to print and sell the character itself. Have Personal and want to sell? Email thijs@dortus.com with your order number to upgrade for the difference ($30).</p>
```

Beelden in deze tekst, allemaal bestaand:
| Onder | Beeld | Bron |
|---|---|---|
| Quick Start stap 1 | Install from Disk | `commercie/plaatsrij/2026-12-14-demo-pro/stap1-install.png` = https://dortus.com/click-joints/media/quickstart/stap1-install.png |
| Quick Start stap 3 | VRoid-avatar, "Rig found", Figure from rig | `commercie/plaatsrij/2026-12-14-demo-pro/stap3-avatar.png` = https://dortus.com/click-joints/media/quickstart/stap3-avatar.png |
| One click, the whole figure | "One figure. 10 printable parts." (render) | huidige galerij, beeld 2 (productimage 1447036) |
| See how far every joint bends | "Every joint and how far it bends, in one view." (Blender-schermbeeld) | huidige galerij, beeld 4 (productimage 1471475) |
| Honest when it cannot | "VRoid sample avatar: 9 of 9 joints placed by Pro" (renders) | huidige galerij, beeld 5 (productimage 1493039) |

### Plaatsen (hoofdchat, Chrome)
1. Superhive > Creator dashboard > Click Joints Pro > Edit > Overview.
2. In Summernote de knop **Code View** (`</>`), alles selecteren, vervangen door de HTML hierboven, Code View weer uit. De oude embed aSZYpGMjmio bovenaan gaat daarmee weg (privé, toont nu "Video unavailable").
3. Beelden: staan de vijf beelden er na Code View niet, zet ze met de beeldknop (uploaden: download het galerijbeeld eerst via de link in de tabel, of gebruik het bestand uit `2026-12-14-demo-pro/`). Uploaden is veiliger dan een link naar de galerij: haalt iemand later een galerijbeeld weg, dan breekt de link.
4. **Videoveld** (bovenaan de galerij, nu aSZYpGMjmio, privé): vervangen door `https://www.youtube.com/watch?v=Yte--ysR1ZI`, zodat de galerij weer met een werkende video opent (patroon 1).
5. **FAQ-tab**: twee vragen toevoegen (de About verwijst ernaar):
```
Does it work with my character?
Characters with two arms and two legs, best from about 25 cm (10 in) tall: slim anime arms need that size for a hinge. Figure from rig needs a rig (an armature). It reads VRoid, Mixamo, Rigify, Auto-Rig Pro, Unreal, Character Creator, Biped and Daz bone names, and CATS and Unity humanoid names for VRChat (tested on our own test figure, not yet on an avatar bought from BOOTH). No rig? Use the six body-part buttons with the 3D cursor. Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7, and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why. Blender 4.2 or newer, best in 4.5 and newer.

Can I see it on my own character first?
Yes, two ways. Install the free Click Joints from Blender Extensions, scale your figure to about 30 cm and place one ball joint at a shoulder: green means a good fit. Or email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.
```
   (Beide letterlijk uit de live Gumroad-FAQ van 14 dec, alleen "from Blender Extensions" erbij.)
6. Opslaan. Controle met curl op de productpagina:
   - `aSZYpGMjmio` 0 (ook niet in het videoveld), `Yte--ysR1ZI` 1 of meer
   - `Quick Start` 1, `superhive-quickstart` 1, `superhive-docs` 1, `superhive-pro-free` 1, `digitalproduction.com` 1, `Pro demo` 1 (de mail zelf toont Superhive als "[email protected]", dat is hun beveiliging)
   - `Built for real` 0, `Why not a ball joint` 0
   - `<img` in de About 5
   - `/faq`: `Pro demo` 1, `Does it work with my character` 1

## Voor de hoofdchat (buiten deze kaart, niet door mij gedaan)
- **Superhive galerijbeeld 3** ("Your avatar, in a real pose"): de geposeerde figuur heeft geen rok (vóór 1.2.25). Sinds 1.2.25 blijft de rok. Weghalen of vervangen door een nieuwe render van 1.2.27 is aan de hoofdchat (galerij valt niet onder deze tekstkaart).
- **Gumroad video-cover** (cover 2, mp4): volgens geplaatst.md 11 dec 18:23 was de droomvideo liggend cover 3; de droomvideo's met de nep-rok gingen 13 dec 22:36 op privé. Of de mp4-cover die nu op plek 2 staat de nep-rok-versie is, heb ik niet bekeken. Even nakijken.
- **Docs**: de cookie-fout ("acquire(): cookie doesn't exist!") staat nergens in de docs; voorstel: één regel in `#messages`.

## Meten
Vóór en na plaatsen, per winkel: verkopen per utm in Gumroad (`gumroad-quickstart`, `gumroad-pro-docs`, `gumroad-pro-free`), kliks naar de docs in Umami (`gumroad-docs`, `superhive-docs`, `superhive-quickstart`). Over 7 dagen naast de 7 dagen ervoor leggen. GOK of korter meer verkoopt; de bron is het afkijkstuk (patroon 5).

## Keuring
Zie `keuring-2026-12-14-winkeltekst-pro-kort.md`: eerst nee (moet: VRChat- en Blender 4.2-voorbehoud terug in de Gumroad-FAQ), verwerkt; nakeuring ja 8/8/8. Open kan-punten voor de hoofdchat: FAQ-tab en videoveld Superhive in dezelfde ronde, een beeld onder "What you get" op Gumroad, galerijbeeld 5 nakijken op de rok.
- 14 dec 16:14 hoofdchat: Gumroad GEPLAATST (Superhive al eerder). Kaart klaar.
