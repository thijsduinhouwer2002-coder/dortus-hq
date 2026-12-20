"""Interne proef. python3 kitcheck.py originele.zip > kitcheck.html
Bron https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm
Bestandsvergelijking https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest
"""
import base64
import hashlib
import json
from pathlib import Path
import sys
import zipfile

ZIP = "7ffa37f6db264807dbc74adaf2d4b3b5665cb88ec10bb71a1ea432178c21a49b"


def maak(pad):
    if hashlib.sha256(pad.read_bytes()).hexdigest() != ZIP:
        raise ValueError("Gebruik de gecontroleerde AvatarSample_D van 30 cm")
    with zipfile.ZipFile(pad) as kit:
        delen = {naam[6:]: hashlib.sha256(kit.read(naam)).hexdigest()
                 for naam in sorted(kit.namelist()) if naam.startswith("parts/Body_")}
        foto = base64.b64encode(kit.read("exploded.jpg")).decode()
    return PAGINA.replace("@foto", foto).replace("@delen", json.dumps(delen)).replace("@zip", ZIP)


PAGINA = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:">
<title>Click Joints Pro | Sample D file check</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f5ee;color:#192f31;font:16px/1.48 system-ui}
main{max-width:980px;margin:auto;padding:4vw 5vw}header,footer{font-size:13px;font-weight:650}
header{letter-spacing:.11em;border-bottom:1px solid #b6c3be;padding-bottom:15px}
section{display:grid;grid-template-columns:45% 1fr;gap:5%;margin:30px 0}
img{width:100%;border-radius:16px}h1{font-size:clamp(32px,4vw,47px);letter-spacing:-.05em;line-height:1.04;margin:0}
button{border:none;background:#075d51;color:white;font:inherit;font-weight:bold;border-radius:10px;padding:13px 22px;cursor:pointer}
output{display:block;font-weight:650;margin-top:18px;overflow-wrap:anywhere}
.bad{color:#973912}li{padding:5px 0;border-bottom:1px solid #d5dad4;font-size:14px}
ul{list-style:none;padding:0}small,footer{color:#455955}h2{font-size:21px}
@media(max-width:680px){section{display:flex;flex-direction:column-reverse;margin:20px 0}img{margin-top:16px;max-width:360px}}
</style>
<main><header>DORTUS &nbsp; / &nbsp; CLICK JOINTS PRO &nbsp; / &nbsp; INTERNAL PREVIEW</header>
<section><div><img src="data:image/jpeg;base64,@foto" alt="Sample D with head, torso, arms and legs separated">
<small>AvatarSample_D · 30 cm body · Early VRoid Studio alpha via OpenGameArt (CC0). Digital model.</small></div>
<div><h1>Got all ten parts?</h1>
<p>Choose the original Sample D ZIP or select all ten STL files from its <b>parts</b> folder together. Leave out <b>fit_test</b>.</p>
<input hidden id="files" type="file" multiple accept=".stl,.zip">
<button id="pick">Check sample files</button>
<p><small>Runs on this device. No uploads. Each selection replaces the last.</small></p>
<output id="result" aria-live="polite">Waiting for files</output>
<ul id="list"></ul></div></section>
<h2>Before you slice</h2>
<p>Unzip the kit. Import the ten parts in millimetres. Compare them with the picture and check the layer preview. The kit lists three ball joints (neck and shoulders) and six hinges (elbows, hips and knees). Test the fit samples first on your printer.</p>
<p>This checks file identity only. It cannot confirm print quality, movement or physical fit.</p>
<h2>Making your own figure?</h2>
<p>The sample uses 0.20 mm clearance and a 98% socket opening. Click Joints Pro for Blender lets you adjust both for your own model. Joint placement depends on available space. Check the report for skipped joints.</p>
<footer>Source · Sample D kit README and exploded.jpg · printkit-d-30cm</footer></main>
<script>
const parts = @delen, zip = '@zip';
const files = document.querySelector('#files'), result = document.querySelector('#result');
const list = document.querySelector('#list'), pick = document.querySelector('#pick');
pick.onclick = () => files.click();
files.onchange = async () => {
  const batch = [...files.files];
  files.value = '';
  pick.disabled = true;
  list.replaceChildren();
  result.className = 'bad';
  result.textContent = 'Checking…';
  try {
    if (!window.crypto?.subtle) throw Error();
    const seen = new Set(), duplicates = new Set();
    let extra = 0;
    for (const file of batch) {
      if (file.size > 18031218) { extra++; continue; }
      const bytes = await crypto.subtle.digest('SHA-256', await file.arrayBuffer());
      const hash = Array.from(new Uint8Array(bytes), x => x.toString(16).padStart(2,'0')).join('');
      if (batch.length === 1 && hash === zip) {
        result.className = '';
        result.textContent = 'Original ZIP matches. All 10 parts are in the archive. Extract it before slicing.';
        return;
      }
      if (parts[file.name] === hash) {
        if (seen.has(file.name)) duplicates.add(file.name);
        seen.add(file.name);
      }
      else extra++;
    }
    const ok = seen.size === 10 && !extra && !duplicates.size;
    result.className = ok ? '' : 'bad';
    result.textContent = ok ? '10/10 original parts match. Continue to the slicer check below.' :
      'Recheck selection. ' + seen.size + '/10 match.' +
      (duplicates.size ? ' Remove duplicates: ' + [...duplicates].join(', ') + '.' : '') +
      (extra ? ' Extra or changed files: ' + extra + '.' : '') +
      (seen.size < 10 ? ' See missing or changed parts below.' : '') +
      (batch.some(f => /[.]zip$/i.test(f.name)) ? ' Choose the original Sample D ZIP by itself.' : '');
    for (const name of Object.keys(parts)) {
      const row = document.createElement('li');
      if (!seen.has(name)) row.className = 'bad';
      row.textContent = (seen.has(name) ? 'OK · ' : 'Missing or changed · ') + name;
      list.append(row);
    }
  } catch {
    result.textContent = 'Could not verify files. Reopen this page in a current desktop browser and select the files again.';
  } finally { pick.disabled = false; }
};
</script></html>"""

if __name__ == "__main__":
    print(maak(Path(sys.argv[1])))
