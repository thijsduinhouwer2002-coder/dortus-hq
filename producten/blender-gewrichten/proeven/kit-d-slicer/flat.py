import sys, re
f, keys, out = sys.argv[1], sys.argv[2:-1], sys.argv[-1]
sec, cur = {}, None
for r in open(f, encoding="utf-8"):
    r = r.rstrip("\n")
    m = re.match(r"^\[(.+)\]$", r)
    if m: cur = m.group(1); sec[cur] = {}; continue
    if cur and " = " in r and not r.startswith("#"):
        k, v = r.split(" = ", 1); sec[cur][k] = v
    elif cur and r.endswith(" =") : sec[cur][r[:-2]] = ""
def res(name):
    s = sec[name]; d = {}
    for p in [x.strip() for x in s.get("inherits", "").split(";") if x.strip()]:
        typ = name.split(":")[0]
        d.update(res(f"{typ}:{p}"))
    d.update(s); return d
alles = {}
for k in keys: alles.update(res(k))
for k in ("inherits", "renamed_from", "compatible_printers", "compatible_printers_condition", "compatible_prints_condition", "alias"):
    alles.pop(k, None)
with open(out, "w") as o:
    for k, v in sorted(alles.items()): o.write(f"{k} = {v}\n")
print(len(alles), "sleutels")
