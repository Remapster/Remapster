import json
s=open("scratch/build.py").read()
a='"align":"center","valign":"middle","wrap":320},"note":"gamemap: printed at (1186, 509); centred over its arrow"'
assert s.count(a)==1
s=s.replace(a,a.replace('"note"','"link":{"zone":233},"note"'));open("scratch/build.py","w").write(s)
h=json.load(open("out/handoff.json"))
for x in h:
    if x["id"]=="chateau-no-zone-line": x["text"]="The Chateau d'Oraguille label and its arrow come from the game's map. exits.json has no zone line there; the link to zone 233 comes from the zone marker at (1218, 728) in features.geojson."
json.dump(h,open("out/handoff.json","w"),indent=1)
n=open("out/notes.md").read()
b="- Chateau d'Oraguille has no link, as no zone line in the data leads there."
assert b in n
open("out/notes.md","w").write(n.replace(b,"- Chateau d'Oraguille is not in exits.json; its link to zone 233 comes from the zone marker at the drawbridge."))
