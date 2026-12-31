import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and true to the data. All six ladder openings now have their ledge line and a red two-way arrow, and the 3D view shows a ladder at each. Halls, tunnels, doors and the ways to 27/1 and 27/3 are open, walls join, and nothing new was found."
d['remarks']={"cartographer:ledges-at-ladder-openings":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']))
