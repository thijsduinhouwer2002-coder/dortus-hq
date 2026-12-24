"""Maakt een GLB klein genoeg voor de pagina: alleen de kleurplaat, verkleind. python3 krimp.py in.glb uit.glb [pixels]"""
import io
import json
import struct
import sys

from PIL import Image

source, target, size = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 512
data = open(source, "rb").read()
length = struct.unpack("<I", data[12:16])[0]
doc, blob = json.loads(data[20:20 + length]), data[28 + length:]


def view(index):
    v = doc["bufferViews"][index]
    start = v.get("byteOffset", 0)
    return blob[start:start + v["byteLength"]]


material = doc["materials"][0]
pbr = material["pbrMetallicRoughness"]
texture = doc["textures"][pbr["baseColorTexture"]["index"]]["source"]
image = Image.open(io.BytesIO(view(doc["images"][texture]["bufferView"]))).convert("RGB").resize((size, size), Image.LANCZOS)
out = io.BytesIO()
image.save(out, "JPEG", quality=86)

primitive = doc["meshes"][0]["primitives"][0]
primitive["attributes"] = {k: v for k, v in primitive["attributes"].items() if k in ("POSITION", "NORMAL", "TEXCOORD_0")}
keep = [*primitive["attributes"].values(), primitive["indices"]]
views, accessors, chunks = [], [], b""


def add(raw, extra):
    global chunks
    chunks += b"\0" * (-len(chunks) % 4)
    views.append({"buffer": 0, "byteOffset": len(chunks), "byteLength": len(raw), **extra})
    chunks += raw
    return len(views) - 1


for index in keep:
    a = dict(doc["accessors"][index])
    a["bufferView"] = add(view(a["bufferView"]), {})
    accessors.append(a)
names = list(primitive["attributes"])
primitive["attributes"] = {name: i for i, name in enumerate(names)}
primitive["indices"] = len(names)
picture = add(out.getvalue(), {})
doc.update(bufferViews=views, accessors=accessors, buffers=[{"byteLength": len(chunks)}], images=[{"bufferView": picture, "mimeType": "image/jpeg"}], textures=[{"source": 0}])
doc.pop("samplers", None)
doc["materials"] = [{"name": material.get("name", ""), "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": 0.55}}]
primitive["material"] = 0
text = json.dumps(doc, separators=(",", ":")).encode()
text += b" " * (-len(text) % 4)
chunks += b"\0" * (-len(chunks) % 4)
with open(target, "wb") as file:
    file.write(struct.pack("<III", 0x46546C67, 2, 28 + len(text) + len(chunks)))
    file.write(struct.pack("<II", len(text), 0x4E4F534A) + text + struct.pack("<II", len(chunks), 0x004E4942) + chunks)
