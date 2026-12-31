import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='one-way-passage-j9']
h.append({"id":"one-way-passage-j9","for":["reviewer"],"text":"The small red arrow at the end of the passage to 69/4 is asked for by the remark drop-behind-passage-j9. The ledge itself is on map 69/4, so this map has no line there. The 3D view of the zone shows the rock face just behind the ice door _1xl. The arrow has size 0.5; its head lies in the wider part, where floor stays free on both sides.","applies_to":{"box":[1206,1108,1262,1129]}})
json.dump(h,open(p,'w'),indent=2)
