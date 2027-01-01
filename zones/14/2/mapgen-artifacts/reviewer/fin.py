import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ticket's changes are on the map: both machines are a ring with a pointed shell behind it, and both side spaces beside the landing are drawn. In 3D the hall of 14/1 has the same machine and the same side space. Walls join, the way from the platform to Promyvion - Dem is open, and no fault was found."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
json.dump(d,open(p,'w'),indent=1)
