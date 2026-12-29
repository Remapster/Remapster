import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole mine with its true shape: three halls, the tunnels, the pond and the three passages, all open and joined. It agrees with the game map and the data, and I found no fault. The game map prints no name but its title, so the map rightly has no labels."
json.dump(d,open(p,'w'),indent=1)
