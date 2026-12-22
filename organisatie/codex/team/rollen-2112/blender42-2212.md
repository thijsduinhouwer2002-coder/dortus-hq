# Click Joints Pro in Blender 4.2: eerlijke teksten (V5, 22 dec 2026)

Status: KLAAR VOOR PLAATSING, **variant A (4.5)**. Codex mat 9 van 9 in 4.5.18 LTS (22 dec, commit 9badd9a036), dus de voorwaarde voor A is vervuld. Keuring (`blender42-2212-keuring.md`): site, winkels en BOOTH ja, gegeven op variant B voordat die meting er was; A heeft dezelfde zinnen met 4.5 in plaats van 5.2. Niets geplaatst, gepusht of gecommit.

## Het feit
| Blender | Gewrichten op de VRoid-voorbeeldavatar (AvatarSample_D met haar, rond 30 cm) | Bron |
|---|---|---|
| 4.2.0 | 2 van 9 (linkerelleboog, linkerknie), Pro 1.2.30 | `click-joints-3mf-2212.md` (Codex, 22 dec) |
| 4.2.23 | wisselt: 2 met haar (Pro 1.2.23, 11 dec); eerder 6 zonder haar en 8 met haar (5 dec). Een MakeHuman-figuur kreeg er 9 | `producten/blender-gewrichten/architectuur.md` r192 en r186, `winkel/plak-42-eerlijk.md`, `e2e/toetsen_reis_vroid.py` (opmerking boven `streng`) |
| 4.5.18 LTS | 9 van 9, niets overgeslagen, Pro 1.2.30 | `click-joints-3mf-2212.md` (Codex, 22 dec, commit 9badd9a036), een run |
| 5.2 | 9 van 9 in 5.2.5 (11 dec). In 5.2.3 eist de toets 9 op drie maten; de job 5.2.3 van run 49632296952 (Pro 1.2.30) is groen | `architectuur.md` r192, `berichten/hoofdchat.md` r35; de keurder zag de groene stap. Geen nieuwe run van Codex nodig |
| 5.3.0 | 9 van 9, Pro 1.2.25 en 1.2.30 | `vroid-17cm-2212.md`, docs #results, Codex |

Oorzaak volgens de code: onder 4.5 heeft Blender alleen de Exact-solver, vanaf 4.5 gebruikt Click Joints Manifold (`gewricht.py`). Bij 4.2 meldt Pro zelf "or use a newer Blender such as 5.2, which cuts more reliably" (`betaald/redenen.py` r16). De CI slaat de VRoid-reistoets in 4.2 over en telt gemiste gewrichten daar niet als fout; daarom bleef hij groen.

"A newer Blender installs next to your old one": Blender-handleiding, "It's perfectly possible to have multiple versions installed side by side" (https://docs.blender.org/manual/en/latest/getting_started/installing/windows.html, GEZIEN met curl 22 dec).

## Twee varianten
- **A, "4.5 or newer": deze.** 9 van 9 gemeten in 4.5.18 LTS, 5.2.5 en 5.3.0. Ook het advies van Codex.
- **B, "5.2 or newer":** reserve. De keurder raadde B aan omdat 4.5 niet in onze CI zit en maar een keer is gemeten. Terecht als kanttekening: zet 4.5 LTS bij de CI-versies.

Het enige verschil is het versienummer, hieronder {V} (A: 4.5, B: 5.2). `blender42_maak.py` is de bron; `blender42-A.patch` en `blender42-B.patch` zijn de site-wijzigingen. In de worktree `scratchpad/v5-bl42` staat A (32 pagina's; /ja/click-joints/docs/ noemt 4.5 al).

Keuze in de woorden: "can skip many joints". Niet "does not work" (4.2 wisselt en andere figuren lukken daar wel) en niet "some joints" (dat is te zacht voor 7 van de 9). Het getal 2 van 9 staat op een plek: docs, Test results.

## Site: 33 pagina's, 58 zinnen (oud live GEZIEN op origin/main dd96a3b)

1. **/**
   - Oud: `<p>Blender 4.2 or newer. Pro works best in Blender 4.5 or newer, on figures with separate arms and legs. In Blender 4.2, some joints may need manual placement.</p>`
   - Nieuw: `<p>Blender 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. A newer Blender is free and installs next to your old one. Pro works best on figures with separate arms and legs.</p>`
2. **/**
   - Oud: `On this 30 cm VRoid sample, Pro placed nine joints.`
   - Nieuw: `On this 30 cm VRoid sample, Pro placed nine joints in Blender 5.3.`
3. **/click-joints/**
   - Oud: `<p>4.2 or newer; Pro works best in 4.5 or newer. We test figures at about 30 cm, not smaller.</p>`
   - Nieuw: `<p>4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. A newer Blender is free and installs next to your old one. Make your figure about 25 to 30 cm tall.</p>`
4. **/click-joints/**
   - Oud: `On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model.`
5. **/click-joints/**
   - Oud: `</strong>Hinges at elbows, knees and hips, ball joints at neck and shoulders.</figcaption>`
   - Nieuw: `</strong>Hinges at elbows, knees and hips, ball joints at neck and shoulders. Blender 5.3.</figcaption>`
6. **/click-joints/docs/**
   - Oud: `in Click Joints Pro 1.2.25: 9 of 9 joints. Renders in Blender, not prints.`
   - Nieuw: `in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints. Renders in Blender, not prints.`
7. **/click-joints/docs/**
   - Oud: `you need version 4.2 or newer (Pro works best in 4.5 or newer).</p>`
   - Nieuw: `you need version 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. Already have an older Blender? A newer one installs next to it; install Click Joints there too.</p>`
8. **/click-joints/docs/**
   - Oud: `<li><strong>Skipped:</strong> none.</li> </ul> <h3 style="margin: 1.8rem 0 0.2rem">Test figure with a Mixamo rig`
   - Nieuw: `<li><strong>Skipped:</strong> none.</li> <li><strong>In Blender 4.2.0:</strong> on the same avatar, Pro 1.2.30 placed only 2 of the 9 joints, the left elbow and the left knee. We recommend Blender {V} or newer.</li> </ul> <h3 style="margin: 1.8rem 0 0.2rem">Test figure with a Mixamo rig`
9. **/click-joints/docs/**
   - Oud: `In Blender 4.2 some Pro joints may need to be placed by hand.</p>`
   - Nieuw: `In Blender 4.2 Pro can skip many joints, so we recommend {V} or newer.</p>`
10. **/click-joints/docs/**
   - Oud: `Pro works best on figures with separate arms and legs, in Blender 4.5 or newer.`
   - Nieuw: `Pro works best on figures with separate arms and legs, in Blender {V} or newer.`
11. **/click-joints/docs/**
   - Oud: `Pro placed all nine joints in Blender at both sizes`
   - Nieuw: `Pro placed all nine joints in Blender 5.3 at both sizes`
12. **/click-joints/vroid/**
   - Oud: `you need version 4.2 or newer (Pro works best in 4.5 or newer).`
   - Nieuw: `you need version 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. Already have an older Blender? A newer one installs next to it.`
13. **/click-joints/vroid/**
   - Oud: `in Click Joints Pro 1.2.25: 9 of 9 joints.`
   - Nieuw: `in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints.`
14. **/click-joints/gids/ai-3d-model-poseable/**
   - Oud: `<strong>Install it</strong> (Blender 4.2 or newer):`
   - Nieuw: `<strong>Install it</strong> (Blender 4.2 or newer; {V} or newer recommended):`
15. **/click-joints/gids/ai-3d-model-poseable/**
   - Oud: `in Click Joints Pro 1.2.25: 9 of 9 joints.`
   - Nieuw: `in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints.`
16. **/click-joints/gids/ai-3d-model-poseable/**
   - Oud: `the VRoid sample avatar above got 9 of 9 joints.`
   - Nieuw: `the VRoid sample avatar above got 9 of 9 joints in Blender 5.3.`
17. **/click-joints/gids/make-model-poseable-3d-print/**
   - Oud: `Pro placed all nine joints in Blender at 25 cm and 30 cm`
   - Nieuw: `Pro placed all nine joints in Blender 5.3 at 25 cm and 30 cm`
18. **/click-joints/gids/make-model-poseable-3d-print/**
   - Oud: `<p>Click Joints and Click Joints Pro work in Blender 4.2 or newer.`
   - Nieuw: `<p>Click Joints and Click Joints Pro work in Blender 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints.`
19. **/click-joints/merch/**
   - Oud: `On the VRoid sample avatar Pro placed 9 of 9 joints; on other characters some joints can be skipped`
   - Nieuw: `On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; on other characters, or in Blender 4.2, joints can be skipped`
20. **/click-joints/press/**
   - Oud: `Every change runs automated tests inside Blender 4.2, 5.2 and 5.3.`
   - Nieuw: `Every change runs automated tests inside Blender 4.2, 5.2 and 5.3. In 4.2 Pro can skip many joints, so we recommend {V} or newer.`
21. **/avatar/**
   - Oud: `Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints.</p>`
   - Nieuw: `Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints.</p>`
22. **/avatar/vroid-figure/**
   - Oud: `Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints.</p>`
   - Nieuw: `Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints.</p>`
23. **/avatar/free-kit/**
   - Oud: `so check every joint, even if you see no warning. <a href=`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer. <a href=`
24. **/avatar/gids/mmd-model-3d-print/**
   - Oud: `We test figures at about 30 cm; on a smaller figure the elbows may be skipped, and the list says so.`
   - Nieuw: `Start at about 25 to 30 cm; on a smaller figure the elbows may be skipped, so check every joint.`
25. **/click-joints/gids/articulated-figure-3d-print-blender/**
   - Oud: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer):`
   - Nieuw: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer; {V} or newer recommended):`
26. **/click-joints/gids/hinge-joint-3d-print-blender/**
   - Oud: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer):`
   - Nieuw: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer; {V} or newer recommended):`
27. **/click-joints/gids/mixamo-character-3d-print/**
   - Oud: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer):`
   - Nieuw: `<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer; {V} or newer recommended):`
28. **/avatar/gids/mmd-model-3d-print/**
   - Oud: `so check every joint, even if you see no warning. Then you export`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export`
29. **/avatar/gids/vrchat-avatar-3d-print/**
   - Oud: `so check every joint, even if you see no warning. Then you export`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export`
30. **/avatar/gids/vrm-to-stl/**
   - Oud: `so check every joint, even if you see no warning. Then you export`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export`
31. **/avatar/gids/vroid-vrm-to-3d-print/**
   - Oud: `so check every joint, even if you see no warning. Then you export`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export`
32. **/avatar/gids/vtuber-model-3d-print/**
   - Oud: `so check every joint, even if you see no warning. Then you export`
   - Nieuw: `so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export`
33. **/click-joints/de/**
   - Oud: `<p>Blender 4.2 oder neuer. In Blender:`
   - Nieuw: `<p>Blender 4.2 oder neuer. Für Pro empfehlen wir {V} oder neuer: In 4.2 kann Pro viele Gelenke überspringen. In Blender:`
34. **/click-joints/es/**
   - Oud: `<p>Blender 4.2 o superior. En Blender:`
   - Nieuw: `<p>Blender 4.2 o superior. Para Pro recomendamos {V} o superior: en 4.2 Pro puede omitir muchas articulaciones. En Blender:`
35. **/click-joints/fr/**
   - Oud: `<p>Blender 4.2 ou plus récent. Dans Blender`
   - Nieuw: `<p>Blender 4.2 ou plus récent. Pour Pro, nous recommandons {V} ou plus récent : avec la 4.2, Pro peut sauter beaucoup d'articulations. Dans Blender`
36. **/click-joints/pt/**
   - Oud: `<p>Blender 4.2 ou mais novo. No Blender:`
   - Nieuw: `<p>Blender 4.2 ou mais novo. Para o Pro, recomendamos o {V} ou mais novo: no 4.2, o Pro pode pular muitas juntas. No Blender:`
37. **/click-joints/id/**
   - Oud: `<p>Blender 4.2 atau lebih baru. Di Blender:`
   - Nieuw: `<p>Blender 4.2 atau lebih baru. Untuk Pro, kami sarankan {V} atau lebih baru: di 4.2, Pro bisa melewatkan banyak sendi. Di Blender:`
38. **/click-joints/de/**
   - Oud: `Kugelgelenke an Hals und Schultern.</figcaption>`
   - Nieuw: `Kugelgelenke an Hals und Schultern. Blender 5.3.</figcaption>`
39. **/click-joints/es/**
   - Oud: `rótulas en cuello y hombros.</figcaption>`
   - Nieuw: `rótulas en cuello y hombros. Blender 5.3.</figcaption>`
40. **/click-joints/fr/**
   - Oud: `rotules au cou et aux épaules.</figcaption>`
   - Nieuw: `rotules au cou et aux épaules. Blender 5.3.</figcaption>`
41. **/click-joints/pt/**
   - Oud: `juntas esféricas no pescoço e ombros.</figcaption>`
   - Nieuw: `juntas esféricas no pescoço e ombros. Blender 5.3.</figcaption>`
42. **/click-joints/id/**
   - Oud: `ball joint di leher dan bahu.</figcaption>`
   - Nieuw: `ball joint di leher dan bahu. Blender 5.3.</figcaption>`
43. **/ja/avatar/**
   - Oud: `Click Joints Pro 1.2.25 の Figure from rig で、9つの関節がすべて入りました。`
   - Nieuw: `Click Joints Pro 1.2.25（Blender 5.3.0）の Figure from rig で、9つの関節がすべて入りました。`
44. **/ja/avatar/**
   - Oud: `VRoidのサンプルアバターをBlenderで試したところ、`
   - Nieuw: `VRoidのサンプルアバターをBlender 5.3で試したところ、`
45. **/ja/avatar/**
   - Oud: `<li>Blender 4.2以降。4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは Blender 4.5以降です。</li>`
   - Nieuw: `<li>Blender 4.2以降で使えますが、おすすめは{V}以降です。4.2では、多くの関節がスキップされることがあります。新しいBlenderは無料で、今お使いのバージョンを残したまま追加できます。</li>`
46. **/ja/click-joints/docs/**
   - Oud: `Blender 4.2以降（おすすめは4.5以降）`
   - Nieuw: `Blender 4.2以降（おすすめは{V}以降）`
47. **/ja/click-joints/vroid/**
   - Oud: `Click Joints Pro 1.2.25 で Make watertight と Figure from rig を実行：`
   - Nieuw: `Click Joints Pro 1.2.25（Blender 5.3.0）で Make watertight と Figure from rig を実行：`
48. **/ja/click-joints/vroid/**
   - Oud: `（Pro は4.5以降がおすすめ）`
   - Nieuw: `（Pro は{V}以降がおすすめです。4.2では、多くの関節がスキップされることがあります）`
49. **/ja/click-joints/merch/**
   - Oud: `VRoidサンプルアバターでは9か所すべて入りました。`
   - Nieuw: `VRoidサンプルアバターでは、Blender 5.3で9か所すべて入りました。`
50. **/ja/click-joints/merch/**
   - Oud: `キャラクターによっては入らない関節があります。`
   - Nieuw: `キャラクターによっては、また Blender 4.2 では、入らない関節があります。`
51. **/ja/avatar/gids/vroid-figure-3d-print/**
   - Oud: `<p>Blender 4.2以降を使います。`
   - Nieuw: `<p>Blender 4.2以降を使います（Click Joints Pro には{V}以降がおすすめ）。`
52. **/ja/avatar/gids/vroid-figure-after-pixivfactory/**
   - Oud: `Blender 4.2以降を使います。`
   - Nieuw: `Blender 4.2以降を使います（Click Joints Pro には{V}以降がおすすめ）。`
53. **/ko/avatar/**
   - Oud: `Click Joints Pro 1.2.25에서 Make watertight와`
   - Nieuw: `Click Joints Pro 1.2.25(Blender 5.3.0)에서 Make watertight와`
54. **/ko/avatar/**
   - Oud: `블렌더(무료, 4.2 이상)에서`
   - Nieuw: `블렌더(무료, 4.2 이상, Pro는 {V} 이상 권장)에서`
55. **/zh-hans/avatar/**
   - Oud: `在 Click Joints Pro 1.2.25 中执行`
   - Nieuw: `在 Click Joints Pro 1.2.25（Blender 5.3.0）中执行`
56. **/zh-hans/avatar/**
   - Oud: `（免费，4.2 或更新）`
   - Nieuw: `（免费，4.2 或更新，Pro 推荐 {V} 或更新）`
57. **/zh-hant/avatar/**
   - Oud: `在 Click Joints Pro 1.2.25 中執行`
   - Nieuw: `在 Click Joints Pro 1.2.25（Blender 5.3.0）中執行`
58. **/zh-hant/avatar/**
   - Oud: `（免費，4.2 或更新版本）`
   - Nieuw: `（免費，4.2 或更新版本，Pro 建議 {V} 或更新版本）`

## Winkels en README (oud GEZIEN met curl 22 dec; Superhive geeft 403, dus eerst live vergelijken in Chrome)

1. **Gumroad Pro, kenmerk naast de prijs (Blender)**
   - Oud: `4.2 or newer (best in 4.5 and newer)`
   - Nieuw: `4.2 or newer ({V} or newer recommended)`
2. **Gumroad Pro, onder die lijst**
   - Oud: `Every model is different: on the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows.`
   - Nieuw: `Every model is different: on the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on one buyer's Mixamo model only the two elbows.`
3. **Gumroad Pro, onder de Quick Start**
   - Oud: `On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model.`
4. **Gumroad Pro, FAQ Does it work with my character?, versie**
   - Oud: `Blender 4.2 or newer, best in 4.5 and newer; in 4.2 some joints may need to be placed by hand.`
   - Nieuw: `We recommend Blender {V} or newer. Pro also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one.`
5. **Gumroad Pro, lijst met wat je nodig hebt (na de FAQ-zin plakken, want hij zit daar letterlijk in)**
   - Oud: `Blender 4.2 or newer, best in 4.5 and newer`
   - Nieuw: `Blender 4.2 or newer; we recommend {V} or newer`
6. **Gumroad Pro, zelfde FAQ, 9 van 9**
   - Oud: `Results differ: on the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows.`
   - Nieuw: `Results differ: on the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on one buyer's Mixamo model only the two elbows.`
7. **Gumroad bundel, wat je nodig hebt**
   - Oud: `Neither add-on builds the rig for you. Blender 4.2 or newer.`
   - Nieuw: `Neither add-on builds the rig for you. Blender 4.2 or newer; for Click Joints Pro we recommend {V} or newer.`
8. **Gumroad bundel, 9 van 9**
   - Oud: `On the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows.`
   - Nieuw: `On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on one buyer's Mixamo model only the two elbows.`
9. **itch Pro, lijst met wat je nodig hebt**
   - Oud: `Blender 4.2 or newer, best in 4.5 and newer`
   - Nieuw: `Blender 4.2 or newer; we recommend {V} or newer`
10. **itch Pro, onder die lijst**
   - Oud: `Every model is different: on the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows.`
   - Nieuw: `Every model is different: on the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on one buyer's Mixamo model only the two elbows.`
11. **itch Pro, Free en Pro naast elkaar**
   - Oud: `On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model.`
12. **itch Pro, Does it work with my character?**
   - Oud: `Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure`
   - Nieuw: `Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on our test figure`
13. **itch Pro, Good to know**
   - Oud: `Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may be skipped, so check every joint.`
   - Nieuw: `We recommend Blender {V} or newer. Pro also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one.`
14. **Superhive Pro, onder de Quick Start (repo-tekst)**
   - Oud: `On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model.`
15. **Superhive Pro, Honest when it cannot (repo-tekst)**
   - Oud: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7,`
   - Nieuw: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on our Mixamo test figure 7,`
16. **Superhive Pro, tab FAQ, 9 van 9 (repo-tekst)**
   - Oud: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7,`
   - Nieuw: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on our test figure with a Mixamo rig 7,`
17. **Superhive Pro, tab FAQ, versie (repo-tekst)**
   - Oud: `Blender 4.2 or newer, best in 4.5 and newer.`
   - Nieuw: `We recommend Blender {V} or newer. Pro also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one.`
18. **itch Pro, versielijst 1.2.25**
   - Oud: `the skirt was in the STL files and all 9 joints were placed.`
   - Nieuw: `the skirt was in the STL files and all 9 joints were placed (Blender 5.3).`
19. **BOOTH Pro 9296907, lijst met wat je nodig hebt (samen met de volgende)**
   - Oud: `② Blender 4.2以降（無料）`
   - Nieuw: `② Blender {V}以降（無料）`
20. **BOOTH Pro 9296907, tekstblok 動作環境｜System Requirements (samen met de vorige)**
   - Oud: `・Blender 4.2以降（4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは4.5以降）。Windows・macOS・Linux。`
   - Nieuw: `・Blender {V}以降をおすすめします。4.2でも動きますが、多くの関節がスキップされることがあります。Windows・Linux。`
21. **BOOTH Pro 9296907, tekstblok bij Figure from rig (mag na 29 dec)**
   - Oud: `VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。`
   - Nieuw: `VRoidのサンプルアバター（高さ30 cm、Blender 5.3）では、9か所すべてに関節が入りました。`
22. **BOOTH Pro 9296907, tekstblok met resultaten (mag na 29 dec)**
   - Oud: `VRoidのサンプルアバターでは9か所すべて、`
   - Nieuw: `VRoidのサンプルアバターでは9か所すべて（Blender 5.3）、`
23. **GitHub-README click-joints**
   - Oud: `Best in Blender 4.5 and newer; in Blender 4.2 it works, but some joints may need to be placed by hand (check every joint before you print).`
   - Nieuw: `For Pro we recommend Blender {V} or newer. It also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one.`
24. **Gumroad Free, Free en Pro naast elkaar**
   - Oud: `On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model.`
25. **itch Free, Free en Pro naast elkaar**
   - Oud: `On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.`
   - Nieuw: `On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model.`

De twee "9 of 9"-zinnen op Gumroad Free en itch Free horen niet bij de opdracht, maar hebben dezelfde fout.

**BOOTH, besluit voor de hoofdchat:** het bord (05:08 NL) zegt dat deze pagina tot 29 dec niet mag veranderen vanwege de zoekproef. De eerste twee BOOTH-regels horen bij elkaar: plaats ze allebei of geen van beide, anders spreekt de pagina zichzelf tegen. Advies: nu, want de huidige tekst raadt iets aan wat niet gemeten is, en er zit geen zoekwoord van de proef in. Schrijf de tijd bij de proef. De twee regels over 9か所 mogen na 29 dec.
De losse tekstblokken staan niet in de `.json`, alleen in de HTML-pagina. Het oude blok noemt een besturingssysteem dat nooit getest is; dat valt met de nieuwe zin weg.

## Mag erbij, niet gekeurd
Docs, Test results, na "the left elbow and the left knee.": `In Blender 4.5.18 LTS it placed all 9.` Dan staat het bewijs voor het advies er direct naast.

## Bewust laten staan
- `operatingSystem` en `HowToTool` in JSON-LD, "Blender 4.2+ add-on" bovenaan /click-joints/, en "Blender 4.2 or newer" bij de gratis versie, het importeren van een .vrm of .blend en de installatie van MMD Tools. Dat is het technische minimum en het klopt: Pro draait in 4.2.
- "Blender 4.2 LTS, 5.2 LTS and 5.3" bij de gratis versie: voorlopig. `free-hulp-proef-2212.md` lukte in 4.2.0, maar `click-joints-3mf-2212.md` vond bij een klikpositie losse beenresten terwijl het paneel Good fit meldde. Blijft dat staan, dan hoort hetzelfde advies ook bij Free. Wacht op Codex.
- "9 of 9" waar "(Blender 5.3.0)" er al bij staat (vijf avatar-gidsen, vrchat-avatar-figure, articulated-figure, /ja/-gidsen), waar het de gratis figuur beschrijft ("10 parts, 9 joints"), en in alt-teksten en onderschriften bij een beeld.
- `/yt/` en `/tt/`: noemen geen Blender-versie.
- Kerstregels (`sale-xmas`, `sale-2212.js`): niet aangeraakt.

## Nog na te lopen door wie plaatst
- Superhive: het veld met ondersteunde Blender-versies en de tab Documentation, live in Chrome.
- Jinxxy, ArtStation, BlendKit en CGTrader: niet gevraagd en niet nagelopen.
