import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-arrow-at-west-hall':
        e['text']="The ledge between the entrance hall and the west hall, the low terrace, has no red arrow, on purpose: remark no-drop-west-hall says nobody can drop there, and stops.geojson has an unseen wall along the whole ledge. The ledge line stays full and without a gap. The cartographer's pale outer wall (terrace-pale) goes with this; no decor lies on the terrace, so nothing of mine had to become pale."
json.dump(h,open(p,'w'),indent=2);open(p,'a').write('\n')
