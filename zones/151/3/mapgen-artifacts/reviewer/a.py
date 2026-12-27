import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
 "H-8":"end of the wide passage and the narrow way south to the hall: open, walls join, as on the game map",
 "H-9":"wavy hall wall and green pool as on the game map, both ways in open; the drops listed here are lamp stands and the pool's rim, which need no line"})
json.dump(d,open(p,'w'),indent=1)
