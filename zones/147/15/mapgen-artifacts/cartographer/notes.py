import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='beyond-exits':
        e['text']="The tunnels and chambers in the data past the three exits to Qulun Dome are left out on purpose; only a fading piece of each way is drawn. The two ways at the burnt hole run on under it on purpose, from the east to x 1606 and from the south to y 950, so that their fade lies hidden there (F005). They need the hole drawn over them: no shape in the data matches it, so it is the decorator's, after the game map, and it has to cover (1606, 984) to (1636, 1000) and (1496, 950) to (1512, 980). It is not in the drawing."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"Both ways now go on under the burnt hole: floor-7 ends at x 1606 (was 1640), floor-9 at y 950 (was 985). On the game map both ends lie wholly in the black, walls included, and no chamber behind is drawn. The hole itself is not in my preview, so I checked the two rims against the game map, not on the finished map.","changed":["floor-7","floor-9"]}],open('out/replies.json','w'),indent=2)
