import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="Both spiral stairs are now open at their top end, and dashes along the rims show how they go on to map 2, as the two new remarks ask. The closed niche at the door _545 is still in place, and the rest of the map agrees with the game map in every cell. There is no new finding."
d["remarks"]={"cartographer:spirals-open":"followed","decorator:spirals-go-on":"followed"}
json.dump(d,open(p,"w"),indent=1); print(len(d["coverage"]),d["new"],d["changes"])
