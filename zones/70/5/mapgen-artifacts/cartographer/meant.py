import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"no-exit-in-data","for":["decorator","reviewer"],"meant":True,"text":"svgq reach calls the whole floor an island, because the brief lists no exit. The way out is the south door to Port Jeuno, which only the game map shows.","applies_to":{"box":[912,924,1092,1108]}})
json.dump(d,open(p,'w'),indent=1)
