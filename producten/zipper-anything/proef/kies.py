"""Trekt modellen uit Objaverse met een vast lotnummer. python kies.py <set> <map met lijsten> <doelmap>
Sets: oefen, toets1, toets2. Elke soort zit in precies een set, dus geen overlap."""
import gzip, json, os, random, subprocess, sys
SOORTEN = {
    "figuur": ["figurine", "doll", "snowman", "gargoyle", "teddy_bear", "mascot", "puppet", "rag_doll", "costume", "scarecrow",
               "nutcracker", "person", "sculpture", "toy", "statue_(sculpture)", "armor", "gorilla", "monkey"],
    "dier": ["dog", "cat", "lion", "elephant", "frog", "owl", "rabbit", "penguin", "shark", "bear", "hog", "wolf", "cow", "duck",
             "turtle", "tiger", "hippopotamus", "rhinoceros"],
    "ding": ["pumpkin", "vase", "teapot", "trunk", "barrel", "egg", "watermelon", "boot", "suitcase", "piggy_bank", "bottle",
             "cushion", "backpack", "hamburger", "jar"]}
SETS = {"oefen": 0, "toets1": 1, "toets2": 2}
AANTAL = 4                                      # kandidaten per soort, de eerste goede telt


def main(welke, lijsten, doel):
    soort = json.load(gzip.open(lijsten + "/lvis-annotations.json.gz"))
    pad = json.load(gzip.open(lijsten + "/object-paths.json.gz"))
    r = random.Random(20261224)
    uit = []
    for groep, namen in SOORTEN.items():
        namen = sorted(namen)
        r.shuffle(namen)
        for i, naam in enumerate(namen):
            ids = sorted(soort[naam])
            r.shuffle(ids)
            if i % 3 == SETS[welke]:
                uit += [(groep, naam, k, uid) for k, uid in enumerate(ids[:AANTAL])]
    os.makedirs(doel, exist_ok=True)
    klus = []
    for groep, naam, k, uid in uit:
        f = "%s/%s-%d.glb" % (doel, naam.split("_(")[0], k)
        klus.append("https://huggingface.co/datasets/allenai/objaverse/resolve/main/%s\n  out=%s" % (pad[uid], f))
        if not os.path.exists(f):
            subprocess.Popen(["curl", "-sfL", "--retry", "3", "-m", "110", "--max-filesize", "40000000", "-o", f,
                              klus[-1].split("\n")[0]])
    with open(doel + "/lijst.json", "w") as f:
        json.dump([dict(groep=g, soort=n, nr=k, uid=u) for g, n, k, u in uit], f, indent=1)


main(*sys.argv[1:])
