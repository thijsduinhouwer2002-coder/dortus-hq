# Test als gebruiker

Los van de tests in `src`. Pas een eis nooit aan om hem te laten slagen.

```
npm run build
node gebruikerstest/scherm.cjs dist/index.html /tmp/maze-test
pip install trimesh numpy scipy networkx manifold3d
python gebruikerstest/stl_check.py /tmp/maze-test/*.stl
```

`scherm.cjs` opent de pagina zonder internet, vult gewone, lege, te lange en vreemde teksten in, downloadt STL's en kijkt op drie telefoonformaten.

`stl_check.py` rekent alleen met de STL: is elk deel dicht, is er ruimte, is er precies één weg naar buiten, ook als het deksel scheef hangt. Hard trekken of buigen rekent het niet na.
