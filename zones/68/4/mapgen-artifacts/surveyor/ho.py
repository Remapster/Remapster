import json
p='out/handoff.json';d=json.load(open(p))
d=[x for x in d if x['id']!='dark-hollows']
d.append({"id":"dark-hollows","for":["cartographer","decorator","reviewer"],"text":"The dark patches and the dark winding band in the big chamber are shallow hollows with glowing plants in them, about half a yalm deep where I measured (bottom at about -9.3, ground around at about -8.8). They are floor: no water, no pits. The band also runs along the foot of the mound, where the side is higher.","applies_to":{"box":[251,256,272,272]}})
json.dump(d,open(p,'w'),indent=1)
