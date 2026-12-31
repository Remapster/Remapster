import json
p="out/trim.json"; d=json.load(open(p))
ids=[232,233,234,235,236,237,238,239,240,242,251,252,255,622,627,717,719,721]
keep={"op":"keep","ids":[f"0:{i}" for i in ids],"why":"the free rock pillars round the disc and by the terrace: they hide no floor, and their whole outline is wanted (F-05)"}
a=d["trims"][0]["ops"]
a[3]={"op":"cut","above":3,"why":"the rock over the lower cave with the upper cave in it, the cliffs that lean over the terrace, ledges and cleft, and the floating rocks over the east rim of the disc"}
del a[4:]; a.append(keep)
b=d["trims"][1]["ops"]
b[1]={"op":"cut","above":3,"why":"the rock over the upper cave"}
del b[2:]
json.dump(d,open(p,"w"),indent=1)
