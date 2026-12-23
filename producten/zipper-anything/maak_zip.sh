#!/usr/bin/env bash
# Maakt dist/zipper_anything-<versie>.zip, zoals een koper hem krijgt.
set -e
cd "$(dirname "$0")"
v=$(sed -n 's/^version = "\(.*\)"/\1/p' zipper_anything/blender_manifest.toml)
mkdir -p dist; uit="$PWD/dist/zipper_anything-$v.zip"; rm -f "$uit"
(cd zipper_anything && find . -name "*.py" -o -name "*.toml" -o -name LICENSE | sort | zip -q -X "$uit" -@)
echo "$uit"
