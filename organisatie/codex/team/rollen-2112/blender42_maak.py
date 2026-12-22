"""Blender-advies voor Click Joints Pro (22 dec 2026, V5). Eén bron voor de site-wijzigingen en voor de tabellen in blender42-2212.md.

    python -I blender42_maak.py site <A|B> <map met dortus-site>     past de zinnen toe (stopt als een oude zin niet precies 1 keer voorkomt)
    python -I blender42_maak.py tabel                                print alle plekken met oud en nieuw, met {V} voor de versie

A = Blender 4.5 blijkt goed: advies "4.5 or newer". B = advies "5.2 or newer" (9 van 9 gemeten in 5.2 en 5.3)."""
import os
import sys

VERSIE = {"A": "4.5", "B": "5.2"}
FREE = "A newer Blender is free and installs next to your old one."
CJ, AV = "click-joints/", "avatar/"
# (pagina, oud, nieuw); {V} wordt het versienummer
SITE = [
    ("", "<p>Blender 4.2 or newer. Pro works best in Blender 4.5 or newer, on figures with separate arms and legs. In Blender 4.2, some joints may need manual placement.</p>",
     f"<p>Blender 4.2 or newer. For Pro we recommend {{V}} or newer: in 4.2 it can skip many joints. {FREE} Pro works best on figures with separate arms and legs.</p>"),
    ("", "On this 30 cm VRoid sample, Pro placed nine joints.", "On this 30 cm VRoid sample, Pro placed nine joints in Blender 5.3."),
    (CJ, "<p>4.2 or newer; Pro works best in 4.5 or newer. We test figures at about 30 cm, not smaller.</p>",
     f"<p>4.2 or newer. For Pro we recommend {{V}} or newer: in 4.2 it can skip many joints. {FREE} Make your figure about 25 to 30 cm tall.</p>"),
    (CJ, "On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model."),
    (CJ, "</strong>Hinges at elbows, knees and hips, ball joints at neck and shoulders.</figcaption>", "</strong>Hinges at elbows, knees and hips, ball joints at neck and shoulders. Blender 5.3.</figcaption>"),
    (CJ + "docs/", "in Click Joints Pro 1.2.25: 9 of 9 joints. Renders in Blender, not prints.", "in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints. Renders in Blender, not prints."),
    (CJ + "docs/", "you need version 4.2 or newer (Pro works best in 4.5 or newer).</p>",
     "you need version 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. Already have an older Blender? A newer one installs next to it; install Click Joints there too.</p>"),
    (CJ + "docs/", """            <li><strong>Skipped:</strong> none.</li>
          </ul>
          <h3 style="margin: 1.8rem 0 0.2rem">Test figure with a Mixamo rig""",
     """            <li><strong>Skipped:</strong> none.</li>
            <li><strong>In Blender 4.2.0:</strong> on the same avatar, Pro 1.2.30 placed only 2 of the 9 joints, the left elbow and the left knee. We recommend Blender {V} or newer.</li>
          </ul>
          <h3 style="margin: 1.8rem 0 0.2rem">Test figure with a Mixamo rig"""),
    (CJ + "docs/", "In Blender 4.2 some Pro joints may need to be placed by hand.</p>", "In Blender 4.2 Pro can skip many joints, so we recommend {V} or newer.</p>"),
    (CJ + "docs/", "Pro works best on figures with separate arms and legs, in Blender 4.5 or newer.", "Pro works best on figures with separate arms and legs, in Blender {V} or newer."),
    (CJ + "docs/", "Pro placed all nine joints in Blender at both sizes", "Pro placed all nine joints in Blender 5.3 at both sizes"),
    (CJ + "vroid/", "you need version 4.2 or newer (Pro works best in 4.5 or newer).",
     "you need version 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints. Already have an older Blender? A newer one installs next to it."),
    (CJ + "vroid/", "in Click Joints Pro 1.2.25: 9 of 9 joints.", "in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints."),
    (CJ + "gids/ai-3d-model-poseable/", "<strong>Install it</strong> (Blender 4.2 or newer):", "<strong>Install it</strong> (Blender 4.2 or newer; {V} or newer recommended):"),
    (CJ + "gids/ai-3d-model-poseable/", "in Click Joints Pro 1.2.25: 9 of 9 joints.", "in Click Joints Pro 1.2.25 (Blender 5.3.0): 9 of 9 joints."),
    (CJ + "gids/ai-3d-model-poseable/", "the VRoid sample avatar above got 9 of 9 joints.", "the VRoid sample avatar above got 9 of 9 joints in Blender 5.3."),
    (CJ + "gids/make-model-poseable-3d-print/", "Pro placed all nine joints in Blender at 25 cm and 30 cm", "Pro placed all nine joints in Blender 5.3 at 25 cm and 30 cm"),
    (CJ + "gids/make-model-poseable-3d-print/", "<p>Click Joints and Click Joints Pro work in Blender 4.2 or newer.", "<p>Click Joints and Click Joints Pro work in Blender 4.2 or newer. For Pro we recommend {V} or newer: in 4.2 it can skip many joints."),
    (CJ + "merch/", "On the VRoid sample avatar Pro placed 9 of 9 joints; on other characters some joints can be skipped",
     "On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; on other characters, or in Blender 4.2, joints can be skipped"),
    (CJ + "press/", "Every change runs automated tests inside Blender 4.2, 5.2 and 5.3.", "Every change runs automated tests inside Blender 4.2, 5.2 and 5.3. In 4.2 Pro can skip many joints, so we recommend {V} or newer."),
    (AV, "Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints.</p>", "Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints.</p>"),
    (AV + "vroid-figure/", "Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints.</p>", "Nothing tuned by hand: 9 of 9 joints. Renders in Blender, not prints. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints.</p>"),
    (AV + "free-kit/", "so check every joint, even if you see no warning. <a href=", "so check every joint, even if you see no warning. We recommend Blender {V} or newer. <a href="),
]
SITE.append((AV + "gids/mmd-model-3d-print/", "We test figures at about 30 cm; on a smaller figure the elbows may be skipped, and the list says so.",
             "Start at about 25 to 30 cm; on a smaller figure the elbows may be skipped, so check every joint."))
for g in ("articulated-figure-3d-print-blender", "hinge-joint-3d-print-blender", "mixamo-character-3d-print"):
    SITE.append((CJ + f"gids/{g}/", "<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer):", "<strong>Install Click Joints Pro</strong> (Blender 4.2 or newer; {V} or newer recommended):"))
for g in ("mmd-model-3d-print", "vrchat-avatar-3d-print", "vrm-to-stl", "vroid-vrm-to-3d-print", "vtuber-model-3d-print"):
    SITE.append((AV + f"gids/{g}/", "so check every joint, even if you see no warning. Then you export",
                 "so check every joint, even if you see no warning. We recommend Blender {V} or newer: in 4.2 Pro can skip many joints. Then you export"))
SITE += [
    (CJ + "de/", "<p>Blender 4.2 oder neuer. In Blender:", "<p>Blender 4.2 oder neuer. Für Pro empfehlen wir {V} oder neuer: In 4.2 kann Pro viele Gelenke überspringen. In Blender:"),
    (CJ + "es/", "<p>Blender 4.2 o superior. En Blender:", "<p>Blender 4.2 o superior. Para Pro recomendamos {V} o superior: en 4.2 Pro puede omitir muchas articulaciones. En Blender:"),
    (CJ + "fr/", "<p>Blender 4.2 ou plus récent. Dans Blender", "<p>Blender 4.2 ou plus récent. Pour Pro, nous recommandons {V} ou plus récent : avec la 4.2, Pro peut sauter beaucoup d'articulations. Dans Blender"),
    (CJ + "pt/", "<p>Blender 4.2 ou mais novo. No Blender:", "<p>Blender 4.2 ou mais novo. Para o Pro, recomendamos o {V} ou mais novo: no 4.2, o Pro pode pular muitas juntas. No Blender:"),
    (CJ + "id/", "<p>Blender 4.2 atau lebih baru. Di Blender:", "<p>Blender 4.2 atau lebih baru. Untuk Pro, kami sarankan {V} atau lebih baru: di 4.2, Pro bisa melewatkan banyak sendi. Di Blender:"),
    (CJ + "de/", "Kugelgelenke an Hals und Schultern.</figcaption>", "Kugelgelenke an Hals und Schultern. Blender 5.3.</figcaption>"),
    (CJ + "es/", "rótulas en cuello y hombros.</figcaption>", "rótulas en cuello y hombros. Blender 5.3.</figcaption>"),
    (CJ + "fr/", "rotules au cou et aux épaules.</figcaption>", "rotules au cou et aux épaules. Blender 5.3.</figcaption>"),
    (CJ + "pt/", "juntas esféricas no pescoço e ombros.</figcaption>", "juntas esféricas no pescoço e ombros. Blender 5.3.</figcaption>"),
    (CJ + "id/", "ball joint di leher dan bahu.</figcaption>", "ball joint di leher dan bahu. Blender 5.3.</figcaption>"),
    ("ja/avatar/", "Click Joints Pro 1.2.25 の Figure from rig で、9つの関節がすべて入りました。", "Click Joints Pro 1.2.25（Blender 5.3.0）の Figure from rig で、9つの関節がすべて入りました。"),
    ("ja/avatar/", "VRoidのサンプルアバターをBlenderで試したところ、", "VRoidのサンプルアバターをBlender 5.3で試したところ、"),
    ("ja/avatar/", "<li>Blender 4.2以降。4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは Blender 4.5以降です。</li>",
     "<li>Blender 4.2以降で使えますが、おすすめは{V}以降です。4.2では、多くの関節がスキップされることがあります。新しいBlenderは無料で、今お使いのバージョンを残したまま追加できます。</li>"),
    ("ja/click-joints/docs/", "Blender 4.2以降（おすすめは4.5以降）", "Blender 4.2以降（おすすめは{V}以降）"),
    ("ja/click-joints/vroid/", "Click Joints Pro 1.2.25 で Make watertight と Figure from rig を実行：", "Click Joints Pro 1.2.25（Blender 5.3.0）で Make watertight と Figure from rig を実行："),
    ("ja/click-joints/vroid/", "（Pro は4.5以降がおすすめ）", "（Pro は{V}以降がおすすめです。4.2では、多くの関節がスキップされることがあります）"),
    ("ja/click-joints/merch/", "VRoidサンプルアバターでは9か所すべて入りました。", "VRoidサンプルアバターでは、Blender 5.3で9か所すべて入りました。"),
    ("ja/click-joints/merch/", "キャラクターによっては入らない関節があります。", "キャラクターによっては、また Blender 4.2 では、入らない関節があります。"),
    ("ja/avatar/gids/vroid-figure-3d-print/", "<p>Blender 4.2以降を使います。", "<p>Blender 4.2以降を使います（Click Joints Pro には{V}以降がおすすめ）。"),
    ("ja/avatar/gids/vroid-figure-after-pixivfactory/", "Blender 4.2以降を使います。", "Blender 4.2以降を使います（Click Joints Pro には{V}以降がおすすめ）。"),
    ("ko/avatar/", "Click Joints Pro 1.2.25에서 Make watertight와", "Click Joints Pro 1.2.25(Blender 5.3.0)에서 Make watertight와"),
    ("ko/avatar/", "블렌더(무료, 4.2 이상)에서", "블렌더(무료, 4.2 이상, Pro는 {V} 이상 권장)에서"),
    ("zh-hans/avatar/", "在 Click Joints Pro 1.2.25 中执行", "在 Click Joints Pro 1.2.25（Blender 5.3.0）中执行"),
    ("zh-hans/avatar/", "（免费，4.2 或更新）", "（免费，4.2 或更新，Pro 推荐 {V} 或更新）"),
    ("zh-hant/avatar/", "在 Click Joints Pro 1.2.25 中執行", "在 Click Joints Pro 1.2.25（Blender 5.3.0）中執行"),
    ("zh-hant/avatar/", "（免費，4.2 或更新版本）", "（免費，4.2 或更新版本，Pro 建議 {V} 或更新版本）"),
]
NEGEN = "on the VRoid sample avatar Pro placed 9 of 9 joints"
FAQ = f"We recommend Blender {{V}} or newer. Pro also runs in 4.2, but there it can skip many joints. {FREE}"
WINKEL = [
    ("Gumroad Pro, kenmerk naast de prijs (Blender)", "4.2 or newer (best in 4.5 and newer)", "4.2 or newer ({V} or newer recommended)"),
    ("Gumroad Pro, onder die lijst", f"Every model is different: {NEGEN}, on one buyer's Mixamo model only the two elbows.", f"Every model is different: {NEGEN} in Blender 5.3, on one buyer's Mixamo model only the two elbows."),
    ("Gumroad Pro, onder de Quick Start", "On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model."),
    ("Gumroad Pro, FAQ Does it work with my character?, versie", "Blender 4.2 or newer, best in 4.5 and newer; in 4.2 some joints may need to be placed by hand.", FAQ),
    ("Gumroad Pro, lijst met wat je nodig hebt (na de FAQ-zin plakken, want hij zit daar letterlijk in)", "Blender 4.2 or newer, best in 4.5 and newer", "Blender 4.2 or newer; we recommend {V} or newer"),
    ("Gumroad Pro, zelfde FAQ, 9 van 9", f"Results differ: {NEGEN}, on one buyer's Mixamo model only the two elbows.", f"Results differ: {NEGEN} in Blender 5.3, on one buyer's Mixamo model only the two elbows."),
    ("Gumroad bundel, wat je nodig hebt", "Neither add-on builds the rig for you. Blender 4.2 or newer.", "Neither add-on builds the rig for you. Blender 4.2 or newer; for Click Joints Pro we recommend {V} or newer."),
    ("Gumroad bundel, 9 van 9", "On the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows.", "On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on one buyer's Mixamo model only the two elbows."),
    ("itch Pro, lijst met wat je nodig hebt", "Blender 4.2 or newer, best in 4.5 and newer", "Blender 4.2 or newer; we recommend {V} or newer"),
    ("itch Pro, onder die lijst", f"Every model is different: {NEGEN}, on one buyer's Mixamo model only the two elbows.", f"Every model is different: {NEGEN} in Blender 5.3, on one buyer's Mixamo model only the two elbows."),
    ("itch Pro, Free en Pro naast elkaar", "On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model."),
    ("itch Pro, Does it work with my character?", "Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure", "Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3, on our test figure"),
    ("itch Pro, Good to know", "Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may be skipped, so check every joint.", FAQ),
    ("Superhive Pro, onder de Quick Start (repo-tekst)", "On the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar Pro placed 9 of 9 joints in Blender 5.3; results differ per model."),
    ("Superhive Pro, Honest when it cannot (repo-tekst)", f"Results differ per model: {NEGEN}, on our Mixamo test figure 7,", f"Results differ per model: {NEGEN} in Blender 5.3, on our Mixamo test figure 7,"),
    ("Superhive Pro, tab FAQ, 9 van 9 (repo-tekst)", f"Results differ per model: {NEGEN}, on our test figure with a Mixamo rig 7,", f"Results differ per model: {NEGEN} in Blender 5.3, on our test figure with a Mixamo rig 7,"),
    ("Superhive Pro, tab FAQ, versie (repo-tekst)", "Blender 4.2 or newer, best in 4.5 and newer.", FAQ),
    ("itch Pro, versielijst 1.2.25", "the skirt was in the STL files and all 9 joints were placed.", "the skirt was in the STL files and all 9 joints were placed (Blender 5.3)."),
    ("BOOTH Pro 9296907, lijst met wat je nodig hebt (samen met de volgende)", "② Blender 4.2以降（無料）", "② Blender {V}以降（無料）"),
    ("BOOTH Pro 9296907, tekstblok 動作環境｜System Requirements (samen met de vorige)", "・Blender 4.2以降（4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは4.5以降）。Windows・macOS・Linux。",
     "・Blender {V}以降をおすすめします。4.2でも動きますが、多くの関節がスキップされることがあります。Windows・Linux。"),
    ("BOOTH Pro 9296907, tekstblok bij Figure from rig (mag na 29 dec)", "VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。", "VRoidのサンプルアバター（高さ30 cm、Blender 5.3）では、9か所すべてに関節が入りました。"),
    ("BOOTH Pro 9296907, tekstblok met resultaten (mag na 29 dec)", "VRoidのサンプルアバターでは9か所すべて、", "VRoidのサンプルアバターでは9か所すべて（Blender 5.3）、"),
    ("GitHub-README click-joints", "Best in Blender 4.5 and newer; in Blender 4.2 it works, but some joints may need to be placed by hand (check every joint before you print).", f"For Pro we recommend Blender {{V}} or newer. It also runs in 4.2, but there it can skip many joints. {FREE}"),
]
LET_OP = [("Gumroad Free, Free en Pro naast elkaar", "On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model."),
          ("itch Free, Free en Pro naast elkaar", "On the VRoid sample avatar it placed 9 of 9 joints; results differ per model.", "On the VRoid sample avatar it placed 9 of 9 joints in Blender 5.3; results differ per model.")]
WINKEL += LET_OP

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "site":
        v, wortel = VERSIE[sys.argv[2]], sys.argv[3]
        tel = {}
        for pagina, oud, _ in SITE:  # eerst alles nakijken, dan pas schrijven
            t = open(os.path.join(wortel, pagina, "index.html"), encoding="utf-8", newline="").read().replace("\r\n", "\n")
            if t.count(oud) != 1:
                tel[pagina, oud[:70]] = t.count(oud)
        assert not tel, tel
        for pagina, oud, nieuw in SITE:
            pad = os.path.join(wortel, pagina, "index.html")
            b = open(pad, "rb").read()
            crlf = b"\r\n" in b
            o, n = oud, nieuw.replace("{V}", v)
            if crlf:
                o, n = o.replace("\n", "\r\n"), n.replace("\n", "\r\n")
            aantal = b.count(o.encode())
            assert aantal == 1, (pagina, aantal, oud[:80])
            open(pad, "wb").write(b.replace(o.encode(), n.encode()))
        print(len(SITE), "wijzigingen op", len({p for p, _, _ in SITE}), "pagina's, variant", sys.argv[2])
    else:
        for kop, lijst in (("site", [("/" + p, o, n) for p, o, n in SITE]), ("winkels", WINKEL)):
            print(f"\n### {kop}\n")
            for i, (p, o, n) in enumerate(lijst, 1):
                print(f"{i}. **{p}**\n   - Oud: `{' '.join(o.split())}`\n   - Nieuw: `{' '.join(n.split())}`")
