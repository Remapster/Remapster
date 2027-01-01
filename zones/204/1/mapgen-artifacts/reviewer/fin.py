import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="Every hall, corridor, small room and exit of the data is drawn, joined and open, and the map reads like the game map with its missing ways added. The three rubble edges have their ledge lines from wall to wall and small red arrows pointing down, as the two new remarks ask. No findings."
d["remarks"]={"cartographer:rubble-ledges":"followed","decorator:rubble-arrows":"followed"}
json.dump(d,open(p,'w'),indent=1);print(len(d["coverage"]),d["new"],d["changes"])
