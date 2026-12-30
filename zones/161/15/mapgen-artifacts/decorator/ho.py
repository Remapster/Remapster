import json
p='out/handoff.json';d=json.load(open(p))
i=[k for k,e in enumerate(d) if e['id']=='no-drop-arrows'][0]
d[i:i+1]=[
{"id":"balcony-arrows","for":["reviewer"],"applies_to":{"box":[860,800,1125,1185]},
"text":"Twelve red one-way arrows at K 0.3 stand at the balconies of the four round rooms, as decorator:balcony-drop-arrows asks, at its points and in its directions. Their ids are drop-<room>-<corner>, such as drop-nw-sw. Only drop-nw-nw and drop-nw-sw are written out in the remark; the other ten follow the same pattern and could not be compared with 138/3 from this sandbox. If an id differs there, that arrow would stand twice on the alternate."},
{"id":"hall-ledges-no-arrows","for":["reviewer"],"applies_to":{"box":[918,918,1066,1066]},
"text":"The eight ledges of the great hall, from the raised quarters (4) down into the sunken cross (0), have no arrow. stops.geojson has drops along all of them, with no way back, so E-09 speaks for arrows. The earlier reason against them, their size, no longer holds: at K 0.3 the head reaches about 10 px past the edge, and an arm is 24 px wide. They are left out because balcony-drop-arrows names only the balconies, nobody has reported a try in the game here, and whether 138/3 has arrows there is not known. For the reviewer or the editors to decide."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
