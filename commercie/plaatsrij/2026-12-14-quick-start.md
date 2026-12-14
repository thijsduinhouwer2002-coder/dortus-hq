STATUS: GEKEURD. Keuring EN eerst nee (5 moet-punten), verwerkt in versie 2, nakeuring ja (8/8/8); keuring JA ja. Kan-punten 1 en 2 van de nakeuring verwerkt (oogje in de Outliner, Japans stap 1). Niets geplaatst; plaatsen doet de hoofdchat.

# Click Joints Pro: Quick Start in 7 stappen, voor elke winkel (ma 14 dec 2026, versie 2)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Opdracht hoofdchat 14 dec (Thijs wees op https://extensions.blender.org/add-ons/simple-deform-helper/): bovenaan een demo-video, daaronder "Quick Start" met korte genummerde stappen en bij elke stap een klein beeld, zodat een koper in 10 seconden ziet wat hij doet. De echte demo-video van Pro komt later boven de Quick Start; daar zit niets van in deze kaart.

Keuringen: `keuring-2026-12-14-quick-start.md` (Engels) en `keuring-2026-12-14-quick-start-ja.md` (Japans), in deze map.

## Wat er in versie 2 veranderde (moet-punten keuring EN)
1. **Eén regel per stap**, zoals Simple Deform Helper (was ±330 woorden, nu ±130). Importdetails voor VRoid in één regel onder de stappen; de rest staat in de docs.
2. **"delete the Fit test collection" weg**: Delete op een collectie in de Outliner laat de staafjes staan, en Export STL neemt alle zichtbare delen mee. Nu: "hide the Fit test collection" (oogje).
3. **Beeld stap 1** (1-rig-panel.jpg, paneel van vóór 1.2.9) weg: stap 1 krijgt pas een beeld met het demo-frame.
4. **Beeld stap 2** (w3-testkaart.png is de scharnierstrook, de tekst zegt ball) weg: stap 2 krijgt pas een beeld met het demo-frame.
5. **"Beginner guide" op Gumroad, itch en Superhive blijft een link naar de docs** (geen sprong binnen de pagina; de editors kunnen dat niet betrouwbaar). Die docs-sectie wordt zelf de Quick Start.
Ook verwerkt (kan): itch heet `itch-quickstart` (zoals de bestaande namen), op de site linkt "fit test" naar de docs (#fittest) in plaats van naar de gratis strook, in de docs ook regel 9 en 83 naar "7 steps".

## Waar de zinnen vandaan komen (GEZIEN in de code van 1.2.25, commit 4566f2f6f, en op de live pagina's met curl 14 dec)
| Zin | Bron |
|---|---|
| Install from Disk, zip niet uitpakken, N, tab Click Joints | live "After you buy" op Gumroad, itch, BOOTH |
| Fit test: ball, Export STL, Clearance van het gewricht dat draait zonder te wiebelen | `betaald/testkaart.py` (knoppen, UITLEG), staafjes hebben `cj_deel` dus Export STL schrijft ze; collectie "Fit test" |
| Proefstrook vóór de figuur | `eigenschappen.py` speling_mm zonder update-callback: speling geldt bij het snijden (keurder A2) |
| VRoid .vrm naar .glb, glTF 2.0, Bone Dir Temperance; ±30 cm | live gids Gumroad, itch, BOOTH, docs |
| Figure from rig: scharnier met eindstop aan ellebogen en knieën, gewrichten aan schouders, nek en heupen | `betaald/figuur.py`, live "What you get" (heup: kogel of scharnier, daarom alleen "joints") |
| Bend, rood voorbij de stop, overgeslagen met reden | `eigenschappen.py` pose_graden, docs Bend bij Hinges |
| Export STL, één bestand per deel, mm | `exporteer.py`, paneelknop "Export STL" |
| VRoid sample avatar 9 van 9 | live tekst, plakkaart 1.2.25 |

**Niet gezegd (bewust):** niets uit v1.3; niet dat wij printten, niet dat het klikt, geen "snap" of "click together"; geen tijd voor proefprint of Figure from rig; niet dat Figure from rig opnieuw draaien veilig is (niet getest, daarom staat de proefstrook vóór de figuur); Load sample character niet (dat figuurtje heeft geen rig).

**Afwijking van de opdracht:** de proefstrook staat als stap 2, niet als laatste: de speling wordt bij het snijden gebruikt. De regel "Print the Fit test strip first: every printer is different" staat er letterlijk in.

---

## De tekst (Engels, bron voor alle Engelse winkels)

```
Quick Start
No Blender experience needed.

1. Install: Edit > Preferences > Get Extensions > Install from Disk, and pick the zip (keep it zipped). Press N for the Click Joints tab.
2. Test your printer: Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL. Set Clearance to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner).
3. Open: import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.
4. Figure from rig: one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.
5. Look and bend: drag Bend. Past the stop, the parts turn red. A skipped joint tells you why.
6. Export: click Export STL. One file per part, in millimetres.
7. Print and pose: your character, on your desk, in your hand.

VRoid? Rename the .vrm to .glb and use File > Import > glTF 2.0 (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Every click in detail: Click Joints docs.
```

## Beeld per stap (voorstel; alles zelf bekeken met Read op 14 dec)
| Stap | Nu al beschikbaar | Uit de demo-video die nu wordt opgenomen |
|---|---|---|
| 1 Install | geen (nog geen beeld van Install from Disk) | frame met Get Extensions open en "Install from Disk" uitgeklapt |
| 2 Test your printer | geen (het bestaande testkaartbeeld is de scharnierstrook met het paneel van 1.2.8) | frame direct na "Fit test: ball", met het paneel van 1.2.25 |
| 3 Open | geen | frame van de VRoid-voorbeeldavatar net na de import, grijs, "Rig found" in het paneel |
| 4 Figure from rig | `dortus-site/click-joints/media/results/vroid-front.jpg` (VRoid, gekleurde delen, 9 van 9, render) | frame waarin de delen verschijnen, met de lijst |
| 5 Look and bend | `dortus-site/click-joints/pro-rig.jpg` (graden bij elk gewricht en de lijst; testfiguur) | frame met een knie die voorbij de stop rood wordt, op de VRoid |
| 6 Export | `dortus-site/click-joints/media/results/vroid-exploded.jpg` (delen uit elkaar, render) | frame met de melding "10 STL files in ..." |
| 7 Print and pose | `dortus-site/click-joints/media/results/vroid-pose.jpg` (**label "Render" moet blijven**, onderschrift "Render, not a print") | blijft tot er een echte printfoto van een koper is |

Formaat: klein beeld bij elke stap, hooguit ±600 px breed. BOOTH kan geen beelden in de tekst.

---

## 1. Gumroad, Click Joints Pro (https://duinhouwer8.gumroad.com/l/click-joints-pro)
**utm_source: `gumroad-quickstart`**

**Waar:** in de beschrijving direct na de regel "Featured in Digital Production: ..." en vóór "15 free updates since 19 Nov 2026". Dus eerst de droom (vier alinea's en prijsregel) en het citaat, dan de Quick Start, dan updates, tabel en functielijst. Kop op "Heading". Beelden met de beeldknop tussen de stappen (tabel hierboven).

```html
<h3>Quick Start</h3>
<p>No Blender experience needed.</p>
<p><strong>1. Install:</strong> Edit &gt; Preferences &gt; Get Extensions &gt; Install from Disk, and pick the zip (keep it zipped). Press N for the Click Joints tab.</p>
<p><strong>2. Test your printer:</strong> Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL. Set Clearance to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner).</p>
<p><strong>3. Open:</strong> import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.</p>
<p><strong>4. Figure from rig:</strong> one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.</p>
<p><strong>5. Look and bend:</strong> drag Bend. Past the stop, the parts turn red. A skipped joint tells you why.</p>
<p><strong>6. Export:</strong> click Export STL. One file per part, in millimetres.</p>
<p><strong>7. Print and pose:</strong> your character, on your desk, in your hand.</p>
<p>VRoid? Rename the .vrm to .glb and use File &gt; Import &gt; glTF 2.0 (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Every click in detail: <a href="https://dortus.com/click-joints/docs/?utm_source=gumroad-quickstart&amp;utm_medium=winkel&amp;utm_campaign=pro#first-figure">Click Joints docs</a>.</p>
```

**Ook aanpassen:** in de alinea "For anyone with a 3D character ...": "The guide below shows every click." wordt "The Quick Start below shows every click." De link "Beginner guide" bovenaan blijft zoals hij is (naar de docs).
**Weg (dubbel):** het blok "Guide: from VRM to STL" (5 stappen) en de regel "Every setting explained: Click Joints docs." eronder. "After you buy" blijft (zipnaam, gratis update, cookie-vraag, support).

## 2. Superhive, Click Joints Pro (https://superhivemarket.com/products/click-joints-pro), tab About
**utm_source: `superhive-quickstart`**

**Waar:** in de overview direct na "Featured in Digital Production: ... Read the article" en vóór "15 free updates since 19 Nov 2026". Kop op hetzelfde niveau als "Built for real 3D printers". Zelfde tekst als Gumroad, slotregel:

```
VRoid? Rename the .vrm to .glb and use File > Import > glTF 2.0 (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Every click in detail: the Documentation tab, or https://dortus.com/click-joints/docs/?utm_source=superhive-quickstart&utm_medium=winkel&utm_campaign=pro#first-figure
```

**Ook aanpassen:** "The Documentation tab shows every click." wordt "The Quick Start below shows every click." De link "Beginner guide" blijft.
**Weg:** niets (de VRM-gids staat in de tab Documentation en blijft).

## 3. itch.io, Click Joints Pro (https://thijs-dortus.itch.io/click-joints-pro)
**utm_source: `itch-quickstart`**

**Waar:** in de description direct na "Featured in Digital Production: ..." en vóór "15 free updates since 19 Nov 2026". Zelfde HTML als Gumroad, met in de slotregel `utm_source=itch-quickstart`.

**Ook aanpassen:** "The guide below shows every click." wordt "The Quick Start below shows every click." De link "Beginner guide" blijft.
**Weg (dubbel):** het blok "Guide: from VRM to STL" en de regel "Every setting explained: Click Joints docs." eronder. "After you buy" blijft.

## 4. BOOTH, Click Joints Pro (https://dortus.booth.pm/items/9296907), Japans
**utm_source: `booth-quickstart`**

**Waar:** direct na de Engelse alinea "English: your VRoid or VRChat avatar, ..." en vóór "■ 2026年11月19日から、無料アップデート15回". Alleen tekst.

```
■ クイックスタート
Blenderの経験は不要です。

1. インストール：Edit > Preferences > Get Extensions > Install from Disk で、zipを解凍せずに指定します。3DビューポートでNキーを押し、「Click Joints」タブを開きます。
2. プリンターを確かめる：まずFit test stripをプリントしてください。最適なクリアランスはプリンターごとに違います。「Fit test: ball」を押して「Export STL」。ガタつかずに回った関節の数値を「Clearance」に入れ、「Fit test」コレクションは非表示にします（アウトライナーの目のアイコン）。
3. 読み込む：VRoid・VRChat・Mixamoのキャラクターを読み込み、高さ約30 cmにします。
4. Figure from rig：ワンクリック。ひじとひざにはストッパー付きのヒンジ、肩・首・股関節にも関節が入ります。
5. 曲げて確かめる：「Bend」を動かすと、ストッパーを超えたところでパーツが赤くなります。入らなかった関節は、理由が表示されます。
6. 書き出す：「Export STL」で、パーツごとに1ファイル（mm単位）。
7. プリントして、ポーズを付ける：あなたのキャラクターが、机の上に。あなたの手の中に。

VRoidの .vrm は拡張子を .glb に変え、File > Import > glTF 2.0 で読み込みます（Bone Dir は「Temperance」。VRM 1.0で書き出したファイルは、まだ個別に確認していません）。VRoidのサンプルアバターでは9か所すべてに関節が入りました。結果はモデルによって違います。
詳しい手順（日本語）：https://dortus.com/ja/avatar/?utm_source=booth-quickstart&utm_medium=winkel&utm_campaign=pro
```

**Ook aanpassen:** "手順はこのページの下にあります。" wordt "手順はすぐ下のクイックスタートにあります。" De regel "▶ 日本語ガイド" bovenaan blijft.
**Weg (dubbel):** "■ 手順（VRMからSTLまで）" (de VRM-regel staat nu onder de stappen) en "■ インストール" (staat in stap 1).

## 5. dortus.com/click-joints/ (bestand `dortus-site/click-joints/index.html`)
**utm_source: `dortus-quickstart`** (koopknop onder de Quick Start)

**Waar:** in `<section id="pro">`, direct na de `</div>` die de kop afsluit (na de alinea "Pick your rigged figure, press one button, ...") en vóór "Featured in Digital Production". **Weg:** niets.
**Los gezien, niet in deze opdracht:** die lede zegt "shoulders, hips and neck get a ball joint"; een heup kan ook een scharnier krijgen. Voor de eigenaar van de site.

```html
        <div id="quick-start" style="margin: 0.4rem 0 2rem" aria-labelledby="quick-start-title">
          <style>
            .qs-steps { list-style: none; counter-reset: q; padding: 0; margin: 1rem 0 0; display: grid; gap: 0.9rem; }
            .qs-steps > li { counter-increment: q; display: grid; grid-template-columns: 2.2rem 1fr 160px; gap: 0.9rem; align-items: start; }
            .qs-steps > li::before { content: counter(q); width: 2.2rem; height: 2.2rem; border-radius: 50%; background: var(--ink); color: #fff; font-weight: 800; line-height: 2.2rem; text-align: center; }
            .qs-steps p { margin: 0; }
            .qs-steps img { display: block; width: 160px; height: auto; border-radius: 8px; border: 1px solid var(--line); }
            @media (max-width: 640px) { .qs-steps > li { grid-template-columns: 2.2rem 1fr; } .qs-steps img { grid-column: 2; width: 100%; max-width: 320px; } }
          </style>
          <h3 id="quick-start-title" style="margin: 0 0 0.3rem">Quick Start</h3>
          <p style="margin: 0">No Blender experience needed.</p>
          <ol class="qs-steps">
            <li><p><strong>Install:</strong> <em>Edit &gt; Preferences &gt; Get Extensions &gt; Install from Disk</em>, and pick the zip (keep it zipped). Press N for the Click Joints tab.</p><span aria-hidden="true"></span></li>
            <li><p><strong>Test your printer:</strong> Print the Fit test strip first: every printer is different. Click <em>Fit test: ball</em>, then <em>Export STL</em>. Set <em>Clearance</em> to the joint that turns without wobble, and hide the Fit test collection (the eye next to it in the Outliner). <a href="docs/#fittest">How</a>.</p><span aria-hidden="true"></span></li>
            <li><p><strong>Open:</strong> import your VRoid, VRChat or Mixamo character and scale it to about 30 cm.</p><span aria-hidden="true"></span></li>
            <li><p><strong>Figure from rig:</strong> one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.</p><img src="media/results/vroid-front.jpg" alt="Render of the VRoid sample avatar after Figure from rig, cut into coloured parts." width="800" height="1000" loading="lazy" /></li>
            <li><p><strong>Look and bend:</strong> drag <em>Bend</em>. Past the stop, the parts turn red. A skipped joint tells you why.</p><img src="pro-rig.jpg" alt="Click Joints Pro in Blender: a degree number at every joint and the joint list in the panel." width="1600" height="900" loading="lazy" /></li>
            <li><p><strong>Export:</strong> click <em>Export STL</em>. One file per part, in millimetres.</p><img src="media/results/vroid-exploded.jpg" alt="Render of the same avatar with the parts pulled apart at the neck, shoulder and hip joints." width="800" height="1000" loading="lazy" /></li>
            <li><p><strong>Print and pose:</strong> your character, on your desk, in your hand.</p><img src="media/results/vroid-pose.jpg" alt="Render, not a print: the VRoid sample avatar as a figure with its hands on its hips, on a desk." width="800" height="1000" loading="lazy" /></li>
          </ol>
          <p class="small" style="margin: 0.8rem 0 0">VRoid? Rename the .vrm to .glb and use <em>File &gt; Import &gt; glTF 2.0</em> (Bone Dir: Temperance). On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model. Pictures are renders in Blender, not prints. Every click in detail: <a href="docs/#first-figure">Click Joints docs</a>.</p>
          <p style="margin: 0.8rem 0 0"><a class="btn btn-primary" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;wanted=true&amp;utm_source=dortus-quickstart&amp;utm_medium=click-joints&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="quick-start">Get Click Joints Pro, $19 <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
        </div>
```
Stap 1 tot 3 hebben nog geen beeld (lege `<span>` houdt het raster gelijk); vervang door het demo-frame zodra het er is. Na plaatsen: `curl -s https://dortus.com/click-joints/ | grep -c 'id="quick-start"'` geeft 1, `grep -c 'utm_source=dortus-quickstart'` geeft 1.

## 6. dortus.com/click-joints/docs/ (bestand `dortus-site/click-joints/docs/index.html`)
**utm_source: `docs-quickstart`**

Hier mag het langer: dit is de plek waar alle winkels naar linken voor "every click in detail".
**Waar:** in `<section id="first-figure">`: kop "Your first figure in 4 steps" wordt "Your first figure in 7 steps", en het hele `<ol class="guide-steps">` (4 stappen) wordt het blok hieronder. De video erboven blijft. `id="first-figure"` blijft.
**Weg (dubbel):** de oude 4 stappen (alles zit in stap 1, 3, 4 en 6, met de regels voor de gratis versie).
**Ook "4 steps" naar "7 steps":** docs/index.html regel 9 (meta description), 83 (JSON-LD description), 126, 135 en 222; `gids/index.html` regel 49; `prints/index.html` regel 162.

```html
          <ol class="guide-steps">
            <li>
              <h3>Install</h3>
              <p>Keep the zip zipped. In Blender 4.2 or newer (Pro works best in 4.5 or newer; Blender is free at <a href="https://www.blender.org/download/">blender.org</a>): <em>Edit &gt; Preferences &gt; Get Extensions</em> &gt; the arrow at the top right &gt; <em>Install from Disk</em>, and pick the zip. Press <strong>N</strong> and open the <strong>Click Joints</strong> tab. Enabling Pro turns the free Click Joints off for you. Save your <code>.blend</code> file now, so your exports land next to it.</p>
              <p><strong>Free version:</strong> <a href="/click-joints/click-joints-free.zip" download data-umami-event="gratis-zip" data-umami-event-pagina="click-joints-docs" data-umami-event-plek="docs-install" data-umami-event-versie="0.1.11">download the free zip</a> and install it the same way, or get it on <a href="https://extensions.blender.org/add-ons/click-joints/" data-umami-event="gratis-extensions" data-umami-event-pagina="click-joints-docs" data-umami-event-plek="docs-install">Blender Extensions</a>.</p>
            </li>
            <li>
              <h3>Test your printer</h3>
              <p>Print the Fit test strip first: every printer is different. Click <a href="#fittest">Fit test: ball</a> (and <em>Fit test: hinge</em> for knees and elbows), then <em>Export STL</em>, and print the five small joints (0.10 to 0.30 mm). Set <a href="#clearance">Clearance</a> to the one that turns without wobble. Then hide the <em>Fit test</em> collection with the eye in the Outliner, so its parts stay out of your figure export.</p>
              <p><strong>Free version:</strong> <a href="/click-joints/#fit-test">download the fit test strip</a> as an STL.</p>
            </li>
            <li>
              <h3>Open your character</h3>
              <p><strong>VRoid:</strong> rename the <code>.vrm</code> to <code>.glb</code>, then <em>File &gt; Import &gt; glTF 2.0</em> (Bone Dir: <em>Temperance</em>). <strong>VRChat or Mixamo:</strong> <em>File &gt; Import &gt; FBX</em>. No 3D model yet? <a href="/click-joints/vroid/" data-umami-event="naar-vroid-gids" data-umami-event-pagina="click-joints-docs">Start in VRoid Studio</a>.</p>
              <p>Select the armature, press <strong>S</strong> and scale it to about 30 cm tall (select the mesh, press <strong>N</strong> and read <em>Dimensions</em> Z in the <em>Item</em> tab). If the panel shows <a href="#convert">Convert to mm</a>, click it.</p>
            </li>
            <li>
              <h3>Figure from rig</h3>
              <p>Click the body (if <a href="#check">Check mesh</a> says it is not watertight, click <em>Make watertight</em> first), then click <a href="#from-rig">Figure from rig</a>. One click: hinges with an end stop at the elbows and knees, ball joints at the shoulders and neck, a ball joint or a hinge at each hip. On a full figure this takes a few minutes, longer on a very detailed model. A skirt gets a little thickness, so it stays in your parts. No rig? Put the 3D cursor on a joint and click <a href="#presets">Shoulder, Elbow, Hip, Knee, Ankle or Neck</a>.</p>
              <p><strong>Free version:</strong> <strong>Shift + right click</strong> on the joint to put the 3D cursor there, then click <a href="#place">Place joint</a>. Do this for each joint.</p>
            </li>
            <li>
              <h3>Look and bend</h3>
              <p>Every joint shows how far it bends, in degrees. Select a part and drag <a href="#bend-range">Bend</a>: past the stop, the spot where the parts hit turns red. A joint that does not fit is skipped, and the list tells you why.</p>
            </li>
            <li>
              <h3>Export</h3>
              <p>Click <em>Export STL</em>: one file per part, in millimetres, in a folder <code>click_joints</code> next to your .blend. Or pick <a href="#format">3MF</a> for Bambu Studio, PrusaSlicer and Cura.</p>
            </li>
            <li>
              <h3>Print and pose</h3>
              <p>Print the parts, put your figure together and give it a pose. Your character, on your desk, in your hand.</p>
              <p class="small">On the VRoid sample avatar Pro placed 9 of 9 joints. Results differ per model. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=docs-quickstart&amp;utm_medium=conversie&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints-docs" data-umami-event-plek="docs-quickstart">Click Joints Pro, $19</a>.</p>
            </li>
          </ol>
```

## Controle na plaatsen (hoofdchat, per winkel)
- `curl -sL <url> | grep -c "Quick Start"` (BOOTH: `クイックスタート`) minstens 1.
- Gumroad en itch: `grep -c "Guide: from VRM to STL"` geeft 0. BOOTH: `grep -c "手順（VRMからSTLまで）"` geeft 0.
- `grep -c "utm_source=<bron>-quickstart"` minstens 1 per plek.

## Meten
Kliks op de docs-link per winkel (utm_source gumroad-, superhive-, itch-, booth-quickstart) in Umami; verkopen met utm_source dortus-quickstart en docs-quickstart in Gumroad. Over 7 dagen naast de week ervoor leggen.
