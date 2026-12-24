"""Makes the two zips from one source.

  python3 maak_zips.py <blender> <output folder>

extensions: for extensions.blender.org. Only the four poses that work well, and no word about a
            paid version or a page that mentions one (terms 6.1 to 6.3).
direct:     for dortus.com, with the two test poses and the question what people miss.
Everything between the lines '# direct-only >' and '# < direct-only' is left out of the first.
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ONLY = re.compile(r'^[ \t]*# direct-only >\n(.*?)^[ \t]*# < direct-only\n', re.S | re.M)
WEBSITE = 'website = "https://dortus.com/touch/"\n'
SUPPORT = ('website = "https://dortus.com/touch/help/"\n'
           'support = "https://github.com/thijsduinhouwer2002-coder/dortus/issues"\n')
FORBIDDEN = re.compile(r'paid|full version|upgrade|(?<!rig )\bpro\b|dortus\.com/touch/\?|\(test\)|direct-only|hug\b|vrm_addon', re.I)


def build(blender, out, kind):
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / 'click_together'
        shutil.copytree(HERE / 'click_together', src, ignore=shutil.ignore_patterns('__pycache__'))
        for f in sorted(src.glob('*.py')):
            text = f.read_text(encoding='utf-8')
            text = ONLY.sub('' if kind == 'extensions' else r'\1', text)
            if 'direct-only' in text:
                sys.exit('Unmatched direct-only line in ' + f.name)
            f.write_text(text, encoding='utf-8')
        if kind == 'extensions':
            manifest = src / 'blender_manifest.toml'
            text = manifest.read_text(encoding='utf-8')
            if text.count(WEBSITE) != 1:
                sys.exit('Website line not found in the manifest')
            manifest.write_text(text.replace(WEBSITE, SUPPORT), encoding='utf-8')
            for f in sorted(src.iterdir()):
                hit = FORBIDDEN.search(f.read_text(encoding='utf-8'))
                if hit:
                    sys.exit('Not allowed on extensions.blender.org: %s in %s' % (hit.group(), f.name))
        folder = pathlib.Path(out) / kind
        folder.mkdir(parents=True, exist_ok=True)
        subprocess.run([blender, '--command', 'extension', 'build', '--source-dir', str(src),
                        '--output-dir', str(folder)], check=True)


if __name__ == '__main__':
    for name in ('extensions', 'direct'):
        build(sys.argv[1], sys.argv[2], name)
