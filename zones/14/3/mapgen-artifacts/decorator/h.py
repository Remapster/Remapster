import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='side-devices']
d.append({"id":"side-devices","for":["reviewer"],"applies_to":{"box":[936,1110,1112,1170]},
"text":"For ticket-2026-12-31: in 3D the west device here and its counterpart on 14/1 are the same model (rock back, two arms, dark round plate, ring on top, same place beside the stairs; the hall of 14/1 is turned 90 degrees clockwise). Their drawing is NOT matched with 14/1: the finished map 14/1 is not in the decorator's sandbox. The plates are unchanged, a plain brown circle each (plate-west, plate-east: rm-s-decoration, r 12, no fill). Please compare them with the plates on 14/1. If they differ, send a finding with the shapes of 14/1 (class, fill, radius, inner lines) and they will be copied here."})
json.dump(d,open(p,'w'),indent=2)
