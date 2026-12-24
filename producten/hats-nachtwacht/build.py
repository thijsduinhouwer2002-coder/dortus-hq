#!/usr/bin/env python3
"""Voegt src/*.css en src/*.js (op naam) samen tot een los html-bestand. Gebruik: build.py [uitvoer.html]"""
import pathlib, sys
d = pathlib.Path(__file__).parent; s = d / 'src'
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else d / 'hats-of-the-fallen.html'
css = '\n'.join(p.read_text() for p in sorted(s.glob('*.css')))
js = '\n'.join('<script>\n' + p.read_text().replace('</script', '<\\/script') + '\n</script>' for p in sorted(s.glob('*.js')))
out.write_text((s / 'index.html').read_text().replace('/*CSS*/', css).replace('<!--JS-->', js))
print(out, out.stat().st_size // 1024, 'KB')
