"""D88: D82 plus de verbeteringen uit keuring-d88-2412.md. In een verse kopie van de site:
  python d88-wissel.py A    de goedgekeurde patch (zelfde uitkomst als d88-site.patch)
  python d88-wissel.py B    pas na een ja van Thijs: het gratis demo-aanbod eruit, bovenop A
Zoekt op tekst en stopt als er iets anders staat."""
import subprocess, sys
from pathlib import Path
HIER = Path(__file__).resolve().parent
def L(p): return open(p, encoding='utf-8', newline='').read()
def S(p, t): open(p, 'w', encoding='utf-8', newline='').write(t)
def r(p, oud, nieuw, n=1):
    t = L(p); c = t.count(oud)
    if c != n: sys.exit(f'{p}: {c} keer i.p.v. {n}: {oud[:90]}')
    S(p, t.replace(oud, nieuw))
def d82(deel):
    if subprocess.run([sys.executable, str(HIER / 'd82-wissel.py'), deel]).returncode: sys.exit('d82-wissel.py stopte')
AV, CJ = 'avatar/gids/%s/index.html', 'click-joints/gids/%s/index.html'
OUD = '<p>Look at the legs first. With a clear gap between them there is room for knee and hip joints. Where the legs touch, as in a long coat or wide trousers, Pro usually skips both. And if Pro doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad.</p>'
GELD = ' If Pro doesn&rsquo;t work for you, you have 14 days to get your money back on Gumroad.</p>'
KLEDING = 'Check the outfit first. A clear gap between the legs works best. Where the legs touch, as in a long coat or wide trousers, Pro usually skips the knees and hips.'
RIG = ' Has your character got a rig? Pro tries up to nine joints in one click.'
SKIP = 'With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips.'
GIDS = {
    AV % 'vroid-vrm-to-3d-print': KLEDING, AV % 'vtuber-model-3d-print': KLEDING,
    AV % 'vrchat-avatar-3d-print': KLEDING + ' We haven&rsquo;t tried an avatar from BOOTH yet.',
    AV % 'vrchat-avatar-figure': KLEDING + ' We haven&rsquo;t tried an avatar from BOOTH yet.',
    AV % 'mmd-model-3d-print': KLEDING + ' We haven&rsquo;t tried an MMD model yet.',
    CJ % 'ai-3d-model-poseable': KLEDING, CJ % 'articulated-figure-3d-print-blender': KLEDING,
    CJ % 'make-model-poseable-3d-print': KLEDING, CJ % 'hinge-joint-3d-print-blender': KLEDING,
    CJ % 'mixamo-character-3d-print': KLEDING + ' On our own test figure with a Mixamo rig it placed 7 of 9 joints, without the hips.',
}
GRATIS_EERST = {
    AV % 'vrm-to-stl': 'Want joints in it? The free version adds them one at a time. Pro tries up to nine in one click, and there the outfit matters: a clear gap between the legs works best. ' + SKIP,
    CJ % 'ball-joint-3d-print-blender': 'The ball joint on this page is in the free version, so try that on your own model first.' + RIG,
    CJ % 'print-in-place-joints': 'The free version cuts ball and pin joints as separate parts, one at a time. Try that on your own model first.' + RIG,
}
STUUR, STUUR2 = '<p>Send it to us. We run Click Joints Pro on it', '<p>Or send us your character. We run Click Joints Pro on it'
KOST = 'A long coat, or trousers whose legs touch, usually costs you the knees and hips.'
def A():
    d82('A')
    for p, tekst in {**GIDS, **GRATIS_EERST}.items():
        r(p, OUD, '<p>' + tekst + GELD); r(p, STUUR, STUUR2)
    for p in GRATIS_EERST:
        t = L(p); i = t.index('<div class="cta-row"', t.index('id="demo"')); j = t.index('        </div>', i)
        kop, *knoppen = t[i:j].splitlines(keepends=True)
        assert len(knoppen) == 3 and 'koop-gumroad-pro' in knoppen[0] and 'naar-extensions' in knoppen[1], p
        pro, gratis, demo = knoppen
        S(p, t[:i] + kop + gratis.replace('btn-line', 'btn-primary') + pro.replace('btn-primary', 'btn-line') + demo + t[j:])
    r('index.html', 'Look between the legs: a short', 'Check the outfit first: a short'); r('index.html', KOST, SKIP)
    for p in ('avatar/index.html', 'avatar/vroid-figure/index.html'):
        r(p, 'Look between the legs.', 'Check the outfit first.'); r(p, KOST, SKIP)
        r(p, 'placed fewer. In a dress and a short skirt: 8 and 6, with both knees and both hips. In trousers or a long coat: 3, 3, 2 and 0.',
             'placed 8, 6, 3, 3, 2 and 0 of the 9 joints. The 8 and 6 wore a dress and a short skirt and got both knees and both hips. The other four wore trousers or a long coat.')
    k = 'avatar/free-kit/index.html'
    r(k, 'Look between the legs first: a short', 'Check the outfit first: a short'); r(k, KOST, SKIP)
    r(AV % 'vroid-vrm-to-3d-print', 'Look between the legs.', 'Check the outfit first.')
    c = 'click-joints/index.html'
    r(c, 'Two others, in a dress and a short skirt, got 8 and 6. Four in trousers or a long coat got 3, 3, 2 and 0.',
         'Six others got 8, 6, 3, 3, 2 and 0. The 8 and 6 wore a dress and a short skirt, the other four trousers or a long coat.')
    r(c, 'Made it in VRoid? Look between the legs.', 'Made it in VRoid? Check the outfit first.')
    r(c, 'Look between the legs first: with a clear gap there is room for the knees and hips. In a long coat, or trousers whose legs touch, Pro usually skips them.',
         'Check the outfit first: a clear gap between the legs works best. ' + SKIP)
def B():
    for p in {**GIDS, **GRATIS_EERST}: r(p, STUUR2, STUUR)
    d82('B')
{'A': A, 'B': B}[sys.argv[1]]()
