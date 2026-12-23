#!/usr/bin/env bash
# Pakt de add-on in: dist/mimic_maker-<versie>.zip
set -e
cd "$(dirname "$0")"
v=$(sed -n 's/^version = "\(.*\)"/\1/p' mimic_maker/blender_manifest.toml)
mkdir -p dist; rm -f "dist/mimic_maker-$v.zip"
python3 - "$v" <<'P'
import sys, zipfile, pathlib
z = zipfile.ZipFile(f'dist/mimic_maker-{sys.argv[1]}.zip', 'w', zipfile.ZIP_DEFLATED)
for f in sorted(pathlib.Path('mimic_maker').iterdir()):
    if f.suffix in {'.py', '.toml'}:
        z.write(f, f.name)
P
echo "dist/mimic_maker-$v.zip"
