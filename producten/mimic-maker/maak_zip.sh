#!/usr/bin/env bash
# Pakt de add-on in: dist/<id>-<versie>.zip
set -e
cd "$(dirname "$0")"
v=$(sed -n 's/^version = "\(.*\)"/\1/p' mimic_maker/blender_manifest.toml)
mkdir -p dist; rm -f dist/*.zip
n=$(sed -n 's/^id = "\(.*\)"/\1/p' mimic_maker/blender_manifest.toml)
python3 - "$v" "$n" <<'P'
import sys, zipfile, pathlib
z = zipfile.ZipFile(f'dist/{sys.argv[2]}-{sys.argv[1]}.zip', 'w', zipfile.ZIP_DEFLATED)
for f in sorted(pathlib.Path('mimic_maker').iterdir()):
    if f.suffix in {'.py', '.toml'} or f.name == 'LICENSE':
        z.write(f, f.name)
P
echo "dist/$n-$v.zip"
