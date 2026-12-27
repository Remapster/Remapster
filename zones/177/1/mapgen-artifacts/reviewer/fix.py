import json
p='out/review-delta.json'
d=json.load(open(p))
f=[f for f in d["new"] if f["cell"]=="D-12/b1"][0]
f["box"]=[466,1490,494,1518]
f["ids"]+=["wall-67","wall-68","floor-46","wall-69","wall-70"]
t=f["text"].replace("Also in: L-12, the same mirrored (x 1554 to 1582, y 1468 to 1494).","Also in: L-12, the same mirrored, with wall-67, wall-68 and floor-46 (x 1554 to 1582, y 1490 to 1518; the zone line is at x 1594).")
assert t!=f["text"]; f["text"]=t
d["coverage"].update({"H-11":"lone round room with pale lines, meant","H-12":"head of the south hall follows the data"})
json.dump(d,open(p,"w"),indent=1)
