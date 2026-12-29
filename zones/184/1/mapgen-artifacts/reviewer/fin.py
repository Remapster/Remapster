import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The way south from the north corridor now ends at a plain wall at the door _545, as the remark asks, and nothing is drawn past it. The rest of the map agrees with the data and the game map in every cell, the earlier fixes are still in place, and there is no new finding."
d["remarks"]={"cartographer:behind-door-545":"followed"}
json.dump(d,open(p,"w"),indent=1)
