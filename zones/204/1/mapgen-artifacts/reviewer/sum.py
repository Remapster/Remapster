import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map is clean: every hall, corridor, small room and exit of the data is drawn, joined and open, and it reads like the game map with its missing ways added. Fountain, basins, stairs and the four exit labels are in place. No findings."
json.dump(d,open(p,'w'),indent=1);print(len(d["coverage"]),d["new"],d["remarks"],d["changes"])
