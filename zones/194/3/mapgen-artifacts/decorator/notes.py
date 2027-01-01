import json
p='out/handoff.json'
h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='way-under-stairs-unlabelled':
        h[i]={"id":"false-wall-leader-on-wall","for":["reviewer"],
        "text":"The remark false-wall-label asks for the label door.false-wall and for its leader to end at the wall line of the ring beside the stairs. So it has no dot, and svgq.py leaders reports that it ends on a wall and on no floor: that is meant. The false wall itself, _5e3 at (1133, 1056), lies under the entrance stairs, 13 px north of the leader's end. The room at I-8 therefore still looks cut off from the ring; the floorplan is right.",
        "applies_to":{"box":[1104,1040,1275,1125]}}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
