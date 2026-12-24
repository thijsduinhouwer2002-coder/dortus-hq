#!/usr/bin/env python3
"""Bouwt het losse voorbeeld (dorp met Gloop) uit alleen de herbruikbare onderdelen. Gebruik: bouw.py uit.html"""
import pathlib, sys
d = pathlib.Path(__file__).parent; s = d.parent / 'src'
DELEN = ['00-core', '01-cast', '10-gl', '40-hatart', '41-gloopart', '45-village', '50-heroart', '70-fx', '71-audio']
bron = [s / f'{n}.js' for n in DELEN] + [d / 'dorp.js']
js = '\n'.join('<script>\n' + p.read_text().replace('</script', '<\\/script') + '\n</script>' for p in bron)
uit = pathlib.Path(sys.argv[1]); uit.write_text((s / 'index.html').read_text().replace('/*CSS*/', (s / '00-base.css').read_text()).replace('<!--JS-->', js))
print(uit, uit.stat().st_size // 1024, 'KB')
