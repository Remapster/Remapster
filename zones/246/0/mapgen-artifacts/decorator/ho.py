import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e["id"]=="agency-names":
        e["text"]="labels-larger-again: both Air Travel Agency stand on three lines in the region size between the two halls they name, at the place the remark gives. They keep 4.5 px from the walls of the halls (F004)."
d.append({"id":"dock-names","for":["reviewer"],"applies_to":{"box":[960,515,1230,1515]},
"text":"labels-larger-again: San d'Oria, Kazham, Bastok and Windurst have the type of a place, not of a water name, at the places the remark gives. It says that this is meant and goes before N-06 and N-08. The ends of San d'Oria and Windurst lie where the water fades. Kazham stands left of the grid line at x 1216 (F016)."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
