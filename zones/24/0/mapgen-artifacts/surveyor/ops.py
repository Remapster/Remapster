import json
p='out/trim.json'; t=json.load(open(p))
ops=[{"op":"drop","names":["_tab_w0*","_rat_w0*"],"why":"trees: their crowns hide the ground of the meadows and the tree-lined ways"}]
for b,w in [([357.5,252.5,366,262],"south-east, from the meadow at K-8"),
            ([322,242.5,336,266],"between the middle and the north-east meadow"),
            ([143,265.5,165,284],"west, to the exit at (607, 1104) px"),
            ([186,292,205,310],"south-west, to the exit at (767, 1200) px"),
            ([212,176,219.5,183],"north, at the end of the way from G-6")]:
    ops.append({"op":"cut","above":3,"box":b,"why":"rock over the tunnel "+w})
t["trims"][0]["ops"]=ops
json.dump(t,open(p,'w'),indent=1)
ops[0]["names"].append("_tab_sugi*")
ops.append({"op":"drop","names":["koya_yane"],"why":"roof of the open hut in G-6: its floor lies under it"})
for b,h,w in [([341,201,346.3,205.8],14.5,"rock over the short tunnel west of the north way in K-7"),
              ([335.9,242.3,338.3,245.4],14.5,"rock over the east mouth of the tunnel in J-8; the hill over it counts as floor, so 'above' does not open it"),
              ([322.4,263.5,325.3,266.3],6.5,"rock over the south mouth of the same tunnel, for the same reason"),
              ([357.8,258.6,360.2,261.6],6.5,"rock over the mouth of the tunnel in K-8, for the same reason")]:
    ops.append({"op":"cut","h":h,"box":b,"why":w})
for b,w in [([186,223.4,190.2,226],"F-7"),([244.6,254.6,248.8,257.3],"G-8"),([261.9,311.3,265.6,315],"H-10")]:
    ops.append({"op":"cut","above":3,"box":b,"why":"roof of the lookout in "+w+": its platform is walked on"})
json.dump(t,open(p,'w'),indent=1)
