#!/usr/bin/env python3
# python3 tools/proef.py <uit.html> <nacht> <goud>: speelbestand dat meteen op een nacht begint, met eigen opslag
import sys, subprocess, os
uit, n, g = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
subprocess.check_call([sys.executable, os.path.join(os.path.dirname(__file__), '../build.py'), uit])
s = open(uit, encoding='utf8').read().replace('hats-nachtwacht-1', 'hats-proef-loop')
js = f"<script>H.sim.newGame(); for (let i = 1; i < {n}; i++) {{ H.S.phase = 'reward'; H.sim.nextNight() }} H.S.gold = {g}; H.S.tutDone = {{}}; const nw = setInterval(() => document.querySelector('[data-a=news]')?.click(), 20); setTimeout(() => clearInterval(nw), 2000)</script>"
i = s.rindex('</body>') if '</body>' in s else len(s)
open(uit, 'w', encoding='utf8').write(s[:i] + js + s[i:])
